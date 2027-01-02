import sys,json,subprocess as sp,re,numpy as np,soundfile as sf,librosa,pyloudnorm as L
import build as B,sfx as X
from scipy.ndimage import gaussian_filter1d as gf
sr=44100;ep,order,bs,out=sys.argv[1],json.loads(sys.argv[2]),sys.argv[3],sys.argv[4]
J=json.load(open(f'work/{ep}.json'));C,D=J['cuts'],J['dur'];F=[round(c*30) for c in C]
v0=sf.read(f'work/{ep}_v.wav')[0];N=int(C[-1]*sr)+10;v0=np.pad(v0,(0,max(0,N-len(v0))))[:N]
by=[[] for _ in D]
for t,s,g,p in B.events(ep,C,D):
    k=max(i for i in range(len(D)) if C[i]<=t+1e-6);by[k].append((t-C[k],s,g,p))
n=sum(int(round(D[k]*sr)) for k in order);v=np.zeros(n);fx=np.zeros((n,2));pos=0;SK=int(sys.argv[5]) if len(sys.argv)>5 else 0
for j,k in enumerate(order):
    d=int(round(D[k]*sr));a=int(C[k]*sr);q=v0[a:a+d].copy();v[pos:pos+len(q)]=q
    for t,s,g,p in by[k]:
        t=t-(SK/30 if j==0 else 0)
        if t<0: continue
        i=pos+int(t*sr);z=s[:max(0,n-i)];fx[i:i+len(z),0]+=z*g*np.sqrt((1-p)/2);fx[i:i+len(z),1]+=z*g*np.sqrt((1+p)/2)
    pos+=d
m=L.Meter(sr);v=np.stack([v,v],1);v=L.normalize.loudness(v,m.integrated_loudness(v),-16)
k=np.clip(gf(np.sqrt(gf(v.mean(1)**2,sr*.02)),sr*.06)/.05,0,1)
nm=B.CFG[ep]['bgm'];b,_=librosa.load(f'dl/bgm-{nm}/{nm}_{bs}.wav',sr=sr,mono=False);b=b.T;on=np.argmax(np.abs(b.mean(1))>.02);b=b[on:on+n];b=np.pad(b,((0,n-len(b)),(0,0)))
b=L.normalize.loudness(b,m.integrated_loudness(b),-19);b*=(1-.5*gf(k,sr*.1))[:,None];f=int(1.2*sr);b[-f:]*=np.linspace(1,0,f)[:,None]**1.3
fx*=.29*(1-.25*k)[:,None]/.35;x=v+b+fx*.85;x*=10**((-13.1-m.integrated_loudness(x))/20);sf.write(f'work/{ep}_t.wav',x,sr,subtype='FLOAT')
fc=''.join(f'[0:v]trim=start_frame={F[q]+(SK if i==0 else 0)}:end_frame={F[q+1]},setpts=PTS-STARTPTS'+(f',tpad=stop={SK}:stop_mode=clone' if i==0 and SK else '')+f'[s{i}];' for i,q in enumerate(order))+''.join(f'[s{i}]' for i in range(len(order)))+f'concat=n={len(order)}:v=1:a=0[v]'
sp.run(['ffmpeg','-v','error','-y','-i',f'work/{ep}.mp4','-i',f'work/{ep}_t.wav','-filter_complex',fc,'-map','[v]','-map','1:a','-r','30','-c:v','libx264','-crf','20','-maxrate','5M','-bufsize','10M','-preset','slow','-pix_fmt','yuv420p','-af','aresample=192000,alimiter=limit=0.74:level=0:attack=4:release=70,aresample=48000','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',out],check=True)
r=sp.run(['ffmpeg','-hide_banner','-i',out,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr[-900:];print(out,round(n/sr,1),'秒',re.findall(r'I:\s+(-?[\d.]+)',r)[-1],re.findall(r'Peak:\s+(-?[\d.]+)',r)[-1])
