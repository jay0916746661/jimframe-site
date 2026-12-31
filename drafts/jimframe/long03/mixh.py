import re,json,numpy as np,subprocess as sp
src=open('/tmp/w/mix4.py').read();J=json.load(open('/tmp/h/tl.json'));END=J['END']
h=src[:src.index(chr(10)+'sys.path.insert')];L_=h.split("\n");L_[1]=f"SR=48000;N=int({END}*SR)";exec("\n".join(L_))
cuts=J['cuts'];chs=[c[0] for c in J['ch']]
A(.05,shut(),.6)
for i,(c,k) in enumerate(cuts):
    if i==0:continue
    if k=='ch':A(c-.2,whoosh(.8),.42);A(c+.1,thud(),.75);A(c+.15,shut(),.45)
    elif k=='end':A(c-.3,whoosh(1.),.45);A(c+.4,shimmer(),.25)
    elif i%3==0:A(c-.15,whoosh(.45),.18)
    elif i%3==1:A(c,flick(),.17)
C=J['caps']
def at(z,o=0):return next(c[0] for c in C if z in c[1])+o
def tk(t,d,n,g=.35):
    for q in range(n):A(t+d*q/n,tick(),g)
def ding(t,i=0):A(t,bell(900+i*200,.8,.2),.22)
ding(at('八個小故事',.8),3);tk(at('真的要好幾分鐘',.2),2,8);A(at('請人畫一張',.3),scribble(1.3),.3);A(at('笑得超開心',.8),shimmer(),.35)
A(at('幫她拍了一張',1.),shut(),.7);tk(at('要拿去洗',.3),2.3,10,.45);ding(at('五十六台',1.),4);A(at('馬上就看得到',.9),shut(),.5)
[A(at('忙著拍的',.4+i*.55),shut(),.45) for i in range(4)];A(at('窗外突然',1.2),shimmer(),.4);A(at('快給我一卷',.4),whoosh(.6),.45);A(at('他拍到了這一張',1.),shut(),.8)
A(at('跌倒了',.9),thud(),.8);A(at('常常比 YA',2.0),shut(),.5);A(at('順手比了',2.),shut(),.55)
[A(at('爬樓梯',.3+i*.3),thud(),.35) for i in range(5)];A(at('壺是空的',1.),thud(),.7);ding(at('三千多',.4),5)
A(at('停在路邊',.9),thud(),.55);[A(at('拍了幾張',.3+i*.35),shut(),.65) for i in range(3)]
[A(at(z,o),shut(),.75) for z,o in(('都會喀擦',1.7),('旁邊喀擦',1.))];A(at('其實不是',0),thud(),.7)
def wind(t,d,g):
    n=int(d*SR);x=np.arange(n)/SR;r=np.random.default_rng(int(t));s=np.convolve(r.standard_normal(n),np.ones(60)/60,'same')*(.55+.45*np.sin(2*np.pi*.7*x));e=np.minimum(1,np.minimum(x/.6,(d-x)/.6));A(t,s*e,g*1.6)
wind(at('從天上拍台灣')-.2,2.4,.4);wind(at('四百個小時'),2.5,.35);wind(at('在花蓮空拍'),3.5,.3);A(at('看到了，就拍',.6),shut(),.8)
sx=np.stack([sx,sx],1)*.30
exec(re.search(r"sx=np.stack.*?\n(v=rd.*?)\nw=int",src,re.S)[1].replace("f'v{EPK}.mp3'","'/tmp/h/voice.wav'"))
w=int(.03*SR);en=np.sqrt(np.convolve(V[:,0]**2,np.ones(w)/w,'same'));on=(en>.012).astype(float);w=int(.35*SR);g=np.convolve(on,np.ones(w)/w,'same')
P='/tmp/w/b4/bgm-photo_play/photo_play_%s.wav';Q='/tmp/w/b4/bgm-photo_chill/photo_chill_%s.wav';R_='/tmp/w/bgm/bgm-photo_news/photo_news_%s.wav'
M_=[R_%22,Q%22,P%11,Q%11,P%22,R_%11,Q%22,'/tmp/w/b3/bgm-photo_news/photo_news_33.wav',Q%11,P%11]
B=np.zeros((N,2));E_=[0]+chs+[END]
def loop(m,n):
    x=int(2.5*SR);m=m[:-int(1.5*SR)];o=m.copy();f=np.linspace(0,1,x)[:,None]
    while len(o)<n:o=np.vstack([o[:-x],o[-x:]*np.cos(f*np.pi/2)+m[:x]*np.sin(f*np.pi/2),m[x:]])
    return o[:n].copy()
for k in range(len(E_)-1):
    m=rd(M_[k]);e=np.abs(m).mean(1);m=m[max(0,np.argmax(e>.02)-500):];a=int(max(0,E_[k]-.3)*SR);b=min(N,int((E_[k+1]+.7)*SR));m=loop(m,b-a);m=to(m,-22.5);q=int(SR);m[:q//10]*=np.linspace(0,1,q//10)[:,None];m[-q:]*=np.linspace(1,0,q)[:,None];B[a:b]+=m[:b-a]
B[-int(2.5*SR):]*=np.linspace(1,0,int(2.5*SR))[:,None];B*=(1.5-.72*g)[:,None]
def out(x,n):
    y=flt(to(x,-13.9),'alimiter=limit=0.76:attack=3:release=60:level=disabled:latency=true')[:N];print(n,loud(y));sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-c:a','aac','-b:a','192k',n],input=y.astype(np.float32).tobytes())
out(V+B+sx,'/tmp/h/full.m4a');out(V+sx*1.1,'/tmp/h/sfx.m4a')
