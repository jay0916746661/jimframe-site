import numpy as np, wave, subprocess
SR=48000; L=int(25.5*SR); out=np.zeros(L); rng=np.random.default_rng(3)
T=[0.0,2.8,6.3,8.3,10.7,12.7,14.9,17.3,19.9,21.9]
def add(t,s,g):
    i=int(t*SR)
    if i>=L: return
    s=s[:L-i]; out[i:i+len(s)]+=s*g
def lp(x,a):
    y=np.zeros_like(x); v=0.
    for k in range(len(x)): v+=a*(x[k]-v); y[k]=v
    return y
def env(n,att,dec):
    t=np.arange(n)/SR; return np.minimum(1,t/att)*np.exp(-np.maximum(0,t-att)/dec)
def whoosh(d=.45):
    n=int(d*SR); x=rng.standard_normal(n); t=np.linspace(0,1,n); a=0.02+0.25*np.sin(np.pi*t)**2
    y=np.zeros(n); v1=v2=0.
    for k in range(n):
        v1+=a[k]*(x[k]-v1); v2+=a[k]*.3*(x[k]-v2); y[k]=v1-v2
    return y*np.sin(np.pi*t)**1.5*3
def thud():
    n=int(.6*SR); t=np.arange(n)/SR
    return np.sin(2*np.pi*(55+60*np.exp(-t*20))*t)*env(n,.003,.18)+lp(rng.standard_normal(n),.08)*env(n,.001,.03)*3
def pop():
    n=int(.12*SR); t=np.arange(n)/SR; f=900*np.exp(-t*30)+300
    return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.002,.04)
def tick(): n=int(.03*SR); return rng.standard_normal(n)*env(n,.0005,.004)*.8
def snare():
    n=int(.22*SR); return rng.standard_normal(n)*env(n,.001,.05)*.9+np.sin(2*np.pi*190*np.arange(n)/SR)*env(n,.001,.05)*.5
def clap(): n=int(.25*SR); return lp(rng.standard_normal(n),.5)*env(n,.001,.06)*2
for i in range(1,10): add(T[i]-.05,whoosh(),.5)
add(.55,thud(),1.2)
for i in (1,2,3): add(T[i]+.12,pop(),.6)
for k in range(12): add(T[1]+.6+k*.08,tick(),.5)
add(T[3]+.3,pop(),.6)
for k in range(12): add(T[4]+.5+k*.5,thud() if k%2==0 else snare(),.6)
for k in range(14): add(T[5]+.2+k*.1,tick(),.4)
for k in range(10): add(T[7]+1.0+k*.15+rng.random()*.05,clap(),.35)
add(T[7]+.5,thud(),.6)
add(T[8]+.35,thud(),1.2)
for k in range(8): add(T[8]+.7+k*.07,pop(),.3)
for k in (0,1): add(T[9]+.6+k*.3,pop(),.6)
out=out/np.max(np.abs(out))*.8
w=wave.open('sfx.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
