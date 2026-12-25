"""批次渲染與 Drive 交付腳本（支援平行渲染、磁碟空間檢查、整批 3 格縮圖總表）。

用法：
  python3 run_batch.py --batch C1 --workers 3 --spec batch_C1.json
"""
import argparse, concurrent.futures, json, os, shutil, subprocess, sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RENDER_EP = os.path.join(BASE_DIR, 'render_ep.py')
HOME = os.path.expanduser('~')
MODEL_DIR = os.path.join(HOME, 'render-coffee-jazz/models/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17')
DRIVE_T034 = os.path.join(
    HOME,
    'Library/CloudStorage/GoogleDrive-jay0916746661@gmail.com/我的雲端硬碟/AI 共同大腦/20_Gemini交件/antigravity/T034'
)


def free_gb(path=HOME):
    st = os.statvfs(path)
    return (st.f_bavail * st.f_frsize) / (1024 ** 3)


def render_one(item):
    ch = item['channel']       # 'coffee101' or 'jazz101'
    ch_zh = '咖啡101' if ch == 'coffee101' else '爵士101'
    ep = item['ep']            # e.g. 'EP174'
    key = item['key']          # e.g. '咖啡101_EP174_手沖分段注水'
    mp3 = os.path.join(HOME, 'render-coffee-jazz/in', ch_zh, f'{ep}.mp3')
    work = os.path.join(HOME, 'render-coffee-jazz/work', f'{ch}_{ep}')
    out = os.path.join(HOME, 'render-coffee-jazz/out', ch_zh)

    if free_gb() < 5.0:
        return {'ep': ep, 'channel': ch_zh, 'key': key, 'ok': False, 'error': f'磁碟空間不足 ({free_gb():.1f} GB)'}

    cmd = [
        sys.executable, RENDER_EP,
        '--channel', ch, '--ep', ep, '--key', key,
        '--mp3', mp3, '--work', work, '--out', out, '--model', MODEL_DIR
    ]
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, check=True)
        qa = json.load(open(os.path.join(work, 'qa.json'), encoding='utf-8'))
        # 複製兩版 MP4 到 Drive
        drive_ch = os.path.join(DRIVE_T034, ch_zh)
        os.makedirs(drive_ch, exist_ok=True)
        for suffix in ('配音配樂版', '人聲音效版'):
            src_mp4 = os.path.join(out, f'{key}_{suffix}.mp4')
            shutil.copy2(src_mp4, os.path.join(drive_ch, f'{key}_{suffix}.mp4'))
        # 清理本機 work 的大 wav（留 qa.json, preview, contact_png）
        for wfile in ('a16.wav', 'a44.wav', 'e_music.wav', 'e_sfx.wav'):
            wp = os.path.join(work, wfile)
            if os.path.exists(wp):
                os.remove(wp)
        return {'ep': ep, 'channel': ch_zh, 'key': key, 'ok': True, 'qa': qa, 'work': work}
    except subprocess.CalledProcessError as e:
        return {'ep': ep, 'channel': ch_zh, 'key': key, 'ok': False, 'error': (e.stderr or e.stdout)[-500:]}


def make_batch_contact(batch_name, results):
    # 每個成功集數取 3 張 preview PNG（開頭、中段、結尾），拼成整批縮圖總表（3 欄 x N 列）
    ok_items = [r for r in results if r['ok']]
    if not ok_items:
        return None
    tmp_dir = os.path.join(HOME, 'render-coffee-jazz/work', f'batch_sheet_{batch_name}')
    os.makedirs(tmp_dir, exist_ok=True)
    idx = 0
    for r in ok_items:
        pdir = os.path.join(r['work'], 'preview')
        for fn in ('01_start.png', '02_mid.png', '03_end.png'):
            src = os.path.join(pdir, fn)
            if os.path.exists(src):
                shutil.copy2(src, os.path.join(tmp_dir, f'p{idx:03d}.png'))
                idx += 1
    rows = len(ok_items)
    out_png = os.path.join(HOME, 'render-coffee-jazz/work', f'batch_{batch_name}_contact.png')
    subprocess.run([
        'ffmpeg', '-nostdin', '-y', '-v', 'error',
        '-pattern_type', 'glob', '-i', os.path.join(tmp_dir, 'p*.png'),
        '-vf', f'scale=270:480,tile=3x{rows}:padding=6:margin=8:color=0x222222',
        out_png
    ], check=True)
    shutil.rmtree(tmp_dir)
    os.makedirs(os.path.join(DRIVE_T034, 'preview'), exist_ok=True)
    shutil.copy2(out_png, os.path.join(DRIVE_T034, 'preview', f'batch_{batch_name}_contact.png'))
    return out_png


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--batch', required=True)
    ap.add_argument('--spec', required=True)
    ap.add_argument('--workers', type=int, default=3)
    args = ap.parse_args()

    items = json.load(open(args.spec, encoding='utf-8'))
    print(f'[{args.batch}] Starting {len(items)} episodes (workers={args.workers}, free={free_gb():.1f} GB)', flush=True)
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = [ex.submit(render_one, it) for it in items]
        for fut in futs:
            r = fut.result()
            results.append(r)
            if r['ok']:
                m = r['qa']['files']['music']
                s = r['qa']['files']['sfx']
                print(f"  [OK] {r['channel']} {r['ep']} {r['key']} | {m['duration']}s | {m['size_mb']}/{s['size_mb']}MB | spec={m['pass_spec'] and s['pass_spec']}", flush=True)
            else:
                print(f"  [FAIL] {r['channel']} {r['ep']}: {r['error']}", flush=True)

    sheet = make_batch_contact(args.batch, results)
    summary_path = os.path.join(HOME, 'render-coffee-jazz/work', f'batch_{args.batch}_summary.json')
    json.dump({'batch': args.batch, 'free_gb': round(free_gb(), 1), 'sheet': sheet, 'results': results},
              open(summary_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(f'[{args.batch}] DONE. Summary: {summary_path} | Free: {free_gb():.1f} GB', flush=True)


if __name__ == '__main__':
    main()
