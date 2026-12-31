"""爵士101 夜色版：滿版真照片（推鏡、暗部壓藍、亮部偏金）＋示意動畫，不用拼貼去背。"""
import sys,json
sys.path.insert(0,'/tmp/vv')
from pop import *
NAV=hx('#0B1626');GOLD=hx('#E0A83A');TEA=hx('#3FA39A');BUR=hx('#A63A34');SKY=hx('#5B8DB8')
MJ=json.load(open('/tmp/w/meta.json'));H=lambda b,s='',yr='',**k:((b,s,yr),dict(dict(c=CRM,sc=GOLD),**k))
def fl(k):
    a,i=k.split('/');return [x for x in MJ[a] if x['file'].rsplit('/',1)[1].rsplit('.',1)[0]==i][0]['file']
_c={}
def photo(F,k,p,fx=.5,fy=.4,z0=1.0,z1=1.12,dx=0,dy=0,tone=.55):
    """照片鋪在標題下方（y 540–1440），焦點 (fx,fy) 對到畫面 y=900"""
    if k not in _c:
        g=cv2.imread(fl(k)).astype(np.float32)/255;l=g@np.array([.114,.587,.299],np.float32);lo,hi=np.percentile(l,(1,99));l=np.clip((l-lo)/(hi-lo+1e-4),0,1)[...,None]
        sh=np.array([.16,.09,.05],np.float32);mi=np.array([.44,.46,.45],np.float32);hl=np.array([.76,.91,1.0],np.float32)
        d=np.where(l<.5,sh+(mi-sh)*l*2,mi+(hl-mi)*(l-.5)*2);_c[k]=((g*(1-tone)+d*tone)*255).clip(0,255).astype(np.uint8)
    g=_c[k];h,w=g.shape[:2];s=max(1080/w,940/h)*(z0+(z1-z0)*p)*1.02;cx=(fx+dx*(p-.5))*w*s;cy=(fy+dy*(p-.5))*h*s
    x=cl(540-cx,1080-w*s,0);y=cl(900-cy,1440-h*s,540);n=tuple(int(v*255) for v in NAV[:3][::-1])
    F[:,:,:3]=cv2.warpAffine(g,np.float32([[s,0,x],[0,s,y]]),(1080,1920),flags=cv2.INTER_AREA if s<.7 else cv2.INTER_LINEAR,borderValue=n);F[:,:,3]=255
def shade(F):
    y=np.arange(1920)[:,None,None].astype(np.float32);a=np.clip((760-y)/220,0,1);b=np.clip((y-1130)/300,0,1);m=1-np.maximum(a*a*(3-2*a),b*b*(3-2*b));n=np.array(NAV[:3][::-1],np.float32)*255
    F[:,:,:3]=(F[:,:,:3]*m+n[None,None]*(1-m)).astype(np.uint8)
def P(k,hd=None,nt='',T=5.,post=None,**kw):
    def d(F,t,TT,A):
        photo(F,k,ea(cl(t/TT))*.35+cl(t/TT)*.65,**kw);shade(F)
        if post:post(F,t)
        if hd:head(F,t,*hd[0],**hd[1])
        capbar(F)
        if nt:note(F,nt)
    return fin(d,name='JAZZ 101')
def D(fn,hd=None,nt='示意動畫',c=NAV,post=None):
    def d(F,t,TT,A):
        paper(F,c,t,dots=.06);fn(F,t)
        if hd:head(F,t,*hd[0],**hd[1])
        if post:post(F,t)
        capbar(F)
        if nt:note(F,nt)
    return fin(d,name='JAZZ 101')
def neon(F,t,s,x,y,sz,c,fam=BK,on=.4):
    f=1 if t>on+.5 else (0 if t<on else float(math.sin(t*70)>0))
    g=C(F);q=g.c
    if f:
        for r,a in((34,.05),(22,.08),(12,.14)):
            for o in range(8):g.tx(s,x+r*math.cos(o*.785),y+r*math.sin(o*.785),sz,c,fam,al=.5,a=a)
    g.tx(s,x,y,sz,CRM if f else c,fam,al=.5,a=1 if f else .22)
def medal(F,t,x,y,r,s,c=GOLD):
    if t<0:return
    g=C(F);q=g.c;k=bk(t/.45);q.save();q.translate(x,y);q.scale(max(.02,k),max(.02,k))
    for i in range(24):
        q.save();q.rotate(i*math.pi/12+t*.25);poly_(q,[(-r*.09,-r*.95),(0,-r*1.22),(r*.09,-r*.95)]);g.col(c,1);q.fill();q.restore()
    g.dot(0,0,r,c,1);g.dot(0,0,r*.84,NAV,1);n=len(s.split('\n'))
    for i,l in enumerate(s.split('\n')):g.tx(l,0,(i-(n-1)/2)*r*.42+r*.14,r*.36,CRM,BK,al=.5)
    q.restore()
def poly_(q,P):
    q.new_path()
    for i,p in enumerate(P):(q.move_to if i==0 else q.line_to)(*p)
    q.close_path()
