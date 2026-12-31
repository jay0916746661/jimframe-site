"""逐字對時：把每句旁白的每個字切出起訖時間（MMS 強制對齊），給聲調檢查和逐字字幕用。用法：align.py <資料夾> <第幾份> <共幾份>"""
import sys,os,re,json,glob,torch,torchaudio,soundfile as sf
from pypinyin import lazy_pinyin
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from norm import norm
B=torchaudio.pipelines.MMS_FA;M=B.get_model(with_star=False).eval();D=B.get_dict(star=None);torch.set_num_threads(os.cpu_count())
J=[]
for p in sorted(glob.glob(sys.argv[1]+'/**/*.json',recursive=True)):
    for r in json.load(open(p)):
        w=p[:-5]+f"_{r['j']}.wav"
        if os.path.exists(w):J.append((w,r))
i,n=int(sys.argv[2]),int(sys.argv[3]);O={}
for w,r in J[i::n]:
    try:
        y,sr=sf.read(w,dtype='float32');x=torchaudio.functional.resample(torch.tensor(y)[None],sr,16000)
        T=[]
        for m in re.finditer(r'[\u4e00-\u9fff]|[A-Za-z\']+',norm(r['say'])):
            c=m[0];s=lazy_pinyin(c)[0] if len(c)==1 and '\u4e00'<=c<='\u9fff' else c.lower();s=''.join(z for z in s.replace('ü','u').replace('v','v') if z in D and z not in "-|*")
            if s:T.append((c,s))
        with torch.inference_mode():e,_=M(x)
        a,sc=torchaudio.functional.forced_align(torch.log_softmax(e,-1),torch.tensor([[D[z] for _,s in T for z in s]]),blank=0)
        S=torchaudio.functional.merge_tokens(a[0],sc[0].exp());k=0;R=[];q=x.shape[1]/e.shape[1]/16000
        for c,s in T:
            g=S[k:k+len(s)];k+=len(s);R.append([c,round(g[0].start*q,3),round(g[-1].end*q,3),round(sum(z.score for z in g)/len(g),2)])
        O[os.path.relpath(w,sys.argv[1])]=R
    except Exception as ex:print('X',w,str(ex)[:90],flush=True)
    if len(O)%100==0:print(len(O),flush=True)
os.makedirs('al',exist_ok=True);json.dump(O,open(f'al/{i}.json','w'),ensure_ascii=False)
