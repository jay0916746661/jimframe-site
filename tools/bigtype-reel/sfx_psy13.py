"""佛洛伊德集的動作音效（全部程式合成，無外部素材），壓在原音軌底下。python3 sfx_psy13.py in.mp4 out.mp4"""
import numpy as np,sys,subprocess
from scipy.signal import butter,sosfilt
SR=48000;N=int(61.3*SR);O=np.zeros((N,2));R=np.random.RandomState(3)
def bp(x,a,b):return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def put(x,t,g,p=0):i=int(t*SR);n=min(len(x),N-i);O[i:i+n]+=np.c_[x[:n]*(1-max(0,p)),x[:n]*(1+min(0,p))]*g
def env(n,a,d):t=np.arange(n)/SR;return np.minimum(1,t/a)*np.exp(-t/d)
def nz(d):return R.normal(0,1,int(d*SR))
def fade(x,a=.3,b=.4):n=len(x);t=np.arange(n)/SR;return x*np.minimum(1,t/a)*np.minimum(1,(n/SR-t)/b)
def whoosh(t,g=.05):
    x=nz(.5);T_=np.linspace(0,1,len(x));y=bp(x,250,900)*(1-T_)+bp(x,900,3500)*T_;put(y*np.sin(np.pi*T_**.6)**2,t-.25,g)
def ring(f,d,h=(1,2.76,5.4),a=(1,.45,.2)):n=int(d*3*SR);t=np.arange(n)/SR;return sum(k*np.sin(2*np.pi*f*q*t)*np.exp(-t/d*(1+i)) for i,(q,k) in enumerate(zip(h,a)))
def thud(t,g=.2,f=70):n=int(.4*SR);q=np.arange(n)/SR;put(np.sin(2*np.pi*(f*q+18*np.exp(-q*30)/30))*np.exp(-q/.09)+.25*bp(nz(.4),120,600)*np.exp(-q/.03),t,g)
for t in(4.2,7.23,13.83,17.83,22.17,26.5,30.4,34.57,40.17,42.63,48.2,54.33):whoosh(t)
for i in range(16):n=int(.12*SR);put(bp(nz(.12),1500,6000)*env(n,.01,.03),R.uniform(.1,7.0),.035,R.uniform(-.7,.7))     # 書頁
put(fade(bp(nz(2.6),700,3000),.8,.8)*(.6+.4*np.sin(np.arange(int(2.6*SR))/SR*7)),9.3,.022);thud(12.0,.16)                    # 翻開封面
t=14.0
while t<17.6:n=int(R.uniform(.05,.12)*SR);put(bp(nz(n/SR+.001)[:n],2500,7500)*np.hanning(n),t,.035,.3);t+=R.uniform(.08,.15)  # 鋼筆
put(sum(fade(ring(f,1.4,(1,2.0,3.0),(1,.25,.08)),.02,.5)*1 for f in(523,659,784)),18.0,.018)                               # 月亮
thud(23.65,.12,110);x=fade(bp(nz(.9),300,1100),.1,.3);put(x*(1+np.sin(np.arange(len(x))/SR*2*np.pi*31)),24.3,.03)            # 面具、門
for i in range(4):thud(25.0+i*.33,.09-.012*i,120)
put(fade(bp(nz(4.0),60,320),1.2,.8),30.6,.055)                                                                               # 水下
for i in range(12):q=np.arange(int(.08*SR))/SR;put(np.sin(2*np.pi*(500*q+2600*q*q*(1+R.rand())))*np.exp(-q/.03),R.uniform(31.3,34.3),.02,R.uniform(-.6,.6))
for i in range(9):                                                                                                             # 滾輪
    p=(i+.65)/9;l,h=0,1
    for _ in range(30):
        m=(l+h)/2;l,h=(m,h) if m*m*(3-2*m)<p else (l,m)
    n=int(.06*SR);put(bp(nz(.06),1200,5000)*env(n,.001,.01)+ring(1900,.02)[:n]*.4,40.29+l*1.35,.10)
put(ring(1050,.5),41.72,.03)
for i in range(6):thud(43.0+i*.86,.09,60)
for i in range(3):put(ring((820,980,1230)[i],.35),48.72+i*.32,.045,-.5);thud(48.72+i*.32,.12,90)                             # 砝碼
x=nz(6.8);w=np.arange(len(x))/SR;put(fade(bp(x,150,1400)*(.5+.5*np.sin(w*1.5)**2),.6,.8),54.4,.030)                           # 海浪
n=int(1.9*SR);q=np.arange(n)/SR;put(fade(sum(np.sign(np.sin(2*np.pi*f*q))*.3+np.sin(2*np.pi*f*q) for f in(98,123)),.18,.5),56.0,.022) # 汽笛
pk=np.abs(O).max();print('峰值',pk);O=np.tanh(O*4.5)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-i',sys.argv[1],'-f','f32le','-ar','48000','-ac','2','-i','-','-filter_complex','[0:a]aresample=48000[a];[a][1:a]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95:level=0[m]','-map','0:v','-map','[m]','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',sys.argv[2]],stdin=subprocess.PIPE);p.communicate(O.astype(np.float32).tobytes());print(p.returncode)
