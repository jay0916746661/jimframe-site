"""免費配樂生成（ACE-Step 1.5，MIT 授權、官方寫明可商用）。只在 GitHub Actions 的 CPU 上跑，不花 API 錢。"""
import argparse, json, os, sys, time
a = argparse.ArgumentParser(); a.add_argument('--preset', required=True); a.add_argument('--seconds', type=int, default=60)
a.add_argument('--seeds', default='11,22'); a.add_argument('--caption', default=''); a = a.parse_args()
here = os.path.dirname(os.path.abspath(__file__)); root = os.environ['ACE_ROOT']; sys.path.insert(0, root)
P = json.load(open(here + '/presets.json'))[a.preset]; cap = a.caption or P['caption']
from acestep.handler import AceStepHandler
from acestep.llm_inference import LLMHandler
from acestep.inference import GenerationParams, GenerationConfig, generate_music
h = AceStepHandler(); print(h.initialize_service(project_root=root, config_path='acestep-v15-turbo', device='cpu'), flush=True)
os.makedirs('out', exist_ok=True)
for s in [int(x) for x in a.seeds.split(',')]:
    t = time.time()
    p = GenerationParams(caption=cap, lyrics='[Instrumental]', instrumental=True, bpm=P['bpm'], keyscale=P['keyscale'], timesignature='4', duration=a.seconds, inference_steps=8, seed=s, thinking=False, use_cot_metas=False, use_cot_caption=False, use_cot_language=False)
    r = generate_music(h, LLMHandler(), p, GenerationConfig(batch_size=1, use_random_seed=False, seeds=[s], audio_format='wav'), save_dir='tmp')
    print(a.preset, s, r.success, r.error, round(time.time() - t), 's', flush=True)
    if not r.success: sys.exit(1)
    os.rename(r.audios[0]['path'], f'out/{a.preset}_{s}.wav')
