import numpy as np,subprocess as sp,re,sys,librosa,soundfile as sf
SR=48000;EPK=sys.argv[1];BG=sys.argv[2];DU={'02':35.6,'03':35.3,'19':30.7,'20':30.2}[EPK];N=int(DU*SR)
ns={};exec(open('/home/claude/jimframe-site/tools/video-styles/sfx_synth.py').read().split('for t in [T[1]')[0],ns)
whoosh,pop,thud,tick,flick,shimmer=[ns[k] for k in('whoosh','pop','thud','tick','flick','shimmer')]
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
CU=json.loads(subprocess.run(['python3','-c',"import sys;sys.argv=['x'];sys.path.insert(0,'/tmp/vv');import jf2,json;print(json.dumps([s[0] for s in jf2.EP['%s'][0]][1:]))"%EPK],capture_output=True,text=True,cwd='/tmp/vv').stdout)
for i,c in enumerate(CU):A(c-.22,whoosh(.45 if i%2 else .6),.28)
A(.02,shut(),.6);A(.08,thud(),.4);A(CU[-1]+.05,shut(),.45)
def run(t,d,n,g=.45):
    for i in range(n):A(t+d*i/n,tick(),g)
def wipe(t):A(t-.1,shimmer(),.16);A(t+.1,flick(),.5)
if EPK=='02':
    A(3.8,thud(),.5);A(7.1,pop(),.35)
    for i in range(3):A(10.0+i*.7,pop(),.4)
    run(11.4,2,10,.25);run(15.0,1.3,18);A(16.3,bell(2100),.28);A(16.3,thud(),.5);A(20.8,thud(),.75)
    for d in(.1,.25,.8):A(23.63+d,pop(),.35)
    for i,d in enumerate((1.35,2.25,3.2)):A(26.89+d,bell(900+i*220,.6,.15),.28)
if EPK=='03':
    run(6.4,.7,10);A(7.1,thud(),.4);run(8.6,.7,16);A(9.35,thud(),.8);run(13.3,.9,16);A(14.2,bell(2100),.3);A(15.3,pop(),.35);A(22.62,shut(),.9);A(22.62,shimmer(),.25);A(24.5,thud(),.5)
    for i,d in enumerate((.5,.85,1.15,1.4,1.65)):A(26.44+d,bell(1500+(i%2)*380,.35,.09),.3)
    A(29.2,thud(),.5);A(30.1,shut(),.6)
if EPK=='19':
    A(3.05,thud(),.7)
    for i in range(5):A(6.2+i*.32,shut(),.55)
    A(8.6,shimmer(),.25);A(8.65,thud(),.4);wipe(10.1);wipe(11.55);wipe(13.1);A(15.2,flick(),.4);wipe(18.1);A(18.6,thud(),.5);run(22.4,1.1,14,.5);run(25.5,1.1,14,.5)
if EPK=='20':
    A(2.45,flick(),.5)
    for i,(c,w) in enumerate(((3.7,1),(6.85,1),(10.95,.9),(13.6,1.1))):A(c+.05,pop(),.45);A(c+.1,bell(800+i*160,.6,.15),.25);wipe(c+w)
    run(14.9,1.2,24,.14);A(18.75,thud(),.9);A(21.05,thud(),.5);wipe(25.3)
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
