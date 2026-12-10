"""手搖飲的身世 a02／b01 合成音效。用法：python3 sfx_bt.py a02|b01（輸出 sfx_<ep>.wav 在目前資料夾）"""
import numpy as np, wave
import sys
EP=sys.argv[1]
SR=48000
T,DUR={'a02':([0.0,2.5,8.05,10.75,13.9,19.15,25.5,28.15],31.766),'b01':([0.0,3.7,8.45,13.0,17.25,22.2,26.6,29.6],32.566)}[EP]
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

for t in T[1:]: add(t-.05,whoosh(.5),.35)   # 每場轉場
if EP=='a02':
    add(.15,whoosh(.4),.25); add(.3,thud(),.45); add(.7,pop(),.3)
    for k in range(10): add(.85+k*.09,flick(),.18)                      # 「搖」晃動
    for k in range(12): add(T[1]+.1+1.0*(k/12)**.6,tick(),.22)         # 年份滾動
    add(T[1]+.9,whoosh(.4),.25); add(T[1]+1.3,pop(),.3); add(T[1]+1.9,pop(),.3); add(T[1]+2.5,whoosh(.4),.25); add(T[1]+2.9,pop(),.3)
    add(T[1]+3.6,thud(),.45)
    for k in range(14): add(T[1]+4.1+k*.08,flick(),.2)                  # 雪克杯搖
    add(T[1]+4.2,scribble(.9),.07)
    add(T[2]+.1,thud(),.35)
    for k in range(18): add(T[2]+.3+k*.07,pop(),.07)                     # 泡沫冒出
    add(T[2]+1.5,scribble(.6),.08); add(T[2]+1.7,pop(),.3)
    add(T[3]+.05,whoosh(.4),.25)
    for k in range(8): add(T[3]+.2+k*.1,flick(),.15)
    add(T[3]+.9,whoosh(.3),.2); add(T[3]+1.2,whoosh(.4),.25); add(T[3]+1.6,rumble(),.15)
    add(T[4]+.05,pop(),.3)
    for k in range(14): add(T[4]+1.1+1.3*(k/14)**.6,tick(),.22)
    add(T[4]+2.3,whoosh(.4),.25); add(T[4]+2.9,whoosh(.4),.25); add(T[4]+3.8,scribble(.9),.07)
    add(T[5]+.05,thud(),.35); add(T[5]+.2,whoosh(.4),.25); add(T[5]+.8,pop(),.3); add(T[5]+2.0,whoosh(.4),.25); add(T[5]+2.5,pop(),.3)
    add(T[5]+3.6,whoosh(.4),.25); add(T[5]+3.9,whoosh(.4),.25); add(T[5]+4.4,pop(),.35); add(T[5]+4.8,scribble(.9),.07)
    add(T[6]+.05,thud(),.35); add(T[6]+.25,thud(),.35); add(T[6]+.95,thud(),.6); add(T[6]+1.4,scribble(.8),.07)
    add(T[7]+.1,whoosh(.4),.25); add(T[7]+.3,whoosh(.4),.25); add(T[7]+.6,pop(),.3); add(T[7]+1.0,pop(),.3); add(T[7]+1.8,shimmer(),.15)
else:
    add(.1,whoosh(.4),.25); add(.35,thud(),.4); add(1.0,whoosh(.4),.25); add(1.4,pop(),.3)
    for k in range(7): add(1.6+k*.14,tick(),.3)                         # 攤子組起來
    add(2.3,scribble(.9),.07)
    for k in range(12): add(T[1]+.1+1.1*(k/12)**.6,tick(),.22)
    add(T[1]+1.0,whoosh(.4),.25); add(T[1]+1.35,whoosh(.4),.25); add(T[1]+2.0,pop(),.3)
    for k in range(16): add(T[1]+2.4+1.2*(k/16)**.6,tick(),.22)          # 數字滾動
    add(T[1]+3.5,pop(),.3)
    add(T[2]+.1,whoosh(.4),.25); add(T[2]+.7,pop(),.3); add(T[2]+2.0,whoosh(.4),.2); add(T[2]+2.3,pop(),.3)
    for k in range(9): add(T[2]+2.3+k*.17,tick(),.35)                    # 爸爸敲木頭
    add(T[2]+3.3,pop(),.3); add(T[2]+3.2,scribble(.9),.07)
    for k in range(5): add(T[3]+k*.1,flick(),.25)                        # 翻雜誌
    add(T[3]+.4,pop(),.3); add(T[3]+.8,thud(),.35)
    for k in range(3): add(T[3]+1.2+k*.3,pop(),.3)
    add(T[3]+2.3,scribble(.7),.09); add(T[3]+2.6,pop(),.3); add(T[3]+2.9,scribble(.9),.07)
    add(T[4]+.1,whoosh(.4),.25); add(T[4]+.5,pop(),.3); add(T[4]+.9,whoosh(.4),.25)
    add(T[4]+1.4,scribble(.3),.12); add(T[4]+1.6,scribble(.3),.12)
    add(T[4]+2.4,whoosh(.4),.25); add(T[4]+2.6,pop(),.3); add(T[4]+3.0,pop(),.3); add(T[4]+3.65,thud(),.6)
    for k in range(10): add(T[5]+.1+.9*(k/10)**.6,tick(),.22)
    add(T[5]+.4,whoosh(.4),.25); add(T[5]+1.2,whoosh(.4),.25); add(T[5]+2.6,thud(),.45); add(T[5]+2.9,pop(),.3)
    add(T[6]+.05,whoosh(.4),.25)
    for k in range(30): add(T[6]+.8+k*.055,pop(),.07)
    for k in range(14): add(T[6]+.9+1.3*(k/14)**.6,tick(),.2)
    add(T[6]+2.0,pop(),.3); add(T[6]+2.2,shimmer(),.15)
    add(T[7]+.1,thud(),.4); add(T[7]+.7,pop(),.3); add(T[7]+1.0,pop(),.3); add(T[7]+1.6,shimmer(),.12)
out=np.tanh(out*1.2)*.9
st=np.stack([out,out],1)
w=wave.open(f'sfx_{EP}.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st*32767).astype(np.int16).tobytes()); w.close()
