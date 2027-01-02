import numpy as np,cv2,sys,subprocess,glob,os
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1080,1920,30
SER='/usr/share/fonts/opentype/noto/NotoSerifCJK-%s.ttc';SAN='/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc'
def tc(path):
    for i in range(12):
        try:
            f=ImageFont.truetype(path,20,index=i)
            if f.getname()[0].endswith('TC') and 'Mono' not in f.getname()[0]: return i
        except Exception: break
    return 0
IX={}
def F(p,w,s):
    k=p%w
    if k not in IX: IX[k]=tc(k)
    return ImageFont.truetype(k,s,index=IX[k])
INK=(34,28,26);RED=(176,40,36);PAPER=(243,235,219);CARD=(252,248,239);SUB=(98,86,76)
rng=np.random.default_rng(3)
n=cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype('f4'),(0,0),1.2)*5+cv2.resize(rng.normal(0,1,(24,14)).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC)*2.2
yy,xx=np.mgrid[0:H,0:W];vig=1-.13*(((xx-W/2)/(W*.75))**2+((yy-H/2)/(H*.72))**2)
BG=np.clip((np.array(PAPER,'f4')+n[...,None])*vig[...,None],0,255).astype('f4')
DARK=np.clip((np.array((38,34,36),'f4')+n[...,None]*.6)*vig[...,None],0,255).astype('f4')
E=lambda x:(lambda x:1-(1-x)**3)(min(1,max(0,x)))
S=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
def ink(name): return 1-np.array(Image.open(f'src/ws/{name}.png').convert('L'),'f4')/255
def rgba(a,fill=None):
    "ink alpha -> premade RGB card"
    b=np.ones(a.shape+(3,),'f4')*np.array(CARD,'f4')
    if fill is not None: b=b*(1-fill[...,None])+np.array(RED,'f4')*fill[...,None]
    return b*(1-a[...,None])+np.array(INK,'f4')*a[...,None]
def put(fr,im,cx,cy,sc,rot=0,al=1,shadow=True):
    h,w=im.shape[:2];M=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);M[0,2]+=cx-w/2;M[1,2]+=cy-h/2
    c=np.array([[0,0,1],[w,0,1],[w,h,1],[0,h,1]]).T;p=M@c;x0,y0=np.floor(p.min(1)).astype(int)-40;x1,y1=np.ceil(p.max(1)).astype(int)+50
    x0,y0=max(0,x0),max(0,y0);x1,y1=min(W,x1),min(H,y1)
    if x1<=x0 or y1<=y0: return
    M2=M.copy();M2[0,2]-=x0;M2[1,2]-=y0;sz=(x1-x0,y1-y0);fl=cv2.INTER_AREA if sc<.6 else cv2.INTER_LINEAR
    if sc<.55:
        k=.5 if sc>.27 else .25;im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);M2=M2.copy();M2[:,:2]/=k
    m=cv2.warpAffine(np.ones(im.shape[:2],'f4'),M2,sz,flags=cv2.INTER_LINEAR);o=cv2.warpAffine(im,M2,sz,flags=cv2.INTER_LINEAR)
    R=fr[y0:y1,x0:x1]
    if shadow:
        s=cv2.GaussianBlur(np.roll(m,(14,8),(0,1)),(0,0),13)*.36*al;R*=(1-s[...,None])
    R*=(1-m[...,None]*al);R+=o*al if al==1 else o*al
_tc={}
def text(fr,s,cx,cy,font,col,al=1,track=0):
    k=(s,font.path,font.size,track)
    if k not in _tc:
        ws=[font.getlength(c)+track for c in s] if track else None
        tw=int(sum(ws) if track else font.getlength(s))+20;th=int(font.size*1.6)
        im=Image.new('L',(tw,th));d=ImageDraw.Draw(im)
        if track:
            x=10
            for c,w in zip(s,ws): d.text((x,th/2),c,font=font,fill=255,anchor='lm');x+=w
        else: d.text((10,th/2),s,font=font,fill=255,anchor='lm')
        _tc[k]=np.array(im,'f4')/255
    m=_tc[k];h,w=m.shape;x=int(cx-w/2);y=int(cy-h/2)
    a,b=max(0,-x),max(0,-y);x2,y2=min(w,W-x),min(h,H-y)
    if x2<=a or y2<=b: return
    mm=m[b:y2,a:x2,None]*al;R=fr[y+b:y+y2,x+a:x+x2];R*=(1-mm);R+=np.array(col,'f4')*mm