def harmonic(F,t,y=960,A0=150,n0=2):
    """泛音：弦上駐波從 2 段變 5 段，指尖輕碰節點"""
    g=C(F);q=g.c;n=n0+int(t/1.15)%4;ph=(t%1.15);am=A0*math.exp(-ph*.8)/(.6+n*.25)
    for s in(1,-1):
        q.new_path()
        for x in range(60,1021,8):(q.move_to if x==60 else q.line_to)(x,y+s*am*math.sin(n*math.pi*(x-60)/960)*abs(math.cos(t*30)) )
        g.col(GOLD,.95 if s==1 else .4);q.set_line_width(9 if s==1 else 5);q.stroke()
    for i in range(n+1):
        x=60+960*i/n;g.dot(x,y,15,CRM,1)
    x=60+960/n;k=bk(ph/.25);g.dot(x,y-46*k,38,BUR,1);g.tx('輕碰',x,y-110,40,CRM,BK,al=.5)
    g.tx(f'{n} 段',900,y+230,72,GOLD,BK,al=.5)
def daynight(F,t):
    """白天練古典／晚上吹爵士：太陽落下、月亮升起，譜面換成聲波"""
    p=ea(cl((t-1.9)/1.0));a=np.array(hx('#7FB2D6'))[:3];b=np.array(NAV)[:3];g=C(F);g.rect(0,540,1080,680,tuple(a*(1-p)+b*p),1);q=g.c
    q.save();q.rectangle(0,540,1080,680);q.clip();g.dot(250,700+560*p,86,hx('#F4C542'),1);g.dot(830,1290-560*p,78,CRM,1);g.dot(862,1268-560*p,70,tuple(a*(1-p)+b*p),1)
    if p>.4:
        for i in range(26):g.dot((i*157)%1080,560+(i*83)%300,2+i%3,CRM,(p-.4)*abs(math.sin(t*2+i)))
    for i in range(5):
        q.new_path()
        for x in range(0,1081,16):(q.move_to if x==0 else q.line_to)(x,930+i*34+p*46*math.sin(x/90+t*5+i*.5)*math.sin(math.pi*x/1080))
        g.col(CRM if p>.5 else INK,.95);q.set_line_width(4+3*p);q.stroke()
    for i in range(7):
        x=110+i*150-((t*70)%150);y=950+((i*53)%4)*34;yy=y+p*46*math.sin(x/90+t*5);g.dot(x,yy,17,GOLD if p>.5 else INK,1);g.rect(x+13,yy-92,5,92,GOLD if p>.5 else INK,1)
    q.restore();g.tx('白天　古典' if p<.5 else '晚上　爵士',540,640,64,INK if p<.5 else CRM,BK,al=.5)
def two(F,t,t1=1.2,t2=7.0,a='爵士\n獨奏獎',b='古典\n獨奏獎'):
    g=C(F);g.rect(538,640,4,520,CRM,.25);g.tx('同一個晚上',540,1170,48,GOLD,BK,al=.5,a=cl((t-t2+3)*3))
    for x in(290,790):q=g.c;q.new_path();q.arc(x,870,170,0,7);g.col(CRM,.25);q.set_line_width(5);q.set_dash([16,14]);q.stroke();q.set_dash([])
    medal(F,t-t1,290,870,170,a);medal(F,t-t2,790,870,170,b,TEA)
def lowend(F,t):
    """低音：喇叭膜被低頻推動"""
    g=C(F);q=g.c;b=abs(math.sin(t*4.2))**3
    for i in range(5):v=(t*.9+i/5)%1;q.new_path();q.arc(540,900,250+330*v,0,7);g.col(GOLD,.5*(1-v));q.set_line_width(12);q.stroke()
    g.dot(540,900,270,hx('#1B1B1D'),1);q.new_path();q.arc(540,900,258,0,7);g.col(CRM,.5);q.set_line_width(6);q.stroke()
    for r in(225,190,155):q.new_path();q.arc(540,900,r+14*b,0,7);g.col(CRM,.16);q.set_line_width(9);q.stroke()
    g.dot(540,900,100+18*b,GOLD,1);g.tx('LOW',540,896,64+8*b,NAV,AN,al=.5);g.tx('END',540,960,64+8*b,NAV,AN,al=.5)
def beep(F,t):
    """歌詞裡的髒話被槓掉"""
    g=C(F);q=g.c;q.save();q.translate(540,890);q.rotate(-.03);k=bk(t/.4);q.scale(k,k);g.rect(-340,-270,690,570,INK,.35,12);g.rect(-350,-280,690,570,CRM,1,12);g.tx('歌詞',0,-180,76,INK,BK,al=.5)
    for i in range(5):
        y=-110+i*76;w=(520,430,560,380,480)[i];g.rect(-260,y,w,16,INK,.3)
        if i in(1,3):
            d=2.7+i*.22;p=ea((t-d)/.2);x0=-260+w*.45;g.tx('@#%!',x0+75,y+24,54,BUR,AN,al=.5)
            if p>0:g.rect(x0-10,y-24,170*p,58,INK,1,4)
    q.restore()
    if t>3.4:stamp(F,t-3.4,'不准有髒話',560,1080,88,-.1,BUR)
