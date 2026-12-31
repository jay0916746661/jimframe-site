import numpy as np,subprocess as sp,re,sys,librosa,soundfile as sf
SR=48000;EPK=sys.argv[1];BG=sys.argv[2];import subprocess as _s;DU=float(_s.run(['python3','-c',"import sys;sys.path.insert(0,'/tmp/vv');import jf19;print(jf19.EP['%s'][2])"%EPK],capture_output=True,text=True,cwd='/tmp/vv').stdout.split()[-1]);N=int(DU*SR)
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
CU=json.loads(subprocess.run(['python3','-c',"import sys;sys.argv=['x'];sys.path.insert(0,'/tmp/vv');import jf19,json;print(json.dumps([s[0] for s in jf19.EP['%s'][0]][1:]))"%EPK],capture_output=True,text=True,cwd='/tmp/vv').stdout)
for i,c in enumerate(CU):A(c-.22,whoosh(.45 if i%2 else .6),.28)
A(.02,shut(),.6);A(.08,thud(),.4);A(CU[-1]+.05,shut(),.45)
def run(t,d,n,g=.45):
    for i in range(n):A(t+d*i/n,tick(),g)
def wipe(t):A(t-.1,shimmer(),.16);A(t+.1,flick(),.5)
def ding(t,i=0):A(t,bell(900+i*200,.7,.18),.27)
def hit(t):A(t,thud(),.75)
def pops(t,L):[A(t+d,pop(),.4) for d in L]
def drops(t,d,n,g=.3):
    for i in range(n):A(t+d*(i/n)+float(rng.uniform(0,.05)),pop() if i%3 else thud(),g*(.5+.5*float(rng.random())))
def fanb(t,d):
    n=int(d*SR);x=np.arange(n)/SR;s=np.convolve(rng.standard_normal(n),np.ones(24)/24,'same')*(.6+.4*np.sin(2*np.pi*16*x))+.25*np.sin(2*np.pi*112*x);e=np.minimum(1,np.minimum(x/.5,(d-x)/.5));A(t,s*e,.32)
def wind(t,d,g=.5):
    n=int(d*SR);x=np.arange(n)/SR;s=np.convolve(rng.standard_normal(n),np.ones(60)/60,'same')*(.55+.45*np.sin(2*np.pi*.7*x));e=np.minimum(1,np.minimum(x/.6,(d-x)/.6));A(t,s*e,g*1.6)
import jf19 as _j,os as _o;_o.chdir('/tmp/w')
_f=lambda t:t;_A=A
def A(t,x,g):_A(_f(t),x,g)
if EPK=='k01':[A(.3+i*.16,shut(),.5) for i in range(4)];A(3.7,flick(),.6);A(10.2,shimmer(),.35);ding(12.2,3);[A(14.6+i*.18,shut(),.6) for i in range(4)];ding(16.9,2);[A(19.4+i*.18,shut(),.6) for i in range(5)];hit(22.0);hit(24.5);A(25.0,shimmer(),.4);A(29.2,pop(),.5);[A(30.3+i*.15,shut(),.6) for i in range(6)];A(33.6,pop(),.5)
if EPK=='k02':A(1.7,shut(),.7);ding(5.6,2);hit(7.4);A(8.0,whoosh(1.1),.4);A(14.6,whoosh(.6),.6);hit(15.2);A(17.0,shimmer(),.35);A(21.8,shut(),.6);hit(22.8);A(27.4,shut(),.6);ding(29.2,4);[A(30.6+i*.7,pop(),.45) for i in range(4)];A(37.6,flick(),.5);A(40.2,shut(),.6)
if EPK=='k03':A(.3,shut(),.6);run(3.4,2.4,9,.5);A(6.2,scribble(1.0),.3);hit(10.9);ding(13.6,2);A(17.3,scribble(1.6),.35);ding(22.4,4);A(25.0,shut(),.6);[A(26.8+i*.4,shut(),.5) for i in range(4)];hit(30.2);A(32.3,shimmer(),.4);ding(36.4,5);A(37.9,flick(),.5);A(38.6,flick(),.5);A(41.6,pop(),.5)
sx=np.stack([sx,sx],1)*.33
v=rd(f'n{EPK}.mp3');V=np.zeros((N,2),np.float32);V[:min(len(v),N)]=v[:N];V=to(flt(V,'highpass=f=75,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=120,equalizer=f=3200:t=q:w=1.2:g=1.5')[:N],-16)
w=int(.03*SR);en=np.sqrt(np.convolve(V[:,0]**2,np.ones(w)/w,'same'));on=(en>.012).astype(float);w=int(.22*SR);g=np.convolve(on,np.ones(w)/w,'same')
def music(f):
    m=rd(f);e=np.abs(m).mean(1);m=m[max(0,np.argmax(e>.02)-500):][:N];m=np.vstack([m,np.zeros((N-len(m),2))]) if len(m)<N else m
    r=[round(float(20*np.log10(np.sqrt((m[i*SR:(i+3)*SR]**2).mean())+1e-9)),1) for i in range(0,33,3)];print(f[-6:],'每3秒音量',r)
    m[-int(1.4*SR):]*=np.linspace(1,0,int(1.4*SR))[:,None]**1.3;return to(m,-22.5)*(1.55-.62*g)[:,None]
def out(x,n):
    y=flt(to(x,-13.8),'alimiter=limit=0.76:attack=3:release=60:level=disabled:latency=true')[:N];print(n,loud(y));sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-c:a','aac','-b:a','192k',n],input=y.astype(np.float32).tobytes())
a=music(BG);out(V+a+sx,f'm{EPK}.m4a');out(V+sx*1.15,f's{EPK}.m4a')