# ---- scene prep
s3=ink('S03-3-of-Swords');hh,ww=s3.shape
def poly(pts):
    m=np.zeros((hh,ww),'u1');cv2.fillPoly(m,[np.array(pts)],1);return m.astype('f4')
SW=[(poly([(130,225),(190,222),(222,300),(278,298),(276,345),(262,392),(375,602),(345,652),(215,410),(140,392)]),(-.47,-.88)),
    (poly([(392,145),(445,145),(445,245),(497,245),(497,295),(444,325),(446,672),(390,676),(392,325),(348,292),(348,245),(392,245)]),(0,-1)),
    (poly([(655,238),(706,240),(706,290),(672,335),(702,355),(692,398),(628,412),(524,630),(466,628),(585,400),(590,355),(566,330),(575,300),(625,318)]),(.47,-.88))]
TIP=poly([(215,880),(620,880),(620,1215),(215,1215)])
nb,lab,st,_=cv2.connectedComponentsWithStats((s3>.45).astype('u1'),connectivity=8)
rain=np.zeros_like(s3);tip=np.zeros_like(s3)
for i in range(1,nb):
    x,y,w,h,a=st[i]
    if a<30000 and h>35 and a/(h)<16 and y>330 and not(x>650 and y>1230): rain[lab==i]=1
rain=cv2.dilate(rain,np.ones((3,3)))*s3
SIG=np.zeros_like(s3);SIG[1240:1352,660:797]=s3[1240:1352,660:797]
swall=np.clip(sum(p for p,_ in SW),0,1)
wall=cv2.morphologyEx((s3>.3).astype('u1'),cv2.MORPH_CLOSE,np.ones((31,31),'u1'));tmp=(1-wall).astype('u1');msk=np.zeros((hh+2,ww+2),'u1');cv2.floodFill(tmp,msk,(415,780),2)
HM=cv2.dilate((tmp==2).astype('u1'),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)))
q=cv2.findContours(HM,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0];HM[:]=0;cv2.drawContours(HM,[max(q,key=cv2.contourArea)],-1,1,-1);HM=cv2.morphologyEx(HM,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(91,91)))
HEART=cv2.GaussianBlur(HM.astype('f4'),(0,0),.8);print('heart',HEART.mean())
if HEART.mean()>.4: HEART[:]=0;print('flood leaked')
base=s3*(1-swall)*(1-(rain>0))-SIG;base=np.clip(base,0,1)
def s3card(t,sig=1,drop=True):
    a=base.copy();fill=HEART*0
    for k,(p,d) in enumerate(SW):
        t0=.55+k*.42;u=(t-t0)/.16
        if u<1 and drop: a=a*(1-TIPS[k])
        if u<=0 and drop: continue
        off=0 if not drop else (1-min(1,u))*900
        L=s3*p
        if off>1: L=cv2.warpAffine(L,np.float32([[1,0,d[0]*off],[0,1,d[1]*off]]),(ww,hh));
        occ=p if off<=1 else cv2.warpAffine(p,np.float32([[1,0,d[0]*off],[0,1,d[1]*off]]),(ww,hh))
        a=a*(1-occ)+L
    r=1 if not drop else E((t-1.75)/.3);hf=HEART*(1-swall)
    fill=hf*(r*(.80+.06*np.sin(t*5)))
    ph=((yyc*.9+xxc*.25)/150-t*2.4)%1
    a=np.maximum(a,rain*(.25+.75*(ph<.62))*r)
    a=np.maximum(a,SIG*sig)
    return rgba(a,fill)
yyc,xxc=np.mgrid[0:hh,0:ww]
TP=TIP*(1-cv2.dilate(HM,np.ones((21,21),'u1')));TIPS=[TP*(xxc>458),TP*((xxc>392)&(xxc<=458)),TP*(xxc<=392)]
names=sorted(os.path.basename(f)[:-4] for f in glob.glob('src/ws/*.png'))
order=[x for c in 'TWCSP' for x in names if x[0]==c]
TH=[cv2.resize(rgba(ink(x)),(150,252),interpolation=cv2.INTER_AREA) for x in order]
C={k:rgba(ink(v)) for k,v in dict(w10='W10-10-of-Wands',c5='C05-5-of-Cups',p5='P05-5-of-Pentacles',fool='T00-Fool',mag='T01-Magician',star='T17-Star',moon='T18-Moon',sun='T19-Sun',world='T21-World',herm='T09-Hermit',p2='P02-2-of-Pentacles',death='T13-Death').items()}
T1=lambda s:F(SER,'Black',s);B=lambda s:F(SER,'Bold',s);SB=lambda s:F(SAN,'Medium',s)
CY=800
def sc1(f,t,d):
    sh=sum(np.exp(-(t-(.71+k*.42))*16)*np.sin((t-k)*95)*11 for k in range(3) if t>.71+k*.42)
    put(f,s3card(t),W/2+sh,CY+sh*.6,.80+.02*t/d,-1)
