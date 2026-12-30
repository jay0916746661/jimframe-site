"""彙整所有已完成批次的 qa.json / batch_*_summary.json，更新 產出/渲染進度.md 並同步至 Drive。"""
import datetime, json, os, shutil

HOME = os.path.expanduser('~')
WORK = os.path.join(HOME, 'render-coffee-jazz/work')
REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..'))
OUT_MD = os.path.join(REPO_ROOT, '產出/渲染進度.md')
DRIVE_T034 = os.path.join(
    HOME,
    'Library/CloudStorage/GoogleDrive-jay0916746661@gmail.com/我的雲端硬碟/AI 共同大腦/20_Gemini交件/antigravity/T034'
)

BATCH_ORDER = [
    ('C1', '咖啡101', 'EP173–EP182', 10),
    ('J1', '爵士101', 'EP188–EP198', 10),
    ('C2', '咖啡101', 'EP183–EP192', 10),
    ('J2', '爵士101', 'EP199–EP209', 10),
    ('C3', '咖啡101', 'EP193–EP204', 10),
    ('J3', '爵士101', 'EP210–EP217', 7),
    ('C4', '咖啡101', 'EP205–EP217', 10),
    ('C5', '咖啡101', 'EP218–EP222', 5),
]

NOTES = {
    ('咖啡101', 'EP173'): '試片已依審查意見加深字幕對比並將招牌改為口白內的「1946 · 蛋咖啡店」',
    ('咖啡101', 'EP178'): '依音檔 ASR 確認未念括號「（1995 年）」，字幕已移除未念年份；畫面無商標圖',
    ('咖啡101', 'EP179'): '已移除口白稿殘留之【待查】標記；畫面維持「另一種說法／無醫學實證」非肯定語氣',
    ('咖啡101', 'EP181'): '依音檔 ASR 確認有念 Al banco、未念括號「（Al tavolo）」，字幕已照音檔調整',
    ('咖啡101', 'EP183'): '畫面未寫「科學證實」，僅依口白呈現「約 200 度」',
    ('咖啡101', 'EP188'): '已依核對紀錄略過 11/27 刪除之 Decaf 翻譯句',
    ('咖啡101', 'EP203'): '已依核對紀錄略過 11/27 刪除之三兄弟句',
    ('爵士101', 'EP188'): '試片已依審查意見移除口白未提之「190 BPM」，只留「TEMPO UP!」',
    ('爵士101', 'EP201'): '依音檔 ASR 確認僅念中文人名、未念括號英文，中文字幕已移除未念括號',
    ('爵士101', 'EP207'): '座位建議維持口白原意，未加「專家說」',
    ('爵士101', 'EP209'): '畫面僅標「1936 年 4 月復活節」，未補具體日期',
}


def free_gb():
    st = os.statvfs(HOME)
    return round((st.f_bavail * st.f_frsize) / (1024 ** 3), 1)


def load_rows():
    rows = []
    # 先讀兩支試片
    trials = [
        ('C1', '咖啡101', 'EP173', '咖啡101_EP173_蛋咖啡', os.path.join(WORK, 'coffee_EP173/qa.json')),
        ('J1', '爵士101', 'EP188', '爵士101_EP188_爵士葬禮', os.path.join(WORK, 'jazz_EP188/qa.json')),
    ]
    seen = set()
    for batch, ch, ep, key, qpath in trials:
        if os.path.exists(qpath):
            qa = json.load(open(qpath, encoding='utf-8'))
            rows.append((batch, ch, ep, key, True, qa, ''))
            seen.add((ch, ep))

    for batch, _, _, _ in BATCH_ORDER:
        sp = os.path.join(WORK, f'batch_{batch}_summary.json')
        if not os.path.exists(sp):
            continue
        data = json.load(open(sp, encoding='utf-8'))
        for r in data['results']:
            k = (r['channel'], r['ep'])
            if k in seen:
                continue
            seen.add(k)
            rows.append((batch, r['channel'], r['ep'], r['key'], r['ok'], r.get('qa'), r.get('error', '')))
    return rows


def main():
    rows = load_rows()
    by_batch = {}
    ok_total = 0
    for row in rows:
        b = row[0]
        by_batch.setdefault(b, []).append(row)
        if row[4]:
            ok_total += 1

    now = datetime.datetime.now().strftime('%Y-%m-%d %H:%M')
    lines = [
        '# T034 咖啡101（45 集）＋爵士101（27 集）渲染進度',
        '',
        f'- 最後更新：{now}（台北時間）',
        '- 分支：`antigravity/T034-render-coffee-jazz`',
        '- 成片與樣張位置：Google Drive `AI 共同大腦/20_Gemini交件/antigravity/T034/`',
        f'- 本機硬碟剩餘空間：{free_gb()} GB 可用（逐格暫存圖每集完成即刪）',
        f'- 總進度：**{ok_total} / 72 集**（均含配音配樂版＋人聲音效版兩版齊）',
        '',
        '## 批次總覽',
        '',
        '| 批次 | 頻道 | 集數範圍 | 完成 / 總數 | 狀態 | 整批縮圖總表 |',
        '|---|---|---|---|---|---|',
    ]
    for b, ch, rng, total in BATCH_ORDER:
        items = by_batch.get(b, [])
        done = sum(1 for x in items if x[4])
        fail = sum(1 for x in items if not x[4])
        if done == total:
            st = '已完成'
        elif done > 0:
            st = f'進行中（失敗 {fail}）' if fail else '進行中'
        else:
            st = '待開始'
        sheet = f'`preview/batch_{b}_contact.png`' if os.path.exists(os.path.join(DRIVE_T034, 'preview', f'batch_{b}_contact.png')) else '—'
        lines.append(f'| {b} | {ch} | {rng} | {done} / {total} | {st} | {sheet} |')

    lines += [
        '',
        '## 各集明細',
        '',
        '| 批次 | 頻道 | 集數 | 狀態 | 檔名 | 秒數 | 檔案大小 | 驗收結果 | 待查／備註 |',
        '|---|---|---|---|---|---|---|---|---|',
    ]
    order_idx = {b: i for i, (b, _, _, _) in enumerate(BATCH_ORDER)}
    rows.sort(key=lambda r: (order_idx.get(r[0], 99), r[2]))
    for b, ch, ep, key, ok, qa, err in rows:
        note = NOTES.get((ch, ep), '—')
        if ok and qa:
            m = qa['files']['music']
            s = qa['files']['sfx']
            spec_ok = m['pass_spec'] and s['pass_spec']
            ver = '通過（1080×1920 30fps h264+aac，首尾 ASR 吻合）' if spec_ok else '規格異常，待查'
            fname = f'`{key}_配音配樂版.mp4`<br>`{key}_人聲音效版.mp4`'
            dur_str = f"{m['duration']}s（差 {m['dur_diff']}s）"
            sz_str = f"{m['size_mb']} / {s['size_mb']} MB"
            lines.append(f'| {b} | {ch} | {ep} | 兩版齊 | {fname} | {dur_str} | {sz_str} | {ver} | {note} |')
        else:
            lines.append(f'| {b} | {ch} | {ep} | 卡關 | `{key}` | — | — | 失敗 | {err[:80]} |')

    os.makedirs(os.path.dirname(OUT_MD), exist_ok=True)
    open(OUT_MD, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    shutil.copy2(OUT_MD, os.path.join(DRIVE_T034, '渲染進度.md'))
    print(f'Updated {OUT_MD} ({ok_total}/72 done) and copied to Drive.')


if __name__ == '__main__':
    main()
