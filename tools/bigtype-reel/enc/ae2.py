"""第 2 集音效與混音：每鏡依種類自動配聲音，再加關鍵時刻。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mix import *; from arest import drip,water,crackle; import e2
A=e2.A
BG={1:('drift',11),2:('drift',22),3:('fire',11),4:('tense',11),5:('doc',22),6:('fire',22),7:('fire',11),8:('drift',11)}
def go(n):
    s,D=e2.build(n,'L'); L=e2.SHOTS[n]; T=[x['t'] for x in s.shots]+[D]; f=Fx(D); f.boom(0,.36)
    for i,(a,(k,nm,o)) in enumerate(L):
        t,d=T[i],T[i+1]-T[i]
        if i: f.whoosh(t,.062)
        q=nm.split('|')[0]
        if o.get('ti') and i: f.boom(t+o.get('d',.3),.26,60)
        if k=='c': f.tick(t+.05,.05,600)
        if k=='n': f.boom(t+.12,.42,48,1.8)
        if q in('39822','clocks'): [f.tick(x,.07,1700) for x in np.arange(t+.1,t+d-.05,.5 if q=='39822' else .42)]
        if q in('52304','lava','lava2','2709','29425','sunfl','sunfl2'): f.rumble(t,d,.10); crackle(f,t,d,int(d*14))
        if q in('682','3465'): crackle(f,t,d,int(d*34),.05)
        if q in('4401','4180','carousel','horses'): f.hiss(t,d,.022,.2,.3,250,2200)
        if q in('50847','5030','4396','2385','2846','fogsf','22728','petals'): f.hiss(t,d,.018,.3,.4,300,5200)
        if q in('4326',): [f.tick(x,.045,2300) for x in np.arange(t,t+d,.09)]
        if q in('4616','4619'): [f.tick(x,.030,900) for x in np.arange(t+.15,t+d,.23)]
        if q in('einstein','moonbw','atomhq'): [f.tick(x,.020,2600) for x in np.arange(t,t+d,1/12)]
        if q in('blackhole','bh2','bhfar','bhfly','bhfly2','bhfall','bhnasa','wh'): f.rumble(t,d,.17,.5,.6,26,90); f.riser(t,d,.028)
        if q in('spacetime','galaxies','cosmos','web','andromeda','m51','30069'): f.rumble(t,d,.06)
        if q=='repel': [f.whoosh(x,.075,.5) for x in np.arange(t+.6,t+d,1.2)]
        if q=='h' or k=='h': f.heart(t+.35,max(1,int(d/1.1)),.24,1.1)
        if q=='ignite' and o.get('at',.58)<1: x=t+d*o['at']; f.riser(max(t,x-1.6),1.6 if x-t>1.6 else max(.3,x-t),.07); f.boom(x,.55,40,2.6)
        if q=='carbon': x=t+d*o.get('at',.55); f.riser(t,max(.4,x-t),.05); f.boom(x,.46,52,1.8)
        if q=='onion': f.rumble(t,d*.6,.14)
        if q=='tunnel': f.whoosh(t+d*.36,.12,1.4); f.boom(t+d*.40,.30); f.riser(t+d*.5,d*.4,.04)
        if q=='levels': f.boom(t+.6,.22,70)
    if n==6: i=[j for j,x in enumerate(L) if x[1][1]=='onion'][0]; W=s.subs[11][0]-T[i]; x=T[i]+W*.62; f.riser(x-1.5,1.45,.10); f.boom(x,.70,34,3.0); f.hiss(x,2.5,.06,.02,2.0,80,1800)
    if n==8: f.boom(D-1.2,.4,42,1.2)
    b,sd=BG[n]; build(A+f'/e2/t{n}/elevenlabs-tts-mp3/speech.mp3',D,f,A+f'/dl/bgm/bgm-cosmos_{b}/cosmos_{b}_{sd}.wav',(A+f'/e2/mix{n}_a.wav',A+f'/e2/mix{n}_b.wav'),bgm_off=8 if n>4 else 0)
if __name__=='__main__':
    for n in map(int,sys.argv[1:] or '12345678'): go(n)
