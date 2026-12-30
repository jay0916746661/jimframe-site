"""咖啡101 EP173 S1 合成音效（沿用 sfx_gs.py / sfx_bt.py 音色，加入打蛋器與咖啡杯輕碰）。
用法：python3 sfx_cf.py <out.wav>
"""
import os, sys, json, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ALIGN = json.load(open(os.path.join(HERE, 'ep173_align.json'), encoding='utf-8'))
T = [float(x) for x in ALIGN['sst']]
DUR = float(ALIGN['dur'])
SR = 48000
L = int(DUR * SR)
out = np.zeros(L, dtype=np.float64)
rng = np.random.default_rng(173)

def add(t, s, g):
    i = max(0, int(t * SR))
    if i >= L:
        return
    s = s[:max(0, L - i)]
    out[i:i + len(s)] += s * g

def lp(x, a):
    y = np.zeros_like(x)
    v = 0.0
    for k in range(len(x)):
        v += a * (x[k] - v)
        y[k] = v
    return y

def env(n, att, dec):
    t = np.arange(n) / SR
    return np.minimum(1.0, t / att) * np.exp(-np.maximum(0.0, t - att) / dec)

def whoosh(d=0.45):
    n = int(d * SR)
    x = rng.standard_normal(n)
    t = np.linspace(0, 1, n)
    a = 0.02 + 0.24 * np.sin(np.pi * t) ** 2
    y = np.zeros(n)
    v1 = v2 = 0.0
    for k in range(n):
        v1 += a[k] * (x[k] - v1)
        v2 += a[k] * 0.3 * (x[k] - v2)
        y[k] = v1 - v2
    return y * np.sin(np.pi * t) ** 1.5 * 3.0

def pop():
    n = int(0.12 * SR)
    t = np.arange(n) / SR
    f = 880 * np.exp(-t * 28) + 290
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, 0.04)

def thud():
    n = int(0.55 * SR)
    t = np.arange(n) / SR
    s = np.sin(2 * np.pi * (55 + 58 * np.exp(-t * 20)) * t) * env(n, 0.003, 0.16)
    nz = lp(rng.standard_normal(n), 0.08) * env(n, 0.001, 0.03) * 2.6
    return s + nz

def tick():
    n = int(0.03 * SR)
    return rng.standard_normal(n) * env(n, 0.0005, 0.004) * 0.8

def scribble(d=0.85):
    n = int(d * SR)
    x = lp(rng.standard_normal(n), 0.3)
    am = 0.5 + 0.5 * np.sin(2 * np.pi * np.cumsum(7 + 5 * rng.random(n)) / SR)
    return x * am * np.sin(np.pi * np.linspace(0, 1, n)) * 0.85

def shimmer():
    n = int(1.6 * SR)
    t = np.arange(n) / SR
    y = np.zeros(n)
    for k, f in enumerate([1320, 1760, 2093, 2640]):
        st = int(k * 0.2 * SR)
        tt = t[:n - st]
        y[st:] += np.sin(2 * np.pi * f * tt) * np.exp(-tt * 2.6) * 0.22
    return y

def clink():
    """陶瓷咖啡杯清脆輕碰聲。"""
    n = int(0.45 * SR)
    t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 2420 * t) * 0.55 + np.sin(2 * np.pi * 3890 * t) * 0.35) * env(n, 0.001, 0.09)

def whisk_spin(d=1.8):
    """高速打蛋器攪拌聲。"""
    n = int(d * SR)
    t = np.arange(n) / SR
    nz = lp(rng.standard_normal(n), 0.16)
    mod = 0.45 + 0.55 * np.sin(2 * np.pi * 16.0 * t) ** 2
    return nz * mod * np.sin(np.pi * np.linspace(0, 1, n)) * 1.1

def stampfx(t):
    add(t, thud(), 0.62)
    add(t + 0.02, tick(), 0.4)

def roll(t, d, n=14):
    for k in range(n):
        add(t + d * (k / n) ** 0.65, tick(), 0.22)

# 每場轉場 whoosh
for t in T[1:]:
    add(t - 0.05, whoosh(0.45), 0.32)

