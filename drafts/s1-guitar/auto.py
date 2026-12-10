"""六弦101 S1 自動組裝：從集數稿（scripts/epNN.json）自動排出 S1 紙卡場景。
用法：python3 auto.py 41 thumbs out.jpg ｜ python3 auto.py 41 0 900 /dev/stdout ｜ python3 auto.py 41 sfx
每句一場：上方「年份／數字滾動」或標題膠囊 → 照片紙卡左右滑入（小角度、回彈）→ 重點詞膠囊 → 第三個動作（手繪圈／蓋章／書寫體英文／第二張卡）；
有地圖的那句放航線地圖卡；有效果示範的那句放「聽聽看」卡；最後一句放兩張卡擺動＋提問＋留言膠囊。"""
import sys, os, re, json, math, random
EP = sys.argv[1]; sys.argv = [sys.argv[0]] + sys.argv[2:]
sys.path.insert(0, '/home/claude/g3'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gs_common import *
from gs_common import _wrap

G3 = '/home/claude/g3'
D = json.load(open(f'{G3}/scripts/ep{EP}.json', encoding='utf-8'))
META = json.load(open(f'{G3}/photos/meta.json'))
for k, v in json.load(open(f'{G3}/lk3.json')).items():
    if k not in META and v.get('title'): META[k] = dict(title=v['title'], author=v['author'], license=v['license'])
DROP = set(open(f'{G3}/dropped.txt').read().split())
EXTRA = json.load(open(HERE + '/extra_photos.json')).get(EP, []) if os.path.exists(HERE + '/extra_photos.json') else []
_tm = json.load(open(f'{G3}/out/ep{EP}_s1timing.json'))
T = [0.0] + [s - .15 for s in _tm['starts'][1:]]; DUR = _tm['dur']; N = len(D['disp'])
DEMO = None
if D.get('demo'):
    di = D['demo']['scene']; DEMO = dict(scene=di, t0=_tm['ends'][di] + .35, sec=D['demo']['sec'], label=D['demo']['label'])

# ── 照片 ──
def okp(k): return k and k not in DROP and os.path.exists(f'{G3}/photos/{k}.jpg') and k in META
PK = lambda k: k if (k or '').startswith('p') else f'p{EP}_{k}'
keys_all = [PK(p['key']) for p in D['photos'] if okp(PK(p['key']))] + [k for k in EXTRA if okp(k)]
TAG = {PK(p['key']): p.get('tag', '') for p in D['photos']}
import shutil
for k in keys_all:
    if not os.path.exists(f'{HERE}/ph/{k}.jpg'): shutil.copy(f'{G3}/photos/{k}.jpg', f'{HERE}/ph/{k}.jpg')
def cred(k):
    m = META[k]; ti = re.sub(r'\.(jpe?g|png|tif)$', '', m['title'], flags=re.I).replace('_', ' ')
    au = re.sub(r'\s+', ' ', m.get('author', '')).strip()[:30] or '佚名'
    return f"{au}｜{ti}{('（' + TAG[k] + '）') if TAG.get(k) in ('同型號', '示意') else ''}｜{m.get('license', '')}"
CRED = {k: cred(k) for k in keys_all}
sp = D.get('scene_photo') or []
SP = []
for i in range(N):
    k = PK(sp[i]) if i < len(sp) and sp[i] else None
    SP.append(k if okp(k) else None)
# 沒有照片的句子：輪流用本集其他照片，避免連續兩句同一張
used = [k for k in SP if k]
pool = keys_all[:] or [None]
for i in range(N):
    if SP[i] is None and keys_all:
        cand = [k for k in pool if k != (SP[i - 1] if i else None)] or pool
        SP[i] = cand[(i * 7) % len(cand)]

# ── 重點詞 ──
NUMRE = re.compile(r'(\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?)\s*(萬美元|億美元|美元|萬|億|公尺|公里|英呎|吋|人|年代|年|把|顆|種|根|個|次|倍|號|歲|%|分鐘|天|首|張|台|組)?')
def pick_hl(z):
    out = []
    m = re.search(r'〈[^〉]+〉|《[^》]+》', z)
    if m: out.append(m.group(0))
    for m in re.finditer(r'[A-Z][A-Za-z0-9&\.\'’\-]*(?:\s+[A-Z0-9][A-Za-z0-9&\.\'’\-]*)*', z):
        s = m.group(0).strip()
        if len(s) >= 2 and s not in out: out.append(s); break
    for m in NUMRE.finditer(z):
        if m.group(2) and m.group(2) not in ('年',) and len(out) < 3: out.append(m.group(0).strip()); break
    return out[:2]
HL = [pick_hl(z) for z in D['disp']]
ep = dict(lines=[dict(zh=z, en=e, hl=h) for z, e, h in zip(D['disp'], D['en'], HL)])
TITLE = D['title']

def first_year(z):
    m = re.search(r'(1[6-9]\d\d|20[0-2]\d)\s*年(代)?', z)
    return (int(m.group(1)), bool(m.group(2))) if m else None
def big_number(z):
    for m in NUMRE.finditer(z):
        v = m.group(1).replace(',', ''); u = m.group(2) or ''
        if u in ('年', '年代') or not u: continue
        try: f = float(v)
        except Exception: continue
        if f >= 2: return f, u, m.group(1)
    return None

# ── 配色：每句換底色，相鄰不同 ──
PAL = [(IND, False), (CR, True), (WOOD, False), (SUN, True), (CR, True), (IND, False), (WOOD, False), (CR, True), (SUN, True)]
rng0 = random.Random(int(EP))
off = rng0.randrange(len(PAL))
BGC = [PAL[(i + off) % len(PAL)] for i in range(N)]
for i in range(1, N):
    if BGC[i][0] == BGC[i - 1][0]: BGC[i] = PAL[(i + off + 3) % len(PAL)]
LIGHT = [l for _, l in BGC]
DISC = {IND: (48, 58, 112), CR: (226, 205, 170), WOOD: (86, 56, 38), SUN: (190, 96, 30)}
def fg(light): return WOOD if light else CR
def acc(light): return RED if light else GOLD

if D.get('map'):
    from map3d import MapClip
    _MC = MapClip(D['map']); _mc = {}
    def mapcard(p):
        k = round(min(1, p), 2)
        if k not in _mc: _mc[k] = imgcard(_MC.frame(k).resize((560, 620), Image.LANCZOS))
        return _mc[k]
MAPI = D['map']['scene'] if D.get('map') else None

def dur_of(i): return (T[i + 1] if i + 1 < N else DUR) - T[i]

# ── 單一句的場景 ──
def make_scene(i):
    z = D['disp'][i]; col, light = BGC[i]; r = random.Random(int(EP) * 31 + i)
    side = -1 if (i + int(EP)) % 2 == 0 else 1; rot = side * (4 + r.random() * 3)
    yr = first_year(z); num = big_number(z); hl = HL[i]; k = SP[i]
    k2 = next((x for x in keys_all if x != k and x != (SP[i - 1] if i else None)), None)
    L = dur_of(i); third = r.choice(['circle', 'script', 'stamp', 'card2']) if i not in (0, N - 1) else None
    if third == 'stamp' and not (hl and re.fullmatch(r'[\u4e00-\u9fff0-9 ]{2,6}', hl[-1])): third = 'circle'
    if third == 'card2' and (not k2 or L < 5): third = 'circle'
    words = [w for w in re.findall(r"[A-Za-z][A-Za-z'’\-]+", D['en'][i])]
    phrase = ' '.join(words[-3:]) if words else ''
    cold = z.startswith('冷知識')

    def sc(t):
        lt = t - T[i]; b = bg(col, t); disc(b, 540, 780, int(lerp(0, 500, eo(pr(lt, 0, .45)))), DISC[col])
        keys = []
        # 上方：年份／數字／冷知識
        top = 300
        if cold:
            place(b, pill('冷知識', GOLD if not light else RED, INK if not light else WH, 50), 540, top, back(pr(lt, 0, .35)))
        elif yr:
            y0 = yr[0] - (30 if yr[0] > 1900 else 50)
            num_roll(b, y0, yr[0], pr(lt, .1, 1.1), 540, top, acc(light), 170, 's' if yr[1] else '', '{}')
        elif num:
            f, u, s = num; isint = float(f).is_integer()
            if isint:
                num_roll(b, 0, int(f), pr(lt, .1, 1.3), 500, top, acc(light), 160)
                place(b, TL_(u, BLK, 56, fg(light)), 500 + 40 + len(f'{int(f):,}') * 46, top + 30, 1, 0, eo(pr(lt, .9, 1.3)))
            else:
                place(b, TL_(s + u, SER, 150, acc(light)), 540, top, back(pr(lt, .1, .5)))
        elif i > 0:
            st = D.get('scene_titles', [''] * N)[i] if i < len(D.get('scene_titles', [])) else ''
            if st: place(b, pill(st[:12], INK if light else CR, WH if light else INK, 46), 540, top, back(pr(lt, .05, .45)))
        # 地圖句
        if i == MAPI:
            if lt < 1.6 and k:
                place(b, pcard(k, 420), lerp(-600 * side, 540, back(pr(lt, .1, .6))), 720, 1, rot); keys.append(k)
            else:
                place(b, mapcard(.3 + .7 * pr(lt, 1.6, min(L - .3, 6.5))), lerp(1500 * side if side > 0 else -500, 540, back(pr(lt, 1.6, 2.1))), 760, 1, -2)
            if hl: place(b, pill(hl[0][:16], RED, WH, 44), 540, 1160, back(pr(lt, 2.4, 2.8)))
            return b, keys
        # 最後一句：兩張卡擺動＋提問
        if i == N - 1:
            sw = math.sin(lt * 2.2) * 4; ka = k or (keys_all[0] if keys_all else None); kb = k2 or ka
            if ka: place(b, pcard(ka, 380), lerp(-500, 320, back(pr(lt, 0, .5))), 620, 1, -6 + sw); keys.append(ka)
            if kb and kb != ka:
                place(b, pcard(kb, 320), lerp(1500, 770, back(pr(lt, .3, .8))), 650, 1, 6 - sw)
                if lt > .3: keys.append(kb)
            q = D['question']; qs = _wrap(q, font(BLK, 56), 940, ImageDraw.Draw(b))[:2]
            for j, line in enumerate(qs):
                place(b, TL_(line, BLK, 56, WH, 4, WOOD), 540, 920 + j * 76, 1, 0, eo(pr(lt, 1.0 + j * .2, 1.4 + j * .2)))
            place(b, pill('留言告訴我', INK, WH, 46), 540, 920 + len(qs) * 76 + 50, back(pr(lt, 1.8, 2.2)))
            place(b, TL_('@theguitarstory101', SANS, 44, WH), 540, 1240, 1, 0, eo(pr(lt, 2.6, 3.0)))
            return b, keys
        # 主卡
        if k:
            land = .15 if i else .6
            x = lerp(-600 if side < 0 else 1600, 540 + side * -30, back(pr(lt, land, land + .5)))
            if third == 'card2' and lt > 2.4:
                a = eio(pr(lt, 2.4, 3.0)); x = lerp(x, 330 if side < 0 else 750, a)
            hgt = 470 if not (yr or num or cold) else 440
            place(b, pcard(k, hgt), x, 730, 1, rot); keys.append(k)
        else:
            place(b, strat_body(SUN, 1.0), 540, 720, back(pr(lt, .15, .6)), rot)
        # 重點詞膠囊
        if hl:
            t1 = 1.0 if i else 1.6
            place(b, pill(hl[0][:18], RED if not light else INK, WH, 46), 540 + side * 160, 1060, back(pr(lt, t1, t1 + .4)), -rot * .5)
            if len(hl) > 1 and L > 3.6:
                place(b, pill(hl[1][:18], CR if not light else WOOD, INK if not light else WH, 42), 540 - side * 170, 1160, back(pr(lt, t1 + .7, t1 + 1.1)), rot * .5)
        # 第三個動作
        if i == 0:
            sh = math.sin(lt * 70) * 14 * max(0, 1 - pr(lt, .4, .8))
            place(b, TL_('？', BLK, 260, GOLD, 6, INK), 540 + 300 * side + sh, 470, back(pr(lt, .2, .5)), 0)
            if phrase: reveal(b, script(phrase, CR, 96), 540, 1270, eio(pr(lt, 2.2, 3.4)))
        elif third == 'circle' and k:
            circle_draw(b, 540 - side * 30, 730, 330, 300, eio(pr(lt, 2.0, 2.7)), GOLD if not light else RED, 9)
        elif third == 'script' and phrase:
            reveal(b, script(phrase, acc(light), 84), 540, 1270, eio(pr(lt, 2.0, 3.2)))
        elif third == 'stamp':
            sh = math.sin(lt * 80) * 14 * max(0, 1 - pr(lt, 2.5, 2.9)) if lt > 2.2 else 0
            stamp(b, 540 + sh, 980, hl[-1][:6], pr(lt, 2.2, 2.5), RED, 180)
        elif third == 'card2' and k2 and lt > 2.5:
            place(b, pcard(k2, 300), lerp(1600 if side < 0 else -600, 760 if side < 0 else 320, back(pr(lt, 2.5, 3.0))), 760, 1, -rot)
            if lt > 2.7: keys.append(k2)
        # 效果示範（聽聽看）
        if DEMO and DEMO['scene'] == i and t >= DEMO['t0'] - .1:
            dl = t - DEMO['t0']; q = back(pr(dl, 0, .4))
            place(b, paper(640, 300), 540, 1040, q, 0)
            place(b, TL_('♪ ' + DEMO['label'], BLK, 54, RED), 540, 990, q)
            dd = ImageDraw.Draw(b)
            for j in range(22):
                hh = 12 + 40 * abs(math.sin(t * 9 + j * .7)); x = 300 + j * 22
                if q > .5: dd.rounded_rectangle((x, 1110 - hh, x + 12, 1110), 4, fill=SUN)
        return b, keys
    return sc

SC = [make_scene(i) for i in range(N)]

def sfx_events():
    ev = []
    for i in range(N):
        t0 = T[i]; z = D['disp'][i]
        if i: ev.append(('whoosh', t0 - .05))
        if first_year(z) or big_number(z): ev.append(('roll', t0 + .1, 1.1))
        ev.append(('thud', t0 + (.6 if i else 1.0)))
        if HL[i]: ev.append(('pop', t0 + (1.0 if i else 1.6)))
        if i == N - 1: ev += [('pop', t0 + 1.8), ('pluck', t0 + 2.6, 64), ('shimmer', t0 + 2.7)]
    if not first_year(D['disp'][0]): ev.insert(0, ('pluck', .2, 52))
    return ev

if __name__ == '__main__':
    if sys.argv[1] == 'sfx':
        json.dump(dict(T=T, DUR=DUR, ev=sfx_events()), open(f'{HERE}/out/ev_{EP}.json', 'w')); print('ev', len(sfx_events()))
    else:
        if sys.argv[1] == 'thumbs' and len(sys.argv) == 3:
            ss = [0.0] + T[1:] + [DUR]; sys.argv = [sys.argv[0], 'thumbs', ','.join(str(round(ss[i] + f * (ss[i + 1] - ss[i]), 2)) for i in range(N) for f in (.3, .85))[:400], sys.argv[2]]
        run(globals())
