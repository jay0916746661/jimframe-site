"""一集一個設定檔的語音對時（通用版，取代一批 9 集寫死的 align_ep.py 流程）。

用法：
  python3 prep_ep.py --mp3 EP173.mp3 --txt EP173.txt --model <sensevoice 資料夾> --out <集數資料夾> \
      [--drop "要從口白稿拿掉的整句"]...

輸出（都在 --out）：
  asr.txt      整集辨識全文＋每個字的時間
  align.json   每句、每個子句的開始時間、對齊率
  epdata.js    給 eng.html 用：var EPD=[{dur,sst,clauses}]
規則：
  - 句子以「。！？」切；超過 40 個中文字的長句在最靠近中間的逗號再切成兩個場景；
    5 個中文字以下的短句併進前一句（例：「留言告訴我。」）。
  - 字幕子句以「，、：；」切，太短（4 字以下）併到下一個子句。
  - 片長＝音檔長度＋0.3 秒（驗收要求與 mp3 差 0.6 秒內）。
"""
import argparse, json, re, subprocess, difflib, os
import numpy as np, soundfile as sf

HAN = r'[\u4e00-\u9fff]'


def nhan(s):
    return len(re.findall(HAN, s))


def normalize_ws(text):
    # 移除【待查】標記與換行、CJK 之間的多餘空白，保留英文單字間的空白（例如 Second Line）
    text = re.sub(r'【待查】|\[待查\]', '', text)
    text = re.sub(r'[\r\n\t]+', '', text)
    text = re.sub(r' {2,}', ' ', text)
    text = re.sub(r'(?<![A-Za-z0-9]) (?![A-Za-z0-9])', '', text)
    return text.strip()


def split_sents(text):
    text = normalize_ws(text)
    out, buf = [], ''
    i = 0
    while i < len(text):
        c = text[i]; buf += c
        if c in '。！？!?':
            while i + 1 < len(text) and text[i + 1] in '」』）)”"':
                i += 1; buf += text[i]
            out.append(buf.strip()); buf = ''
        i += 1
    if buf.strip(): out.append(buf.strip())
    return out


def split_long(s, lim=40):
    if nhan(s) <= lim: return [s]
    cut = [m.end() for m in re.finditer(r'[，；：]', s)]
    cut = [c for c in cut if 8 <= nhan(s[:c]) and nhan(s[c:]) >= 8]
    if not cut: return [s]
    mid = len(s) / 2; c = min(cut, key=lambda x: abs(x - mid))
    return split_long(s[:c], lim) + split_long(s[c:], lim)


def make_scenes(text, drops):
    text = normalize_ws(text)
    for d in drops:
        d = normalize_ws(d)
        if d not in text: raise SystemExit('找不到要刪的句子：' + d)
        text = text.replace(d, '')
    sents = []
    for s in split_sents(text):
        for p in split_long(s): sents.append(p)
    merged = []
    for s in sents:
        if merged and nhan(s) <= 5: merged[-1] += s
        else: merged.append(s)
    return merged


def split_clauses(s):
    parts = re.findall(r'[^，、：；。！？!?]+[，、：；。！？!?」』）)”"]*', s)
    parts = [p for p in parts if p.strip()]
    out = []
    carry = ''
    for p in parts:
        p = carry + p; carry = ''
        if nhan(p) <= 4 and not re.search(r'[A-Za-z]{3,}', p): carry = p; continue
        out.append(p)
    if carry:
        if out: out[-1] += carry
        else: out.append(carry)
    return out


def units(s, cc, lazy_pinyin, cn2an):
    s = re.sub(r'\d+(\.\d+)?', lambda m: _num(m.group(0), cn2an), s)
    out = []
    for c in s:
        if re.match(HAN, c): out.append(lazy_pinyin(cc.convert(c))[0])
        elif re.match(r'[A-Za-z]', c): out.append(c.lower())
    return out


def _num(x, cn2an):
    try:
        if len(x) == 4 and x.isdigit() and 1000 <= int(x) <= 2099:  # 年份照字念：一九四六
            return ''.join('零一二三四五六七八九'[int(d)] for d in x)
        return cn2an.an2cn(x)
    except Exception:
        return x


def asr(model, wav16):
    import sherpa_onnx
    rec = sherpa_onnx.OfflineRecognizer.from_sense_voice(model=model + '/model.int8.onnx', tokens=model + '/tokens.txt', language='zh', use_itn=True)
    x, sr = sf.read(wav16); x = x if x.ndim == 1 else x[:, 0]
    # 分段辨識（每段 ≤ 25 秒、在靜音處切），避免長檔時間戳飄
    toks, text = [], ''
    seg = segments(x, sr)
    for a, b in seg:
        s = rec.create_stream(); s.accept_waveform(sr, x[a:b].astype(np.float32)); rec.decode_stream(s)
        r = s.result; text += r.text
        for t, ts in zip(r.tokens, r.timestamps): toks.append((round(ts + a / sr, 2), t))
    return text, toks


