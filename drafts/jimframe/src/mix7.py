import numpy as np,subprocess as sp,re,sys,librosa,soundfile as sf
SR=48000;EPK=sys.argv[1];BG=sys.argv[2];import subprocess as _s;DU=float(_s.run(['python3','-c',"import sys;sys.path.insert(0,'/tmp/vv');import jf7;print(jf7.EP['%s'][2])"%EPK],capture_output=True,text=True,cwd='/tmp/vv').stdout.split()[-1]);N=int(DU*SR)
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
CU=json.loads(subprocess.run(['python3','-c',"import sys;sys.argv=['x'];sys.path.insert(0,'/tmp/vv');import jf7,json;print(json.dumps([s[0] for s in jf7.EP['%s'][0]][1:]))"%EPK],capture_output=True,text=True,cwd='/tmp/vv').stdout)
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
if EPK=='e01':A(3.25,shut(),.8);ding(3.4,2);hit(6.5);hit(10.95);A(12.75,tick(),.5);ding(13.7,3);run(15.9,2.6,22,.4);A(15.8,whoosh(1.6),.35);ding(18.6,4);A(19.5,shut(),.8);run(23.2,1.6,12,.4);ding(24.8,4);A(26.6,whoosh(1.),.4);A(31.0,shut(),.5)
if EPK=='e02':A(4.3,shut(),.5);A(6.6,shimmer(),.2);A(9.0,thud(),.7);A(12.6,whoosh(.6),.4);A(13.2,thud(),.8);ding(15.0,2);A(16.6,whoosh(.7),.4);A(17.1,thud(),.95);[A(18.75+i*.15,pop(),.45) for i in range(12)];ding(20.6,4);run(21.6,4.4,40,.18);A(26.5,shimmer(),.2);A(29.2,thud(),.8);A(33.6,shut(),.45)
if EPK=='e06':A(.4,shut(),.6);hit(2.15);A(5.0,shimmer(),.25);ding(8.6,4);drops(13.2,1.6,46,.42);A(15.8,whoosh(1.4),.6);A(16.2,shimmer(),.3);ding(17.4,3);hit(19.25);A(20.6,shut(),.5);A(25.05,flick(),.6);[A(27.3+i*.9,shut(),.5) for i in range(3)];A(31.25,pop(),.5);A(34.2,shut(),.5)
if EPK=='e03':A(1.8,thud(),.7);A(4.05,shut(),.5);hit(8.8);A(11.1,shimmer(),.25);A(14.8,thud(),.6);run(16.2,6.5,60,.16);ding(17.0,2);ding(20.9,4);hit(23.3);A(27.9,whoosh(.7),.35);A(30.95,scribble(.5),.3);A(32.85,pop(),.5);ding(33.9,4);A(36.4,shut(),.5)
if EPK=='e04':A(.1,shut(),.4);fanb(2.4,6.1);A(3.0,whoosh(.8),.4);A(8.9,thud(),.6);A(9.1,shut(),.7);A(10.3,whoosh(.6),.4);[A(10.8+i*.034,flick(),.22) for i in range(60)];hit(14.55);A(16.0,thud(),.6);fanb(17.1,3.6);A(21.3,shut(),.5);[A(24.5+i*.06,tick(),.35) for i in range(12)];[A(27.45+i*.035,tick(),.3) for i in range(61)];ding(30.5,4);A(31.6,whoosh(.7),.35);A(35.2,shut(),.5)
if EPK=='e09':A(1.7,tick(),.5);A(2.5,tick(),.5);ding(3.6,5);hit(5.2);A(10.0,whoosh(.7),.4);A(10.7,thud(),.9);ding(11.4,5);A(12.8,whoosh(.6),.35);A(13.4,thud(),.7);A(13.8,whoosh(.6),.35);A(14.4,thud(),.7);ding(16.2,2);hit(19.0);A(21.6,shimmer(),.2);A(25.2,shut(),.5);[A(27.6+i*.15,pop(),.45) for i in range(8)];A(29.6,shut(),.5);hit(33.3);A(36.6,pop(),.5)
if EPK=='f01':A(.05,shut(),.4);A(2.95,whoosh(.6),.35);ding(3.8,1);ding(5.6,5);A(5.6,thud(),.6);hit(7.3);A(10.8,whoosh(1.1),.6);A(11.6,shimmer(),.3);ding(12.4,4);ding(13.3,1);A(14.5,shut(),.5);hit(19.5);A(20.8,flick(),.8);ding(20.85,5);hit(22.7);A(26.4,whoosh(.7),.35);A(30.1,pop(),.5);A(32.1,shut(),.5)
if EPK=='f02':wind(0,3.4,.25);A(.4,shimmer(),.2);hit(4.85);hit(8.3);A(12.5,thud(),.7);A(15.2,whoosh(1.2),.5);fanb(15.1,8.8);wind(17.9,3.9,.7);A(21.6,shimmer(),.35);ding(21.7,4);A(24.5,whoosh(1.),.45);A(27.4,pop(),.5);[A(30.7+i*.12,pop(),.42) for i in range(10)];[A(34.15+i*.09,bell(700+i*110,.5,.14),.26) for i in range(7)];A(36.7,shimmer(),.2);A(40.05,thud(),.7);hit(41.4)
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
