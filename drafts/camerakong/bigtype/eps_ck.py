"""相機控：N20 Thomson、N12 格子緞帶、N10 Kodak Disc（大字色塊版型）"""
from eps4 import *
from eng import C
from rv import N,V,B
CO=json.load(open('coast.json'));TG='CAMERA STORIES'
WJ='John Thomson 1871｜Wellcome Collection｜CC BY 4.0'
Pt={'xm':(118.09,24.48),'tk':(120.27,22.615),'tn':(120.20,22.997),'jx':(120.59,23.08),'ln':(120.67,23.05),'lg':(120.633,22.998)}
def mapd(c0,z0,c1,z1,mv,routes,labs,head,sub=''):
    """中心、縮放 c0→c1；routes=[(點列,開始,長度)]；labs=[(點,字,時間,dx,dy,al)]"""
    def d(F,t,T,A):
        bg(F,INK);p=io((t-mv[0])/mv[1]) if mv else 0;z=z0*(z1/z0)**p;cx=c0[0]+(c1[0]-c0[0])*p;cy=c0[1]+(c1[1]-c0[1])*p;z*=1+.03*t/T
        X=lambda q:(540+(q[0]-cx)*z*.92,790-(q[1]-cy)*z);g=C(F);q=g.c
        for r in CO:
            q.new_path();[q.line_to(*X(k)) for k in r];q.close_path();g.col(CRM,.9);q.fill()
        g.grad(0,300,0,640,.97,0);g.grad(0,1210,0,1010,.96,0);
        for P_,s,l in routes:
            pts=[X(Pt[k] if isinstance(k,str) else k) for k in P_];L=[M.dist(a,b) for a,b in zip(pts,pts[1:])];n=sum(L)*io((t-s)/l);o=[pts[0]]
            for a,b,e in zip(pts,pts[1:],L):
                if n<=0:break
                f=min(1,n/e);o.append((a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f));n-=e
            if len(o)>1:g.line(o,INK,20);g.line(o,A,12);g.dot(*o[-1],16,A)
        for k,s,w,dx,dy,al in labs:
            e=ea((t-w)/.3)
            if e>0:
                x,y=X(Pt[k]);g.dot(x,y,20*e,INK);g.dot(x,y,13*e,A);wd=g.tw(s,BK,46);x+=dx;g.rect(x-al*wd-14,y+dy-46,wd+28,64,INK,.88*e,8);g.tx(s,x,y+dy,46,CRM,BK,al=al,a=e)
        by,_=title(g,t+.2,head,64,480 if '\n' not in head else 420,950,130)
        if sub:g.tx(sub,66,1180,42,CRM,TM,a=ea((t-.4)/.3),mw=940)
        g.tx('路線為示意｜海岸線：Natural Earth（公有領域）',52,1412,20,CRM,TC,a=.7)
    return d
def porters(g,t,T,A):
    title(g,t,'六位挑夫',64,400,950,230,INK)
    for i in range(6):
        p=ea((t-.15-i*.16)/.35);x=165+i*150-(1-p)*420;b=12*abs(M.sin(t*5+i*1.1));c=INK if i%2 else CRM;g.rect(x-66,722-b,132,104,c,p,8);g.rect(x-66,764-b,132,14,A,p);g.rect(x-7,722-b,14,104,A,p);man(g,x,1190-b,1.05,INK if i%2 else CRM);0
    g.line([(64,1262),(1016,1262)],INK,10);g.tx('器材跟行李，全靠人扛',540,1400,64,INK,BK,al=.5,a=ea((t-1.6)/.3))