def sc2(f,t,d):
    ks=['moon','sun','star','world','fool']
    for i,k in enumerate(ks):
        u=E((t-.05-i*.09)/.5);a=(i-2)*13*u;put(f,C[k],W/2+np.sin(np.radians(a))*760,CY+120-(np.cos(np.radians(a))-1)*-760+(1-u)*500,.47,-a)
    g=S((t-.5)/.35);f[:]=f*(1-.0*g)
    b=f[250:520];b[:]=b*(1-.0)
    text(f,'Pamela',W/2,300,T1(104),INK,E((t-.45)/.35));text(f,'Colman Smith',W/2,420,T1(104),RED,E((t-.65)/.35))
def sc3(f,t,d):
    cols=10;cw,ch=93,147;z=1+.03*t/d
    for i in range(78):
        r,c=divmod(i,cols);u=E((t-.1-i*.030)/.35)
        if u<=0: continue
        x=W/2+(c-4.5)*cw*z;y=CY+115+(r-3.5)*ch*z
        put(f,TH[i],x+(1-u)*260,y-(1-u)*420,.56*z*(1+.5*(1-u)),(1-u)*35,1,shadow=i%1==0)
    num=min(78,int(max(0,(t-.1)/.030)+1))
    text(f,'1909',200,215,T1(84),RED);text(f,f'{num} 張',W-215,215,T1(84),INK)
def sc4(f,t,d):
    b=np.sin(t*5.2);put(f,C['w10'],W/2+b*10,CY-100+abs(b)*-12,.72,b*1.6)
    a=E((t-1.0)/.4);text(f,'“a big job for',W/2,1335,B(60),INK,a);text(f,'very little cash!”',W/2,1412,B(60),RED,E((t-1.3)/.4))
def sc5(f,t,d):
    for r in range(7):
        for c in range(-1,9):
            i=(r*11+c*5)%78;x=(c*190+(t*150+30)*(1 if r%2 else -1))%1710-190;put(f,TH[i],x,230+r*225 - 40,.95*1.0,(-1)**r*2,shadow=False)
def sc6(f,t,d):
    for k,(s,x,lab,t0) in enumerate([('RIDER','fool','出版商',.25),('WAITE','mag','構思的人',1.15)]):
        u=E((t-t0)/.4);y=520+k*520
        if u<=0: continue
        put(f,C[x],250-(1-u)*500,y,.31,-4+k*8);text(f,s,670+(1-u)*300,y-40,T1(132),INK,u);text(f,lab,670+(1-u)*300,y+75,B(54),SUB,u)
def sc7(f,t,d):
    put(f,C['c5'],W/2,CY+110,.66+.03*t/d,0)
    text(f,'RIDER – WAITE –',W/2-130,225,T1(70),INK)
    bl=.35+.65*(np.sin(t*7)>0);x=890;cv2.rectangle(f,(x-110,175),(x+110,268),tuple(map(float,RED)),4) if bl>.5 else None
    text(f,'？',x,222,T1(66),RED,E((t-.3)/.3))
fl=rng.random((240,4))
def sc8(f,t,d):
    f[:]=DARK;put(f,C['p5'],W/2,CY+70,.74+.04*t/d,0,shadow=False)
    for a,b,c,e in fl:
        y=(b*H+t*(90+190*c))%H;x=(a*W+np.sin(t*1.3+e*6)*26)%W;cv2.circle(f,(int(x*8),int(y*8)),int((2+5*c)*8),(246.,243.,238.),-1,cv2.LINE_AA,3)
    text(f,'1951',W/2,190,T1(96),(243,235,219),E(t/.5))
def sc9(f,t,d):
    u=S((t-.35)/1.1);sc=.80+(3.3-.80)*u;sx,sy=(728-ww/2),(1297-hh/2)
    im=s3card(9,1,False);cx=W/2-sx*sc*u;cy=CY-sy*sc*u;put(f,im,cx,cy,sc,0)
    a=E((t-1.5)/.45)
    if a>0: cv2.ellipse(f,(W/2).__int__().__class__(W/2) and (int(W/2),CY),(290,250),-8,-90,-90+360*a,tuple(map(float,RED)),11,cv2.LINE_AA)
