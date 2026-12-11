# 單集對時：口白稿 txt + asr.py 輸出 → 每句開始時間（sst）與每個子句開始時間（clauses）
# 用法：python3 align_one.py script.txt asr.txt audio_dur out.json [timing.json EPkey]
import re, json, sys, difflib, opencc, cn2an
from pypinyin import lazy_pinyin
cc = opencc.OpenCC('t2s')
txt, asrf, dur, out = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
def units(s):
    o = []
    for c in s:
        if re.match(r'[一-鿿]', c): o.append(lazy_pinyin(cc.convert(c))[0])
        elif re.match(r'[A-Za-z]', c): o.append(c.lower())
    return o
def num2cn(s):
    return re.sub(r'\d+', lambda m: cn2an.an2cn(m.group(0), 'direct') if len(m.group(0)) == 4 else cn2an.an2cn(m.group(0)), s)
text = re.sub(r'\s+', ' ', open(txt).read().strip())
text = re.sub(r'(?<![A-Za-z]) | (?![A-Za-z])', '', text)  # 只保留英文字之間的空格
# sentences: end at 。？！ outside quotes (a following 」 stays with it)
sents, cur, q = [], '', 0
for i, c in enumerate(text):
    cur += c
    if c == '「': q += 1
    elif c == '」':
        q -= 1
        if q == 0 and cur[-2] in '。？！' and (i + 1 >= len(text) or text[i+1] not in '，。'): sents.append(cur); cur = ''
    elif c in '。？！' and q == 0: sents.append(cur); cur = ''
if cur: sents.append(cur)
# clauses (subtitle units): split at ，。：；？！ outside quotes
clauses = []
for si, s in enumerate(sents):
    cur, q = '', 0
    for c in s:
        cur += c
        if c == '「': q += 1
        elif c == '」': q -= 1
        if c in '，。：；？！」' and q == 0 and cur.strip('」'):
            if c == '」' and not re.search(r'[。？！]」$', cur): continue
            clauses.append({'t': cur, 's': si}); cur = ''
    if cur: clauses.append({'t': cur, 's': si})
# merge very short clauses into the previous one of the same sentence
m = []
for c in clauses:
    if m and m[-1]['s'] == c['s'] and len(re.sub(r'[^一-鿿A-Za-z0-9]', '', c['t'])) <= 2: m[-1]['t'] += c['t']
    else: m.append(c)
clauses = m
raw = open(asrf).read().split('\n', 1)[1]
toks = []
for x in raw.split('|'):
    x = x.strip()
    if x: p, _, b = x.partition(' '); toks.append((float(p), b.strip()))
au = []
for k, (tm, b) in enumerate(toks):
    nxt = toks[k+1][0] if k + 1 < len(toks) else tm + 0.3
    if re.search(r'\d', b):
        try: b = num2cn(b)
        except Exception: pass
    u = units(b)
    for j, p in enumerate(u): au.append((p, tm + min(0.3, nxt - tm) * j / max(1, len(u))))
su, sid = [], []
for ci, c in enumerate(clauses):
    for p in units(num2cn(c['t'])): su.append(p); sid.append(ci)
sm = difflib.SequenceMatcher(None, su, [p for p, _ in au], autojunk=False)
mt = [None] * len(su)
for bl in sm.get_matching_blocks():
    for k in range(bl.size): mt[bl.a+k] = au[bl.b+k][1]
cov = sum(x is not None for x in mt) / len(mt)
st = []
for ci in range(len(clauses)):
    ts = [mt[k] for k in range(len(su)) if sid[k] == ci and mt[k] is not None]
    st.append(min(ts) if ts else None)
for i in range(len(st)):
    if st[i] is None:
        p = next((st[j] for j in range(i-1, -1, -1) if st[j] is not None), 0)
        n = next((st[j] for j in range(i+1, len(st)) if st[j] is not None), p + 2)
        st[i] = (p + n) / 2; print('補插值', clauses[i]['t'])
    if i and st[i] <= st[i-1]: st[i] = st[i-1] + 0.2
for c, s in zip(clauses, st): c['st'] = round(max(0, s - 0.03), 2)
sst = [min(c['st'] for c in clauses if c['s'] == s) for s in range(len(sents))]
sst[0] = 0
if len(sys.argv) > 6:  # 已有對時資料：句子開始時間以它為準，並比對差距
    T = json.load(open(sys.argv[5]))[sys.argv[6]]['sents']
    assert len(T) == len(sents), (len(T), len(sents))
    diffs = [round(abs(a - b['start']), 2) for a, b in zip(sst, T)]
    print('與既有對時的句首差（秒）', diffs)
    sst = [round(b['start'], 2) for b in T]
    for s in range(len(sents)):  # 每句第一個子句對齊到句首
        first = next(c for c in clauses if c['s'] == s); first['st'] = max(sst[s], 0)
print('coverage', round(cov, 3), 'sentences', len(sents), 'clauses', len(clauses))
for i, s in enumerate(sents): print(i, sst[i], s)
json.dump({'dur': round(dur, 2), 'sst': sst, 'sents': sents, 'clauses': [{'t': c['t'], 'st': c['st'], 's': c['s']} for c in clauses]}, open(out, 'w'), ensure_ascii=False, indent=1)
