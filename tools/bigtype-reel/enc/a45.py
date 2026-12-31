import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mix import *; import s4,s5
A=os.environ.get('ENC','/home/claude/enc')
def seg4():
    D=s4.DUR; T=[x['t'] for x in s4.build('V').shots]; f=Fx(D); f.boom(0,.42); f.rumble(0,T[4],.12,.05,1.2); rr=np.random.default_rng(4)
    for t in np.sort(rr.uniform(0,T[3],70)): f.tick(t,.030,rr.uniform(900,3600))
    for i in(1,2,3): f.whoosh(T[i],.10)
    f.boom(T[1]+1.3,.32); f.riser(T[3],T[4]-T[3],.05); f.whoosh(T[4]+1.6,.10,1.4); f.boom(T[4]+2.0,.42,52); f.boom(T[5]+.35,.30,60)
    f.heart(T[5]+.8,1,.25); f.boom(T[6]+.55,.40,38); 
    for k in range(9): f.tick(T[6]+.55+k*.11,.05*(1-k/12),500)
    f.whoosh(T[7],.12); f.hiss(T[7],T[8]-T[7],.010); f.boom(T[7]+2.2,.35)
    n=T[9]-T[8]
    for k in range(60): f.tick(T[8]+.4+n*.62*(k/60)**.7,.035,1200+rr.uniform(-300,900))
    f.boom(T[8]+n*.70,.42,40,2.0); f.whoosh(T[9],.10,1.0); f.whoosh(T[10],.09); f.boom(T[10]+.1,.3); f.rumble(T[10],T[11]-T[10],.05); f.riser(T[11],D-T[11]-.6,.05); f.boom(D-.75,.35,44,.8); return D,f
def seg5():
    D=s5.DUR; T=[x['t'] for x in s5.build('V').shots]; f=Fx(D); f.boom(0,.40); f.tick(.05,.12,700); f.tick(.22,.08,520); f.tick(.36,.05,430)
    f.whoosh(T[1]); f.rumble(T[1],T[2]-T[1],.05); f.whoosh(T[2],.08)
    for k in range(40): f.tick(T[2]+k*.018,.018,1500+k*20)
    b=T[2]+ (T[3]-T[2])*.45; f.boom(b,.40); f.whoosh(b,.10)
    for t in np.arange(T[3],T[5]-.3,.21): f.whoosh(t+.1,.045,.34,5200)
    f.rumble(T[3],T[5]-T[3],.10); f.boom(T[4]+2.2,.34); f.whoosh(T[5],.10); f.boom(T[5]+1.6,.34)
    f.rumble(T[6],T[7]-T[6],.16,.3,.5,28,220); f.hiss(T[6],T[7]-T[6],.018,.3,.4,300,2600); f.boom(T[6]+1.9,.36)
    f.whoosh(T[7],.08); f.boom(T[7]+.1,.18,90,.3); f.riser(T[7]+1,T[8]-T[7]-1,.05); f.rumble(T[8],T[9]-T[8],.14); f.boom(T[8]+.9,.36); f.whoosh(T[9],.12,1.0); f.heart(T[9]+.6,3,.30,1.1); return D,f
for n,g,b in((4,seg4,'tense'),(5,seg5,'doc')):
    D,f=g(); build(A+f'/tts/{n}/elevenlabs-tts-mp3/speech.mp3',D,f,A+f'/dl/bgm/bgm-cosmos_{b}/cosmos_{b}_{"11" if n==4 else "22"}.wav',(A+f'/mix{n}_a.wav',A+f'/mix{n}_b.wav'))
