"""把各段接成一支，輸出 mp3、字幕 srt、要重聽的清單。用法：merge.py <稿 id>"""
import sys,json,os,subprocess,numpy as np,soundfile as sf
H=os.path.dirname(os.path.abspath(__file__));id=sys.argv[1];d=json.load(open(f"{H}/scripts/{id}.json"))
f=lambda t,s=",":f"{int(t//3600):02d}:{int(t%3600//60):02d}:{int(t%60):02d}{s}{int(t%1*1000):03d}"
A=[];off=0;srt=[];bad=[];ch=[];miss=[]
for i,s in enumerate(d["sections"]):
    p=f"parts/{id}_{i}"
    if not os.path.exists(p+".json"):miss.append(i+1);continue
    y,sr=sf.read(p+".wav");r=json.load(open(p+".json"));ch.append(f"{int(off//60):02d}:{int(off%60):02d} {s['title']}")
    for x in r["rep"]:
        a=off+x["start"];srt.append(f"{len(srt)+1}\n{f(a)} --> {f(off+x['end'])}\n{x['text']}\n")
        if x["score"]<.9:bad.append(f"{int(a//60):02d}:{int(a%60):02d}｜{x['score']}\n  稿：{x['text']}\n  聽寫：{x['heard']}")
    A.append(y);off+=len(y)/sr
os.makedirs("final",exist_ok=True);n=f"final/{d['title']}"
sf.write("t.wav",np.concatenate(A),sr)
subprocess.check_call(["ffmpeg","-y","-loglevel","error","-i","t.wav","-af","loudnorm=I=-16:TP=-1.5","-ar","44100","-ac","1","-b:a","96k",n+".mp3"])
open(n+".srt","w").write("\n".join(srt))
open(n+"_重聽清單.txt","w").write(f"總長 {f(off)}　缺段：{miss or '無'}\n\n章節\n"+"\n".join(ch)+f"\n\n要重聽 {len(bad)} 句（共 {len(srt)} 句）\n"+"\n".join(bad))
print(open(n+"_重聽清單.txt").read())