SG=[('S03-3-of-Swords',.873,.907),('P02-2-of-Pentacles',.90,.925),('W10-10-of-Wands',.935,.90),('P05-5-of-Pentacles',.92,.935),('T09-Hermit',.90,.80),('C05-5-of-Cups',.93,.80)]
CR=[]
for n_,a,b in SG:
    im=rgba(ink(n_));h,w=im.shape[:2];x=int(min(w-240,max(0,a*w-120)));y=int(min(h-240,max(0,b*h-120)));CR.append(cv2.resize(im[y:y+240,x:x+240],(440,440),interpolation=cv2.INTER_CUBIC))
def sc10(f,t,d):
    for i,c in enumerate(CR):
        u=E((t-.05-i*.13)/.35)
        if u>0: put(f,c,300+(i%2)*480,375+(i//2)*450,.96*u,(-1)**i*(2+3*(1-u)))
SC=[(sc1,3.9,'你一定看過這張圖：一顆心，插著三把劍。',"You've seen this: one heart, three swords."),
(sc2,3.2,'畫它的人，叫 Pamela Colman Smith。','It was drawn by Pamela Colman Smith.'),
(sc3,4.0,'一九零九年，她替一副新的塔羅牌畫完整套圖。','In 1909 she drew an entire new tarot deck.'),
(sc4,4.9,'她寫信給攝影師 Stieglitz，說這是一件大工作，錢卻很少。','She told Stieglitz it was big work, small pay.'),
(sc5,2.6,'後來這副牌賣到全世界。','The deck went on to sell worldwide.'),
(sc6,4.3,'大家叫它萊德偉特，一個是出版商，一個是構思的人。','People called it Rider-Waite: publisher and author.'),
(sc7,2.9,'畫畫的她，沒有被寫進去。','The artist was left out.'),
(sc8,3.9,'一九五一年她過世的時候，身上幾乎沒有錢。','She died in 1951, almost penniless.'),
(sc9,3.9,'但她早就把簽名，畫在牌面的角落裡。','But her signature was there all along.'),
(sc10,3.6,'下次看到偉特牌，找找看。','Next time you see the deck, look for it.')]
def wrap(s,font,mx):
    if font.getlength(s)<=mx: return [s]
    c=[i for i,ch in enumerate(s) if ch in '，：'];m=min(c,key=lambda i:abs(font.getlength(s[:i+1])-font.getlength(s)/2)) if c else len(s)//2
    return [s[:m+1],s[m+1:]]
CUT=np.cumsum([0]+[x[1] for x in SC]);TOT=CUT[-1]
def draw(k,t):
    fn,d,zh,en=SC[k];f=BG.copy();fn(f,t,d)
    dark=fn is sc8;L=wrap(zh,B(54),930);al=E(t/.2);y0=1560 if len(L)==1 else 1526
    bh=96*len(L)+78;yt=y0-64;p=f[yt:yt+bh,50:W-50];bgc=np.array((30,27,28) if dark else (250,244,232),'f4');p[:]=p*.10+bgc*.90
    for i,s in enumerate(L): text(f,s,W/2,y0+i*74,B(54),(247,240,226) if dark else INK,al)
    text(f,en,W/2,y0+len(L)*74-6,SB(33),(196,186,172) if dark else SUB,al)
    cr='線稿：Pamela Colman Smith，1909 設計／1922 年印本｜公有領域（waitesmith.org）'+('｜紅色為後製' if k in(0,8) else '')
    text(f,cr,W/2,60,SB(22),(170,160,150) if dark else (128,114,102))
    return f
def frame(T):
    k=min(len(SC)-1,int(np.searchsorted(CUT,T,'right')-1));t=T-CUT[k];f=draw(k,t)
    return f
if __name__=='__main__':
    if sys.argv[1]=='prev':
        o=Image.new('RGB',(5*360,2*640))
        for k in range(10):
            fr=Image.fromarray(np.clip(draw(k,SC[k][1]*float(sys.argv[2])),0,255).astype('u1')).resize((360,640));o.paste(fr,((k%5)*360,(k//5)*640))
        o.save('prev.jpg',quality=90);print('tot',TOT)
    else:
        a,b=int(sys.argv[1]),int(sys.argv[2]);out=sys.argv[3]
        P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','fast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for i in range(a,min(b,int(TOT*FPS))): P.stdin.write(np.clip(frame(i/FPS),0,255).astype('u1').tobytes())
        P.stdin.close();P.wait()
