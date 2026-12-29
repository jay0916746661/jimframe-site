"""免費配音：Qwen3-TTS（Apache 2.0）逐塊生成＋Whisper 聽寫檢查，不清楚就重做。用法：gen.py <稿 id> <段號>"""
import sys,os,re,json,time,gc,difflib,warnings
warnings.filterwarnings("ignore")
import numpy as np,torch,soundfile as sf,torchaudio.functional as F
from pypinyin import lazy_pinyin
from faster_whisper import WhisperModel
from qwen_tts import Qwen3TTSModel
H=os.path.dirname(os.path.abspath(__file__));id,sec=sys.argv[1],int(sys.argv[2])
torch.set_num_threads(os.cpu_count());torch.set_grad_enabled(False)
M=os.environ["MODELS"]
m=Qwen3TTSModel.from_pretrained(f"{M}/qwen",device_map="cpu",dtype=torch.float32)
pr=m.create_voice_clone_prompt(ref_audio=f"{H}/refB.wav",ref_text="這週二、三，台北地下室有一場超狂的爵士現場。美國鋼琴家 Uri Caine，出生費城，曾獲葛萊美提名。")
W=WhisperModel(f"{M}/whisper",compute_type="int8")
key=lambda s:lazy_pinyin(re.sub(r"[^\u4e00-\u9fff]|[零一二三四五六七八九十百千兩]","",s))
def hear(y,sr):
    z=F.resample(torch.tensor(y,dtype=torch.float32),sr,16000).numpy()
    return "".join(x.text for x in W.transcribe(z,language="zh",initial_prompt="以下是台灣繁體中文的旁白，有標點符號。")[0])
S=json.load(open(f"{H}/scripts/{id}.json"))["sections"][sec];os.makedirs("out",exist_ok=True)
t0=time.time();out=[];rep=[];pos=0
for j,c in enumerate(S["chunks"]):
    t=c["say"];best=None
    for k in range(3):
        torch.manual_seed(1000*sec+10*j+k+7)
        w,sr=m.generate_voice_clone(text=t,language="Chinese",voice_clone_prompt=pr,max_new_tokens=int(len(t)*4.5+40))
        y=np.asarray(w[0]).squeeze();h=hear(y,sr);d=len(y)/sr
        sc=difflib.SequenceMatcher(None,key(t),key(h),autojunk=False).ratio()
        if d>len(t)*.42+2:sc-=.3
        if best is None or sc>best[0]:best=(sc,y,h,k)
        if sc>=.94:break
    sc,y,h,k=best;y=y*(.08/max(float(np.sqrt(np.mean(y**2))),1e-4))
    gap=.35 if j<len(S["chunks"])-1 else 1.0
    rep.append(dict(sec=sec,j=j,start=pos,end=pos+len(y)/sr,score=round(sc,3),text=c["show"],heard=h))
    out+=[y,np.zeros(int(sr*gap))];pos+=len(y)/sr+gap;gc.collect()
    print(f"{sec}-{j} {sc:.2f} {len(y)/sr:.1f}s t{time.time()-t0:.0f} | {h}",flush=True)
sf.write(f"out/{id}_{sec}.wav",np.concatenate(out).astype("float32"),sr)
json.dump(dict(dur=pos,rep=rep),open(f"out/{id}_{sec}.json","w"),ensure_ascii=False)
