"""單集完整渲染＋驗收管線（支援咖啡101與爵士101）。

用法：
  python3 render_ep.py --channel coffee101 --ep EP173 --key 咖啡101_EP173_蛋咖啡 \
      --mp3 ~/render-coffee-jazz/in/咖啡101/EP173.mp3 \
      --work ~/render-coffee-jazz/work/coffee_EP173 \
      --out ~/render-coffee-jazz/out/咖啡101 \
      --model ~/render-coffee-jazz/models/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17
"""
import argparse, json, os, shutil, subprocess, sys
import numpy as np, soundfile as sf

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ENGINE_ROOT = os.path.dirname(BASE_DIR)


def run(cmd, **kw):
    print('>>', ' '.join(cmd), flush=True)
    subprocess.run(cmd, check=True, **kw)


def ffprobe_info(path):
    out = subprocess.check_output([
        'ffprobe', '-v', 'error', '-show_format', '-show_streams', '-of', 'json', path
    ]).decode('utf-8')
    d = json.loads(out)
    v = next((s for s in d['streams'] if s['codec_type'] == 'video'), None)
    a = next((s for s in d['streams'] if s['codec_type'] == 'audio'), None)
    fps = eval(v['r_frame_rate']) if v and '/' in v['r_frame_rate'] else float(v['r_frame_rate'])
    return {
        'width': int(v['width']),
        'height': int(v['height']),
        'fps': round(fps, 2),
        'vcodec': v['codec_name'],
        'acodec': a['codec_name'] if a else None,
        'duration': round(float(d['format']['duration']), 2),
        'size_mb': round(os.path.getsize(path) / (1024 * 1024), 2),
    }


