"""免費配音第二代：一句最多做 N 次，用大型聽寫模型逐字比對拼音，挑最準的。用法：gen2.py <稿 id> <段號> <模型資料夾> <最多次數> [只做前幾句]"""
import sys,os,re,json,time,gc,difflib,warnings
warnings.filterwarnings("ignore")
import numpy as np,torch,soundfile as sf,torchaudio.functional as F
from pypinyin import lazy_pinyin
from faster_whisper import WhisperModel
from qwen_tts import Qwen3TTSModel
from norm import norm
H=os.path.dirname(os.path.abspath(__file__));id,sec,mod,N=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]);lim=int(sys.argv[5]) if len(sys.argv)>5 else 999
CPU=open("/proc/cpuinfo").read()
torch.set_num_threads(os.cpu_count());torch.set_grad_enabled(False);M=os.environ["MODELS"]
m=Qwen3TTSModel.from_pretrained(f"{M}/{mod.rstrip('L')}",device_map="cpu",dtype=torch.bfloat16 if "17" in mod and ("avx512_bf16" in CPU or "amx_bf16" in CPU) else torch.float32)
L=mod.endswith("L");REF=("refL.wav","這週二、三，台北地下室有一場超狂的爵士現場。美國鋼琴家 Uri Caine，出生費城，曾獲葛萊美提名，最擅長把馬勒、巴赫、貝多芬拆開，直接接進爵士即興。十二月十五號第一晚，他找來謝明諺、黃偉駿、陳穎達等五位台灣樂手，用小提琴、薩克斯風與吉他展開跨界碰撞。") if L else ("refB.wav","這週二、三，台北地下室有一場超狂的爵士現場。美國鋼琴家 Uri Caine，出生費城，曾獲葛萊美提名。")
pr=m.create_voice_clone_prompt(ref_audio=f"{H}/{REF[0]}",ref_text=REF[1])
W=WhisperModel(f"{M}/turbo",compute_type="int8")
py=lambda s:lazy_pinyin(re.sub(r"[^\u4e00-\u9fff]","",norm(s)))
def hear(y,sr):
    z=F.resample(torch.tensor(y,dtype=torch.float32),sr,16000).numpy()
    return "".join(x.text for x in W.transcribe(np.pad(z,1600),language="zh",beam_size=3,condition_on_previous_text=False,initial_prompt="以下是台灣繁體中文的旁白，有標點符號。")[0])
def errs(a,b):
    n=0
    for op,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if op!="equal":n+=max(j-i,l-k)
    return n
TC=os.environ.get("TONE")=="1"
if TC:
    import tone,opencc;TM=tone.mk_ph();CC=opencc.OpenCC("t2s")
S=json.load(open(f"{H}/scripts/{id}.json"))["sections"][sec];os.makedirs("out",exist_ok=True);tag=f"out/{id}_{sec}_{mod}"
t0=time.time();rep=[];print("bf16:","avx512_bf16" in CPU or "amx_bf16" in CPU,flush=True)
for j,c in enumerate(S["chunks"][:lim]):
    t=c["say"];best=None;T=[]
    for k in range(N):
        torch.manual_seed(7919*sec+101*j+k+11)
        w,sr=m.generate_voice_clone(text=CC.convert(t) if TC and k%2 else t,language="Chinese",voice_clone_prompt=pr,max_new_tokens=int(len(t)*4.5+40))
        y=np.asarray(w[0]).squeeze().astype("float32");h=hear(y,sr);d=len(y)/sr;e=errs(py(t),py(h))+(3 if d>len(t)*.42+2 else 0)
        if TC:
            q,z=tone.check(TM,c["show"],F.resample(torch.tensor(y,dtype=torch.float32),sr,16000).numpy());z=[x for x in z if x[3] not in c.get("ig",[])];e=round(2*e+sum(x[2] for x in z),1);h+=" ｜ "+" ".join(f"{x[0]}{x[1]}" for x in z)
        T.append(e)
        if best is None or e<best[0]:best=(e,y,h,k)
        if e==0:break
    e,y,h,k=best;sf.write(f"{tag}_{j}.wav",y,sr);rep.append(dict(sec=sec,j=j,err=e,n=len(py(t)),takes=T,dur=len(y)/sr,show=c["show"],say=t,heard=h));gc.collect()
    print(f"{sec}-{j} 錯{e}/{len(py(t))} {T} {len(y)/sr:.1f}s t{time.time()-t0:.0f} | {h}",flush=True)
    json.dump(rep,open(tag+".json","w"),ensure_ascii=False)
