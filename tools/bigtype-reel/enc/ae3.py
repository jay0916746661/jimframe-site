"""第 3 集音效與混音"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mix import *; from arest import drip,water,crackle; import e3
A=e3.A
BG={1:('doc',11),2:('fire',22),3:('life',11),4:('life',22),5:('life',11),6:('drift',22),7:('tense',22),8:('drift',11)}
def go(n):
    s,D=e3.build(n,'L'); L=e3.SHOTS[n]; T=[x['t'] for x in s.shots]+[D]; f=Fx(D); f.boom(0,.36)
    for i,(a,(k,nm,o)) in enumerate(L):
        t,d=T[i],T[i+1]-T[i]; q=nm.split('|')[0]
        if i: f.whoosh(t,.062)
        if o.get('ti') and i: f.boom(t+o.get('d',.3),.26,60)
        if k=='c': f.tick(t+.05,.05,600)
        if k=='n': f.boom(t+.12,.42,48,1.8)
        if k=='h': f.heart(t+.35,max(1,int(d/1.1)),.24,1.1)
        if q=='39822': [f.tick(x,.07,1700) for x in np.arange(t+.1,t+d-.05,.5)]
        if q in('52304','lava2','lavasea','sunfl2','4428'): f.rumble(t,d,.10); crackle(f,t,d,int(d*14))
        if q in('accrete','bennu','moonsim','iss','cosmos','4433','moonfull'): f.rumble(t,d,.07)
        if q in('4251','4401','4380','4362'): f.hiss(t,d,.022,.2,.3,250,2200)
        if q in('22729','2846','4075','1611','4396','2385','52009','4124','2717'): f.hiss(t,d,.018,.3,.4,300,5200)
        if q in('1273','4291','4465','jelly','vent','smoker','champ','wave','106','icegold','rust','51945'): water(f,t,d,.035)
        if q in('4616','4767'): [f.tick(x,.030,900) for x in np.arange(t+.15,t+d,.23)]
        if q=='walk11': [f.tick(x,.020,2600) for x in np.arange(t,t+d,1/12)]
        if q in('4422',): f.rumble(t,d,.26,.05,.5); f.boom(t+.1,.4,42,1.6)
        if q in('4369','neuron','net'): crackle(f,t,d,int(d*22),.05); f.hiss(t,d,.012,.2,.3,2500,7000)
        if q=='flask': crackle(f,t,d,int(d*26),.06); f.rumble(t,d,.05)
        if q=='impact': x=t+d*o['at']; f.riser(max(t,x-2.2),min(2.2,x-t),.09); f.boom(x,.75,34,3.0); f.rumble(x,T[i+1]-x+1.5,.30,.02,1.0)
        if q=='engulf': x=t+d*o['at']; f.riser(t,x-t,.03); f.boom(x,.34,64)
        if q=='typo': [f.tick(x,.045,1900) for x in np.arange(t+.05,t+d*.95,.085)]; f.boom(t+d*.38,.30,70)
        if q in('dna','dna2'): [f.tick(x,.030,1300+300*(j%4)) for j,x in enumerate(np.arange(t+.2,t+d,.16))]
        if q=='entropy': [f.tick(x,.035,700+90*(j%7)) for j,x in enumerate(np.arange(t+d*.22,t+d,.13))]
        if q=='guess' or q=='guess2': [f.tick(t+d*j/7.5,.09,500+160*j) for j in range(1,7)]
        if q=='blind': f.tick(t+.1,.08,500)
        if q in('laser',): f.whoosh(t+.2,.10,1.2)
    if n==8: f.boom(D-1.2,.4,42,1.2)
    b,sd=BG[n]; p=A+f'/dl/bgm/bgm-cosmos_{b}/cosmos_{b}_{sd}.wav'
    if not os.path.exists(p): b='doc'; p=A+f'/dl/bgm/bgm-cosmos_doc/cosmos_doc_{sd}.wav'; print(n,'配樂還沒到，先用',b)
    build(A+f'/e3/t{n}/elevenlabs-tts-mp3/speech.mp3',D,f,p,(A+f'/e3/mix{n}_a.wav',A+f'/e3/mix{n}_b.wav'),bgm_off={5:8,8:6}.get(n,0))
if __name__=='__main__':
    for n in map(int,sys.argv[1:] or '12345678'): go(n)
