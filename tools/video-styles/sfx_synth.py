import numpy as np, wave
SR=48000; L=int(49.27*SR); out=np.zeros(L)
T=[0.0,4.8,11.0,15.9,20.0,23.7,29.7,35.1,38.7,43.8]
rng=np.random.default_rng(3)
def add(t,s,g):
    i=int(t*SR); s=s[:max(0,L-i)]; out[i:i+len(s)]+=s*g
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
for t in [T[1],T[2],T[4],T[5],T[6],T[7],T[9]]: add(t-.05,whoosh(.5),.35)
for t in [0.0,T[1]+1.9,T[6],T[6]+.15,T[9]+.2,T[9]+.4]: add(t,whoosh(.4),.22)
for t in [T[2]-.1]: add(t,whoosh(.7),.25)
for t in [2.55,T[4]+.45]: add(t,thud(),.55)
for t in [T[2]+.5,T[2]+.75,T[3]+2.0,T[6]+.9,T[9]+1.0,T[9]+1.6,T[9]+1.8,T[7]+2.4]+[T[8]+.7+k*.35 for k in range(4)]: add(t,pop(),.3)
for k in range(14): add(T[1]+1.3*(1-(1-k/14)**.5)*1.0,tick(),.25)
tt=[T[5]+.3+3.5*(1-(1-k/30)**0.4) for k in range(30)]
for t in tt: add(t,tick(),.18)
for k in range(38): add(T[5]+.35+k*.085+.3,flick(),.12)
add(T[2]+2.0,rumble(),.35)
add(T[6]+2.0,shimmer(),.18)
for t,d in [(.15,1.0),(T[1]+.9,1.1),(T[5]+.5,1.1),(T[9]+.1,.9)]: add(t,scribble(d),.08)
add(T[3]+1.1,scribble(.7),.06)  # 圈行人
add(T[7]+1.5,scribble(1.1),.06)  # 描邊框
out=np.tanh(out*1.2)*.9
st=np.stack([out,out],1)
w=wave.open('sfx.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st*32767).astype(np.int16).tobytes()); w.close()
