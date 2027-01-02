import numpy as np
from scipy.signal import butter,sosfilt
sr=44100;R=np.random.default_rng(7)
def N(d): return R.normal(0,1,int(d*sr))
def bp(x,a,b): return sosfilt(butter(2,[a,b],'bandpass',fs=sr,output='sos'),x)
def lp(x,a): return sosfilt(butter(2,a,'low',fs=sr,output='sos'),x)
def T(d): return np.arange(int(d*sr))/sr
def nz(x): return x/(np.abs(x).max()+1e-9)
def slap(p=1.): t=T(.22);return nz(bp(N(.22),700*p,5200*p)*np.exp(-t*55)+.9*np.sin(2*np.pi*(150*p*t-120*t*t))*np.exp(-t*32))
def flick(p=1.): t=T(.07);return nz(bp(N(.07),1800*p,8500)*np.exp(-t*80)*(1-np.exp(-t*900)))
def whoosh(d=.5,a=300,b=2600):
    t=T(d);x=N(d);n=12;o=np.zeros(len(t))
    for i in range(n):
        f=a*(b/a)**(i/(n-1));o+=bp(x,f*.8,min(f*1.25,18000))*np.exp(-((t/d-(i+.5)/n)/.16)**2)
    return nz(o*np.sin(np.pi*t/d)**1.2)
def sword(p=1.):
    t=T(.9);m=sum(np.sin(2*np.pi*f*p*t)*np.exp(-t*q)*g for f,q,g in[(1870,7,.5),(2950,9,.4),(4310,11,.3),(5690,15,.2)])
    return nz(m*.45+np.sin(2*np.pi*(95*t-60*t*t))*np.exp(-t*22)*1.4+bp(N(.9),1500,9000)*np.exp(-t*60)*.35)
def thump(f=62,q=9): t=T(.7);return nz(np.sin(2*np.pi*(f*t+14*(1-np.exp(-t*18))/18*6))*np.exp(-t*q))
def pencil(d,rate=9): t=T(d);return nz(bp(N(d),2200,7500)*(.25+np.abs(np.sin(np.pi*rate*t))**1.5)*np.minimum(1,np.minimum(t,d-t)/.04))
def bell(f=880,d=1.8): t=T(d);return nz(sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(2.2+k))*g for k,g in[(1,1),(2.01,.5),(2.99,.3),(4.2,.15)])*(1-np.exp(-t*400)))
def shimmer(d=1.4):
    o=np.zeros(int((d+1.2)*sr))
    for i,f in enumerate([1175,1397,1760,2093,2349,2794]):
        b=bell(f,1.1);k=int(i*d/6*sr);o[k:k+len(b)]+=b[:len(o)-k]*.5
    return nz(o)
def snip(): a=flick(1.4);o=np.zeros(int(.16*sr));o[:len(a)]+=a*.6;k=int(.07*sr);t=T(.08);b=nz(bp(N(.08),3000,11000)*np.exp(-t*70)+.3*np.sin(2*np.pi*4200*t)*np.exp(-t*60));o[k:k+len(b)]+=b[:len(o)-k];return nz(o)
def thunder(): t=T(2.4);return nz(lp(N(2.4),240)*np.exp(-t*1.7)*(1+.6*np.sin(2*np.pi*5.3*t)*np.exp(-t))+.25*bp(N(2.4),900,5000)*np.exp(-t*16))
def wind(d): t=T(d);return nz(bp(N(d),250,900)*(.55+.45*np.sin(2*np.pi*.32*t+1))*np.minimum(1,np.minimum(t,d-t)/.4))
def tick(p=1.): t=T(.05);return nz(np.sin(2*np.pi*1900*p*t)*np.exp(-t*120)+bp(N(.05),2500,8000)*np.exp(-t*150)*.6)
def room(n): x=lp(R.normal(0,1,n),500);return nz(x)
