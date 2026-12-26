import numpy as np,subprocess as sp,sys,re,random,importlib
import tinysoundfont as tsf
SR=48000;K=sys.argv[1]
src=open('/home/claude/jimframe-site/tools/video-styles/sfx_synth.py').read().split('for t in [T[1]')[0]
ns={};exec(src,ns);whoosh,pop,thud,tick,flick,shimmer,scribble,rumble=[ns[k] for k in('whoosh','pop','thud','tick','flick','shimmer','scribble','rumble')]
DUR={'n20':37.9,'n12':39.0,'n10':29.3}[K];N=int(DUR*SR)
def rd(f,ch=2):return np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,ch)
# ── 音效
sx=np.zeros(N);t_=lambda d:np.arange(int(d*SR))/SR;rng=np.random.default_rng(1)
def bell(f,d=1.2,dec=.35):t=t_(d);return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t/dec*m**.5) for m,a in((1,.6),(2.76,.3),(5.4,.15)))
def shutter():
    a=np.zeros(int(.22*SR))
    for o,g in((0,1),(.075,.8)):n=int(.03*SR);i=int(o*SR);a[i:i+n]+=rng.standard_normal(n)*np.exp(-np.arange(n)/SR/.006)*g
    return a
def step():n=int(.12*SR);return ns['lp'](rng.standard_normal(n),.12)*np.exp(-np.arange(n)/SR/.03)*2
def buzz(f,d):t=t_(d);return np.sin(2*np.pi*f*t+1.5*np.sin(2*np.pi*f*1.01*t))*np.sin(np.pi*t/d)
def A(t,s,g):
    i=max(0,int(t*SR));s=s[:N-i];sx[i:i+len(s)]+=s*g
C={'n20':[4.6,10.35,14.5,18.9,22.15,24.75,28.8,31.9,33.93],'n12':[4.0,7.1,9.2,13.1,15.6,18.7,22.1,26.2,27.75,30.95,34.6],'n10':[3.35,5.6,8.15,10.65,13.75,15.0,16.6,22.6,25.15]}[K]
for i,c in enumerate(C):A(c-.22,whoosh(.45 if i%2 else .6),.3)
if K=='n20':
    A(.05,bell(2100),.22);A(.05,thud(),.4);A(1.5,shutter(),.35)
    A(6.8,pop(),.3);A(7.5,scribble(1.9),.12);A(9.3,pop(),.35);A(10.4,rumble(),.3)
    for i in range(6):A(14.65+i*.16,pop(),.25)
    for i in range(14):A(15.6+i*.24,step(),.3)
    for i,d in enumerate((.05,.4,.9,1.7,2.2)):A(18.9+d,pop(),.32)
    A(19,scribble(2.2),.1);A(22.2,bell(2600),.28);A(23.25,shimmer(),.12);A(23.25,flick(),.5)
    for i in range(24):A(24.95+2.6*(i/24),tick(),.3)
    A(27.6,thud(),.5);A(28.85,thud(),.35);A(30.8,bell(1300),.18);A(32,pop(),.2);A(34,shutter(),.4)
if K=='n12':
    A(.05,thud(),.4);A(.1,shimmer(),.2);A(4.05,thud(),.7);A(5.4,bell(1500),.15);A(7.2,pop(),.2)
    for i,d in enumerate((.1,.6,1.1)):A(9.2+d,bell([880,1108,1318][i],1.4,.5),.25)
    A(11.1,shimmer(),.2);A(13.15,thud(),.3)
    for i in range(3):A(15.8+i*.75,shutter(),.5)
    A(18.75,buzz(110,1.9),.06);A(20.75,shimmer(),.35);A(20.75,thud(),.3)
    for i in range(3):A(22.4+i*.45,pop(),.3)
    A(24.4,scribble(.35),.3);A(24.6,thud(),.4);A(26.25,thud(),.7)
    A(28,buzz(520,1.2),.05);[A(28.95+i*.12,bell(1760+i*200,.8,.2),.18) for i in range(3)]
    for i in range(10):A(31.3+i*.13,tick(),.35)
    A(34.7,shimmer(),.25);A(36.4,shutter(),.35)
