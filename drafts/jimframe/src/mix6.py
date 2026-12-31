import numpy as np,subprocess as sp,re,sys,librosa,soundfile as sf
SR=48000;EPK=sys.argv[1];BG=sys.argv[2];import subprocess as _s;DU=float(_s.run(['python3','-c',"import sys;sys.path.insert(0,'/tmp/vv');import jf6;print(jf6.EP['%s'][2])"%EPK],capture_output=True,text=True,cwd='/tmp/vv').stdout.split()[-1]);N=int(DU*SR)
ns={};exec(open('/home/claude/jimframe-site/tools/video-styles/sfx_synth.py').read().split('for t in [T[1]')[0],ns)
whoosh,pop,thud,tick,flick,shimmer,scribble=[ns[k] for k in('whoosh','pop','thud','tick','flick','shimmer','scribble')]
def rd(f):return np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def flt(x,af):return np.frombuffer(sp.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-af',af,'-ar','48000','-f','f32le','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def loud(x):
    e=sp.run(['ffmpeg','-hide_banner','-f','f32le','-ar','48000','-ac','2','-i','-','-af','ebur128=peak=true','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode();return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+)',e)[-1])
to=lambda x,l:x*10**((l-loud(x)[0])/20)
rng=np.random.default_rng(1);sx=np.zeros(N)
def A(t,s,g):i=max(0,int(t*SR));s=s[:N-i];sx[i:i+len(s)]+=s*g
def bell(f,d=1.,dec=.3):t=np.arange(int(d*SR))/SR;return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t/dec*m**.5) for m,a in((1,.6),(2.76,.3),(5.4,.15)))
def shut():
    a=np.zeros(int(.22*SR))
    for o,g in((0,1),(.075,.8)):n=int(.03*SR);i=int(o*SR);a[i:i+n]+=rng.standard_normal(n)*np.exp(-np.arange(n)/SR/.006)*g
    return a
sys.path.insert(0,'/tmp/vv')
import subprocess,json
CU=json.loads(subprocess.run(['python3','-c',"import sys;sys.argv=['x'];sys.path.insert(0,'/tmp/vv');import jf6,json;print(json.dumps([s[0] for s in jf6.EP['%s'][0]][1:]))"%EPK],capture_output=True,text=True,cwd='/tmp/vv').stdout)
for i,c in enumerate(CU):A(c-.22,whoosh(.45 if i%2 else .6),.28)
A(.02,shut(),.6);A(.08,thud(),.4);A(CU[-1]+.05,shut(),.45)
def run(t,d,n,g=.45):
    for i in range(n):A(t+d*i/n,tick(),g)
def wipe(t):A(t-.1,shimmer(),.16);A(t+.1,flick(),.5)
def ding(t,i=0):A(t,bell(900+i*200,.7,.18),.27)
def hit(t):A(t,thud(),.75)
def pops(t,L):[A(t+d,pop(),.4) for d in L]
if EPK=='e01':A(3.25,shut(),.8);ding(3.4,2);hit(6.5);hit(10.95);A(12.75,tick(),.5);ding(13.7,3);run(15.9,2.8,22,.4);A(15.8,whoosh(1.6),.35);ding(18.8,4);A(19.5,shut(),.8);run(22.8,1.6,12,.4);ding(24.5,4);A(26.6,whoosh(1.),.4);A(31.0,shut(),.5)
if EPK=='e02':A(4.3,shut(),.5);A(6.6,shimmer(),.2);A(8.7,pop(),.5);A(12.85,thud(),.6);ding(14.95,2);A(16.75,thud(),.8);[A(18.4+i*.16,pop(),.4) for i in range(12)];ding(20.4,4);run(21.6,4.4,40,.18);A(26.5,shimmer(),.2);A(29.2,thud(),.8);A(33.6,shut(),.45)
if EPK=='e06':A(.4,shut(),.6);hit(2.15);A(5.0,shimmer(),.25);ding(8.6,4);A(14.3,whoosh(.9),.4);A(15.1,thud(),.7);A(17.8,tick(),.6);hit(19.25);A(20.6,shut(),.5);A(25.05,flick(),.6);[A(27.3+i*.9,shut(),.5) for i in range(3)];A(31.25,pop(),.5);A(34.2,shut(),.5)
sx=np.stack([sx,sx],1)*.33
v=rd(f'v{EPK}.mp3');V=np.zeros((N,2),np.float32);V[:min(len(v),N)]=v[:N];V=to(flt(V,'highpass=f=75,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=120,equalizer=f=3200:t=q:w=1.2:g=1.5')[:N],-16)
w=int(.03*SR);en=np.sqrt(np.convolve(V[:,0]**2,np.ones(w)/w,'same'));on=(en>.012).astype(float);w=int(.22*SR);g=np.convolve(on,np.ones(w)/w,'same')
def music(f):
    m=rd(f);e=np.abs(m).mean(1);m=m[max(0,np.argmax(e>.02)-500):][:N];m=np.vstack([m,np.zeros((N-len(m),2))]) if len(m)<N else m
    r=[round(float(20*np.log10(np.sqrt((m[i*SR:(i+3)*SR]**2).mean())+1e-9)),1) for i in range(0,33,3)];print(f[-6:],'每3秒音量',r)
    m[-int(1.4*SR):]*=np.linspace(1,0,int(1.4*SR))[:,None]**1.3;return to(m,-22.5)*(1.55-.62*g)[:,None]
def out(x,n):
    y=flt(to(x,-13.8),'alimiter=limit=0.76:attack=3:release=60:level=disabled:latency=true')[:N];print(n,loud(y));sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-c:a','aac','-b:a','192k',n],input=y.astype(np.float32).tobytes())
a=music(BG);out(V+a+sx,f'm{EPK}.m4a');out(V+sx*1.15,f's{EPK}.m4a')
