"""混音：人聲 -16 LUFS 左右＋AI 生成配樂（側鏈壓低）＋音效。輸出配音配樂版與人聲音效版。"""
import numpy as np,subprocess,sys,os
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; R=np.random.default_rng(7)
def load(p,a=0,d=None):
    c=['ffmpeg','-v','error']+(['-ss',str(a)] if a else [])+['-i',p]+(['-t',str(d)] if d else [])+['-ac','2','-ar',str(SR),'-f','f32le','-']; return np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(np.float64)
def lufs(x):
    p=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','ebur128=peak=true','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode(); s=p[p.rindex('Summary:'):]
    return float(s.split('I:')[1].split()[0]),float(s.split('Peak:')[1].split()[0])
filt=lambda x,a,b,k='band':sosfilt(butter(2,[a,b] if k=='band' else a,k,fs=SR,output='sos'),x,axis=0)
class Fx:
    def __init__(s,dur): s.N=int(dur*SR); s.o=np.zeros((s.N,2)); s.ir=(R.normal(0,1,(int(2.2*SR),2))*np.exp(-np.arange(int(2.2*SR))/SR/.45)[:,None]); s.ir=filt(s.ir,200,5000)/np.sqrt((s.ir**2).sum(0)); s.wet=np.zeros((s.N,2))
    def put(s,x,t,g,pan=0,rev=.25):
        if x.ndim==1: x=np.c_[x*(1-max(0,pan)),x*(1+min(0,pan))]
        i=max(0,int(t*SR)); n=min(len(x),s.N-i); 
        if n>0: s.o[i:i+n]+=x[:n]*g; s.wet[i:i+n]+=x[:n]*g*rev
    def t(s,d): return np.arange(int(d*SR))/SR
    def env(s,d,a,r): t=s.t(d); return np.minimum(1,t/a)*np.minimum(1,(d-t)/r)
    def whoosh(s,t,g=.10,d=.55,hi=3800):
        q=s.t(d); n=R.normal(0,1,(len(q),2)); lo=filt(n,250,900); h=filt(n,900,hi); m=np.sin(np.pi*q/d)**2; k=(q/d)[:,None]; s.put((lo*(1-k)+h*k)*m[:,None],t-d*.55,g)
    def boom(s,t,g=.35,f=46,d=1.6): q=s.t(d); s.put(np.sin(2*np.pi*(f*q+30*(1-np.exp(-q*22))/22))*np.exp(-q/.42)*np.minimum(1,q/.004)+.10*filt(R.normal(0,1,len(q)),90,700)*np.exp(-q/.05),t,g,rev=.35)
    def tick(s,t,g=.08,f=2100): q=s.t(.09); s.put((np.sin(2*np.pi*f*q)+.5*np.sin(2*np.pi*f*2.7*q))*np.exp(-q/.010),t,g)
    def hiss(s,t,d,g=.03,a=.15,r=.15,lo=900,hi=7500):
        n=filt(R.normal(0,1,(int(d*SR),2)),lo,hi); w=1+.25*filt(R.normal(0,1,int(d*SR)),6,'','low')*40; s.put(n*(s.env(d,a,r)*np.clip(w,.6,1.5))[:,None],t,g,rev=.05)
    def rumble(s,t,d,g=.2,a=.6,r=.8,lo=28,hi=110): s.put(filt(R.normal(0,1,(int(d*SR),2)),lo,hi)*s.env(d,a,r)[:,None]*4,t,g)
    def riser(s,t,d,g=.06): q=s.t(d); n=filt(R.normal(0,1,(len(q),2)),500,6000); s.put(n*((q/d)**3)[:,None],t,g)
    def flap(s,t,n=9,g=.16,rate=8.5):
        for k in range(n): q=s.t(.10); s.put(filt(R.normal(0,1,len(q)),180,1900)*np.sin(np.pi*q/.10)**2,t+k/rate+R.uniform(-.01,.01),g*(1-.07*k),pan=-.6+1.2*k/n)
    def coo(s,t,g=.10,f=310):
        for a,d,k in((0,.22,1),(.28,.55,1.08),(.9,.30,.95)):
            q=s.t(d); v=f*k*(1+.05*np.sin(np.pi*q/d)); ph=2*np.pi*np.cumsum(v)/SR; am=1+.5*np.sin(2*np.pi*24*q); s.put((np.sin(ph)+.22*np.sin(2*ph))*am*np.sin(np.pi*q/d)**.8,t+a,g,pan=.2,rev=.8)
    def heart(s,t,n=3,g=.4,gap=1.0):
        for k in range(n): s.boom(t+k*gap,g,40,.5); s.boom(t+k*gap+.22,g*.6,38,.5)
    def out(s): w=np.stack([fftconvolve(s.wet[:,c],s.ir[:,c])[:s.N] for c in(0,1)],1); return s.o+w*.9
def limit(x,pk=10**(-2.6/20)):
    a=np.abs(x).max(1); w=int(.004*SR); from_=np.lib.stride_tricks.sliding_window_view(np.pad(a,(w,w)),2*w+1).max(1); g=np.minimum(1,pk/np.maximum(from_,1e-9)); k=np.hanning(2*w+1); k/=k.sum(); return x*np.convolve(np.pad(g,(w,w),mode='edge'),k,'valid')[:,None]
def build(voice,dur,fx,bgm,outs,bgm_db=-9,bgm_off=0,vt=0):
    N=int(dur*SR); v=np.zeros((N,2)); x=load(voice); x=filt(x,75,'','high'); n=min(len(x),N-int(vt*SR)); v[int(vt*SR):int(vt*SR)+n]=x[:n]; v*=10**((-16-lufs(v)[0])/20)
    e=np.abs(v).max(1); k=int(.012*SR); e=np.convolve(e,np.ones(k)/k,'same'); g=np.zeros(N); c=0; at,rl=np.exp(-1/(.02*SR)),np.exp(-1/(.35*SR)); d=8
    es=e[::d]; at**=d; rl**=d; gs=np.empty(len(es))
    for i,q in enumerate(es): c=(at if q>c else rl)*c+(1-(at if q>c else rl))*q; gs[i]=c
    duck=1-.55*np.clip(np.interp(np.arange(N),np.arange(len(es))*d,gs)/.09,0,1)
    m=load(bgm,bgm_off,dur+.1)[:N]; m=np.pad(m,((0,N-len(m)),(0,0))); m*=10**((-16+bgm_db+3-lufs(m)[0])/20); q=np.arange(N)/SR; m*=(np.minimum(1,q/.4)*np.minimum(1,(dur-q)/1.6)*duck)[:,None]
    f=fx.out()
    for p,mix in((outs[0],v+f+m),(outs[1],v+f)):
        for _ in range(2): mix=limit(mix*10**((-14-lufs(mix)[0])/20))
        subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ac','2','-ar',str(SR),'-i','-',p],input=mix.astype(np.float32).tobytes(),check=True); print(p,'LUFS %.1f 峰值 %.1f'%lufs(mix))
