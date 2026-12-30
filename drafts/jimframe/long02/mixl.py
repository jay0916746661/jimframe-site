import re,json,numpy as np,subprocess as sp
src=open('/tmp/w/mix4.py').read()
J=json.load(open('tl.json'));END=J['END']
h=src[:src.index(chr(10)+'sys.path.insert')]
L_=h.split("\n");L_[1]=f"SR=48000;N=int({END}*SR)";h="\n".join(L_);exec(h)
import film
cuts=[s[0] for s in film.SH];chs=film.chs
for i,c in enumerate(cuts[1:],1):
    if film.SH[i][2]=='ch':A(c-.2,whoosh(.8),.42);A(c+.1,thud(),.7);A(c+.15,shut(),.4)
    elif film.SH[i][2]=='ttl':A(c-.3,whoosh(1.),.5);A(c+.15,thud(),.9);A(c+.5,shimmer(),.2)
    elif i%3==0:A(c-.15,whoosh(.45),.17)
    elif i%3==1:A(c,flick(),.16)
A(.05,shut(),.6)
def at(i,j):return next(x['t'] for x in J['TL'] if x['k']=='s' and x['i']==i and x['j']==j)
def run(t,d,n,g=.35):
    for q in range(n):A(t+d*q/n,tick(),g)
def ding(t,i=0):A(t,bell(900+i*200,.8,.2),.22)
[A(at(0,3)+3.6+k*.55,thud(),.35) for k in range(3)];ding(at(0,5)+2.4,1);run(at(1,2)+.2,3.2,18,.22);run(at(1,3)+.2,3.6,18,.22);ding(at(1,3)+4.2,2);A(at(1,6)+2.9,whoosh(.9),.4);ding(at(1,6)+4.2,2)
A(at(2,0)+.4,shut(),.5);A(at(2,2)+.9,shut(),.45);[A(at(2,4)+1.7+k*1.1,shut(),.55) for k in range(3)];[A(at(3,1)+.8+k*.35,pop(),.28) for k in range(6)];A(at(3,4)+2.2,thud(),.8);A(at(3,6)+.55,pop(),.4);ding(at(3,6)+1.3,3)
A(at(4,3)+.1,whoosh(1.7),.4);A(at(4,3)+2.1,shut(),.7);[A(at(4,4)+x,pop(),.35) for x in(0,.5,2.)];A(at(4,5)+.4,whoosh(.6),.3);A(at(4,5)+1.4,whoosh(.6),.3);A(at(5,2)+.9,pop(),.4);A(at(5,2)+2.8,scribble(.4),.3);A(at(6,2)+2.8,shut(),.6);ding(at(6,4)+3.,2)
sx=np.stack([sx,sx],1)*.30
exec(re.search(r"sx=np.stack.*?\n(v=rd.*?)\nw=int",src,re.S)[1].replace("f'v{EPK}.mp3'","'voice.wav'"))
w=int(.03*SR);en=np.sqrt(np.convolve(V[:,0]**2,np.ones(w)/w,'same'));on=(en>.012).astype(float);w=int(.35*SR);g=np.convolve(on,np.ones(w)/w,'same')
R='/tmp/w/';M_=[R+'b4/bgm-photo_chill/photo_chill_11.wav',R+'b4/bgm-photo_chill/photo_chill_22.wav',R+'bgm/bgm-photo_news/photo_news_22.wav',R+'b4/bgm-photo_play/photo_play_11.wav',R+'b4/bgm-photo_play/photo_play_22.wav',R+'bgm/bgm-photo_news/photo_news_11.wav',R+'b3/bgm-photo_news/photo_news_33.wav',R+'b4/bgm-photo_chill/photo_chill_22.wav']
B=np.zeros((N,2));E_=[0]+chs+[END]
def loop(m,n):
    x=int(2.5*SR);m=m[:-int(1.5*SR)];o=m.copy();f=np.linspace(0,1,x)[:,None]
    while len(o)<n:o=np.vstack([o[:-x],o[-x:]*np.cos(f*np.pi/2)+m[:x]*np.sin(f*np.pi/2),m[x:]])
    return o[:n].copy()
for k in range(len(E_)-1):
    m=rd(M_[k]);e=np.abs(m).mean(1);m=m[max(0,np.argmax(e>.02)-500):];a=int(max(0,E_[k]-.3)*SR);b=min(N,int((E_[k+1]+.7)*SR));m=loop(m,b-a);m=to(m,-22.5);q=int(1.0*SR);m[:int(.1*SR)]*=np.linspace(0,1,int(.1*SR))[:,None];m[-q:]*=np.linspace(1,0,q)[:,None];B[a:b]+=m
B[-int(2*SR):]*=np.linspace(1,0,int(2*SR))[:,None];B*=(1.5-.72*g)[:,None]
def out(x,n):
    y=flt(to(x,-13.9),'alimiter=limit=0.76:attack=3:release=60:level=disabled:latency=true')[:N];print(n,loud(y));sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-c:a','aac','-b:a','192k',n],input=y.astype(np.float32).tobytes())
out(V+B+sx,'full.m4a');out(V+sx*1.1,'sfx.m4a')
