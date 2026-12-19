"""通用單集配樂＋音效混音器（支援爵士101 與 咖啡101）。

用法：
  python3 audio_ep.py --ep-dir <集數資料夾> --work <暫存資料夾(含 a44.wav)>

輸出（都在 --work）：
  e_music.wav  配音配樂版（人聲＋配樂 -7 dB 並於講話時壓低 35%＋音效 -9 dB）
  e_sfx.wav    人聲音效版（人聲＋音效 1.15x＋配樂 12%）
"""
import argparse, json, os, re, sys
import numpy as np, soundfile as sf

# 匯入同資料夾的 audio.py 樂器、爵士風格、音效與混音工具
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audio as A

SR = A.SR
rng = A.rng


# ---------- 咖啡101 配樂風格（安靜、溫暖、不搶人聲） ----------
def cafe_bossa(tr, dur):
    # 柔和 Bossa Nova 尼龍吉他＋低音＋輕沙鈴
    spb = 60 / 104
    prog = ['Cmaj7', 'A7', 'Dm7', 'G7', 'Em7', 'A7', 'Dm7', 'G7']
    t, k = 0.0, 0
    while t < dur:
        ch = prog[k % len(prog)]
        r, iv = A.chordtones(ch)
        vo = A.voicing(ch, 62)
        # Bossa 低音：1, 2.5, 3, 4.5
        for b, note in [(0, r - 12), (1.5, r - 5), (2.0, r - 12), (3.5, r - 5)]:
            tr.add(A.bass(note, spb * 0.9, 0.42), t + b * spb, -0.1)
        # 尼龍吉他切分和弦
        for b, d_len in [(0.0, 0.6), (0.75, 0.4), (1.5, 0.7), (2.5, 0.5), (3.25, 0.5)]:
            for idx, m in enumerate(vo[:4]):
                tr.add(A.lp(A.guitar(m, spb * d_len, 0.085, 0.75), 2400), t + b * spb + idx * 0.012, 0.22)
        # 極輕沙鈴（八分音符）
        for b in range(8):
            tr.add(A.brush(spb * 0.35, 0.018 if b % 2 else 0.025), t + b * spb * 0.5, 0.35)
        t += 4 * spb
        k += 1


def cafe_acoustic(tr, dur):
    # 溫暖慢板木吉他分解和弦＋極輕鋼琴點綴（適合亞洲／越南／日常故事）
    spb = 60 / 88
    prog = ['Fmaj7', 'Dm7', 'Gm7', 'C7', 'Am7', 'Dm7', 'Gm7', 'C7']
    t, k = 0.0, 0
    while t < dur:
        ch = prog[k % len(prog)]
        r, iv = A.chordtones(ch)
        vo = A.voicing(ch, 64)
        tr.add(A.bass(r - 12, spb * 3.6, 0.38), t, -0.1)
        # 分解和弦撥弦
        pat = [0, 1, 2, 3, 2, 1, 2, 3]
        for b in range(8):
            m = vo[pat[b] % len(vo)]
            tr.add(A.lp(A.guitar(m, spb * 1.1, 0.09, 0.8), 2600), t + b * spb * 0.5, 0.2)
        if k % 2 == 0:
            tr.add(A.piano([vo[-1] + 12], spb * 2.2, 0.12), t + 1.5 * spb, -0.25)
        tr.add(A.brush(spb * 3.6, 0.02), t, 0.3)
        t += 4 * spb
        k += 1


def cafe_waltz(tr, dur):
    # 三拍子歐式咖啡館（適合義大利／維也納／法國咖啡）
    spb = 60 / 108
    prog = ['Cmaj7', 'Am7', 'Dm7', 'G7', 'Em7', 'Am7', 'Dm7', 'G7']
    t, k = 0.0, 0
    while t < dur:
        ch = prog[k % len(prog)]
        r, iv = A.chordtones(ch)
        vo = A.voicing(ch, 64)
        tr.add(A.bass(r - 12, spb * 1.6, 0.45), t, -0.1)
        tr.add(A.piano(vo, spb * 0.8, 0.18), t + spb, 0.2)
        tr.add(A.piano(vo, spb * 0.7, 0.14), t + 2 * spb, 0.2)
        if k % 2 == 1:
            tr.add(A.strings([x for x in vo[:2]], spb * 2.8, 0.06), t, -0.25)
        t += 3 * spb
        k += 1


def cafe_arabic(tr, dur):
    # 中東／土耳其沙煮咖啡（Hijaz 音階撥弦＋低沉手鼓）
    spb = 60 / 96
    scale = [50, 51, 54, 55, 57, 58, 61, 62]  # D Hijaz
    t, k = 0.0, 0
    while t < dur:
        tr.add(A.bass(38, spb * 3.5, 0.42), t, -0.1)
        tr.add(A.lp(A.kick(0.22), 260), t, 0)
        tr.add(A.lp(A.kick(0.14), 320), t + 2.5 * spb, 0)
        for j in range(6):
            m = scale[(k * 2 + j) % len(scale)]
            tr.add(A.lp(A.guitar(m + 12, spb * 0.8, 0.08, 1.2), 2400), t + j * spb * 0.65, 0.25)
        t += 4 * spb
        k += 1


COFFEE_STY = {
    'cafe_bossa': cafe_bossa,
    'cafe_acoustic': cafe_acoustic,
    'cafe_waltz': cafe_waltz,
    'cafe_arabic': cafe_arabic,
}


