"""程式合成配樂＋音效（沒有版權問題），照 AI科技101 蘋果產品線的做法：
配樂五層以上（pad、sub、撥弦琶音、FM 鐘、鼓組＋riser／impact），
音效依畫面類型自動放在場景切換那一格，人聲出現時配樂自動壓低。"""
import numpy as np, wave, subprocess

SR = 44100
rng = np.random.default_rng(7)


def t_(d): return np.arange(int(d * SR)) / SR
def env(n, a=.005, r=.3):
    e = np.ones(n); na = max(1, int(a * SR)); e[:na] = np.linspace(0, 1, na)
    return e * np.exp(-np.arange(n) / SR / max(r, 1e-3))
def lp(x, k=.08):   # 一階低通
    y = np.empty_like(x); acc = 0.0
    for i in range(len(x)):
        acc += k * (x[i] - acc); y[i] = acc
    return y
def lp_fast(x, cutoff):
    # 頻域低通，給長訊號用
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / (1 + (f / cutoff) ** 4); return np.fft.irfft(X, len(x))
def hp_fast(x, cutoff):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 - 1 / (1 + (f / cutoff) ** 4); return np.fft.irfft(X, len(x))
def add(buf, x, at):
    i = int(at * SR)
    if i >= len(buf) or i + len(x) <= 0: return
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), len(buf) - i); buf[i:i + n] += x[:n]
def saw(f, d): tt = t_(d); return 2 * ((tt * f) % 1) - 1
def mtof(m): return 440 * 2 ** ((m - 69) / 12)

# ---------- 音效 ----------
def whoosh(d=.45, up=True):
    n = rng.standard_normal(int(d * SR)); tt = np.linspace(0, 1, len(n))
    sw = np.sin(np.pi * tt) ** 2
    x = hp_fast(lp_fast(n, 2500 if up else 1800), 300) * sw
    return x / (np.abs(x).max() + 1e-9) * .5
def tick(): tt = t_(.03); return np.sin(2 * np.pi * 2400 * tt) * env(len(tt), .001, .008) * .35
def pop():
    tt = t_(.12); f = 600 + 900 * np.exp(-tt * 40)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(tt), .002, .04) * .5
def glass():
    tt = t_(1.4); x = sum(np.sin(2 * np.pi * f * tt) * a for f, a in [(2093, 1), (3136, .5), (4186, .35), (5274, .2)])
    return x * env(len(tt), .002, .45) * .16
def boom():
    tt = t_(1.6); f = 70 * np.exp(-tt * 1.5) + 38
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(tt), .003, .5)
    return np.tanh(x * 2) * .6
def shimmer():
    tt = t_(1.2); x = sum(np.sin(2 * np.pi * f * tt + rng.random() * 6) for f in [1568, 2093, 2637, 3136])
    e = np.minimum(1, tt / .5) * np.exp(-np.maximum(0, tt - .5) * 3)
    return x * e * .05
def shutter():
    x = np.zeros(int(.2 * SR))
    for at in (0, .07):
        nn = rng.standard_normal(int(.03 * SR)) * env(int(.03 * SR), .0005, .01)
        add(x, hp_fast(nn, 1500) * .6, at)
    return x
def draw(d=.6):
    n = rng.standard_normal(int(d * SR)); x = hp_fast(lp_fast(n, 6000), 2500)
    return x * np.sin(np.pi * np.linspace(0, 1, len(x))) * .08
def riser(d=2.0):
    n = rng.standard_normal(int(d * SR)); tt = np.linspace(0, 1, len(n))
    x = hp_fast(n, 800) * tt ** 2 * .25
    return x + np.sin(2 * np.pi * np.cumsum(200 + 600 * tt ** 2) / SR) * tt ** 2 * .08

SFX = {
    'photo': lambda: [(0, shutter()), (.05, whoosh(.35))],
    'veo': lambda: [(0, whoosh(.35))],
    'num': lambda: [(k * .08, tick()) for k in range(14)] + [(1.2, pop()), (1.2, glass())],
    'year': lambda: [(0, boom()), (.1, glass())] + [(k * .1, tick()) for k in range(10)],
    'word': lambda: [(0, shimmer()), (.1, glass())],
    'q': lambda: [(0, boom()), (.15, glass())],
    'chips': lambda: [(.25 + j * .35, pop()) for j in range(3)],
    'cmp': lambda: [(0, tick()), (.4, whoosh(.3)), (.75, pop()), (.75, glass())],
}


def sfx_track(scenes, dur):
    buf = np.zeros(int(dur * SR) + SR)
    for i, s in enumerate(scenes):
        if i: add(buf, whoosh(.4), s['start'] - .2)
        for off, x in SFX.get(s['v'][0], lambda: [])():
            if s['v'][0] == 'chips' and off > .25 + .35 * (len(s['v'][1]) - 1) + .01: continue
            add(buf, x, s['start'] + off)
    add(buf, whoosh(.6, False)[::-1], dur - 1.0)
    return buf[:int(dur * SR)]


# ---------- 配樂 ----------
PROGS = {'major': [[0, 4, 7, 11, 14], [-3, 0, 4, 7, 11], [5, 9, 12, 16, 19], [7, 11, 14, 17, 21]],
         'minor': [[0, 3, 7, 10, 14], [-4, 0, 3, 7, 10], [-7, -3, 0, 3, 7], [-2, 2, 5, 9, 12]]}


