"""第 1、2、6、7、8 段音效與混音（橫式長片與短片共用）"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mix import *; import rest
A=os.environ.get('ENC','/home/claude/enc')
def drip(f,t,g=.12,p=900): q=f.t(.16); f.put(np.sin(2*np.pi*(p*q+p*2.2*q*q))*np.exp(-q/.035),t,g,rev=.7)
def water(f,t,d,g=.05): f.hiss(t,d,g,.3,.5,350,3800)
def crackle(f,t,d,n,g=.06):
    r=np.random.default_rng(int(t*10)+3)
    for x in r.uniform(t,t+d,n): q=f.t(.02); f.put(filt(r.normal(0,1,len(q)),1200,8000)*np.exp(-q/.003),x,g*r.uniform(.4,1.3),pan=r.uniform(-.6,.6))
def go(n):
    D=rest.DUR[n]; T=[x['t'] for x in rest.build(n,'L').shots]+[D]; f=Fx(D); f.boom(0,.36)
    for t in T[1:-1]: f.whoosh(t,.075)
    if n==1:
        water(f,0,T[2],.045); [drip(f,t,.11,p) for t,p in((T[1]+.5,850),(T[1]+1.3,1050),(T[1]+2.3,780))]; f.boom(T[2]+.1,.30); f.rumble(T[3],T[4]-T[3],.10); f.rumble(T[5],T[6]-T[5],.12); f.boom(T[6],.42,40,2.2); f.boom(T[7]+.05,.16,90,.3); water(f,T[8],T[9]-T[8],.09); f.hiss(T[9],T[10]-T[9],.02); f.heart(T[10]+.3,3,.28,1.0); f.riser(T[11],T[12]-T[11]-.1,.05); f.boom(T[12]+.1,.38)
    if n==2:
        for k in range(int((T[1])*9)): f.tick(k/9,.018,2600)
        f.boom(T[2]+.1,.3); f.rumble(T[4],T[5]-T[4],.07); t=T[5]; d=T[6]-T[5]
        k=t
        while k<t+d-.2: f.tick(k,.055,1500+900*(k-t)/d); k+=.16-.10*(k-t)/d
        f.riser(t+d*.35,d*.63,.09); f.boom(T[6]+.02,.50,38,2.6); f.boom(T[7]+.4,.25); f.rumble(T[8],D-T[8],.12); crackle(f,T[8],D-T[8],30)
    if n==6:
        f.rumble(0,T[2],.10); crackle(f,0,T[2],70); d=T[2]-T[1]; z=7.9/(d) ; f.boom(T[1]+.31*8/z*1.0*(7.9/8),.38,62); f.boom(T[1]+.695*8/z*(7.9/8),.5,46,2.0); f.hiss(T[2],T[3]-T[2],.03,.05,1.0,300,3000); f.boom(T[3]+.65,.28); f.boom(T[4]+.1,.24); f.boom(T[4]+.6,.24); f.boom(T[4]+1.1,.24); f.heart(T[5]+.4,3,.24,1.1)
        for t in np.arange(T[6]+.1,T[7]-.1,.23): f.whoosh(t+.1,.032,.30,6500)
        for k in range(28): f.tick(T[7]+.1+k*.06,.035,900+k*30)
        f.boom(T[7]+1.9,.34); f.boom(T[8]+.5,.30)
    if n==7:
        for t in np.arange(.4,T[1],.62): f.tick(t,.10,1800)
        d=T[2]-T[1]; k=0.; r=np.random.default_rng(2)
        while k<d: f.tick(T[1]+k,.075*(1-.55*k/d),r.uniform(1300,2600)); k+=max(.018,.55*np.exp(-3.6*k/d))
        f.boom(T[1]+d*.80,.36); f.rumble(T[2],T[3]-T[2],.09); f.whoosh(T[3]+1.5,.10,2.4); f.rumble(T[4],T[5]-T[4],.07); f.hiss(T[5],T[6]-T[5],.014,.6,.8,2500,9000); f.boom(T[5]+1.5,.32); f.hiss(T[6],T[7]-T[6],.016,.4,.4,200,1400); f.boom(T[7]+.9,.40); 
    if n==8:
        f.boom(.8,.28,60); f.rumble(T[1],T[2]-T[1],.13); f.hiss(T[1],T[2]-T[1],.03,.3,.8,150,1200); f.riser(T[2]-.9,.9,.05); f.boom(T[2]+.05,.44,40,2.6); f.hiss(T[4],T[5]-T[4],.05,.1,.3); f.boom(T[4],.3); q=f.t(T[6]-T[5]); u=q/q[-1]; f.put(np.sin(2*np.pi*np.cumsum(330*(1/9.)**u)/SR)*np.minimum(1,q/.2)*(1-u)**.6,T[5],.10,rev=.5); f.rumble(T[6],D-T[6],.05); f.riser(T[8],D-T[8]-.9,.06); f.heart(T[7]+.6,3,.20,1.4); f.boom(D-1.0,.45,42,1.2)
    b,s=dict([(1,('doc',11)),(2,('doc',22)),(6,('tense',22)),(7,('tense',11)),(8,('doc',11))])[n]
    build(A+f'/tts/{n}/elevenlabs-tts-mp3/speech.mp3',D,f,A+f'/dl/bgm/bgm-cosmos_{b}/cosmos_{b}_{s}.wav',(A+f'/mix{n}_a.wav',A+f'/mix{n}_b.wav'))
if __name__=='__main__':
    for n in map(int,sys.argv[1:] or '12678'): go(n)
