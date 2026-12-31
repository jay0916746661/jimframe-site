"""六弦 ep74–76 剪貼動畫版。python3 g7476p.py g74|g75|g76 [s]"""
import sys
EPX=sys.argv[1];ST=len(sys.argv)>2;sys.argv=['c1','cf'];sys.path.insert(0,'/tmp/vv')
from pop import *
from caps_g4 import CAP
A=hx('#D99A2B');BLU=hx('#2B6CB0');H=lambda b,s='',yr='',**k:((b,s,yr),k);W={'c':CRM,'sc':CRM}
def star(F,t,L):
    g=C(F);q=g.c
    for i,(x,y,r) in enumerate(L):
        a=abs(math.sin(t*2.6+i*1.3));z=r*(.35+.65*a);q.new_path();q.move_to(x,y-z)
        for dx,dy in((z,0),(0,z),(-z,0),(0,-z)):q.curve_to(*q.get_current_point(),x,y,x+dx,y+dy)
        g.col(CRM,.95);q.fill()
def tagp(F,t,big,sm,x,y,c=RED,sc=1.):
    if t<0:return
    g=C(F);q=g.c;k=bk(t/.4)*sc;q.save();q.translate(x,y);q.rotate(.32*math.exp(-t*1.1)*math.sin(t*5)+.03*math.sin(t*2));q.scale(k,k)
    g.col(INK,1);q.set_line_width(6);q.new_path();q.move_to(0,-260);q.line_to(0,-120);q.stroke()
    q.new_path();q.move_to(-70,-150);q.line_to(70,-150);q.line_to(190,-50);q.line_to(190,190);q.line_to(-190,190);q.line_to(-190,-50);q.close_path();g.col(CRM,1);q.fill_preserve();g.col(c,1);q.set_line_width(12);q.stroke();g.dot(0,-105,20,c,1)
    g.tx(big,0,95,150,c,AN,al=.5);g.tx(sm,0,155,40,INK,TM,al=.5);q.restore()
def wave(F,t,y0=1000,key=None,h=600):
    g=C(F);q=g.c
    for L,(c,a,sp,dy) in enumerate(((BLU,46,1.6,0),(TEAL,56,-1.2,90),(hx('#174A7A'),50,2.1,190))):
        if L==1 and key:
            x=540+260*math.sin(t*1.1);y=y0-h*.32+46*math.sin(x/150+t*1.6);put(F,key,x,y,h,62+12*math.sin(t*2.2));g=C(F);q=g.c
        q.new_path();q.move_to(0,1920)
        for x in range(0,1101,20):q.line_to(x,y0+dy+a*math.sin(x/150+t*sp*1.3+L)+16*math.sin(x/47+t*3))
        q.line_to(1100,1920);q.close_path();g.col(c,1);q.fill()
        q.new_path()
        for x in range(0,1101,20):(q.move_to if x==0 else q.line_to)(x,y0+dy+a*math.sin(x/150+t*sp*1.3+L)+16*math.sin(x/47+t*3))
        g.col(CRM,.9);q.set_line_width(12);q.stroke()
