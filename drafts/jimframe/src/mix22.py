import numpy as np,subprocess as sp,re,sys,librosa,soundfile as sf
SR=48000;EPK=sys.argv[1];BG=sys.argv[2];import subprocess as _s;DU=float(_s.run(['python3','-c',"import sys;sys.path.insert(0,'/tmp/vv');import jf22;print(jf22.EP['%s'][2])"%EPK],capture_output=True,text=True,cwd='/tmp/vv').stdout.split()[-1]);N=int(DU*SR)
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
CU=json.loads(subprocess.run(['python3','-c',"import sys;sys.argv=['x'];sys.path.insert(0,'/tmp/vv');import jf22,json;print(json.dumps([s[0] for s in jf22.EP['%s'][0]][1:]))"%EPK],capture_output=True,text=True,cwd='/tmp/vv').stdout)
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
import jf22 as _j,os as _o;_o.chdir('/tmp/w')
_f=lambda t:t;_A=A
def A(t,x,g):_A(_f(t),x,g)
c=[r[0] for r in _j.EP[EPK][1]]
if EPK=='n01':A(.5,whoosh(1.2),.45);A(c[1]+1.7,whoosh(1.2),.4);run(c[1]+3.2,1.2,16,.32);hit(c[1]+4.5);ding(c[2]+1.,3);hit(c[3]+.5);ding(c[4]+.5,1);hit(c[5]+.2);A(c[6]+.6,scribble(),.4);run(c[7]+1.9,1.4,18,.34);A(c[7]+3.3,shut(),.6);A(c[8]+.3,whoosh(.5),.35);A(c[8]+1.1,whoosh(.5),.35);drops(c[9]+.2,1.6,10,.18);A(c[10]+.5,shimmer(),.35);ding(c[11]+.2,4);A(c[12]+.5,shimmer(),.25);A(c[13]+.3,pop(),.45);A(c[13]+2.3,flick(),.5);A(c[14]+1.4,shut(),.6)
if EPK=='n02':A(.4,shimmer(),.3);ding(c[1]+1.9,2);A(c[2]+.5,whoosh(.9),.35);A(c[2]+2.2,shut(),.6);ding(c[3]+1.5,1);[A(c[4]+d,pop(),.45) for d in(.4,2.05,2.95)];wind(c[5],3.2,.35);hit(c[6]+.5);A(c[7]+2.,thud(),.8);A(c[7]+2.3,shimmer(),.35);hit(c[8]+1.5);ding(c[9]+.3,3);ding(c[9]+1.3,4);A(c[10]+.5,whoosh(.8),.35);run(c[11]+.6,1.8,14,.28);[A(c[12]+.5+i*.16,shut(),.3) for i in range(8)];A(c[13]+1.6,shut(),.55)
if EPK=='n03':drops(.3,1.8,8,.16);ding(c[1]+2.2,2);ding(c[1]+2.6,4);ding(c[2]+.4,2);ding(c[3]+.5,0);A(c[4]+.4,shimmer(),.35);run(c[5]+.6,1.8,13,.28);ding(c[6]+.1,1);ding(c[6]+.5,3);ding(c[6]+1.,0);A(c[6]+1.35,scribble(),.4);A(c[7]+.4,tick(),.5);run(c[8]+1.5,1.3,12,.28);A(c[8]+2.9,tick(),.6);A(c[9]+.3,shut(),.5);A(c[9]+1.7,shut(),.5);hit(c[10]+.5);drops(c[11],2.,26,.22);ding(c[12]+.4,3);ding(c[12]+.95,0);A(c[13]+.5,shut(),.55)
if EPK=='n04':A(.3,flick(),.6);A(.9,thud(),.5);A(c[1]+.4,flick(),.55);A(c[1]+1.,flick(),.4);hit(c[2]+3.3);A(c[3]+.4,tick(),.6);ding(c[4]+.1,1);A(c[4]+.8,whoosh(.9),.35);ding(c[5]+.1,2);A(c[5]+1.1,pop(),.5);A(c[5]+2.5,tick(),.6);A(c[6]+.3,whoosh(.5),.4);A(c[6]+2.,tick(),.6);A(c[6]+2.2,shut(),.5);ding(c[7]+.1,3);A(c[7]+1.1,shimmer(),.35);hit(c[8]+1.6);A(c[8]+2.2,shut(),.6);A(c[9]+.3,flick(),.6);A(c[9]+1.2,scribble(),.45);ding(c[10]+2.2,2);hit(c[11]+.6);A(c[12]+.7,shut(),.55)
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
