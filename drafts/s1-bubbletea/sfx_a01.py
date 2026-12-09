import numpy as np, wave
SR=48000; L=int(34.8*SR); out=np.zeros(L)
T=[0.0,3.1,10.1,17.0,19.9,22.8,27.4,30.9]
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
for t in T[1:]: add(t-.05,whoosh(.5),.35)           # 每場轉場
add(.25,thud(),.5); add(.9,whoosh(.4),.2); add(1.2,whoosh(.4),.2); add(1.75,pop(),.3)   # ？落下、兩張卡、VS
for k in range(14): add(T[1]+.2+1.2*(k/14)**.6,tick(),.22)   # 年份滾動
add(T[1]+.05,thud(),.35); add(T[1]+2.0,whoosh(.45),.25); add(T[1]+3.4,pop(),.3); add(T[1]+3.9,scribble(.7),.08)
add(T[1]+4.6,thud(),.4); add(T[1]+5.4,pop(),.3)
for k in range(14): add(T[2]+.2+1.2*(k/14)**.6,tick(),.22)
add(T[2]+1.6,flick(),.4); add(T[2]+3.2,thud(),.4); add(T[2]+4.2,scribble(.7),.08); add(T[2]+5.5,pop(),.3)
add(T[3]+.05,whoosh(.4),.25); add(T[3]+.35,whoosh(.4),.25); add(T[3]+.95,thud(),.6)
add(T[4]+.1,thud(),.35); add(T[4]+.4,thud(),.35)
for k in range(4): add(T[4]+.9+k*.17,scribble(.3),.12)
for k in range(40): add(T[5]+.6+k*.075,pop(),.08)
add(T[5]+3.4,pop(),.3); add(T[6]+.3,thud(),.4); add(T[6]+1.5,shimmer(),.18)
for k in range(8): add(T[6]+.8+k*.12,whoosh(.25),.12)
add(T[7]+.1,whoosh(.4),.25); add(T[7]+.6,pop(),.3); add(T[7]+1.0,pop(),.3); add(T[7]+1.3,pop(),.3)
out=np.tanh(out*1.2)*.9
st=np.stack([out,out],1)
w=wave.open('sfx.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st*32767).astype(np.int16).tobytes()); w.close()
