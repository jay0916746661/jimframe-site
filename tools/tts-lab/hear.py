import json,glob
from faster_whisper import WhisperModel
W=WhisperModel("deepdml/faster-whisper-large-v3-turbo-ct2",compute_type="int8")
for p in glob.glob("out/*.json"):
    R=json.load(open(p))
    for r in R:
        g=list(W.transcribe("out/"+r["f"],language="zh",beam_size=3,word_timestamps=True,condition_on_previous_text=False,initial_prompt="以下是台灣繁體中文的旁白，有標點符號。")[0]);r["heard"]="".join(x.text for x in g);r["w"]=[(w.word,round(float(w.start),2),round(float(w.end),2),round(w.probability,3)) for x in g for w in x.words];print(r["f"],r["heard"],flush=True)
    json.dump(R,open(p,"w"),ensure_ascii=False)
