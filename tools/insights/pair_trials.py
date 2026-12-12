"""試驗片 vs 正片配對表。
用法（在 jimframe-site 根目錄）：
  python3 pair_trials.py                       # 全部已發、有數據的試驗片
  python3 pair_trials.py jazz-c06-s7-t coffee-ep73-t   # 只看指定 id
規則：試驗片＝ig_queue.csv 裡 trial 欄有值；對照正片＝同帳號、同一天、trial 欄空白的 reel，取時間最接近的一支。
數據：social/insights/ig_insights_*.csv 最新一份，用 queue 的 post_id 對 insights 的 id。
贏＝觀看或分享 ≥ 正片 1.5 倍。
"""
import csv, glob, sys
from datetime import datetime

Q = 'tools/meta-poster/ig_queue.csv'
snaps = sorted(glob.glob('social/insights/ig_insights_*.csv'))
if not snaps: sys.exit('找不到 social/insights/ig_insights_*.csv')
snap = snaps[-1]
ins = {}
with open(snap, encoding='utf-8-sig') as f:
    for r in csv.DictReader(f): ins[r['id']] = r
rows = list(csv.DictReader(open(Q, encoding='utf-8')))

def num(r, k):
    try: return float(r.get(k) or 0)
    except ValueError: return 0.0
def views(r): return max(num(r, 'views'), num(r, 'plays'))
def t(r): return datetime.strptime(r['publish_at'][:16], '%Y-%m-%d %H:%M')

want = set(sys.argv[1:])
trials = [r for r in rows if r.get('trial') and r.get('type') == 'reel' and (not want or r['id'] in want)]
print(f'數據快照：{snap}\n')
print('| 試驗片 | 發文 | 觀看 | 分享 | 收藏 | 對照正片 | 觀看 | 分享 | 倍數(觀看/分享) | 判定 |')
print('|---|---|---|---|---|---|---|---|---|---|')
missing = []
for tr in sorted(trials, key=t):
    a = ins.get(tr.get('post_id', ''))
    if not a: missing.append(tr['id']); continue
    mains = [r for r in rows if r['account'] == tr['account'] and not r.get('trial') and r.get('type') == 'reel'
             and r['publish_at'][:10] == tr['publish_at'][:10] and ins.get(r.get('post_id', ''))]
    if not mains:
        print(f"| {tr['id']} | {tr['publish_at']} | {views(a):.0f} | {num(a,'shares'):.0f} | {num(a,'saved'):.0f} | （同日沒有有數據的正片） | | | | |"); continue
    m = min(mains, key=lambda r: abs((t(r) - t(tr)).total_seconds())); b = ins[m['post_id']]
    rv = views(a) / max(views(b), 1); rs = num(a, 'shares') / max(num(b, 'shares'), 1)
    win = '贏' if (rv >= 1.5 or rs >= 1.5) else ('輸' if rv < 0.67 else '平')
    print(f"| {tr['id']} | {tr['publish_at']} | {views(a):.0f} | {num(a,'shares'):.0f} | {num(a,'saved'):.0f} | {m['id']} | {views(b):.0f} | {num(b,'shares'):.0f} | {rv:.1f} / {rs:.1f} | {win} |")
if missing:
    print(f"\n還沒有數據（沒發、沒 post_id 或快照太舊）：{', '.join(missing)}")