def fader(F,t):
    g=C(F);q=g.c;N=['人聲','鼓','貝斯','取樣','鍵盤']
    for i in range(5):
        x=160+i*190;g.rect(x-9,640,18,470,CRM,.18,9);v=(.35+.1*math.sin(t*3+i*2)) if i!=2 else .3+.65*ea(cl((t-.5)/1.2));y=1110-470*v
        for j in range(16):
            if j/16<v*abs(.75+.25*math.sin(t*9+i)):g.rect(x+34,1090-j*29,26,20,GOLD if i==2 else SKY,.9 if j<13 else 1,4)
        g.rect(x-42,y-24,84,48,GOLD if i==2 else CRM,1,10);g.rect(x-42,y-3,84,6,INK,1);g.tx(N[i],x,1170,40,GOLD if i==2 else CRM,BK,al=.5)
def roll(F,t):
    """自動鋼琴紙捲：孔經過，琴鍵自己按下"""
    g=C(F);q=g.c;g.rect(110,600,860,360,hx('#E9D9B4'),1,8);q.save();q.rectangle(110,600,860,360);q.clip()
    P=[(i*7)%14 for i in range(40)]
    for i,c in enumerate(P):
        y=960-((t*150-i*64)%2560)+0;yy=600+((i*64+t*150)%2560)
        g.rect(140+c*58,yy-50,26,34+(i%3)*22,INK,.85,10)
    q.restore();g.rect(90,585,900,22,hx('#6B3A1E'),1,8)
    hit={P[i] for i in range(40) if 920<600+((i*64+t*150)%2560)<990}
    for k in range(14):
        x=122+k*60;d=14 if k in hit else 0;g.rect(x,985+d,56,200,CRM if not d else GOLD,1,6)
    for k in range(13):
        if k%7 not in(2,6):g.rect(162+k*60,985,34,112,INK,1,4)
def wall(F,t,auto=False):
    """他彈一個音，整面牆的樂器跟著響"""
    g=C(F);q=g.c;beat=t%1.1;p0=0 if auto else .15
    for r in range(3):
        for c_ in range(5):
            x=170+c_*185;y=690+r*170;dl=p0+.08*(c_+r);h=max(0,1-abs(beat-dl)/.28) if beat>dl-.02 else 0;k=(r*5+c_)%4;col=(GOLD,TEA,SKY,BUR)[k];s=1+.16*h
            if h>0:g.dot(x,y,86*s,col,.28*h)
            if k==0:g.dot(x,y,52*s,col,1);g.dot(x,y,40*s,CRM,1)
            elif k==1:
                for j in range(4):g.rect(x-52+j*28,y-50+j*7,20,100-j*14,col,1,5)
            elif k==2:g.rect(x-20,y-34,40,86,col,1,14);g.rect(x-9,y-62,18,34,col,1,5)
            else:poly_(q,[(x-46,y+34),(x-24,y-40),(x+24,y-40),(x+46,y+34)]);g.col(col,1);q.fill();g.dot(x,y+46,11,CRM,1)
            a=-.9+.75*h;q.new_path();q.move_to(x+70,y-70);q.line_to(x+70-70*math.cos(a),y-70-70*math.sin(a)*-1);g.col(CRM,.85);q.set_line_width(7);q.stroke()
def genres(F,t):
    g=C(F)
    for i,(n,x,y,c) in enumerate((('爵士',360,820,GOLD),('鄉村',720,820,TEA),('流行',540,1040,BUR))):
        p=ea((t-1.6-i*.45)/.5);d=900*(1-p);g.dot(x+(d if i==1 else -d if i==0 else 0),y+(d if i==2 else 0),205,c,.72*p);g.tx(n,x+(60 if i==1 else -60 if i==0 else 0),y+(20 if i<2 else 90),70,CRM,BK,al=.5,a=p)
def stack(F,t):
    """唱片越疊越高"""
    g=C(F);q=g.c;n=1 if t<3.6 else int(1+34*ea((t-3.6)/2.4))
    for i in range(n):
        x=540+18*math.sin(i*2.1);y=1170-i*17;q.save();q.translate(x,y);q.scale(1,.2);g.dot(0,0,300,INK,1);q.new_path();q.arc(0,0,300,0,7);g.col(CRM,.28);q.set_line_width(6);q.stroke();g.dot(0,0,95,SKY if i%2 else GOLD,1);q.restore()
    if t>4.6:g.tx('幾千萬張',540,1130,0.1,CRM) if 0 else None
def eight(F,t,n=8,cap=None):
    for i in range(n):medal(F,t-.35-i*.27,180+(i%4)*240,760+(i//4)*270,92,str(i+1),GOLD if i%2==0 else TEA)
def rain(F,t):
    g=C(F);q=g.c
    for i in range(110):
        x=(i*173-t*120)%1160-40;y=(i*263+t*(900+i%5*160))%2000-60;q.new_path();q.move_to(x,y);q.line_to(x-9,y+54);g.col(CRM,.22+.2*(i%3)/3);q.set_line_width(3);q.stroke()
