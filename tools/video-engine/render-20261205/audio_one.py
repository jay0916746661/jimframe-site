# 單集配樂＋音效＋混音（兩版）。沿用 jazz101/audio.py 的樂器、音效、殘響與響度；新增咖啡用 mood「cafe」。
# 用法：python3 audio_one.py <cfg 名稱> <人聲 44.1k wav> <輸出資料夾>
import sys, os, json, re, subprocess, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'jazz101'))
import audio as J
SR = J.SR

def cafe(tr, dur):
    """咖啡館巴薩諾瓦：尼龍弦吉他切分和弦、低音 1/3 拍、鼓刷，偶爾鋼琴短句。安靜、不搶人聲。"""
    spb = 60 / 128; t = 0; k = 0
    prog = ['Fmaj7', 'Gm7', 'C7', 'Fmaj7', 'Dm7', 'Gm7', 'C7', 'C7']
    comp = [0, 0.75, 1.5, 2.5, 3.0]
    while t < dur:
        ch = prog[k % 8]; r, iv = J.chordtones(ch); vo = J.voicing(ch, 62)
        tr.add(J.bass(r - 12, spb * 1.4, 0.55), t, -0.1); tr.add(J.bass(r - 5, spb * 0.9, 0.45), t + 1.5 * spb, -0.1)
        tr.add(J.bass(r - 12, spb * 1.4, 0.5), t + 2 * spb, -0.1); tr.add(J.bass(r - 5, spb * 0.9, 0.4), t + 3.5 * spb, -0.1)
        for b in comp:
            for j, m in enumerate(vo): tr.add(J.guitar(m, spb * 0.5, 0.11, 0.7), t + b * spb + j * 0.006, 0.3)
        for b in range(8): tr.add(J.brush(spb * 0.45, 0.05 if b % 2 else 0.08), t + b * spb / 2, 0.2)
        tr.add(J.kick(0.08), t); tr.add(J.kick(0.06), t + 2 * spb)
        if k % 4 == 1:
            for j, m in enumerate([72, 74, 77, 76, 74]): tr.add(J.piano([m], spb * 0.8, 0.13), t + j * spb * 0.75, -0.35)
        t += 4 * spb; k += 1
J.STY['cafe'] = cafe

_sfx0 = J.sfx
def sfx(name):  # 咖啡用新音效：注水、滋滋聲、果汁機、磨豆
    n = lambda s: int(SR * s)
    if name == 'pour':
        k = n(1.3); t = np.arange(k) / SR; return J.bp(J.noise(k), 300, 2500) * np.sin(np.pi * t / 1.3) ** 0.6 * 0.35
    if name == 'sizzle':
        k = n(1.8); t = np.arange(k) / SR; y = J.hp(J.noise(k), 3000) * np.exp(-t * 1.6) * 0.4
        y *= 0.6 + 0.4 * (J.rng.random(k) > 0.97); return y
    if name == 'blend':
        k = n(1.6); t = np.arange(k) / SR; return (J.bp(J.noise(k), 200, 1800) * 0.3 + 0.12 * np.sin(2 * np.pi * 140 * t)) * np.minimum(1, t / 0.1) * np.minimum(1, (1.6 - t) / 0.2)
    if name == 'grind':
        k = n(1.2); t = np.arange(k) / SR; return J.bp(J.noise(k), 800, 5000) * (0.5 + 0.5 * np.sin(2 * np.pi * 18 * t) ** 2) * 0.3 * np.minimum(1, (1.2 - t) / 0.2)
    return _sfx0(name)
J.sfx = sfx

def load_cfg(name):  # 由 shot.js 解析（子句時間已換成秒），與畫面同一份設定
    return json.loads(subprocess.check_output(['node', os.path.join(HERE, 'shot.js'), name, 'json', '/tmp']))

if __name__ == '__main__':
    name, vwav, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True)
    C = load_cfg(name); T = json.load(open(os.path.join(HERE, 'cfg', C['timing']))); dur = T['dur']; sst = T['sst']
    sst = C['SST']
    voice, sr0 = sf.read(vwav); assert sr0 == SR
    if voice.ndim > 1: voice = voice.mean(1)
    vv = np.zeros(int(round(dur * SR))); vv[:min(len(voice), len(vv))] = voice[:len(vv)]
    mus = J.Track(dur + 0.5); J.STY[C['mood']](mus, dur + 0.5); M = J.reverb(mus.st(), 1.8, 0.22)[:len(vv)]
    fo = int(SR * 1.5); M[-fo:] *= np.linspace(1, 0, fo)[:, None]; M[:int(SR * 0.3)] *= np.linspace(0, 1, int(SR * 0.3))[:, None]
    fx = J.Track(dur + 3)
    for i, sc in enumerate(C['sc']):
        for nm, t in sc.get('s', []):
            fx.add(J.sfx(nm), max(0, sst[i] - 0.12) + float(t), J.rng.uniform(-0.4, 0.4))
    F = J.reverb(fx.st(), 1.0, 0.12)[:len(vv)]
    e = np.abs(vv); k = int(SR * 0.08); e = np.convolve(e, np.ones(k) / k, 'same'); e = e / (e.max() + 1e-9)
    duck = 1 - 0.35 * np.clip(e * 4, 0, 1); duck = np.convolve(duck, np.ones(int(SR * 0.15)) / int(SR * 0.15), 'same')
    V = np.stack([vv, vv], 1)
    vr = np.sqrt(np.mean(vv[vv != 0] ** 2)); mr = np.sqrt(np.mean(M ** 2)) + 1e-9; fr = np.sqrt(np.mean(F[np.abs(F).sum(1) > 1e-4] ** 2)) + 1e-9
    Mg = M / mr * vr * 10 ** (-7 / 20); Fg = F / fr * vr * 10 ** (-9 / 20)
    mixA = V + Mg * duck[:, None] + Fg * 0.8          # 配音配樂版
    mixB = V + Fg * 1.15 + Mg * duck[:, None] * 0.12  # 人聲音效版
    sf.write(os.path.join(out, 'music.wav'), J.lufs_norm(mixA), SR); sf.write(os.path.join(out, 'sfx.wav'), J.lufs_norm(mixB), SR)
    print('ok', name, C['mood'], round(dur, 2))