def music(dur, key=57, bpm=100, mode='major'):
    n = int(dur * SR) + SR; out = np.zeros(n); beat = 60 / bpm; bar = beat * 4
    prog = PROGS[mode]; nb = int(dur / bar) + 2
    pad = np.zeros(n); sub = np.zeros(n); pl = np.zeros(n); bell = np.zeros(n); dr = np.zeros(n)
    for b in range(nb):
        ch = prog[b % 4]; t0 = b * bar
        for iv in ch[:4]:                         # pad：三聲部微失諧鋸齒
            f = mtof(key + iv)
            x = sum(saw(f * d, bar) for d in (1, 1.004, .996)) / 3
            e = np.minimum(1, t_(bar) / .6) * np.minimum(1, (bar - t_(bar)) / .4)
            add(pad, x * e * .05, t0)
        f = mtof(key + ch[0] - 24); tt = t_(bar)   # sub
        add(sub, np.sin(2 * np.pi * f * tt) * np.minimum(1, tt / .05) * np.minimum(1, (bar - tt) / .1) * .22, t0)
        for k in range(8):                          # 撥弦琶音（8 分音符）
            iv = ch[[0, 2, 4, 1, 3, 2, 4, 1][k]] + 12; f = mtof(key + iv); tt = t_(.5)
            x = (np.sin(2 * np.pi * f * tt) + .3 * np.sin(4 * np.pi * f * tt)) * env(len(tt), .002, .18)
            add(pl, x * .07, t0 + k * beat / 2)
        if b % 2 == 0:                              # FM 鐘
            f = mtof(key + ch[2] + 24); tt = t_(2.5)
            x = np.sin(2 * np.pi * f * tt + 2.2 * np.exp(-tt * 3) * np.sin(2 * np.pi * f * 3.5 * tt)) * env(len(tt), .002, .7)
            add(bell, x * .05, t0 + beat * 2.5)
        if t0 >= bar * 1 and t0 < dur - bar * .9:   # 鼓組：intro 一小節後進
            for k in range(4):
                tt = t_(.4); f = 50 + 120 * np.exp(-tt * 30)
                add(dr, np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(tt), .001, .12) * .5, t0 + k * beat if k in (0, 2) else -9)
                hh = hp_fast(rng.standard_normal(int(.06 * SR)), 7000) * env(int(.06 * SR), .001, .02) * .12
                add(dr, hh, t0 + k * beat + beat / 2)
                if k in (1, 3):
                    cp = hp_fast(rng.standard_normal(int(.15 * SR)), 1200) * env(int(.15 * SR), .002, .05) * .25
                    add(dr, cp, t0 + k * beat)
    pad = lp_fast(pad, 2200); pl = lp_fast(pl, 5000)
    out = pad + sub + pl + bell + dr
    add(out, riser(2.0), -0.2); add(out, boom() * .7, 1.8)
    # 簡單殘響
    rev = np.zeros_like(out)
    for d, g in [(.031, .35), (.047, .3), (.073, .25), (.11, .2), (.17, .15)]:
        add(rev, out * g, d)
    out = out + lp_fast(rev, 4000) * .5
    fade = np.ones(len(out)); fl = int(1.2 * SR); end = int(dur * SR)
    fade[end - fl:end] = np.linspace(1, 0, fl); fade[end:] = 0
    return (out * fade)[:end]


# ---------- 混音 ----------
def read_wav(path):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(path), "-ac", "1", "-ar", str(SR),
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).astype(np.float64)
def write_wav(path, x):
    x = np.clip(x, -1, 1); st = (np.stack([x, x], 1) * 32767).astype('<i2')
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
def rms_db(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)


def mix(voice_path, lead, scenes, dur, work, look):
    v = read_wav(voice_path); voice = np.zeros(int(dur * SR)); add(voice, v, lead)
    voice = voice / (np.sqrt(np.mean(v ** 2)) + 1e-9) * 10 ** (-20 / 20)
    m = music(dur, look.get('key', 57), look.get('bpm', 100), look.get('mode', 'major'))
    m = m / (np.sqrt(np.mean(m ** 2)) + 1e-9) * 10 ** ((-20 - look.get('music_db', 11.5)) / 20)
    e = np.abs(voice); k = int(.08 * SR); e = np.convolve(e, np.ones(k) / k, 'same')   # ducking
    duck = 1 - .35 * np.clip(e / (e.max() * .25 + 1e-9), 0, 1)
    m = m * duck
    s = sfx_track(scenes, dur); s = s / (np.abs(s).max() + 1e-9) * .35
    outs = {'A': np.tanh((voice + m + .85 * s) * 1.1), 'B': np.tanh((voice + s) * 1.1), 'C': voice}
    paths = {}
    for kname, x in outs.items():
        p = work / f"mix{kname}.wav"; write_wav(p, x * .7); paths[kname] = p
    print(f"音量：人聲 {rms_db(voice):.1f}dB、配樂 {rms_db(m):.1f}dB（差 {rms_db(voice)-rms_db(m):.1f}）", flush=True)
    return paths
