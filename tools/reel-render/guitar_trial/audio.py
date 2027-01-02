import numpy as np, subprocess, os, glob, soundfile as sf
from scipy.signal import butter,sosfilt,lfilter
import jzaudio as jz
SR=48000; HERE=os.path.dirname(os.path.abspath(__file__))
def rd(p,a=0,d=None):
    c=['ffmpeg','-v','error']+(['-ss',str(a)] if a else [])+(['-t',str(d)] if d else [])+['-i',p,'-ar',str(SR),'-ac','2','-f','f32le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float)
def rms(x): return np.sqrt(np.mean(x**2)+1e-12)
def fade(x,a=.02,b=.15):
    x=x.copy(); na,nb=int(a*SR),int(b*SR); x[:na]*=np.linspace(0,1,na)[:,None]; x[-nb:]*=np.linspace(1,0,nb)[:,None]; return x
C0=HERE+'/cand/0/'
CLEAN=(C0+'a3/4.ogg',0.0)
def wah(x):
    n=len(x); y=np.zeros_like(x); t=np.arange(n)/SR; B=128
    f=450*(1900/450)**(.5-.5*np.cos(2*np.pi*t/1.05)); lo=bd=np.zeros(2); q=.16
    lo=lo.copy(); bd=bd.copy()
    g=2*np.sin(np.pi*f/SR)
    for i in range(n):
        h=x[i]-lo-q*bd; bd=bd+g[i]*h; lo=lo+g[i]*bd; y[i]=bd
    return y*.5+x*.12
def demo(k,d):
    if k in('qa','qb','qc'):
        p,a={'qa':(C0+'a3/4.ogg',0.0),'qb':(C0+'a2/0.ogg',QB),'qc':(C0+'a4/2.ogg',0.0)}[k]
        x=rd(p,a,d-.15)
    else:
        x=rd(CLEAN[0],CLEAN[1],4.0); x=x/rms(x)*.09; t=np.arange(len(x))/SR
        import pedalboard as pb
        f=lambda b,tail=0: b(np.pad(x,((0,int(tail*SR)),(0,0))).T.astype(np.float32),SR).T.astype(float)
        if k=='dist': x=f(pb.Pedalboard([pb.HighpassFilter(120),pb.Distortion(38),pb.LowpassFilter(4800)]))
        elif k=='wah': x=wah(f(pb.Pedalboard([pb.Distortion(14)])))
        elif k=='delay': x=f(pb.Pedalboard([pb.Delay(.36,.45,.48)]),.6)
        elif k=='trem': x=x*(.5+.5*np.tanh(4*np.sin(2*np.pi*6*t))[:,None]*.95)
        elif k=='chorus': x=f(pb.Pedalboard([pb.Chorus(1.1,.42,9,.1,.5)]))
    x=x[:int((d-.1)*SR)]
    return fade(x/rms(x)*.15,.01,.25)
QB=67.0
def mix(E,S,total,ep):
    N=int(total*SR)+SR; v=np.zeros((N,2)); dm=np.zeros((N,2)); fx=np.zeros((N,2)); W={}
    vo=rd(f'{HERE}/voice/{ep}.wav'); vo=vo/rms(vo[np.abs(vo[:,0])>.01])*.16
    duck=np.zeros(N)
    def add(b,t,x,g=1):
        i=int(max(0,t)*SR); x=x if x.ndim==2 else np.stack([x,x],1); n=min(len(x),N-i); b[i:i+n]+=x[:n]*g
    def s(nm,g,t):
        x=np.asarray(jz.sfx(nm),float); m=np.abs(x).max()+1e-9; add(fx,t,x/m,g)
    for i,c in enumerate(S):
        seg=vo[int(c['src']*SR):int((c['src']+c['vd'])*SR)]; add(v,c['t0'],fade(seg,.004,.01))
        if i: s('whoosh',.10,c['t0']-.12)
        else: s('hit',.16,0)
        if c.get('num'): s('pop',.16,c['t0']+.12)
        if c.get('sub'): s('tap',.09,c['t0']+.34)
        g0=c['t0']+c['vd']
        if c.get('count'):
            for k in range(c['count']): s('tick',.22,g0+k*c['gap']/c['count'])
        if i and (S[i-1].get('count') or str(S[i-1].get('demo','')).startswith('q')): s('ding',.16,c['t0']+.1)
        if c.get('demo'):
            x=demo(c['demo'],c['gap']); add(dm,g0+.03,x); a,b=int(g0*SR)-4000,int((g0+c['gap'])*SR); duck[max(0,a):b]=1
            m=np.abs(x).mean(1); q=len(m)//54; w=m[:q*54].reshape(54,q).max(1); W[i]=w/w.max()
    s('strum',.10,S[-1]['t0']+.05)
    p=glob.glob(f"{HERE}/bgm/*/{E['bgm']}.wav")[0]; b=rd(p,1.0 if len(rd(p))>total*SR else 0)
    if len(b)<N:
        x=int(1.5*SR); r=np.linspace(0,1,x)[:,None]; b=np.vstack([b[:-x],b[-x:]*(1-r)+b[:x]*r,b[x:]])
    b=b[:N]; b=b/rms(b)*.16*10**(-9/20)
    k=int(.12*SR); e=np.sqrt(np.convolve(v[:,0]**2,np.ones(k)/k,'same')); sc=1-.55*np.clip(e/.08,0,1)
    sm=lambda z,t: np.convolve(z,np.ones(int(t*SR))/int(t*SR),'same')
    b*=(sm(sc,.15)*(1-sm(duck,.2)))[:,None]; t=np.arange(N)/SR; out=np.clip((total-t)/1.1,0,1)[:,None]
    os.makedirs('out',exist_ok=True)
    for tag,m in(('music',v+dm+fx*.8+b*out),('sfx',v+dm+fx)):
        q=f'out/{ep}_{tag}_r.wav'; sf.write(q,m[:int(total*SR)],SR,subtype='FLOAT')
        r=subprocess.run(['ffmpeg','-hide_banner','-i',q,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
        I=float(r.rsplit('I:',1)[1].split()[0]); g=-14-I
        subprocess.run(['ffmpeg','-y','-v','error','-i',q,'-af',f'volume={g}dB,alimiter=limit=0.84:level=0:attack=3:release=60','-ar',str(SR),f'out/{ep}_{tag}.wav'],check=True); os.remove(q)
    return W