# 各場動作音效（精準對齊 ep173.py 動作時間點）
EVENTS = [
    # s0 (0.00)
    ('whoosh', T[0] + 0.08), ('clink', T[0] + 0.55), ('pop', T[0] + 0.98),
    ('scribble', T[0] + 1.8), ('stamp', T[0] + 2.7),
    # s1 (3.81)
    ('roll', T[1] + 0.1, 1.25), ('pop', T[1] + 0.95), ('whoosh', T[1] + 1.1),
    ('whoosh', T[1] + 2.9), ('thud', T[1] + 3.25), ('scribble', T[1] + 4.1),
    # s2 (9.51)
    ('pop', T[2] + 0.35), ('scribble', T[2] + 0.65), ('whoosh', T[2] + 1.4),
    ('clink', T[2] + 1.9), ('pop', T[2] + 2.6),
    # s3 (13.71)
    ('whoosh', T[3] + 0.08), ('thud', T[3] + 0.48), ('pop', T[3] + 0.9),
    ('thud', T[3] + 2.05), ('scribble', T[3] + 3.1),
    # s4 (18.09)
    ('whoosh', T[4] + 0.06), ('stamp', T[4] + 0.3), ('scribble', T[4] + 0.7),
    # s5 (19.53)
    ('whoosh', T[5] + 0.08), ('pop', T[5] + 1.75), ('pop', T[5] + 2.25),
    ('whoosh', T[5] + 3.18), ('whisk', T[5] + 3.45, 2.0), ('pop', T[5] + 4.25),
    ('whoosh', T[5] + 5.75), ('clink', T[5] + 6.35), ('shimmer', T[5] + 6.7),
    # s6 (27.63)
    ('pop', T[6] + 0.15), ('whoosh', T[6] + 1.55), ('thud', T[6] + 1.95),
    ('whoosh', T[6] + 3.85), ('pop', T[6] + 4.2), ('scribble', T[6] + 4.45),
    # s7 (33.39)
    ('whoosh', T[7] + 0.08), ('stamp', T[7] + 1.25), ('scribble', T[7] + 1.9),
    # s8 (36.45)
    ('roll', T[8] + 0.15, 1.3), ('whoosh', T[8] + 1.8), ('thud', T[8] + 2.35),
    ('pop', T[8] + 3.45), ('whoosh', T[8] + 4.95), ('thud', T[8] + 5.4), ('scribble', T[8] + 5.95),
    # s9 (43.89)
    ('whoosh', T[9] + 0.08), ('pop', T[9] + 0.7), ('whisk', T[9] + 0.95, 1.2),
    ('stamp', T[9] + 2.85), ('shimmer', T[9] + 3.05), ('whoosh', T[9] + 4.18),
    ('ticks', T[9] + 4.25, 6, 0.16), ('scribble', T[9] + 5.0),
    # s10 (51.03)
    ('whoosh', T[10] + 0.08), ('whoosh', T[10] + 0.22), ('scribble', T[10] + 0.5),
    ('pop', T[10] + 1.6), ('pop', T[10] + 1.95), ('pop', T[10] + 3.15), ('clink', T[10] + 3.45),
]

for ev in EVENTS:
    k, t = ev[0], ev[1]
    if k == 'whoosh':
        add(t, whoosh(0.42), 0.25)
    elif k == 'thud':
        add(t, thud(), 0.38)
    elif k == 'pop':
        add(t, pop(), 0.3)
    elif k == 'scribble':
        add(t, scribble(0.8), 0.08)
    elif k == 'shimmer':
        add(t, shimmer(), 0.14)
    elif k == 'clink':
        add(t, clink(), 0.24)
    elif k == 'whisk':
        add(t, whisk_spin(ev[2]), 0.18)
    elif k == 'stamp':
        stampfx(t)
    elif k == 'roll':
        roll(t, ev[2])
    elif k == 'ticks':
        for j in range(ev[2]):
            add(t + j * ev[3], tick(), 0.22)

out = np.tanh(out * 1.15) * 0.88
st = np.stack([out, out], 1)
out_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'sfx_173.wav')
with wave.open(out_path, 'wb') as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((st * 32767).astype(np.int16).tobytes())
print(f'sfx saved -> {out_path} ({DUR:.2f}s)')
