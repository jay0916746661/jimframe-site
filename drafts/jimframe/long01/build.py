"""旁白接成一條＋逐字對時＋時間軸"""
import json,glob,re,numpy as np,soundfile as sf,difflib,sys,os,librosa
from pypinyin import lazy_pinyin
sys.path.insert(0,'.')
sys.path.insert(0,'/home/claude/ptts/tools/free-tts')
from story import CHT
VD='/home/claude/L/voice/';d=json.load(open('/home/claude/ptts/tools/free-tts/scripts/photo-v2.json'))['sections']
FIX={(0,2):("photo-fix",0,0),(4,2):("photo-fix",0,1),(4,4):("photo-fix",1,0),(5,5):("photo-fix",1,1),(1,0):("photo-fix2",0,0),(1,1):("photo-fix2",0,1),(1,7):("photo-fix2",1,0),(2,3):("photo-fix3",0,0),(2,6):("photo-fix3",0,1),(3,0):("photo-fix3",1,0)}
from faster_whisper import WhisperModel;W=WhisperModel('small',compute_type='int8')
SR=24000
def wav(i,j):
    f=None
    if (i,j) in FIX:n,a,b=FIX[i,j];g=glob.glob(f"{VD}**/{n}_{a}_*_{b}.wav",recursive=True);f=g[0]
    if not f:g=glob.glob(f'{VD}**/photo-v2_{i}_*_{j}.wav',recursive=True);f=g[0] if g else None
    if not f:return None
    y,sr=sf.read(f);y=y.astype('float32');e=np.sqrt(np.convolve(y**2,np.ones(480)/480,'same'));k=np.where(e>.006)[0];y=y[max(0,k[0]-900):k[-1]+2400];n=600;y[:n]*=np.linspace(0,1,n);y[-1800:]*=np.linspace(1,0,1800);return y
def align(y,s):
    """回傳每個字的起點秒數"""
    n=len(s);T=[None]*n;D=len(y)/SR
    segs,_=W.transcribe(librosa.resample(y,orig_sr=SR,target_sr=16000),language='zh',word_timestamps=True,initial_prompt='以下是台灣繁體中文的旁白。')
    H=[]
    for g in segs:
        for w in g.words:
            q=re.sub(r'[^\u4e00-\u9fff0-9]','',w.word)
            for m,c in enumerate(q):H.append((lazy_pinyin(c)[0],w.start+(w.end-w.start)*m/len(q)))
    A=[(lazy_pinyin(c)[0],i) for i,c in enumerate(s) if '\u4e00'<=c<='\u9fff']
    for a,b,k in difflib.SequenceMatcher(None,[x[0] for x in A],[x[0] for x in H],autojunk=False).get_matching_blocks():
        for z in range(k):T[A[a+z][1]]=H[b+z][1]
    X=[0]+[i for i in range(n) if T[i] is not None and i>0];Y=[0.0]+[T[i] for i in X[1:]]
    X.append(n);Y.append(D);return np.maximum.accumulate(np.interp(range(n+1),X,Y)).tolist()
t=.35;P=[];TL=[];ch=[];miss=[]
for i,s in enumerate(d):
    if i:TL.append(dict(k='ch',i=i,t=t+.35));ch.append((t+.35,CHT[i][0]));t+=2.75
    for j,c in enumerate(s['chunks']):
        y=wav(i,j);show=c['show']
        if y is None:miss.append((i,j));y=np.zeros(int(len(show)*.19*SR),'float32');a=(np.linspace(0,len(y)/SR,len(show)+1)).tolist()
        else:a=align(y,show)
        TL.append(dict(k='s',i=i,j=j,t=t,d=len(y)/SR,a=a));P.append((t,y));t+=len(y)/SR+(.42 if j<len(s['chunks'])-1 else .5)
        if i==0 and j==1:TL.append(dict(k='ttl',t=t));ch.insert(0,(0,'一張照片，要等好幾天'));t+=3.4
END=t+2.2;v=np.zeros(int(END*SR),'float32')
for a,y in P:i=int(a*SR);v[i:i+len(y)]+=y
sf.write('voice.wav',v,SR);json.dump(dict(TL=TL,END=END,ch=ch),open('tl.json','w'),ensure_ascii=False);print('總長',round(END,1),'缺',miss);print(*[f'{int(a//60)}:{int(a%60):02d} {b}' for a,b in ch],sep='\n')
