import numpy as np, wave
SR=48000; L=int(46.0*SR); out=np.zeros(L)
T=[0.0,6.55,9.75,15.25,22.3,27.95,32.7,36.5,40.6]
rng=np.random.default_rng(3)
def add(t,s,g):
    i=int(max(0,t)*SR); s=s[:max(0,L-i)]; out[i:i+len(s)]+=s*g
def lp(x,a):
    y=np.zeros_like(x); v=0
    for k in range(len(x)): v+=a*(x[k]-v); y[k]=v
    return y
def env(n,att,dec):
    t=np.arange(n)/SR; return np.minimum(1,t/att)*np.exp(-np.maximum(0,t-att)/dec)
def whoosh(d=.5):
    n=int(d*SR); x=rng.standard_normal(n)
    # 掃頻帶通：兩次一階低通差
    t=np.linspace(0,1,n); a=0.02+0.25*np.sin(np.pi*t)**2
    y=np.zeros(n); v1=v2=0
    for k in range(n):
        v1+=a[k]*(x[k]-v1); v2+=a[k]*.3*(x[k]-v2); y[k]=v1-v2
    return y*np.sin(np.pi*t)**1.5*3
def pop():
    n=int(.12*SR); t=np.arange(n)/SR; f=900*np.exp(-t*30)+300
    return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.002,.04)
def thud():
    n=int(.7*SR); t=np.arange(n)/SR
    s=np.sin(2*np.pi*(55+60*np.exp(-t*20))*t)*env(n,.003,.18)
    nz=lp(rng.standard_normal(n),.08)*env(n,.001,.03)*3
    return s+nz
def tick():
    n=int(.03*SR); return rng.standard_normal(n)*env(n,.0005,.004)*.8
def flick():
    n=int(.09*SR); return lp(rng.standard_normal(n),.35)*env(n,.003,.025)*1.4
def rumble():
    n=int(2.5*SR); return lp(lp(rng.standard_normal(n),.01),.02)*env(n,.05,.7)*30
def shimmer():
    n=int(1.8*SR); t=np.arange(n)/SR; y=np.zeros(n)
    for k,f in enumerate([1320,1760,2093,2640,3136]):
        st=int(k*.22*SR); tt=t[:n-st]; y[st:]+=np.sin(2*np.pi*f*tt)*np.exp(-tt*2.5)*.25
    return y
def scribble(d=.9):
    n=int(d*SR); x=lp(rng.standard_normal(n),.3)
    am=(0.5+0.5*np.sin(2*np.pi*np.cumsum(7+5*rng.random(n))/SR))
    return x*am*np.sin(np.pi*np.linspace(0,1,n))*.9

def snap():  # 紙片放上去：短促紙聲＋輕悶響
    n=int(.09*SR); x=lp(rng.standard_normal(n),.55)*env(n,.001,.018)*1.6
    m=int(.12*SR); t=np.arange(m)/SR; th=np.sin(2*np.pi*(90+50*np.exp(-t*40))*t)*env(m,.002,.04)*.6
    y=np.zeros(m); y[:n]+=x; return y+th
def key():  # 打字機
    n=int(.04*SR); return (lp(rng.standard_normal(n),.7)*env(n,.0005,.006)*1.2)
def rip(d=.35):  # 膠帶撕
    n=int(d*SR); x=rng.standard_normal(n); am=(rng.random(n)>.6)*1.0
    return lp(x*am,.5)*np.sin(np.pi*np.linspace(0,1,n))*.8
def hum(d=1.0):
    n=int(d*SR); t=np.arange(n)/SR; return (np.sin(2*np.pi*120*t)*.3+lp(rng.standard_normal(n),.05)*2)*np.sin(np.pi*np.linspace(0,1,n))*.5
P={0:[.15,1.0,1.9,3.3],1:[.15,.9,1.6,2.2],2:[.15,1.5,1.9,2.9,3.3,4.4],3:[.3,.65,1.6,1.95,2.9,3.25,4.1,4.45],4:[.15,.8,3.3,4.4],5:[.15,.5,2.2,2.8],6:[.15,2.4],7:[.15,1.0],8:[.15,.6,1.2,1.6,2.6]}
HL=[13,12,11,9,12,8,13,12,12]
for i,t0 in enumerate(T):
    add(t0-.02,whoosh(.25),.28)
    for k in range(HL[i]): add(t0+k/12,key(),.22)
    for dt in P[i]: add(t0+dt,snap(),.45)
for t in [T[1]+1.6,T[5]+2.2,T[6]+1.0,T[6]+1.3,T[6]+1.6]: add(t,rip(),.3)
for t,d in [(4.4,.6),(2.5,.6),(T[2]+4.0,.5),(T[4]+3.9,.6),(T[4]+1.4,.4),(T[4]+1.7,.4),(T[5]+1.1,.6),(T[6]+2.0,.5)]: add(t,scribble(d),.1)
for t in [T[3]+5.2,T[7]+1.6]: add(t,thud(),.6)
for t in [5.0,T[7]+.5]: add(t,hum(1.1),.25)
for k in range(4): add(T[4]+2.2+k*.25,snap(),.35)
out=np.tanh(out*1.2)*.9
st=np.stack([out,out],1)
w=wave.open('sfx_s2.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st*32767).astype(np.int16).tobytes()); w.close()