# ---------- 咖啡101 補充音效 ----------
def coffee_sfx(name):
    n = lambda sec: int(SR * sec)
    if name == 'pour':
        k = n(1.6)
        t = np.arange(k) / SR
        y = A.bp(A.noise(k), 700, 3200, 2) * (0.55 + 0.45 * np.sin(2 * np.pi * 6.5 * t))
        return y * np.minimum(1, t / 0.25) * np.minimum(1, (1.6 - t) / 0.35) * 0.22
    if name == 'whisk':
        k = n(1.5)
        t = np.arange(k) / SR
        pulse = (0.5 + 0.5 * np.sin(2 * np.pi * 11 * t)) ** 2
        y = A.bp(A.noise(k), 1200, 4800, 2) * pulse * 0.25
        return y * np.minimum(1, t / 0.2) * np.minimum(1, (1.5 - t) / 0.3)
    if name == 'steam':
        k = n(1.4)
        t = np.arange(k) / SR
        return A.hp(A.noise(k), 2800) * np.minimum(1, t / 0.15) * np.exp(-t * 1.4) * 0.18
    if name == 'cup':
        k = n(0.45)
        t = np.arange(k) / SR
        y = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, d in ((1850, 14), (3120, 18), (4760, 22))) * 0.14
        return y + A.bp(A.noise(k), 1000, 4000) * np.exp(-t * 45) * 0.12
    if name == 'spoon':
        k = n(0.6)
        t = np.arange(k) / SR
        return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, d in ((2850, 9), (4320, 13), (6180, 17))) * 0.11
    if name == 'shopbell':
        k = n(1.4)
        t = np.arange(k) / SR
        return (np.sin(2 * np.pi * 2217 * t) + 0.6 * np.sin(2 * np.pi * 3322 * t)) * np.exp(-t * 2.8) * 0.14
    return A.sfx(name)


def parse_scene_js(path):
    src = open(path, encoding='utf-8').read()
    m = re.search(r"mood\s*:\s*'(\w+)'", src)
    mood = m.group(1) if m else 'club'
    # 解析每個場景的 s:[['name', 0.3], ...]
    sfx_list = []
    for s_block in re.findall(r"s\s*:\s*\[([^\]]*(?:\[[^\]]*\][^\]]*)*)\]", src):
        items = re.findall(r"\[\s*'(\w+)'\s*,\s*([0-9.]+)\s*\]", s_block)
        sfx_list.append([(nm, float(tm)) for nm, tm in items])
    return mood, sfx_list


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--ep-dir', required=True)
    ap.add_argument('--work', required=True)
    args = ap.parse_args()

    D = json.load(open(os.path.join(args.ep_dir, 'align.json'), encoding='utf-8'))
    dur = float(D['dur'])
    mood, sfx_scenes = parse_scene_js(os.path.join(args.ep_dir, 'scene.js'))

    voice, sr0 = sf.read(os.path.join(args.work, 'a44.wav'))
    if voice.ndim > 1:
        voice = voice[:, 0]
    assert sr0 == SR, f'Expected {SR}Hz, got {sr0}'

    v = voice.copy()
    fz = min(int(SR * 0.12), len(v))
    v[-fz:] *= np.linspace(1, 0, fz)
    vv = np.zeros(int(dur * SR))
    n_copy = min(len(v), len(vv))
    vv[:n_copy] = v[:n_copy]

    # 配樂
    mus = A.Track(dur + 0.5)
    if mood in COFFEE_STY:
        COFFEE_STY[mood](mus, dur + 0.5)
    elif mood in A.STY:
        A.STY[mood](mus, dur + 0.5)
    else:
        A.STY['club'](mus, dur + 0.5)
    M = A.reverb(mus.st(), 1.8, 0.22)[:len(vv)]
    fo = min(int(SR * 1.5), len(M))
    M[-fo:] *= np.linspace(1, 0, fo)[:, None]
    fi = min(int(SR * 0.3), len(M))
    M[:fi] *= np.linspace(0, 1, fi)[:, None]

    # 音效
    fx = A.Track(dur + 3)
    for i, items in enumerate(sfx_scenes):
        t0 = max(0.0, D['sst'][i] - 0.12) if i < len(D['sst']) else 0.0
        for nm, dt in items:
            fx.add(coffee_sfx(nm), t0 + dt, rng.uniform(-0.35, 0.35))
    F = A.reverb(fx.st(), 1.0, 0.12)[:len(vv)]

    # 人聲包絡自動壓低（ducking 35%）
    e = np.abs(vv)
    k = int(SR * 0.08)
    e = np.convolve(e, np.ones(k) / k, 'same')
    e = e / (e.max() + 1e-9)
    duck = 1 - 0.35 * np.clip(e * 4, 0, 1)
    duck = np.convolve(duck, np.ones(int(SR * 0.15)) / int(SR * 0.15), 'same')

    V = np.stack([vv, vv], 1)
    vr = np.sqrt(np.mean(vv[vv != 0] ** 2))
    mr = np.sqrt(np.mean(M ** 2)) + 1e-9
    f_active = F[np.abs(F).sum(1) > 1e-4]
    fr = (np.sqrt(np.mean(f_active ** 2)) + 1e-9) if len(f_active) else 1.0

    Mg = M / mr * vr * 10 ** (-7 / 20)
    Fg = (F / fr * vr * 10 ** (-9 / 20)) if len(f_active) else np.zeros_like(V)

    mixA = V + Mg * duck[:, None] + Fg * 0.8
    mixB = V + Fg * 1.15 + Mg * duck[:, None] * 0.12

    sf.write(os.path.join(args.work, 'e_music.wav'), A.lufs_norm(mixA), SR)
    sf.write(os.path.join(args.work, 'e_sfx.wav'), A.lufs_norm(mixB), SR)
    print(json.dumps({'ok': True, 'mood': mood, 'dur': round(dur, 2), 'sfx_scenes': len(sfx_scenes)}))


if __name__ == '__main__':
    main()
