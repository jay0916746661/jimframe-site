"""配樂＋音效＋混音。輸出 mix_music.wav（配音配樂版）、mix_sfx.wav（人聲音效版）"""
import sys, numpy as np, soundfile as sf, subprocess
sys.path.insert(0, '/home/claude/work/jimframe-site/tools/video-engine/jazz101')
import audio as A
SR = A.SR; DUR = 27.3
T = [0.0, 4.69, 13.35, 17.89, 24.03]

subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'speech.mp3', '-ar', str(SR), '-ac', '1', 'v.wav'], check=True)
v, _ = sf.read('v.wav'); vv = np.zeros(int(DUR * SR)); vv[:min(len(v), len(vv))] = v[:len(vv)]

# ---- music: festive swing (bass, drums, piano comp, horns, lead) + sleigh bells + celesta ----
mus = A.Track(DUR + 0.5)
A.swing_band(mus, DUR + 0.5, 152, ['Fmaj7', 'D7', 'Gm7', 'C7', 'Am7', 'D7', 'Gm7', 'C7'], {'horns': 1, 'lead': 1, 'ptop': 68})
spb = 60 / 152; t = 0
def bell(v=0.06):
    n = int(SR * 0.12); tt = np.arange(n) / SR
    return A.bp(A.noise(n), 5000, 11000) * np.exp(-tt * 40) * v * 3
def celesta(m, v=0.08):
    n = int(SR * 0.9); tt = np.arange(n) / SR; f = A.hz(m)
    return (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 4 * f * tt)) * np.exp(-tt * 5) * v
while t < DUR:
    mus.add(bell(), t, 0.5); mus.add(bell(0.035), t + spb * 0.66, 0.5); t += spb
mel = [77, 76, 74, 72, 74, 77, 81, 79]
for k in range(int(DUR / (spb * 2))):
    mus.add(celesta(mel[k % len(mel)]), k * spb * 2 + spb * 0.66, -0.4)
M = A.reverb(mus.st(), 1.8, 0.22)[:len(vv)]
fo = int(SR * 1.5); M[-fo:] *= np.linspace(1, 0, fo)[:, None]; M[:int(SR * .3)] *= np.linspace(0, 1, int(SR * .3))[:, None]

# ---- sfx ----
fx = A.Track(DUR + 2)
def press():
    n = int(SR * 0.35); tt = np.arange(n) / SR
    return A.lp(A.noise(n), 600) * np.exp(-tt * 18) * 0.9 + np.sin(2 * np.pi * 70 * tt) * np.exp(-tt * 14) * 0.6
for s in T:  # each poster "printed": two ink passes + paper slide
    fx.add(A.sfx('paper'), max(0, s - 0.05), -0.2, 0.7); fx.add(press(), s + 0.05, 0, 0.9); fx.add(press(), s + 0.35, 0.1, 0.7)
fx.add(A.horn([72, 76, 79], 0.5, 0.25, 2600), 0.5, -0.2)          # trumpet stab on title
fx.add(A.sfx('ding'), 1.9, 0.3, 0.6)                                # 三個地方
fx.add(A.sfx('whoosh'), T[1] + 0.4, 0.4, 0.6)                       # date slides in
for r in range(3): fx.add(A.sfx('tick'), T[1] + 3.9 + r * 0.35, -0.3, 0.6)   # stands rise
for k in range(9): fx.add(A.sfx('pop'), T[1] + 6.4 + k * 0.07, -0.4 + k * 0.1, 0.35)  # choir heads
fx.add(A.sfx('chord'), T[1] + 6.45, 0, 0.5)
fx.add(A.piano([72, 76, 79, 84], 1.2, 0.35), T[2] + 2.3, 0.2)       # label chord
fx.add(A.sfx('whoosh'), T[3] + 0.4, 0.4, 0.6)
def boom():
    n = int(SR * 0.8); tt = np.arange(n) / SR
    return (A.lp(A.noise(n), 900) * np.exp(-tt * 7) * 0.7 + A.hp(A.noise(n), 4000) * np.exp(-tt * 3) * 0.12 * (np.random.rand(n) > 0.97))
for d in (0.6, 1.4, 2.4, 3.4, 4.3):
    for rep in range(3):
        st = T[3] + d + rep * 2.6
        if st < T[4]: fx.add(boom(), st, np.random.uniform(-0.6, 0.6), 0.6)
for k in range(10): fx.add(A.sfx('tick'), T[3] + 3.0 + k / 3.4, 0.2, 0.5)   # countdown
fx.add(A.sfx('whoosh'), T[4] + 0.2, -0.3, 0.8); fx.add(A.sfx('pop'), T[4] + 0.5, 0, 0.5)
F = A.reverb(fx.st(), 1.0, 0.12)[:len(vv)]

# map scenes: whoosh in, road slide, two ticks for label, whoosh out to illustration
def slide(d=1.4):
    n = int(SR * d); tt = np.arange(n) / SR; f = 300 + 500 * tt / d
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / d) * 0.25
for s0, has_out in ((T[1], True), (T[2], False)):
    fx.add(A.sfx('whoosh'), s0 + 0.05, 0.3, 0.7); fx.add(slide(), s0 + 0.8, -0.2, 0.7)
    fx.add(A.sfx('tick'), s0 + 2.2, 0.3, 0.7); fx.add(A.sfx('tick'), s0 + 2.32, 0.3, 0.6)
    if has_out: fx.add(A.sfx('whoosh'), s0 + 3.5, -0.3, 0.7); fx.add(press(), s0 + 3.65, 0, 0.8)
# ---- mix (same rules as jazz101 audio.py) ----
e = np.abs(vv); k = int(SR * 0.08); e = np.convolve(e, np.ones(k) / k, 'same'); e /= e.max() + 1e-9
duck = 1 - 0.35 * np.clip(e * 4, 0, 1); duck = np.convolve(duck, np.ones(int(SR * .15)) / int(SR * .15), 'same')
V = np.stack([vv, vv], 1)
vr = np.sqrt(np.mean(vv[vv != 0] ** 2)); mr = np.sqrt(np.mean(M ** 2)) + 1e-9; fr = np.sqrt(np.mean(F[np.abs(F).sum(1) > 1e-4] ** 2)) + 1e-9
Mg = M / mr * vr * 10 ** (-7 / 20); Fg = F / fr * vr * 10 ** (-9 / 20)
mixA = V + Mg * duck[:, None] + Fg * 0.8
mixB = V + Fg * 1.15
sf.write('mix_music.wav', A.lufs_norm(mixA), SR); sf.write('mix_sfx.wav', A.lufs_norm(mixB), SR)
print('ok')
