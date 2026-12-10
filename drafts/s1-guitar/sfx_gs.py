"""六弦101 S1 合成音效（沿用手搖飲 sfx_bt 的音色＋撥弦）。用法：python3 sfx_gs.py 46"""
import numpy as np, wave
import sys
EP=sys.argv[1]
import json
SR=48000
import os
_EV=f'/home/claude/s1g/out/ev_{EP}.json'
if EP not in ('46','47') and os.path.exists(_EV):
    _j=json.load(open(_EV)); T=_j['T']; DUR=_j['DUR']
else:
    _tm=json.load(open(f'/home/claude/g3/out/ep{EP}_s1timing.json')); T=[0.0]+[s-.15 for s in _tm['starts'][1:]]; DUR=_tm['dur']
L=int(DUR*SR); out=np.zeros(L)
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


def pluck(midi=52, d=1.2):
    f=440*2**((midi-69)/12); n=int(d*SR); p=int(SR/f); buf=rng.uniform(-1,1,p); y=np.zeros(n)
    for k in range(n): y[k]=buf[k%p]; buf[k%p]=.996*.5*(buf[k%p]+buf[(k+1)%p])
    return y*env(n,.002,.5)
def stampfx(t): add(t,thud(),.6); add(t+.02,tick(),.4)
def roll(t,d,n=14):
    for k in range(n): add(t+d*(k/n)**.6,tick(),.22)
for t in T[1:]: add(t-.05,whoosh(.5),.35)
E_={EP:_j['ev']} if EP not in ('46','47') and os.path.exists(_EV) else {}
E_.update({
'46':[('pluck',.2,52),('roll',.2,1.0),('whoosh',.9),('thud',1.3),('pop',1.7),('pop',2.5),('scribble',2.8),
 ('whoosh',T[1]+.1),('thud',T[1]+.55),('pop',T[1]+.7),('roll',T[1]+1.6,2.0),('scribble',T[1]+3.8),
 ('roll',T[2]+.1,1.0),('rumble',T[2]+1.2),('stamp',T[2]+2.75),('scribble',T[2]+3.6),
 ('pop',T[3]+.1),('pop',T[3]+.6),('ticks',T[3]+1.0,16,.1),('pop',T[3]+2.6),('whoosh',T[3]+3.0),('thud',T[3]+3.4),
 ('roll',T[4]+.1,1.3),('pop',T[4]+1.0),('whoosh',T[4]+1.8),('thud',T[4]+2.2),('scribble2',T[4]+3.0),('pop',T[4]+3.7),
 ('whoosh',T[5]+.1),('thud',T[5]+.5),('pop',T[5]+.8),('pop',T[5]+1.4),('whoosh',T[5]+2.6),('thud',T[5]+3.0),('shimmer',T[5]+3.4),
 ('pop',T[6]+.1),('ticks',T[6]+.4,12,.1),('pop',T[6]+1.7),('pop',T[6]+1.9),('whoosh',T[6]+2.3),('thud',T[6]+2.7),('pop',T[6]+3.1),
 ('pop',T[7]+.05),('roll',T[7]+.4,1.2),('whoosh',T[7]+2.0),('pop',T[7]+2.5),('pop',T[7]+2.8),('scribble',T[7]+3.4),
 ('whoosh',T[8]+.05),('whoosh',T[8]+.35),('pop',T[8]+1.0),('pop',T[8]+1.6),('pop',T[8]+1.9),('pop',T[8]+2.2),('pluck',T[8]+2.8,64),('shimmer',T[8]+2.9)],
'47':[('pluck',.2,52),('roll',.2,.9),('pop',1.2),('whoosh',1.4),('thud',1.8),('whoosh',2.4),('thud',2.8),('scribble',3.3),
 ('whoosh',T[1]+.1),('thud',T[1]+.55),('pop',T[1]+.8),('pop',T[1]+1.6),('whoosh',T[1]+3.2),('pluck',T[1]+3.6,57),('pluck',T[1]+4.0,64),
 ('pop',T[2]+.1),('whoosh',T[2]+.3),('thud',T[2]+.75),('pop',T[2]+1.5),('pop',T[2]+2.7),('scribble',T[2]+3.6),
 ('pop',T[3]+.1),('whoosh',T[3]+.4),('thud',T[3]+.85),('roll',T[3]+1.0,1.4),('stamp',T[3]+2.95),
 ('pop',T[4]+.1),('pop',T[4]+.5),('pop',T[4]+1.1),('shimmer',T[4]+1.4),('whoosh',T[4]+2.8),('scribble2',T[4]+3.2),('pop',T[4]+3.6),
 ('whoosh',T[5]+.05),('thud',T[5]+.45),('whoosh',T[5]+.65),('thud',T[5]+1.05),('ticks',T[5]+1.8,10,.1),('pop',T[5]+2.7),
 ('pop',T[6]+.1),('whoosh',T[6]+.3),('thud',T[6]+.75),('pop',T[6]+1.0),('scribble2',T[6]+1.6),('stamp',T[6]+2.55),('shimmer',T[6]+2.7),
 ('whoosh',T[7]+.2),('thud',T[7]+.65),('ticks',T[7]+1.0,3,.7),('scribble',T[7]+3.3),
 ('whoosh',T[8]+.05),('whoosh',T[8]+.35),('pop',T[8]+1.2),('pop',T[8]+1.7),('pop',T[8]+2.0),('pluck',T[8]+2.8,64),('shimmer',T[8]+2.9)]})
if EP in E_ and EP not in ('46','47') and os.path.exists(_EV): E_[EP]=_j['ev']
for ev in E_[EP]:
    k=ev[0]; t=ev[1]
    if k=='pluck': add(t,pluck(ev[2]),.35)
    elif k=='roll': roll(t,ev[2])
    elif k=='whoosh': add(t,whoosh(.4),.25)
    elif k=='thud': add(t,thud(),.4)
    elif k=='pop': add(t,pop(),.3)
    elif k=='scribble': add(t,scribble(.9),.07)
    elif k=='scribble2': add(t,scribble(.4),.12)
    elif k=='rumble': add(t,rumble(),.15)
    elif k=='shimmer': add(t,shimmer(),.13)
    elif k=='stamp': stampfx(t)
    elif k=='ticks':
        for j in range(ev[2]): add(t+j*ev[3],tick(),.25)
out=np.tanh(out*1.2)*.9
st=np.stack([out,out],1)
w=wave.open(f'out/sfx_{EP}.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st*32767).astype(np.int16).tobytes()); w.close(); print('sfx',EP,round(DUR,2))
