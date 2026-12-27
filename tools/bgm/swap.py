"""換配樂：抽出旁白 → ACE-Step 生一首新的 → 重混。只輸出音檔，不改佇列、不發文。用法：python swap.py id1,id2"""
import json, os, sys, time, subprocess as sp, numpy as np, soundfile as sf, librosa, pyloudnorm as L
from scipy.ndimage import gaussian_filter1d as gf
here = os.path.dirname(os.path.abspath(__file__)); root = os.environ['ACE_ROOT']; sys.path.insert(0, root); SR = 44100
J = json.load(open(here + '/swap_jobs.json')); ids = [x for x in sys.argv[1].split(',') if x]; os.makedirs('out', exist_ok=True)
M = L.Meter(SR); db = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)
def load(f): return np.frombuffer(sp.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
def split(a):
    import sherpa_onnx as S
    c = S.OfflineSourceSeparationConfig(model=S.OfflineSourceSeparationModelConfig(uvr=S.OfflineSourceSeparationUvrModelConfig(model=os.environ['UVR']), num_threads=4)); m = S.OfflineSourceSeparation(c)
    n = 14 * SR; F = 2205; o = [np.zeros_like(a), np.zeros_like(a)]  # [伴奏, 人聲]
    for k in range(0, len(a), n):
        s = max(0, k - SR); x = a[s:k + n + SR]
        st = m.process(sample_rate=SR, samples=np.pad(x, ((0, max(0, 3 * SR - len(x))), (0, 0))).T.copy()).stems
        for z, q in zip(o, st):
            y = np.zeros_like(x); d = np.array(q.data).T[:len(x)]; y[:len(d)] = d; y = y[k - s:k - s + n + F]; w = np.ones((len(y), 1), np.float32); f = min(F, len(y))
            if k: w[:f, 0] = np.linspace(0, 1, f)
            z[k:k + len(y)] = z[k:k + len(y)] * (1 - w) + y * w
    return o
def fit(y, du):
    m = y.mean(1); on = int(np.argmax(np.abs(m) > .03)); y = y[max(0, on - 900):]; m = y.mean(1)
    r = librosa.feature.rms(y=m, frame_length=4096, hop_length=1024)[0]; end = (len(r) - int(np.argmax(r[::-1] > r.max() * .05))) * 1024
    b = librosa.beat.beat_track(y=m, sr=SR, units='samples')[1]; over = end - int((du - .15) * SR); info = dict(end=round(end / SR, 1), du=round(du, 1))
    if over > .4 * SR and len(b) > 30:
        per = np.median(np.diff(b)); n = int(np.ceil(over / per / 4)) * 4; c = librosa.feature.chroma_cqt(y=m, sr=SR, hop_length=512)
        R = range(8, len(b) - n - 12)
        if len(R):
            _, i = min((np.linalg.norm(c[:, b[i] // 512:b[i] // 512 + 90] - c[:, b[i + n] // 512:b[i + n] // 512 + 90]) + abs(b[i] / SR - du * .5) * .1, i) for i in R)
            i, j = b[i], b[i + n]; x = 1300; w = np.linspace(0, 1, x)[:, None]; y = np.vstack([y[:i], y[i:i + x] * (1 - w) + y[j:j + x] * w, y[j + x:]]); info.update(cut=round((j - i) / SR, 2), at=round(i / SR, 1))
    N = int(du * SR); o = np.zeros((N, 2), np.float32); k = min(N, len(y)); o[:k] = y[:k]; f = int(.6 * SR); o[-f:] *= np.linspace(1, 0, f)[:, None]
    q = librosa.feature.rms(y=o.mean(1), frame_length=8192, hop_length=4410)[0]; s = q < q.max() * .02; g = best = 0
    for t, z in enumerate(s):
        g = g + 1 if z else 0
        if .5 < t / 10 < du - 2: best = max(best, g)
    last = (len(q) - int(np.argmax(q[::-1] > q.max() * .05))) / 10; info.update(gap=best / 10, last=last); return o, info
def mix(v, m, under=-30.5, gap=-21):
    n = min(len(v), len(m)); v = L.normalize.loudness(v[:n], M.integrated_loudness(v[:n]), -15.5); m = L.normalize.loudness(m[:n], M.integrated_loudness(m[:n]), gap)
    e = np.sqrt(gf((v.mean(1) ** 2)[::100], 8)); k = np.minimum(1, np.convolve((e > .02).astype(float), np.ones(35), 'same')); g = 1 - gf(k, 55) * (1 - 10 ** ((under - gap) / 20)); g = np.repeat(g, 100)[:n]; g = np.pad(g, (0, n - len(g)), mode='edge')
    mg = m * g[:, None]; x = v + mg; x = x * 10 ** ((-14.5 - M.integrated_loudness(x)) / 20); pk = np.abs(x).max()
    if pk > .95: x = np.where(np.abs(x) > .75, np.sign(x) * (.75 + .2 * np.tanh((np.abs(x) - .75) / .2)), x)
    talk = np.repeat(k, 100)[:n] > .5; talk = np.pad(talk, (0, n - len(talk))); return x, dict(voice=round(db(v[talk]), 1), music=round(db(mg[talk]), 1), lufs=round(M.integrated_loudness(x), 1), peak=round(float(np.abs(x).max()), 2), talk=round(float(talk.mean()), 2))
stage = sys.argv[2]
if stage == 'voice':
    for i in ids:
        a = load('src/' + os.path.basename(J[i]['media'])); inst, vo = split(a); sf.write(f'out/{i}_voice.flac', vo, SR); print(i, len(a) / SR, 'voice', db(vo), 'old music', db(inst), flush=True)
elif stage == 'gen':  # 一次只生一首，跑完就釋放記憶體
    from acestep.handler import AceStepHandler
    from acestep.llm_inference import LLMHandler
    from acestep.inference import GenerationParams, GenerationConfig, generate_music
    i = ids[0]; j = J[i]; s = j['seed'] + int(sys.argv[3]); du = sf.info(f'out/{i}_voice.flac').duration; t = time.time()
    h = AceStepHandler(); print(h.initialize_service(project_root=root, config_path='acestep-v15-turbo', device='cpu')[1], flush=True)
    r = generate_music(h, LLMHandler(), GenerationParams(caption=j['caption'], lyrics='[Instrumental]', instrumental=True, bpm=j['bpm'], keyscale=j['keyscale'], timesignature=j['ts'], duration=round(du + 5), inference_steps=8, seed=s, thinking=False, use_cot_metas=False, use_cot_caption=False, use_cot_language=False), GenerationConfig(batch_size=1, use_random_seed=False, seeds=[s], audio_format='wav'), save_dir='tmp')
    print(i, s, r.success, r.error, round(time.time() - t), 's', flush=True)
    if not r.success: sys.exit(1)
    os.makedirs('raw', exist_ok=True); os.replace(r.audios[0]['path'], f'raw/{i}_{s}.wav')
else:
    for i in ids:
        vo = sf.read(f'out/{i}_voice.flac', dtype='float32')[0]; du = len(vo) / SR; C = []
        for s in (J[i]['seed'], J[i]['seed'] + 1):
            if not os.path.exists(f'raw/{i}_{s}.wav'): continue
            o, f = fit(load(f'raw/{i}_{s}.wav'), du); f['seed'] = s; f['vocal'] = round(float(db(split(o)[1]) - db(o)), 1)
            f['score'] = round(float(max(0, f['gap'] - .8) * 3 + max(0, du - 1.2 - f['last']) * 2 + max(0, f['vocal'] + 9) * .5), 2); C.append((f['score'], s, o, f)); print(i, f, flush=True)
            sf.write('t.wav', o, SR); sp.run(['ffmpeg', '-v', 'error', '-y', '-i', 't.wav', '-b:a', '192k', f'out/{i}_{s}.mp3'], check=True)
        C.sort(key=lambda c: c[:2]); x, k = mix(vo, C[0][2]); sf.write('t.wav', x, SR); sp.run(['ffmpeg', '-v', 'error', '-y', '-i', 't.wav', '-c:a', 'aac', '-b:a', '192k', f'out/{i}.m4a'], check=True)
        json.dump(dict(id=i, pick=C[0][1], cands=[c[3] for c in C], mix=k), open(f'out/{i}.json', 'w'), default=float); print(i, 'pick', C[0][1], k, flush=True)
