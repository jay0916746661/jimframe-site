"""免費語音模型比對：同一批句子、同一個聲音樣本。gen.py <引擎> <s 逐句|p 整段> <題組.json>"""
import sys,os,json,time,re,traceback
H=os.path.dirname(os.path.abspath(__file__));eng,mode,sf_=sys.argv[1:4]
import numpy as np,torch,soundfile as sf
torch.set_grad_enabled(False)
REF=os.path.join(H,"../free-tts/refB.wav");RT="這週二、三，台北地下室有一場超狂的爵士現場。美國鋼琴家 Uri Caine，出生費城，曾獲葛萊美提名。"
import opencc
cv=opencc.OpenCC("t2s");PIN=lambda s:re.sub("(?<=栽)种|种(?=植)|(?<=就)种(?=在)","[zh][òng]",s.replace("即溶","[j][í][r][óng]"))
S=lambda s:cv.convert(s.replace("著","着"))
if eng=="breezy":
    sys.path[:0]=[os.getcwd(),os.getcwd()+"/third_party/Matcha-TTS"]
    import single_inference as B
    torch.set_num_threads(os.cpu_count())
    from g2pw import G2PWConverter
    m=B.CustomCosyVoice("MediaTek-Research/BreezyVoice");g=G2PWConverter()
    def say(t,o):B.single_inference(REF,t,o,m,g,RT)
elif eng=="cosy3":
    sys.path[:0]=[os.getcwd(),os.getcwd()+"/third_party/Matcha-TTS"]
    from cosyvoice.cli.cosyvoice import AutoModel
    from huggingface_hub import snapshot_download
    snapshot_download("FunAudioLLM/Fun-CosyVoice3-0.5B-2512",local_dir="c3");m=AutoModel(model_dir="c3")
    def say(t,o):
        y=torch.cat([x["tts_speech"] for x in m.inference_zero_shot(PIN(S(t)),"You are a helpful assistant.<|endofprompt|>"+S(RT),REF,stream=False)],1);sf.write(o,y[0].numpy(),m.sample_rate)
elif eng=="vox2":
    from voxcpm import VoxCPM
    m=VoxCPM.from_pretrained("openbmb/VoxCPM2",load_denoiser=False,optimize=False,device="cpu")
    def say(t,o):
        torch.manual_seed(42);y=m.generate(text=S(t),prompt_wav_path=REF,prompt_text=S(RT),reference_wav_path=REF,cfg_value=2.0,inference_timesteps=10);sf.write(o,y,m.tts_model.sample_rate)
elif eng in("qwent","qwens"):
    from qwen_tts import Qwen3TTSModel
    cpu=open("/proc/cpuinfo").read();X=S if eng=="qwens" else (lambda s:s)
    m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base",device_map="cpu",dtype=torch.bfloat16 if "avx512_bf16" in cpu or "amx_bf16" in cpu else torch.float32);pr=m.create_voice_clone_prompt(ref_audio=REF,ref_text=X(RT))
    def say(t,o):
        torch.manual_seed(11);w,sr=m.generate_voice_clone(text=X(t),language="Chinese",voice_clone_prompt=pr,max_new_tokens=int(len(t)*4.5+40));sf.write(o,np.asarray(w[0]).squeeze().astype("float32"),sr)
O=os.path.join(os.environ["GITHUB_WORKSPACE"],"out");os.makedirs(O,exist_ok=True);R=[]
sd=int(mode[1:] or 1);mode0=mode[0]
for i,p in enumerate(json.load(open(os.path.join(H,sf_)))):
    X=lambda c:c.get("pin") if eng=="cosy3" and c.get("pin") else c["say"]
    J=[(c["at"],X(c)) for c in p] if mode0=="s" else [(f"P{i}","".join(X(c) for c in p))]
    for at,t in J:
        o=f"{O}/{sf_[:-5]}_{eng}_{mode}_{at}.wav";t0=time.time()
        try:torch.manual_seed(1000*sd+i);say(t,o);d=sf.info(o).duration;R.append(dict(e=eng,m=mode,at=at,say=''.join(c['say'] for c in p) if mode0=='p' else t,ats=[c['at'] for c in p],f=os.path.basename(o),dur=d,sec=time.time()-t0));print(at,round(d,1),round(time.time()-t0),flush=True)
        except Exception:traceback.print_exc()
        json.dump(R,open(f"{O}/{sf_[:-5]}_{eng}_{mode}.json","w"),ensure_ascii=False)
if not R:sys.exit(1)
