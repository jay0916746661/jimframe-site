import numpy as np,subprocess as sp,re,sys,librosa,soundfile as sf
SR=48000;EPK=sys.argv[1];BG=sys.argv[2];import subprocess as _s;DU=float(_s.run(['python3','-c',"import sys;sys.path.insert(0,'/tmp/vv');import jf3;print(jf3.EP['%s'][2])"%EPK],capture_output=True,text=True,cwd='/tmp/vv').stdout.split()[-1]);N=int(DU*SR)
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
CU=json.loads(subprocess.run(['python3','-c',"import sys;sys.argv=['x'];sys.path.insert(0,'/tmp/vv');import jf3,json;print(json.dumps([s[0] for s in jf3.EP['%s'][0]][1:]))"%EPK],capture_output=True,text=True,cwd='/tmp/vv').stdout)
for i,c in enumerate(CU):A(c-.22,whoosh(.45 if i%2 else .6),.28)
A(.02,shut(),.6);A(.08,thud(),.4);A(CU[-1]+.05,shut(),.45)
def run(t,d,n,g=.45):
    for i in range(n):A(t+d*i/n,tick(),g)
def wipe(t):A(t-.1,shimmer(),.16);A(t+.1,flick(),.5)
def ding(t,i=0):A(t,bell(900+i*200,.7,.18),.27)
def hit(t):A(t,thud(),.75)
def pops(t,L):[A(t+d,pop(),.4) for d in L]
if EPK=='b01':hit(2.85);ding(3.1,3);run(7.5,1,12);ding(8.5);run(12.7,1,18);ding(13.7,4);hit(13.7);hit(15.4);[A(20.0+i*.13,pop(),.3) for i in range(9)];pops(24.22,(.1,1.6))
if EPK=='b02':hit(2.4);pops(5.32,(.9,4.1,5.2));A(5.6,shut(),.6);hit(12.6);A(17.8,thud(),.9);A(17.8,flick(),.6);pops(19.72,(.1,.9))
if EPK=='b03':pops(5.51,(.1,1.0));[A(11.83+i*.12,shut(),.3) for i in range(0,14,2)];hit(14.3);[ding(17.35+i*.7,i) for i in range(4)];A(20.8,shimmer(),.2)
if EPK=='b04':wipe(.8);wipe(5.25);wipe(6.15);A(7.45,shut(),.9);A(7.45,shimmer(),.25);pops(9.05,(.1,1.3));hit(12.45);A(16.8,shut(),.7);[A(20.0+i*.28,pop(),.32) for i in range(14)];A(21.5,shut(),.6)
if EPK=='b05':run(4.45,.9,14);hit(5.35);wipe(8.7);wipe(13.9);[ (hit(t),ding(t,i*2)) for i,t in enumerate((15.9,18.25,22.08))];A(16.6,flick(),.6);run(19,.9,10,.4);A(24.3,tick(),.8);ding(24.4,4)
if EPK=='b06':[(A(t,shut(),.5),A(t+.3,whoosh(.8),.3)) for t in(2.8,5.7,9.1)];hit(12.55);[A(18.3+i*.33,pop(),.22) for i in range(8)];pops(21.4,(.1,2.0));[A(25.1+d,shut(),.5) for d in(0,.7,1.55)]
if EPK=='b07':A(3.9,whoosh(.8),.35);A(4.7,thud(),.5);wipe(7.9);A(7.7,shimmer(),.28);wipe(9.9);pops(13.13,(1.3,2.1));wipe(16.9);wipe(21.4);hit(21.6)
if EPK=='b08':[(A(t,pop(),.5),ding(t+.05,i*2)) for i,t in enumerate((3.2,7.3,10.5))];A(8.0,shut(),.5);A(11.1,shut(),.5);hit(14.5);[ding(16.18+d,i) for i,d in enumerate((1.6,3.5,5.25))];A(23.5,shut(),.5)
if EPK=='b09':wipe(2.1);hit(3.3);[ding(5.82+d,i*2) for i,d in enumerate((.15,.85,1.6))];wipe(9.4);wipe(12.9);[A(16.05+i*.2,shut(),.5) for i in range(9)];pops(18.45,(.1,1.0))
if EPK=='b10':hit(3.45);ding(3.6);pops(7.57,(.1,.25,.4,1.35,2.1));run(10.9,2.6,16,.25);wipe(16.3);A(16.3,shimmer(),.2);wipe(19.2);hit(19.5);pops(21.74,(.1,2.6))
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