def check_frame0_not_black(mp4_path, tmp_png):
    run(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-i', mp4_path, '-vframes', '1', tmp_png])
    out = subprocess.check_output([
        'ffmpeg', '-nostdin', '-v', 'error', '-i', tmp_png,
        '-vf', 'signalstats', '-f', 'null', '-'
    ], stderr=subprocess.STDOUT)
    # 改用 ffprobe + python 讀灰階平均亮度
    raw = subprocess.check_output([
        'ffmpeg', '-nostdin', '-v', 'error', '-i', tmp_png,
        '-f', 'rawvideo', '-pix_fmt', 'gray', '-'
    ])
    mean_luma = float(np.frombuffer(raw, dtype=np.uint8).mean())
    os.remove(tmp_png)
    return round(mean_luma, 1)


def asr_clip(mp4_path, model_dir, start_sec, dur_sec, tmp_wav):
    import sherpa_onnx
    cmd = ['ffmpeg', '-nostdin', '-y', '-v', 'error']
    if start_sec < 0:
        cmd += ['-sseof', str(start_sec)]
    else:
        cmd += ['-ss', str(start_sec)]
    if dur_sec:
        cmd += ['-t', str(dur_sec)]
    cmd += ['-i', mp4_path, '-ar', '16000', '-ac', '1', tmp_wav]
    run(cmd)
    rec = sherpa_onnx.OfflineRecognizer.from_sense_voice(
        model=os.path.join(model_dir, 'model.int8.onnx'),
        tokens=os.path.join(model_dir, 'tokens.txt'),
        language='zh', use_itn=True
    )
    x, sr = sf.read(tmp_wav)
    if x.ndim > 1:
        x = x[:, 0]
    s = rec.create_stream()
    s.accept_waveform(sr, x.astype(np.float32))
    rec.decode_stream(s)
    os.remove(tmp_wav)
    return s.result.text.strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--channel', required=True, choices=['coffee101', 'jazz101'])
    ap.add_argument('--ep', required=True)
    ap.add_argument('--key', required=True)
    ap.add_argument('--mp3', required=True)
    ap.add_argument('--work', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--model', required=True)
    args = ap.parse_args()

    py = sys.executable
    html = os.path.join(ENGINE_ROOT, args.channel, 'eng_ep.html')
    ep_dir = os.path.join(ENGINE_ROOT, args.channel, 'episodes', args.ep)
    shot_js = os.path.join(BASE_DIR, 'shot_ep.js')
    audio_py = os.path.join(BASE_DIR, 'audio_ep.py')

    os.makedirs(args.work, exist_ok=True)
    os.makedirs(args.out, exist_ok=True)

    # 0. 確保 a44.wav 存在（若尚未轉檔就從 mp3 轉出）
    w44 = os.path.join(args.work, 'a44.wav')
    if not os.path.exists(w44):
        run(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-i', args.mp3, '-ar', '44100', '-ac', '1', w44])

    # 1. 混音
    run([py, audio_py, '--ep-dir', ep_dir, '--work', args.work])

    # 2. 截圖（stills + preview + frames）
    stills_dir = os.path.join(args.work, 'stills')
    preview_dir = os.path.join(args.work, 'preview')
    frames_dir = os.path.join(args.work, 'frames')
    if os.path.exists(stills_dir):
        shutil.rmtree(stills_dir)
    if os.path.exists(frames_dir):
        shutil.rmtree(frames_dir)

    run(['node', shot_js, html, args.ep, 'stills', stills_dir])
    run(['node', shot_js, html, args.ep, 'preview', preview_dir])
    run(['node', shot_js, html, args.ep, 'frames', frames_dir])

    # 3. 場景縮圖總表
    n_stills = len([f for f in os.listdir(stills_dir) if f.endswith('.jpg')])
    rows = (n_stills + 3) // 4
    bg_hex = '0x3B2314' if args.channel == 'coffee101' else '0x0E1620'
    contact_png = os.path.join(args.work, f'contact_{args.channel}_{args.ep}.png')
    run([
        'ffmpeg', '-nostdin', '-y', '-v', 'error',
        '-pattern_type', 'glob', '-i', os.path.join(stills_dir, 's*.jpg'),
        '-vf', f'scale=270:480,tile=4x{rows}:padding=8:margin=8:color={bg_hex}',
        contact_png
    ])

    # 4. 合成兩版 MP4
    outputs = {}
    for tag, suffix in [('music', '配音配樂版'), ('sfx', '人聲音效版')]:
        wav = os.path.join(args.work, f'e_{tag}.wav')
        mp4 = os.path.join(args.out, f'{args.key}_{suffix}.mp4')
        run([
            'ffmpeg', '-nostdin', '-y', '-v', 'error',
            '-framerate', '30', '-i', os.path.join(frames_dir, 'f%04d.jpg'),
            '-i', wav,
            '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p',
            '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart',
            mp4
        ])
        outputs[tag] = mp4

    # 5. 立即刪除逐格截圖以節省硬碟空間
    shutil.rmtree(frames_dir)

    # 6. 驗收（ffprobe + 第 0 秒亮度 + 前 20 秒／最後 4 秒 ASR）
    mp3_dur = round(float(subprocess.check_output([
        'ffprobe', '-v', 'error', '-show_entries', 'format=duration',
        '-of', 'default=noprint_wrappers=1:nokey=1', args.mp3
    ]).decode().strip()), 2)

    qa = {'mp3_dur': mp3_dur, 'files': {}}
    for tag, mp4 in outputs.items():
        info = ffprobe_info(mp4)
        info['dur_diff'] = round(abs(info['duration'] - mp3_dur), 2)
        info['frame0_luma'] = check_frame0_not_black(mp4, os.path.join(args.work, f'f0_{tag}.png'))
        info['pass_spec'] = (
            info['width'] == 1080 and info['height'] == 1920 and
            abs(info['fps'] - 30.0) < 0.1 and
            info['vcodec'] == 'h264' and info['acodec'] == 'aac' and
            info['dur_diff'] <= 0.6 and info['frame0_luma'] > 10.0
        )
        qa['files'][tag] = info

    qa['asr_first20s'] = asr_clip(outputs['music'], args.model, 0, 20, os.path.join(args.work, 'chk_first20.wav'))
    qa['asr_last4s'] = asr_clip(outputs['music'], args.model, -4, None, os.path.join(args.work, 'chk_last4.wav'))
    qa['contact_png'] = contact_png
    qa['preview_dir'] = preview_dir

    qa_path = os.path.join(args.work, 'qa.json')
    json.dump(qa, open(qa_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('QA RESULT:', json.dumps(qa, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