if K=='n10':
    A(.02,shutter(),.6);A(.1,thud(),.4);A(3.4,thud(),.8);A(5.7,flick(),.6);A(5.9,shutter(),.4)
    [A(8.3+i*.07,bell(1900+i*60,.4,.08),.16) for i in range(9)];A(8.9,thud(),.4);A(10.9,scribble(.5),.12)
    for i in range(15):A(13.77+i*.074,tick(),.55)
    A(15.05,flick(),.6);A(15.35,thud(),.35);A(17,pop(),.35);A(19.6,whoosh(.6),.25);A(20.2,thud(),.3)
    n=int(2.2*SR);A(22.9,rng.standard_normal(n)*np.linspace(0,1,n)**1.5*np.minimum(1,np.linspace(8,0,n)),.05);A(25.2,shutter(),.5)
sx=np.stack([sx,sx],1).astype(np.float32)
# ── 配樂：每集至少六層
S=tsf.Synth(samplerate=SR);sf=S.sfload('/usr/share/sounds/sf2/TimGM6mb.sf2');NM={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def p(s):
    if isinstance(s,int):return s
    a=0;i=1
    while s[i] in'#b':a+=1 if s[i]=='#' else -1;i+=1
    return 12*(int(s[i:])+1)+NM[s[0]]+a
R=random.Random(5);E=[];bpm={'n20':84,'n12':92,'n10':108}[K];B=60/bpm
def n(c,x,d,k,v):t=max(0,x*B+R.uniform(-.008,.008));k=p(k);v=max(1,min(127,v+R.randint(-6,6)));E.append((t,1,c,k,v));E.append((t+d*B*.96,0,c,k,0))
def prog(d):
    for c,(g,vol,pan) in d.items():
        S.program_select(c,sf,128 if c==9 else 0,g,c==9);S.control_change(c,7,vol);S.control_change(c,10,pan)
bars=int(DUR/B/4)+1
if K=='n20':
    prog({0:(24,95,50),1:(12,70,85),2:(32,105,64),3:(48,60,64),4:(77,85,72),5:(46,60,30),9:(0,70,64)})
    ch=[('A2','A3 C4 E4 A4'),('F2','A3 C4 F4 A4'),('C3','G3 C4 E4 G4'),('G2','G3 B3 D4 G4')]
    mel=[(0,'A4',2),(2,'C5',1),(3,'D5',1),(4,'E5',3),(8,'G5',1),(9,'E5',1),(10,'D5',2),(12,'D5',1),(13,'C5',1),(14,'A4',2)]
    for b in range(bars):
        r,ns_=ch[b%4];nn=ns_.split();x=b*4
        for i,j in enumerate((0,1,2,3,2,1,2,1)):n(0,x+i*.5,.6,nn[j],66 if i%4 else 80)
        n(2,x,1.8,r,88);n(2,x+2.5,1.3,r,74);[n(3,x,4,k,48) for k in nn[:3]]
        if b>=2:[n(1,x+q,.4,nn[j]if j<4 else nn[0],62) for q,j in((0,3),(.75,2),(1.5,3),(2.5,1),(3.25,2))]
        for i in range(8):n(9,x+i*.5,.1,70,42 if i%2 else 56)
        n(9,x,.2,41,78);n(9,x+2.5,.2,43,60)
        if b%4==0:n(5,x,3,p(r)+24,70);n(5,x+.25,3,p(r)+31,60);n(5,x+.5,3,p(r)+36,60)
        if b%4==0 and b>=0:[n(4,x+q,d,k,82) for q,k,d in mel]
if K=='n12':
    prog({0:(0,92,56),1:(8,72,92),2:(43,100,64),3:(49,62,64),4:(45,80,40),5:(46,62,30),6:(71,72,74),9:(0,60,64)})
    a=[('D2','A3 D4 F#4 A4'),('B1','B3 D4 F#4 B4'),('G2','B3 D4 G4 B4'),('A2','A3 C#4 E4 A4')];m=[('B1','B3 D4 F#4 B4'),('G2','B3 D4 G4 B4'),('E2','B3 E4 G4 B4'),('F#2','A#3 C#4 F#4 A#4')]
    for b in range(bars):
        x=b*4;tt=x*B;r,ns_=(m if 22<=tt<31 else a)[b%4];nn=ns_.split()
        for i,j in enumerate((0,2,1,3,2,3,1,2)):n(0,x+i*.5,.7,nn[j],60 if i%4 else 78)
        n(2,x,2,r,86);n(2,x+2,1.8,p(r)+12,70);[n(3,x,4,k,50) for k in nn[:3]];[n(4,x+q,.3,nn[int(q)%3],64) for q in(0,1,2,3)]
        if b%2==0:[n(1,x+i*.5,.8,p(k)+12,62) for i,k in enumerate(nn)]
        if b%4==0:[n(5,x+i*.12,3,p(k)+12,58) for i,k in enumerate(nn)]
        if b%4 in(2,3):n(6,x,1.5,p(nn[2])+12,74);n(6,x+1.5,.5,p(nn[1])+12,66);n(6,x+2,2,p(nn[3]),74)
        n(9,x+1,.2,81,40);n(9,x+3,.2,81,46);[n(9,x+i*.5,.1,69,30+12*(i%2)) for i in range(8)]
if K=='n10':
    prog({0:(5,88,50),1:(38,100,64),2:(89,62,64),3:(81,58,80),4:(80,44,34),5:(98,60,96),9:(0,92,64)})
    ch=[('A1','A3 C4 E4 G4'),('F1','A3 C4 E4 F4'),('C2','G3 C4 E4 B4'),('G1','G3 B3 D4 A4')]
    for b in range(bars):
        x=b*4;r,ns_=ch[b%4];nn=ns_.split();[n(1,x+i*.5,.35,p(r)+(12 if i%2 else 0),88) for i in range(8)]
        for q in(0,1.5,2.5):[n(0,x+q,.8,k,64) for k in nn]
        [n(2,x,4,k,54) for k in nn[:3]];[n(4,x+i*.25,.2,p(nn[(i*3)%4])+12,56) for i in range(16)]
        if b%2==0:n(5,x,3,p(nn[3])+12,60)
        if b%4 in(1,3):[n(3,x+q,d,k,72) for q,k,d in((0,'E5',.5),(.5,'G5',1),(1.5,'E5',.5),(2,'D5',.5),(2.5,'C5',1.5))]
        for i in(0,1,2,3):n(9,x+i,.2,36,96)
        n(9,x+1,.2,39,80);n(9,x+3,.2,39,84);n(9,x+1,.2,38,70);n(9,x+3,.2,38,74);[n(9,x+i*.5+.0,.1,42 if i%2==0 else 46,50) for i in range(8)]
E.sort(key=lambda e:(e[0],e[1]));mu=[];cur=0
for t,o,c,k,v in E:
    i=min(int(t*SR),N)
    if i>cur:mu.append(np.array(np.frombuffer(S.generate(i-cur),np.float32)));cur=i
    if t<DUR:(S.noteon(c,k,v) if o else S.noteoff(c,k))
if cur<N:mu.append(np.array(np.frombuffer(S.generate(N-cur),np.float32)))
mu=np.concatenate(mu).reshape(-1,2)[:N].copy()
# 殘響
from numpy.fft import rfft,irfft
L=int(1.6*SR);ir=rng.standard_normal((L,2))*np.exp(-np.arange(L)/SR/.38)[:,None];ir/=np.sqrt((ir**2).sum(0));sz=N+L
wet=np.stack([irfft(rfft(mu[:,i],sz)*rfft(ir[:,i],sz),sz)[:N] for i in(0,1)],1);mu=mu+.22*wet
f=int(1.6*SR);mu[-f:]*=np.linspace(1,0,f)[:,None]**1.3
def loud(x):
    e=sp.run(['ffmpeg','-hide_banner','-f','f32le','-ar','48000','-ac','2','-i','-','-af','ebur128=peak=true','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode();return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+)',e)[-1])
def to(x,l):return x*10**((l-loud(x)[0])/20)
def flt(x,af):return np.frombuffer(sp.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-af',af,'-ar','48000','-f','f32le','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32).reshape(-1,2)
v=rd(f'/home/claude/ck/v_{K}/speech.mp3');V=np.zeros((N,2),np.float32);V[:min(len(v),N)]=v[:N];V=to(flt(V,'highpass=f=75,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=120,equalizer=f=3200:t=q:w=1.2:g=1.5')[:N],-16)
mu=to(mu,-22.5);w=int(.03*SR);en=np.sqrt(np.convolve(V[:,0]**2,np.ones(w)/w,'same'));on=(en>.012).astype(float);w=int(.22*SR);g=np.convolve(on,np.ones(w)/w,'same');mu*=(1.55-.62*g)[:,None]
sx*=.33
for nm,x in(('配音配樂版',V+mu+sx),('人聲音效版',V+sx*1.15)):
    x=to(x,-13.8);y=flt(x,'alimiter=limit=0.76:attack=3:release=60:level=disabled:latency=true')[:N]
    print(K,nm,loud(y));o=f'/tmp/vv/mix_{K}{"" if nm[0]=="配" else "_s"}.m4a'
    sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-c:a','aac','-b:a','192k',o],input=y.tobytes())