def segments(x, sr, maxlen=25.0):
    hop = int(sr * 0.02); n = len(x) // hop
    e = np.array([np.sqrt(np.mean(x[i * hop:(i + 1) * hop] ** 2)) for i in range(n)])
    thr = max(1e-4, np.percentile(e, 20) * 1.5)
    segs, start = [], 0
    while start < len(x):
        if (len(x) - start) / sr <= maxlen: segs.append((start, len(x))); break
        lo = start + int(sr * maxlen * 0.6); hi = start + int(sr * maxlen)
        a, b = lo // hop, min(n, hi // hop)
        k = a + int(np.argmin([np.mean(e[j:j + 10]) for j in range(a, b)])) + 5
        cut = k * hop; segs.append((start, cut)); start = cut
    return segs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--mp3', required=True); ap.add_argument('--txt', required=True)
    ap.add_argument('--model', required=True); ap.add_argument('--out', required=True)
    ap.add_argument('--work', required=True, help='暫存資料夾（wav）')
    ap.add_argument('--drop', action='append', default=[])
    A = ap.parse_args()
    import opencc, cn2an
    from pypinyin import lazy_pinyin
    cc = opencc.OpenCC('t2s')
    os.makedirs(A.out, exist_ok=True); os.makedirs(A.work, exist_ok=True)
    w16 = os.path.join(A.work, 'a16.wav'); w44 = os.path.join(A.work, 'a44.wav')
    subprocess.run(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-i', A.mp3, '-ar', '16000', '-ac', '1', w16], check=True)
    subprocess.run(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-i', A.mp3, '-ar', '44100', '-ac', '1', w44], check=True)
    adur = sf.info(w44).duration

    text, toks = asr(A.model, w16)
    with open(os.path.join(A.out, 'asr.txt'), 'w') as f:
        f.write(text + '\n' + ' | '.join('%.2f %s' % t for t in toks))

    scenes = make_scenes(open(A.txt, encoding='utf-8').read(), A.drop)
    clauses = []
    for si, s in enumerate(scenes):
        for c in split_clauses(s): clauses.append({'t': c, 's': si})

    au = []
    for k, (tm, b) in enumerate(toks):
        nxt = toks[k + 1][0] if k + 1 < len(toks) else tm + 0.3
        u = units(b, cc, lazy_pinyin, cn2an)
        for j, p in enumerate(u): au.append((p, tm + min(0.3, nxt - tm) * j / max(1, len(u))))
    su, sid = [], []
    for ci, c in enumerate(clauses):
        for p in units(c['t'], cc, lazy_pinyin, cn2an): su.append(p); sid.append(ci)
    sm = difflib.SequenceMatcher(None, su, [p for p, _ in au], autojunk=False)
    mt = [None] * len(su)
    for bl in sm.get_matching_blocks():
        for k in range(bl.size): mt[bl.a + k] = au[bl.b + k][1]
    cov = sum(x is not None for x in mt) / max(1, len(mt))
    st, ccov = [], []
    for ci in range(len(clauses)):
        idx = [k for k in range(len(su)) if sid[k] == ci]
        ts = [mt[k] for k in idx if mt[k] is not None]
        ccov.append(len(ts) / max(1, len(idx)))
        st.append(min(ts) if ts else None)
    for i in range(len(st)):
        if st[i] is None:
            p = next((st[j] for j in range(i - 1, -1, -1) if st[j] is not None), 0)
            n = next((st[j] for j in range(i + 1, len(st)) if st[j] is not None), p + 2)
            st[i] = (p + n) / 2
        if i and st[i] <= st[i - 1]: st[i] = st[i - 1] + 0.2
    for c, s, v in zip(clauses, st, ccov): c['st'] = round(max(0, s - 0.03), 2); c['cov'] = round(v, 2)
    sst = [min(c['st'] for c in clauses if c['s'] == s) for s in range(len(scenes))]
    sst[0] = 0
    dur = round(adur + 0.3, 2)
    low = [{'s': c['s'], 't': c['t'], 'cov': c['cov']} for c in clauses if c['cov'] < 0.5]
    res = {'audio_dur': round(adur, 2), 'dur': dur, 'coverage': round(cov, 3), 'scenes': scenes, 'sst': sst,
           'clauses': clauses, 'low_coverage': low}
    json.dump(res, open(os.path.join(A.out, 'align.json'), 'w'), ensure_ascii=False, indent=1)
    open(os.path.join(A.out, 'epdata.js'), 'w').write('var EPD=' + json.dumps([{'dur': dur, 'sst': sst, 'clauses': [{'t': c['t'], 'st': c['st']} for c in clauses]}], ensure_ascii=False) + ';\n')
    print(json.dumps({'coverage': res['coverage'], 'dur': dur, 'n_scenes': len(scenes), 'low': low}, ensure_ascii=False))
    for i, s in enumerate(scenes): print(i, sst[i], s)


if __name__ == '__main__':
    main()
