"""爵士101 EP60 S2 版合成音效（函式沿用 ../s2-art101/sfx_mh32_s2.py）：python3 sfx_ep60_s2.py → sfx_ep60_s2.wav"""
import numpy as np, wave
SR=48000; L=int(44.27*SR); out=np.zeros(L)
T=[0.0,4.46,6.68,11.36,17.3,20.6,25.16,28.76,33.56,37.16]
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

P={0:[.15,.8,1.6,3.3],1:[.15,1.0],2:[.15,.6,1.2,2.4],3:[.15,2.8,3.6,4.2],4:[.15,.3,1.2,1.4],5:[.15,3.0,3.6],6:[.2,1.0,1.8,2.0,2.2],7:[.15,1.0,1.8],8:[.15,.7,1.3,2.2,2.6],9:[.15,.8,1.6,2.4,3.6,4.4]}
HL=[13,12,9,9,7,8,10,8,11,6]
for i,t0 in enumerate(T):
    add(t0-.02,whoosh(.25),.28)
    for k in range(HL[i]): add(t0+k/12,key(),.22)
    for dt in P[i]: add(t0+dt,snap(),.45)
for t in [.15+T[1]]: add(t,rip(),.3)
for t,d in [(2.6,.6),(T[3]+2.4,.5),(T[5]+2.4,.5),(T[7]+1.3,.4),(T[7]+2.1,.4)]: add(t,scribble(d),.1)
for t in [T[3]+1.2,T[6]+3.0,T[7]+3.2]: add(t,thud(),.6)
for k in range(8): add(T[2]+1.6+k*.5 if k%2==0 else T[2]+1.6+k*.5,thud(),.25 if k%2==0 else 0)
for k in range(12): add(T[3]+4.2+k*.25,tick(),.35)
for k in range(3): add(T[6]+1.8+k*.2,thud(),.5)
for k in range(10): add(T[9]+.8+k*.25,tick(),.3)
add(T[9]+2.4,thud(),.5); add(T[8]+.6,hum(1.0),.2)
out=np.tanh(out*1.2)*.9
st=np.stack([out,out],1)
w=wave.open('sfx_ep60_s2.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st*32767).astype(np.int16).tobytes()); w.close(); print('ok')