def thirty(g,t,T,A):
    q=g.c;p=io((t-.2)/2.6);q.new_path();q.arc(540,900,400,0,7);g.col(CRM,.16);q.fill();q.new_path();q.move_to(540,900);q.arc(540,900,400,-M.pi/2,-M.pi/2+M.pi*(1-p)+.001);q.close_path();g.col(A);q.fill()
    for i in range(60):a=i*M.pi/30;r=360 if i%5 else 335;g.line([(540+r*M.cos(a),900+r*M.sin(a)),(540+392*M.cos(a),900+392*M.sin(a))],CRM,4 if i%5 else 9)
    g.dot(540,900,190,INK);g.tx(str(int(round(30*(1-p)))),540,975,210,CRM,AN,al=.5);title(g,t,'30 分鐘內洗完',64,370,950,150);g.tx('藥水一乾，就來不及了',540,1430,60,A,BK,al=.5,a=ea((t-1.9)/.3))
def top(k,big,sub='',year='',credit='',first=False,y0=0,h=884,crop=None,mx=None):
    """上方放完整原色照片，下方大字"""
    def d(F,t,T,A):
        bg(F,INK);g0=_tp(k,crop,h);z=1+.06*t/T;hh,ww=g0.shape[:2];s=z/1.1;X=cv2.warpAffine(g0,np.float32([[s,0,540-s*ww/2],[0,s,h/2-s*hh/2]]),(W,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);F[y0:y0+h,:,:3]=X
        g=C(F);G_=cairo.LinearGradient(0,y0+h+2,0,y0+h-260);G_.add_color_stop_rgba(0,*INK,1);G_.add_color_stop_rgba(1,*INK,0);g.c.rectangle(0,y0+h-260,W,264);g.c.set_source(G_);g.c.fill();g.c.rectangle(0,0,W,320);g.c.clip();g.grad(0,0,0,320,.45,0);g.c.reset_clip()
        t2=t+(1 if first else 0);L=big.split('\n');m=mx or (118 if len(L)>1 else 150);sz=min(m,min(m*950/max(1,g.tw(l,fam(l),m)) for l in L));y=1150-26-(len(L)-1)*sz*1.16-(0 if sub else -40)
        if year:g.rise(year,64,y-sz*1.02,64,(t2-.05)/.5,c=A,fam=AN)
        title(g,t2,big,64,y,950,m)
        if sub:g.tx(sub,66,1194,42,CRM,TM,a=ea((t2-.4)/.4),mw=940)
        cred(g,credit,1412)
    return d
_t={}
def _tp(k,crop,h):
    if (k,crop) not in _t:
        g=cv2.imread(f's/{k}.jpg')
        if crop:hh,ww=g.shape[:2];g=g[int(crop[1]*hh):int(crop[3]*hh),int(crop[0]*ww):int(crop[2]*ww)]
        f=max(W/g.shape[1],h/g.shape[0])*1.1;_t[(k,crop)]=cv2.resize(g,None,fx=f,fy=f,interpolation=cv2.INTER_AREA if f<1 else cv2.INTER_CUBIC)
    return _t[(k,crop)]
def plate(F,t,T,A):
    if 'pl' not in _t:
        a=cv2.imread('s/women.jpg');_t['pl']=cv2.resize(a,(1000,int(1000*a.shape[0]/a.shape[1])),interpolation=3)
    a=_t['pl'];p=io((t-1.1)/.6);h,w=a.shape[:2];x=int(40);y=510;o=cv2.addWeighted(a,p,255-a,1-p,0);c=int(w*0);F[y:y+h,x:x+w,:3]=o
    g=C(F);g.box(x-6,y-6,w+12,h+12,CRM,4,.8);sx=(t/T*1.5)%1.5*1100;q=g.c;q.save();q.rectangle(x,y,w,h);q.clip();q.move_to(sx-160,y);q.line_to(sx-60,y);q.line_to(sx-260,y+h);q.line_to(sx-360,y+h);q.close_path();g.col((1,1,1),.16);q.fill();q.restore()
    title(g,t+.1,'底片＝玻璃',64,430,950,190);g.tx('負片',64,y+h+78,56,A,BK,a=1-p);g.tx('印成正片',64,y+h+78,56,CRM,BK,a=p);g.tx('一塊大約 10×21 公分',1016,y+h+78,42,CRM,TM,al=1,a=ea((t-.5)/.3))
    cred(g,'荖濃，'+WJ+'｜負片效果為示意',1412)
# ── 緞帶
RGB=(hx('#E23B30'),hx('#2FA84F'),hx('#2F62D9'))
_r={}
def rib(w):
    if w not in _r:
        g=cv2.imread('s/ribbon.jpg');s=w/g.shape[1];_r[w]=cv2.resize(g,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
    return _r[w]
def ch3(i,w):
    g=rib(w);o=np.zeros_like(g);o[:,:,2-i]=cv2.convertScaleAbs(g[:,:,2-i],alpha=1.1);return o
def blit(F,o,x,y,add=False):
    x,y=int(x),int(y);h,w=o.shape[:2];x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0:return
    s=F[y0:y1,x0:x1,:3];q=o[y0-y:y1-y,x0-x:x1-x];s[:]=cv2.add(s,q) if add else q
def rawd(fn,base=INK,tag=False):
    def d(F,t,T,A):bg(F,base);fn(F,t,T,A)
    if not tag:d.n=1
    return d
def lights(F,t,T,A):
    ov=np.zeros((H,W,3),np.uint8);R=235
    for i,(x,y) in enumerate(((540,650),(400,890),(680,890))):
        p=ea((t-.1-[0,.6,1.1][i])/.35)
        if p>0:o=np.zeros((H,W,3),np.uint8);cv2.circle(o,(x,y),int(R*p),[(40,40,235),(50,215,50),(235,70,40)][i],-1,cv2.LINE_AA);ov=cv2.add(ov,o)
    F[:,:,:3]=cv2.add(F[:,:,:3],ov);g=C(F);title(g,t+.2,'三種光',64,390,950,150)
    for i,(s,x,y) in enumerate((('紅',540,560),('綠',290,960),('藍',790,960))):g.tx(s,x,y+20,84,CRM,BK,al=.5,a=ea((t-.2-[0,.6,1.1][i])/.3))
    g.tx('就能拼出色彩',64,1205,60,CRM,BK,a=ea((t-1.9)/.3))
def filt(F,t,T,A):
    w=440
    for i in range(3):
        p=ea((t-.2-i*.75)/.4)
        if p>0:o=ch3(i,w)[60:310];blit(F,o,64+(1-p)*W,425+i*268)
    g=C(F);title(g,t+.2,'同一條，拍三次',64,390,950,130)
    for i,s in enumerate(('紅濾鏡','綠濾鏡','藍濾鏡')):
        e=ea((t-.4-i*.75)/.3);g.dot(580,550+i*268,34*e,RGB[i]);g.tx(s,640,580+i*268,84,CRM,BK,a=e)
    g.tx('示意：由現存影像拆出三色，非原始底片',52,1412,20,CRM,TC,a=.75)
def proj(F,t,T,A):
    k=1-io((t-.45)/1.7);w=820
    for i,(dx,dy) in enumerate(((-330,-190),(330,-190),(0,250))):blit(F,ch3(i,w)if k>.004 else ch3(i,w),130+dx*k,430+dy*k,True)
    if k<=.004:pass
    g=C(F);g.grad(0,0,0,480,.95,0);g.grad(0,H,0,1080,.97,0);title(g,t+.2,'疊起來',64,400,950,170);g.tx('顏色就出現了',64,1190,70,CRM,BK,a=ea((t-2.1)/.3));g.tx('緞帶影像：Thomas Sutton／James Clerk Maxwell｜公有領域｜分色為示意',52,1412,20,CRM,TC,a=.75)
def nored(g,t,T,A):
    title(g,t,'拍不到紅光',64,400,950,200)
    for i,(s,v) in enumerate((('藍',.95),('綠',.34),('紅',.04))):
        p=ea((t-.3-i*.45)/.5);y=560+i*270;g.tx(s,64,y+140,130,CRM,BK);g.rect(240,y,776,190,CRM,.13,14);g.rect(240,y,776*v*p,190,RGB[2-i],1,14)
    z=ea((t-2.3)/.25);g.line([(300,1130),(300+640*z,1130+130*z)],CRM,20,1 if z>0 else 0);g.tx('感光板的反應，示意',1016,1440,36,CRM,TM,al=1,a=.8)
def hund(g,t,T,A):
    g.rise('100',540,980,640,t/.4,c=INK,fam=AN,al=.5);g.tx('年後，才有人猜到原因',540,1190,104,INK,BK,al=.5,a=ea((t-.4)/.3),mw=940)
def uv(g,t,T,A):
    title(g,t,'其實是紫外線？',64,400,950,170);x=520;g.rect(x-26,560,52,700,RGB[0],.92,10);g.tx('紅濾鏡',x,1335,54,CRM,BK,al=.5);g.rect(880,560,70,700,CRM,.92,8);g.tx('感光板',915,1335,54,CRM,BK,al=.5)
    V_=hx('#9B6BFF')
    for i in range(3):
        y=690+i*220;p=cl((t-.3-i*.12)/.9);x1=90+800*p;g.line([(90+(x1-90)*j/60,y+34*M.sin(j*(x1-90)/60/26-t*7)) for j in range(61)],V_,11)
        if p>=1:g.dot(890,y,26+5*M.sin(t*8+i),V_)
    g.tx('後來的推測，示意',1016,1440,36,CRM,TM,al=1,a=.8)
def phone(g,t,T,A):
    title(g,t,'你的螢幕也是',64,400,950,170,INK);g.rect(250,500,580,900,INK,1,60);q=g.c;q.save();q.rectangle(282,540,516,820);q.clip();z=1+io((t-.4)/1.6)*5
    n=int(14/z)+2;c=516/14*z
    for a in range(-1,16):
        for b in range(-1,24):
            x=282+a*c;y=540+b*c
            if x>800 or y>1362:continue
            for i in range(3):g.rect(x+i*c/3+c*.03,y+c*.05,c/3*.82,c*.9,RGB[i],.65+.35*M.sin(a*2.1+b*1.3+i*2+t*2),c*.06)
    q.restore();g.tx('示意',1016,1440,36,INK,TM,al=1,a=.8)
MR='Thomas Sutton／James Clerk Maxwell，1861｜公有領域'
RI=[(0,top('ribbon','第一張\n彩色照片','拍的是一條格子緞帶','1861',MR,True,mx=170)),
(4.0,note('其實是\n一場意外','照理說，它不該成功',mx=300,y=740)),
(7.1,V('statue','MAXWELL','全名 James Clerk Maxwell，物理學家','',tint=True,fx=.55,fy=.33,crop=(.2,.05,1,1),credit='愛丁堡的 Maxwell 雕像｜Jim Barton｜CC BY-SA 2.0')),
(9.2,rawd(lights)),
(13.1,V('faraday','1861','Thomas Sutton 負責拍照','',tint=True,fx=.55,fy=.6,crop=(.04,.07,.96,.93),credit='示意：1856 年 Royal Institution 講座｜Illustrated London News｜公有領域')),
(15.6,rawd(filt)),(18.7,rawd(proj)),(22.1,N(nored)),(26.2,N(hund,'acc')),(27.75,N(uv)),(30.95,N(phone,'acc')),
(34.6,top('ribbon','想想\n這條緞帶','收藏起來，下次看到 RGB','',MR,mx=170))]
RIC=[(0,'被稱為第一張彩色照片的','What’s called the first color photograph'),(2.15,'是一條格子緞帶','shows a tartan ribbon.'),(4.0,'而且它能成功，其實是一場意外','And it worked by accident.'),(7.1,'James Clerk Maxwell 想證明','James Clerk Maxwell wanted to show'),(9.2,'紅、綠、藍三種光','that red, green and blue light'),(11.1,'就能拼出色彩','could build up color.'),(13.1,'一八六一年','In 1861,'),(14.1,'攝影師 Thomas Sutton','photographer Thomas Sutton'),(15.6,'用三種濾鏡，把緞帶各拍一次','shot the ribbon through three filters.'),(18.7,'三台投影機疊在一起','Three projectors overlapped the images,'),(20.55,'顏色就出現了','and color appeared.'),(22.1,'奇怪的是，當時的感光板','Strangely, the plates of the day'),(24.0,'幾乎拍不到紅光','could barely record red light.'),(26.2,'一百年後的研究推測','A century later, researchers suggested'),(27.75,'紅色那張，拍到的可能是紫外線','the “red” plate may have caught ultraviolet.'),(30.95,'你手機螢幕上的顏色','The colors on your phone screen'),(32.4,'也是紅綠藍拼出來的','are built from red, green and blue too.'),(34.6,'收藏起來，下次看到 RGB','Save this. Next time you see RGB,'),(37.0,'想想這條緞帶','think of this ribbon.')]
TH=[(0,B('lau','帶著玻璃\n走進內山','1871 年的台灣','',first=True,fx=.5,fy=.55,credit=WJ)),
(4.6,mapd((119.35,23.7),205,(119.35,23.6),225,(0,5),[(('xm',(118.5,24.0),(119.3,22.9),'tk'),2.9,2.0)],[('xm','廈門',2.2,30,-30,0),('tk','打狗',4.6,34,60,0)],'JOHN THOMSON','蘇格蘭攝影師｜1871 年 4 月')),
(10.35,B('takow','打狗\n＝高雄','從這裡上岸，再北上台灣府','',tint=False,fx=.78,fy=.6,crop=(.5,.1,.985,.95),credit='Takow 打狗港，'+WJ)),
(14.5,N(porters,'acc')),
(18.9,mapd((120.45,22.9),900,(120.5,22.92),1150,(0,3.2),[(('tk',(120.2,22.8),'tn'),.0,.6),(('tn',(120.42,23.02),'jx','ln','lg'),.6,1.9)],[('tk','打狗',.05,34,50,0),('tn','台灣府',.4,-6,-44,.5),('jx','甲仙埔',.9,-30,-60,.5),('ln','荖濃',1.7,40,-6,0),('lg','六龜里',2.2,40,66,0)],'走進內山')),
(22.15,rawd(plate)),
(24.75,N(thirty)),
(28.8,V('poah','HENRY\nWELLCOME','買下這批玻璃底片','1921',tint=True,fx=.5,fy=.5,crop=(.04,.05,.5,.95),credit='Poah-be，'+WJ)),
(31.9,V('nat','現在在倫敦','Wellcome Collection 收藏','',tint=False,fx=.5,fy=.42,crop=(.05,.06,.5,.94),credit=WJ)),
(33.93,B('lau','你認得出\n這裡嗎？','荖濃附近的溪邊，留言告訴我','',fx=.55,fy=.55,z=1.45,tint=False,credit=WJ))]
THC=[(0,'一百五十多年前','Over 150 years ago,'),(1.45,'有人帶著玻璃，走進台灣的內山','someone carried glass into Taiwan’s mountains.'),(4.6,'一八七一年四月','April 1871:'),(6.2,'蘇格蘭攝影師 John Thomson','Scottish photographer John Thomson'),(8.05,'從廈門搭船來台灣','sailed from Xiamen to Taiwan.'),(10.35,'他在打狗，也就是高雄上岸','He landed at Takow, today’s Kaohsiung,'),(12.7,'再北上台灣府','then headed north to Taiwan-fu.'),(14.5,'接著，六位平埔族挑夫','Six Pingpu porters'),(16.4,'幫他扛著器材走進山裡','carried his gear into the mountains.'),(18.9,'一路走過甲仙埔、荖濃、六龜里','Through Jiaxianpu, Laonong and Liuguili.'),(22.15,'那時候的底片，就是一塊玻璃','Back then, film was a sheet of glass.'),(24.75,'拍完，三十分鐘內就要沖洗','Each plate had to be developed within 30 minutes,'),(27.05,'不然藥水會乾掉','before the chemicals dried.'),(28.8,'一九二一年，Henry Wellcome','In 1921, Henry Wellcome'),(30.75,'買下這批玻璃底片','bought these glass negatives.'),(31.95,'現在收在倫敦','They are now kept in London.'),(33.93,'照片裡的地方，你認得出來嗎？','Do you recognize this place?'),(36.3,'留言告訴我','Tell me in the comments.')]

# ── Disc
def stop6(g,t,T,A):
    g.rise('6',540,1010,820,t/.4,c=INK,fam=AN,al=.5);g.tx('年後，停產',540,1230,150,INK,BK,al=.5,a=ea((t-.35)/.3));g.tx('1988 年 2 月，Kodak 宣布暫停生產',540,1350,46,INK,TM,al=.5,a=ea((t-.8)/.3),mw=940)
def ad(g,t,T,A):
    g.rise('1 億',64,900,360,t/.4,fam=BK,c=A);g.tx('美元',64+g.tw('1 億',BK,360)+24,900,130,A,BK,a=ea((t-.4)/.3));g.tx('準備砸下的廣告費',66,1130,84,CRM,BK,a=ea((t-.8)/.3),mw=940);g.tx('據 TIME 1982 年 2 月報導',66,1230,44,CRM,TM,a=.85*ea((t-1)/.3))
def disc(g,cx,cy,R,rot,lit,A,base=INK,fr=CRM):
    q=g.c;g.dot(cx,cy,R,base)
    for i in range(15):
        q.save();q.translate(cx,cy);q.rotate(rot+i*2*M.pi/15);on=i<lit;g.rect(-R*.145,-R*.94,R*.29,R*.36,A if on else fr,1 if on else .22,6);q.restore()
    g.dot(cx,cy,R*.42,fr);g.dot(cx,cy,R*.2,base)
def d15(g,t,T,A):
    title(g,t,'一片 15 張',64,400,950,210,INK);k=min(15,t/T*17);n=int(k);rot=-(n+io((k-n)*2))*2*M.pi/15;disc(g,540,950,400,rot,0,A)
    q=g.c;g.rect(540-76,950-395,152,170,hx('#C8323A'),0,8);g.box(540-72,950-388,144,168,INK,12);g.tx(str(min(15,n+1)),1016,1400,190,INK,AN,al=1)
def size(g,t,T,A):
    title(g,t,'一格有多小',64,400,950,190);S=25;p=ea((t-.4)/.5);w,h=36*S,24*S;x,y=90,520;e=ea((t-3)/.5);g.rect(x,y,w,h,CRM,.95*e,6);g.tx('35 毫米底片',x+w-24,y+h-34,56,INK,BK,al=1,a=e);g.rect(x,y,10*S*p,8*S*p,A,1,4);g.tx('8×10 毫米',x,y+h+100,84,A,BK,a=p);g.tx('面積只有約十分之一',x,y+h+210,72,CRM,BK,a=ea((t-3.6)/.3));g.tx('按比例畫',1016,1440,36,CRM,TM,al=1,a=.75)
_g={}
def grain(F,t,T,A):
    if 'a' not in _g:
        a=cv2.cvtColor(im('front',W,H,color=True,fx=.72,fy=.5),cv2.COLOR_BGRA2BGR);_g['a']=a;r=np.random.default_rng(4);n=r.normal(0,1,(H//5,W//5,3)).astype(np.float32);n=cv2.GaussianBlur(n,(0,0),.7)*1.7;_g['n']=cv2.resize(n,(W+400,H+400),interpolation=cv2.INTER_CUBIC)
    p=io((t-.3)/1.4);a=_g['a'];ih,iw=a.shape[:2];s=1/1.12*(1+.75*p);X=cv2.warpAffine(a,np.float32([[s,0,540-s*iw*.5],[0,s,800-s*ih*.45]]),(W,H),borderMode=cv2.BORDER_REPLICATE);X=cv2.GaussianBlur(X,(0,0),.1+6*p).astype(np.float32);X+=_g['n'][:H,:W]*30*p;F[:,:,:3]=X.clip(0,255).astype(np.uint8);F[:,:,3]=255
    g=C(F);g.grad(0,H,0,H*.22,.92,0);g.grad(0,1120,0,480,.5,0);g.grad(0,0,0,420,.55,0);title(g,t,'一放大\n全是顆粒',64,860,950,190);g.tx('示意，非 Disc 實拍',66,1172,44,CRM,TM);cred(g,'Kodak Disc 4000｜Maddl79｜CC BY-SA 4.0',1412)
KD='Kodak Disc 4000｜'
DI=[(0,B('hand','第一年賣了\n800 萬台','','1982',tint=False,color=True,first=True,fx=.33,fy=.5,credit=KD+'D. Meyer｜CC BY-SA 3.0')),
(3.35,N(stop6,'acc')),
(5.6,top('front','KODAK DISC','這台是 Disc 4000','1982',KD+'Maddl79｜CC BY-SA 4.0',crop=(.12,.05,.9,1))),
(8.15,N(ad)),
(10.65,top('hand','不是一卷\n是一片圓盤','直徑約 2.5 吋','',KD+'D. Meyer｜CC BY-SA 3.0',crop=(0,.2,.75,1))),
(13.75,N(d15,'acc')),(15.0,top('open','放進去\n就能拍','','',KD+'Maddl79｜CC BY-SA 4.0',crop=(.12,0,.88,1),mx=170)),
(16.6,N(size)),(22.6,rawd(grain,tag=True)),
(25.15,B('dm','要輕便\n還是要畫質？','留言告訴我','',tint=False,color=True,fx=.5,fy=.5,credit=KD+'Wilfredo Rodríguez｜CC0'))]
DIC=[(0,'這台相機，第一年就賣了','In its first year, this camera sold'),(1.85,'大約八百萬台','about eight million units.'),(3.35,'六年後，Kodak 停產了','Six years later, Kodak stopped making it.'),(5.6,'一九八二年，Kodak 推出 Disc 相機','In 1982, Kodak launched the Disc camera,'),(8.15,'準備砸一億美元打廣告','with a planned $100 million ad push.'),(10.65,'它的底片不是一卷，是一片圓盤','The film wasn’t a roll. It was a disc.'),(13.75,'一片拍十五張','Fifteen shots each.'),(15.0,'放進去就能拍','Drop it in and shoot.'),(16.6,'問題是，每一格只有八乘十毫米','The problem: each frame was just 8 × 10 mm,'),(19.5,'大約是三十五毫米底片的十分之一','about a tenth of a 35mm frame.'),(22.6,'照片一放大，顆粒全跑出來','Enlarge it, and the grain took over.'),(25.15,'換成你，要輕便，還是要畫質？','Would you pick convenience or quality?'),(27.5,'留言告訴我','Tell me below.')]
E={'n20':(hx('#E08A3C'),TH,THC,37.9),'n12':(hx('#E5533D'),RI,RIC,39.0),'n10':(hx('#F0B51E'),DI,DIC,29.3)}
if __name__=='__main__':
    k=sys.argv[1];A,S,Cc,du=E[k];render(k,A,S,Cc,f'mix_{k}.m4a',f'out_{k}.mp4',TG,du,stills=f'st_{k}.jpg' if len(sys.argv)>2 else None)
