"""番外篇音效與混音"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mix import *; from arest import drip,water,crackle; import e5 as e3
A=e3.A
BG={1:('cold',11),2:('quirk',11),3:('cold',22),4:('quirk',22),5:('home',22),6:('quirk',11),7:('tense',22),8:('cold',11)}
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
        if q in('fade','crunch'): f.rumble(t,d,.12)
        if q=='crunch': f.riser(t+d*.25,d*.72,.10); f.boom(t+d-.05,.6,36,2.2)
        if q=='stencil': f.hiss(t+.2,d*.48,.085,.15,.3,900,7000); f.boom(t+d*.5,.34,54)
        if q in('split','drift'): crackle(f,t,d,int(d*12),.035)
        if q=='split' and i<4: f.whoosh(t+.9,.10,1.6)
        if q=='tele' and o.get('at',9)<1: f.hiss(t,d,.02,.3,.4,2500,7000); x=t+d*o['at']; crackle(f,x,d*.2,60,.07); f.boom(x,.30,60); f.whoosh(t+d*.62,.13,1.6); f.boom(t+d*.72,.42,52,2.0)
        elif q=='tele': f.hiss(t,d,.018,.3,.4,2500,7000); [f.tick(x,.03,1500+300*(j%4)) for j,x in enumerate(np.arange(t+.2,t+d,.22))]
        if q=='both': f.hiss(t,d,.016,.3,.4,1800,6000)
        if q=='both' and o.get('at',9)<1: f.hiss(t,d*.6,.05,.1,.3,900,7000); f.boom(t+d*.42,.38,56)
        if q=='bec': f.riser(t+d*.25,d*.35,.05); f.boom(t+d*.62,.48,44,2.4)
        if q=='ghost': [f.whoosh(x,.05,.5,7000) for x in np.arange(t+.1,t+d,.26)]
        if q=='sym': [f.whoosh(x,.05,.7) for x in np.arange(t+.6,t+d,1.257)]
        if q in('flye','flyw'): f.whoosh(t+.9,.14,1.8); [f.tick(x,.045,1900 if q=='flye' else 2400) for x in np.arange(t+.1,t+d*.88,.07)]; f.boom(t+d*.88,.30,64)
        if q=='two': [f.tick(x,.022,900+120*(j%6)) for j,x in enumerate(np.arange(t+.1,t+d*.84,.12))]; f.boom(t+d*.50,.28,58)
        if q=='lorenz': f.hiss(t,d,.02,.4,.4,600,4000); f.riser(t,d*.9,.04)
        if q=='bubble': [f.boom(x,.16,70,.8) for x in np.arange(t+.1,t+d*.3,.5)]; f.whoosh(t+d*.55,.16,2.4); f.boom(t+d*.82,.34,46,2.0)
        if q in('28886','28893','28897','hp','hp2'): [f.tick(x,.07,1700) for x in np.arange(t+.1,t+d-.05,.5)]
        if q in('10396',): [f.tick(x,.07,1200+250*(j%3)) for j,x in enumerate(np.arange(t+.1,t+d-.05,.19))]
        if q in('3298','3361','4203','4368','4204'): f.rumble(t,d,.16); f.hiss(t,d,.03,.2,.3,300,2600)
        if q in('4060','torn','toraji'): f.rumble(t,d,.26,.1,.5); f.hiss(t,d,.05,.2,.3,200,2400)
        if q in('51549',): f.boom(t+min(1.1,d*.6),.30,120,.25); f.hiss(t+min(1.1,d*.6),max(.3,d*.4),.05,.02,.3,2500,9000)
        if q in('51553',): f.hiss(t,d,.035,.1,.3,3000,9000)
        if q in('43370',): f.hiss(t,d,.05,.05,.1,1200,6000)
        if q in('4008','4642','1622','4431','4794'): f.hiss(t,d,.025,.2,.3,250,2400)
        if q in('28889','28901'): f.hiss(t,d,.03,.2,.3,3500,9000)
        if q=='2709': crackle(f,t,d,int(d*14))
        if q=='libet': [f.tick(x,.05,1500) for x in np.arange(t+.1,t+d-.05,.64)]; f.boom(t+d*.72*.44,.24,60); f.boom(t+d*.72*.84,.30,80)
        if q=='star': [f.tick(x,.022,2100+300*(j%3)) for j,x in enumerate(np.arange(t+.3,t+d-.3,.11))]
        if q=='tank': water(f,t,d,.03); [f.tick(x,.06,2400) for x in np.arange(t+.4,t+d,1.3)]
        if q=='curl': f.riser(t+.4,d*.5,.04)
        if q in('launch','launch2'): f.rumble(t,d,.34)
        if q=='whale': water(f,t,d,.04)
        if q in('41268','29990'): [f.tick(x,.05,1100+200*(j%4)) for j,x in enumerate(np.arange(t+.1,t+d,.17))]
        if q in('3461','3453'): crackle(f,t,d,int(d*6),.03)
        if q=='4421': [f.tick(x,.035,2600) for x in np.arange(t,t+d,1/12)]
        if q in('laser',): f.whoosh(t+.2,.10,1.2)
    if n==8: f.boom(D-1.2,.4,42,1.2)
    b,sd=BG[n]; p=A+f'/dl/bgm/bgm-cosmos_{b}/cosmos_{b}_{sd}.wav'
    if not os.path.exists(p): b='doc'; p=A+f'/dl/bgm/bgm-cosmos_doc/cosmos_doc_{sd}.wav'; print(n,'配樂還沒到，先用',b)
    build(A+f'/e5/t{n}/elevenlabs-tts-mp3/speech.mp3',D,f,p,(A+f'/e5/mix{n}_a.wav',A+f'/e5/mix{n}_b.wav'),bgm_off={6:8,8:7}.get(n,0))
if __name__=='__main__':
    for n in map(int,sys.argv[1:] or '12345678'): go(n)