def tilegrid(k,h,n=12,cols=4):
    def f(F,t):
        for i in range(n):
            x,y=170+(i%cols)*250,800+(i//cols)*330;p=(t-((i*7)%n)*.09)/.3
            if p>0:put(F,k,x,y,h,-8+((i*5)%7)*2.6+3*math.sin(t*3+i),bk(p),edge=6)
    return f
def names(F,t):
    g=C(F);q=g.c
    for i,(a,d) in enumerate((('JAZZ',.3),('MASTER',.75))):
        p=cl((t-d)/.25)
        if p<=0:continue
        q.save();q.translate(560,860+i*215);k=1.9-.9*ea(p);q.scale(k,k);q.rotate(-.05);g.tx(a,0,0,230 if i==0 else 210,RED if i==0 else INK,AN,al=.5,a=p);q.restore()
    if t>1.5:
        k=ea((t-1.5)/.3);g.rect(560-330*k,885,660*k,12,A,1);g.tx('爵士',905,700,70*max(.05,k),INK,BK,al=.5)
def nope(k):
    def f(F,t):
        x=540+(26*math.sin(t*9)*math.exp(-max(0,t-1.4)*1.2) if t>1.4 else 0);put(F,k,x,1030,860,-6,bk(t/.4))
        if t>1.6:
            g=C(F);q=g.c;p=ea((t-1.6)/.25);p2=ea((t-1.85)/.25);g.col(RED,.95);q.set_line_width(46);q.set_line_cap(1)
            q.new_path();q.move_to(260,720);q.line_to(260+560*p,720+500*p);q.stroke()
            if p2>0:q.new_path();q.move_to(820,720);q.line_to(820-560*p2,720+500*p2);q.stroke()
    return f
def orbit(F,t,key,h=560):
    g=C(F);q=g.c
    for i in range(80):
        a=i*2.4;r=((i*97)%950+t*(40+i%5*18))%980;g.dot(540+r*math.cos(a),930+r*math.sin(a),2+r/260,CRM,.75)
    g=C(F);q=g.c;g.dot(150,1120,150,A,1)
    for i,(R,c,s,w) in enumerate(((300,TEAL,18,1.3),(450,RED,26,.9),(560,BLU,34,.6))):
        q.new_path();q.arc(150,1120,R,-1.7,.4);g.col(CRM,.3);q.set_line_width(4);q.stroke();a=-1.2+.5*math.sin(t*w*.6+i);g.dot(150+R*math.cos(a),1120+R*math.sin(a),s,c,1)
    p=ea(t/3.2);put(F,key,380+420*p,1000-260*p,h*(1-.25*p),-8+10*math.sin(t*.9),1,cl(t*5),6)
def launch(F,t,key):
    g=C(F);q=g.c
    for s in(0,1):
        x=330+s*420;d=.5+s*1.6;u=max(0,t-d);y=1010-560*max(0,u-.8)**2
        for j in range(14):
            v=(u*2.2+j*.31)%1.6
            if u>0:g.dot(x+(j%5-2)*30*v,y+215+v*230,26+44*v,CRM,.5*(1-v/1.6))
        q.save();q.translate(x+(4*math.sin(t*50) if 0<u<1 else 0),y);q.new_path();q.move_to(0,-250);q.curve_to(70,-170,66,-90,62,190);q.line_to(-62,190);q.curve_to(-66,-90,-70,-170,0,-250);g.col(CRM,1);q.fill()
        for z in(-1,1):q.new_path();q.move_to(z*62,70);q.line_to(z*125,205);q.line_to(z*62,190);q.close_path();g.col(RED,1);q.fill()
        g.dot(0,-90,30,TEAL,1);g.rect(-62,20,124,18,INK,1);g.tx(str(s+1),0,150,90,INK,AN,al=.5)
        if u>0:
            fl=70+40*math.sin(t*40+s);q.new_path();q.move_to(-42,190);q.line_to(0,190+fl+60);q.line_to(42,190);q.close_path();g.col(A,1);q.fill()
        q.restore()
def spin(F,t,key,cx=560,cy=930,h=860,sp=42):put(F,key,cx,cy,h,t*sp,bk(t/.5))
def count(F,t):
    g=C(F);q=g.c;n=int(1+26*ea(t/3.2))
    for i in range(27):
        x,y=175+(i%9)*96,1010+(i//9)*96-60;on=i<n;b=bk((t*8.3-i)/2.2) if on else .01
        if on:
            q.save();q.translate(x,y);q.scale(max(.05,b),max(.05,b));g.dot(0,0,40,RED if i==26 else INK,1);g.dot(0,0,14,A,1);q.restore()
    g.tx(str(n),540,860,300,INK,AN,al=.5);g.tx('首音樂',800,860,60,INK,BK)
def bubbles(F,t):
    g=C(F);q=g.c
    def bub(x,y,w,h,c,tc,ls,d,side):
        p=(t-d)/.35
        if p<=0:return
        k=bk(p);q.save();q.translate(x,y);q.scale(max(.02,k),max(.02,k));g.rect(-w/2,-h/2,w,h,c,1,36);q.new_path();q.move_to(side*(w/2-130),h/2-4);q.line_to(side*(w/2-60),h/2+70);q.line_to(side*(w/2-50),h/2-4);q.close_path();g.col(c,1);q.fill()
        for i,s in enumerate(ls):g.tx(s,0,-h/2+100+i*92,68,tc,BK,al=.5)
        q.restore()
    bub(430,720,620,170,INK,CRM,['搖滾太幼稚了！'],1.4,-1);bub(610,1035,720,290,A,INK,['地球上本來就有','很多青少年'],5.4,1)
def boundary(F,t,key):
    g=C(F);q=g.c
    for i in range(60):g.dot((i*173+t*(30+i%4*30))%1080 if 0 else (i*173-t*(60+i%4*40))%1080,560+(i*97)%640,2+i%3,CRM,.8)
    x0=620-120*ea(t/2.4)
    q.new_path();q.arc(x0-900,900,900,-.5,.5);g.col(A,1);q.set_line_width(10);q.set_dash([34,24],-t*60);q.stroke();q.set_dash([])
    g.tx('太陽系',70,1130,56,A,BK);g.tx('星際空間',700,1130,56,CRM,BK)
    put(F,key,180+620*ea(t/3.6),850+20*math.sin(t*2),430,-10+8*math.sin(t),1,1,6)
N75='NASA／JPL｜公有領域'
def desk(F,t,key):
    """學分：蓋章"""
    put(F,key,420,1000,880,-8,bk(t/.4))
    g=C(F);q=g.c;p=ea((t-3.0)/.4)
    if p>0:
        q.save();q.translate(800+500*(1-p),900);q.rotate(.08);g.rect(-160,-210,340,450,INK,.3,6);g.rect(-170,-220,340,450,CRM,1,6);g.tx('成績單',0,-140,60,INK,BK,al=.5)
        for i in range(3):g.rect(-130,-90+i*56,260,8,INK,.25)
        q.restore()
    stamp(F,t-5.5,'抵學分',780,1040,92,-.18)
def shop(F,t,key):
    g=C(F);q=g.c;p=ea(t/.5);y=1190
    g.rect(150,y-520*p,780,520*p,hx('#7A2E22'),1,6);g.rect(110,y-560*p,860,64,INK,1,6)
    for i in range(9):
        q.new_path();x=110+i*95.6;q.move_to(x,y-500*p);q.line_to(x+95.6,y-500*p);q.line_to(x+95.6,y-410*p);q.arc(x+47.8,y-410*p,47.8,0,3.1416);q.close_path();g.col(CRM if i%2 else RED,1);q.fill()
    if t>.5:
        g.rect(210,y-350,420,350,hx('#F3D58A'),1,6);g.rect(690,y-350,180,350,INK,1,6);g.dot(850,y-170,10,A,1);put(F,key,420,y-150+10*math.sin(t*3),330,-12+4*math.sin(t*2),bk((t-.6)/.4) if t>.6 else .01,1 if t>.6 else 0,6);g=C(F);g.tx('Annapolis',540,y-530+46-8,54,CRM,AN,al=.5) if 0 else g.tx('ANNAPOLIS',540,y-514,48,CRM,AN,al=.5)
def back(F,t,key):
    """琴被抬進後台門"""
    g=C(F);q=g.c;g.rect(0,1185,1080,10,INK,1);g.rect(640,600,330,590,INK,1,8);g.rect(665,625,280,565,hx('#F3D58A') if t>3.4 else hx('#5B2018'),1,4);g.rect(655,520,300,66,RED,1,8);g.tx('後台',805,574,56,CRM,BK,al=.5)
    p=ea(max(0,t-1.6)/3.0);x=150+640*p;y=960-16*abs(math.sin(t*6))*(1-p);put(F,key,x,y,420*(1-.12*p),70,1,1-cl((t-4.7)/.4),6)
    if p<1:
        g=C(F)
        for i in range(3):g.rect(x-330-i*60,850+i*60,110,9,INK,.5)
def cal(F,t):
    g=C(F);q=g.c;n=min(30,int(1+29*ea(t/2.3)));q.save();q.translate(560,930);q.rotate(-.04+.02*math.sin(t*2));g.rect(-290,-300,600,640,INK,.3,14);g.rect(-300,-310,600,640,CRM,1,14);g.rect(-300,-310,600,130,RED,1,14);g.tx('只花',0,-222,82,CRM,BK,al=.5);g.tx(str(n),0,130,360,INK,AN,al=.5);g.tx('天',0,270,96,INK,BK,al=.5);q.restore()
    k=(t*13)%1
    if n<30:q.save();q.translate(560+420*k,930-500*k);q.rotate(k*1.4);g.rect(-200,-140,400,280,CRM,.9*(1-k),8);q.restore()
NJ='Jazzmaster｜Dirk-X, Auge=mit｜CC BY-SA 4.0'
def duel(F,t):
    put(F,'strat',290,1060,760,-8,bk(t/.4));put(F,'jm1',800,1060,860,6,bk((t-.1)/.4) if t>.1 else .01)
    tagp(F,t-1.6,'$275','Stratocaster',300,800,TEAL,.8);tagp(F,t-.3,'$329','Jazzmaster',830,760,RED,.8)
def punk(F,t):
    g=C(F);q=g.c
    for i in range(3):
        a=.3*math.sin(t*2.2+i*2);x=160+i*380;q.new_path();q.move_to(x,200);q.line_to(x+900*math.sin(a)-150,1250);q.line_to(x+900*math.sin(a)+150,1250);q.close_path();g.col((A,CRM,TEAL)[i],.2);q.fill()
    b=abs(math.sin(t*7));put(F,'jm1',560,1060-50*b,900,14*math.sin(t*3.5),1+.03*b)
    g=C(F);q=g.c
    for s in(-1,1):
        q.save();q.translate(540+s*380,820);q.rotate(s*.15+.1*math.sin(t*12));q.scale(s*1.1,1.1);q.new_path()
        for j,(x,y) in enumerate(((0,-170),(70,-20),(20,-20),(80,170),(-50,20),(6,20))):(q.move_to if j==0 else q.line_to)(x,y)
        q.close_path();g.col(A,.35+.65*(math.sin(t*9+s)>0));q.fill();q.restore()
G74=[(0,shot(RED,[('jm1',690,1090,860,8,0,'pop')],H('做給\n爵士樂手','',y=430,mx=150,**W),NJ,rays=.12,post=lambda F,t:stamp(F,t-3.2,'被搶走了',420,980,110,-.18))),
(5.74,shot(PAP,(),H('名字就寫明','','1958',y=535,mx=165),'文字為示意',pre=names)),
(11.74,shot(TEAL,[('jm1',330,1050,960,-7,0,'U')],H('最貴的電吉他','Fender 當年的定價',y=430,mx=150,**W),NJ,dots=.14,post=lambda F,t:tagp(F,t-2.1,'$329','1958 年，美元',800,880))),
(16.0,shot(A,(),H('比一比','',y=430,mx=175),'1954 年 Stratocaster｜John Seb Barber｜CC BY 2.0　'+NJ,pre=duel,rays=.12)),
(19.66,shot(INK,(),H('爵士樂手不買單','',y=430,mx=135,**W),NJ,pre=nope('jm1'),dots=0)),
(24.44,shot(A,(),H('衝浪樂團愛上它','The Ventures 就是其中之一',y=430,mx=135),NJ+'　海浪為示意',pre=lambda F,t:wave(F,t,1010,'jm1',560),rays=.13)),
(28.64,shot(PAP,(),H('二手很便宜','窮樂手也買得起',y=430,mx=165),NJ,pre=tilegrid('jm1',330),post=lambda F,t:stamp(F,t-2.0,'二手出清',540,1000,100,-.12))),
(33.22,shot(RED,(),H('龐克站上舞台','Tom Verlaine，紐約 Television',y=430,mx=150,**W),NJ,pre=punk,dots=0)),
(38.68,shot(TEAL,[('jm1',690,1110,840,10,0,'pop')],H('它本來是\n給誰的？','',y=430,mx=145,**W),NJ,rays=.12,post=lambda F,t:star(F,t+.5,[(300,900,64),(890,760,52),(360,1130,44)])))]
def fin75(F,t):spin(F,t,'gold',370,1000,680,38);put(F,'cb1',760,1090+900*(1-ea((t-.5)/.5)),900,2,1,1 if t>.5 else 0)
G75=[(0,shot(INK,(),H('正在飛出\n太陽系','',y=430,mx=145,**W),'航海家模型｜NASA｜公有領域　軌道為示意',pre=lambda F,t:orbit(F,t,'voy',470),dots=0)),
(4.42,shot(TEAL,(),H('兩艘太空船','航海家號，Voyager','1977',y=535,mx=165,**W),'發射為示意動畫',pre=lambda F,t:launch(F,t,None),dots=.12)),
(9.62,shot(RED,(),H('鍍金的唱片','寫給外星人聽的',y=430,mx=165,**W),'〈The Sounds of Earth〉金唱片｜NASA｜公有領域',pre=lambda F,t:spin(F,t,'gold',560,1010,800),rays=.1)),
(15.14,shot(PAP,(),H('選曲小組','天文學家卡爾．薩根主持',y=430,mx=175),'示意動畫',pre=lambda F,t:count(F,max(0,t-2.2)*1.35))),
(21.84,shot(TEAL,(),H('有人反對搖滾','',y=430,mx=150,**W),'對話為大意',pre=bubbles,dots=.14)),
(29.98,shot(A,[('cb2',560,1090,1100,0,0,'U')],H('最後入選的是','Chuck Berry〈Johnny B. Goode〉',y=430,mx=150),'Chuck Berry，1976 年｜V. K. Hietanen｜CC BY 4.0',rays=.14)),
(34.32,shot(INK,(),H('進入星際空間','航海家一號','2012',y=535,mx=150,**W),'航海家模型｜NASA｜公有領域　邊界為示意',pre=lambda F,t:boundary(F,t,'voy'),dots=0)),
(40.12,shot(RED,(),H('它飛得\n比誰都遠','',y=430,mx=145,**W),'NASA｜公有領域　Chuck Berry，1987 年｜Roland Godefroy｜CC BY-SA 3.0',pre=fin75,rays=.12))]
NS='Carlos Santana，1978 年｜Chris Hakkens｜CC BY-SA 2.0';NP='吉他為示意圖'
def belt(F,t):
    g=C(F);q=g.c;g.rect(0,1130,1080,60,INK,1);o=(t*230)%300
    for i in range(-1,5):
        x=i*300+o;put(F,'proto',x,880+6*math.sin(t*8+i),500,0,1,1,6)
    g=C(F);q=g.c
    for i in range(10):
        x=60+i*120;g.dot(x,1160,24,CRM,1);q.new_path();a=t*4;q.move_to(x,1160);q.line_to(x+20*math.cos(a),1160+20*math.sin(a));g.col(INK,1);q.set_line_width(6);q.stroke()
def order(F,t):
    g=C(F);q=g.c;q.new_path();q.move_to(480,250);q.line_to(600,250);q.line_to(860,1920);q.line_to(200,1920);q.close_path();g.col(A,.3);q.fill()
    put(F,'proto',360,1010,920,-7+2*math.sin(t*2),bk(t/.45));p=ea((t-2.6)/.4)
    if p>0:
        g=C(F);q=g.c;q.save();q.translate(790+500*(1-p),900);q.rotate(.06);g.rect(-185,-240,380,490,CRM,1,6);g.tx('訂單',0,-150,84,INK,BK,al=.5);g.tx('吉他 × 1',0,-40,56,INK,TM,al=.5)
        for i in range(2):g.rect(-140,20+i*50,280,7,INK,.25)
        q.new_path();q.move_to(-130,190);k=cl((t-3.3)/.8);g.col(RED,1);q.set_line_width(9)
        for i in range(int(40*k)):q.line_to(-130+i*6.6,180+26*math.sin(i*.9)*math.cos(i*.23))
        q.stroke();q.restore()
G76=[(0,shot(RED,[('san1',680,1130,900,0,0,'R'),('proto',210,1070,760,-10,1.6,'L')],H('跑去後台\n堵偶像','',y=430,mx=150,**W),NS+'　'+NP,rays=.12,post=lambda F,t:stamp(F,t-4.3,'帶回訂單',480,1110,96,-.12))),
(6.02,shot(PAP,(),H('做琴抵學分','Paul Reed Smith，大學時',y=430,mx=165),NP,pre=lambda F,t:desk(F,t,'proto'))),
(12.52,shot(TEAL,(),H('小工作室','美國馬里蘭州',y=430,mx=180,**W),'示意動畫',pre=lambda F,t:shop(F,t,'proto'),dots=.12)),
(16.54,shot(A,(),H('把琴送進後台','他最常用的推銷法',y=430,mx=150),'示意動畫',pre=lambda F,t:back(F,t,'proto'),rays=.1)),
(22.24,shot(TEAL,[('san0',560,1190,1060,0,1.2,'U')],H('見到山塔那','那年他 24 歲','1980',y=535,mx=165,**W),NS,rays=.12)),
(28.48,shot(INK,(),H('當場訂一把','桃花心木原型琴',y=430,mx=165,**W),NP,pre=order,dots=0)),
(33.28,shot(PAP,(),H('親手交貨','那年 11 月',y=430,mx=175),'示意動畫',pre=cal)),
(38.56,shot(RED,(),H('成立 PRS','山塔那成了代言人','1985',y=535,mx=175,**W),'示意動畫',pre=belt,dots=0)),
(44.08,shot(A,[('san1',690,1080,940,0,0,'R'),('proto',230,1090,780,-9,.5,'pop')],H('從後台\n開始的','',y=430,mx=150),NS+'　'+NP,rays=.14))]
S={'g74':G74,'g75':G75,'g76':G76}.get(EPX);DU={'g74':46.266667,'g75':47.133333,'g76':52.}[EPX]
if __name__=='__main__' and S:render('x',A,S,CAP[EPX],f'/tmp/w/{EPX}.mp4',f'/tmp/w/out_{EPX}p.mp4','THE GUITAR STORY 101',DU,stills=f'/tmp/w/st_{EPX}p.jpg' if ST else None)
