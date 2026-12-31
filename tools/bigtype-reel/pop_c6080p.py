"""咖啡 ep60、ep80 剪貼動畫版。python3 c6080p.py c60|c80 [s]"""
import sys,json
_e=sys.argv[1];_s=sys.argv[2:];sys.argv=['x','none'];sys.path.insert(0,'/tmp/vv')
exec(open('/tmp/vv/g7476p.py').read().split("NJ='Jazzmaster")[0].replace("EPX=sys.argv[1];ST=len(sys.argv)>2;","").replace("from caps_g4 import CAP","from caps_c4 import CAP"))
import pop as _pp
_f=_pp.fin;fin=lambda fn,**k:_f(fn,name='COFFEE 101');_pp.fin=fin
EPX=_e;ST=bool(_s);S_='/tmp/w/seg/';BRN=hx('#5A3420');COF=hx('#C8553D');CAN,CAN2,BOWL,TOW='c60_can_0','can2','c60_bowl_0','c60_tow_1'
MM=json.load(open('/tmp/w/meta.json'))
z=cv2.imread(S_+'c60_can_1.png',-1);h=z.shape[0];z[int(h*.785):,:,3]=0;cv2.imwrite(S_+'can2.png',z)
def rectcut(k,i,n,c):
    im=cv2.imread(MM[k][i]['file']);h,w=im.shape[:2];im=im[int(c[1]*h):int(c[3]*h),int(c[0]*w):int(c[2]*w)];cv2.imwrite(S_+n+'.png',np.dstack([im,np.full(im.shape[:2],255,np.uint8)]))
rectcut('c80_bk',0,'book',(.035,.02,.97,.985));rectcut('c80_bk',1,'page',(.02,.02,.96,.98))
im=cv2.imread(MM['c80_cl'][0]['file']);im=cv2.resize(im,(900,int(900*im.shape[0]/im.shape[1])));im=cv2.copyMakeBorder(im,28,80,28,28,cv2.BORDER_CONSTANT,value=(228,238,244));cv2.imwrite(S_+'claus.png',np.dstack([im,np.full(im.shape[:2],255,np.uint8)]))
def poly(q,P):
    q.new_path()
    for i,p in enumerate(P):(q.move_to if i==0 else q.line_to)(*p)
    q.close_path()
def arrow(g,q,x0,y0,x1,y1,p,c=INK,w=16):
    if p<=0:return
    x,y=x0+(x1-x0)*p,y0+(y1-y0)*p;a=math.atan2(y1-y0,x1-x0);q.new_path();q.move_to(x0,y0);q.line_to(x,y);g.col(c,1);q.set_line_width(w);q.stroke()
    poly(q,[(x+34*math.cos(a),y+34*math.sin(a)),(x+30*math.cos(a+2.2),y+30*math.sin(a+2.2)),(x+30*math.cos(a-2.2),y+30*math.sin(a-2.2))]);g.col(c,1);q.fill()
def flask(g,q,x,y,s,lv,c,t,goo=0):
    q.save();q.translate(x,y);q.scale(s,s);P=[(-46,-250),(-46,-90),(-190,170),(190,170),(46,-90),(46,-250)];poly(q,P);g.col(CRM,.35);q.fill();q.save();poly(q,P);q.clip()
    top=170-lv*330;q.new_path();q.move_to(-220,200)
    for i in range(-22,23):q.line_to(i*10,top+(9*math.sin(i*.6+t*5)))
    q.line_to(220,200);q.close_path();g.col(c,1);q.fill()
    for i in range(9):v=(t*(.7 if not goo else .2)+i/9)%1;g.dot(-110+i*27,165-v*lv*320,8+i%3*5,CRM,.5*(1-v))
    q.restore();poly(q,P);g.col(INK,1);q.set_line_width(12);q.set_line_join(1);q.stroke();g.rect(-66,-270,132,26,INK,1,8);q.restore()
def lab(F,t):
    g=C(F);q=g.c;g.rect(0,1170,1080,60,INK,1);flask(g,q,330,980,1.05*bk(t/.4),.55,hx('#8FAE5D'),t);flask(g,q,760,1010,.85*bk((t-.25)/.4) if t>.25 else .01,.45,BRN,t+1)
    for i in range(5):
        v=(t*.5+i/5)%1;g.dot(330+30*math.sin(v*6+i),700-170*v,16+26*v,CRM,.4*(1-v))
def teatocof(F,t):
    put(F,BOWL,250,960,330,0,bk(t/.4));g=C(F);q=g.c;arrow(g,q,440,960,610,960,ea((t-1.1)/.6));put(F,CAN,820,960,520,4,bk((t-1.9)/.45) if t>1.9 else .01,1 if t>1.9 else 0);g=C(F)
    g.tx('茶粉',250,740,60,INK,BK,al=.5);g.tx('咖啡？',820,690,64,COF,BK,al=.5,a=cl((t-2.1)*4))
def goo(F,t):
    g=C(F);q=g.c;m=ea((t-1.6)/1.4);c=tuple(np.array(BRN[:3])*(1-m)+np.array(hx('#8B7A35')[:3])*m);flask(g,q,540,950,1.15,.5,c,t*(1-.7*m),1)
    if t<2.2:
        for i in range(4):
            v=(t*1.3-i*.22);
            if 0<v<1:g.dot(540,560+300*v,20,A,1)
    if t>2.6:
        k=ea((t-2.6)/.6)
        for i in range(6):x=400+i*56;L=(70+40*math.sin(i*2))*k;q.new_path();q.move_to(x,1135);q.line_to(x,1135+L);g.col(c,1);q.set_line_width(26);q.set_line_cap(1);q.stroke()
        stamp(F,t-3.0,'很快就壞',760,760,92,.14)
def steps(F,t):
    g=C(F);q=g.c;D=[(2.4,'1','油先分出來'),(4.8,'2','乾成硬塊'),(6.4,'3','油再加回去')]
    for i,(d,n,s) in enumerate(D):
        y=720+i*165;on=t>d;k=bk((t-d)/.4) if on else 1;g.rect(110,y-68,860,138,CRM if on else INK,1 if on else .14,18)
        if not on:g.tx(n,180,y+26,80,INK,AN,al=.5,a=.4);continue
        g.dot(185,y,50*k,COF,1);g.tx(n,185,y+25,70,CRM,AN,al=.5);g.tx(s,265,y+22,66,INK,BK);u=t-d
        if i==0:
            for j in range(5):g.dot(790+j*32,y-22*abs(math.sin(u*4+j)),15,A,1)
        elif i==1:
            for j in range(4):q.save();q.translate(790+j*42,y+4);q.rotate(j*.5+.1*math.sin(u*5));g.rect(-19,-19,38,38,BRN,1,4);q.restore()
        else:
            for j in range(4):q.save();q.translate(790+j*42,y+14);q.rotate(j*.5);g.rect(-19,-19,38,38,BRN,1,4);q.restore();v=(u*1.2+j*.2)%1;g.dot(790+j*42,y-60+60*v,11,A,1-v*.4)
def expo(F,t):
    put(F,TOW,560,960+700*(1-ea(t/.7)),800,0);g=C(F)
    for i in range(46):
        a=abs(math.sin(t*3+i*1.7));x=560+(-1)**i*(20+(i*37)%90)*(.35+(i%12)/14);y=640+(i%12)*46
        if t>.8:g.dot(x,y,9*a,hx('#FFE9A8'),a)
    if t>2.1:
        for i in range(8):
            d=2.1+i*.13;k=bk((t-d)/.3) if t>d else 0
            if not k:continue
            x=95+i*127;y=1130-12*abs(math.sin(t*4+i));q=g.c;q.save();q.translate(x,y);q.scale(k,k);poly(q,[(-44,-40),(44,-40),(34,46),(-34,46)]);g.col(CRM,1);q.fill();q.save();q.scale(1,.3);g.dot(0,-133,42,BRN,1);q.restore();q.new_path();q.arc(48,-2,20,-1.5,1.5);g.col(CRM,1);q.set_line_width(9);q.stroke();q.restore()
def patent(F,t):
    g=C(F);q=g.c;q.save();q.translate(320,900);q.rotate(-.06);g.rect(-190,-250,390,520,INK,.3,6);g.rect(-200,-260,390,520,CRM,1,6);g.tx('U.S. PATENT',-5,-180,54,INK,AN,al=.5);g.tx('735,777',-5,-90,84,COF,AN,al=.5)
    for i in range(6):g.rect(-160,-40+i*44,310 if i%3 else 230,8,INK,.25)
    q.restore();stamp(F,t-.7,'核准',330,1060,100,-.2,TEAL)
    g=C(F);q=g.c;p=cl((t-1.6)/1.8);g.rect(600,680,6,440,INK,1);g.rect(600,1115,400,6,INK,1);q.new_path()
    for i in range(int(40*p)+1):x=606+i*9.6;y=1090-14*abs(math.sin(i*.7))-(i<8)*i*6-(i>=8)*max(0,48-(i-8)*4);(q.move_to if i==0 else q.line_to)(x,y)
    g.col(COF,1);q.set_line_width(14);q.stroke();g.tx('銷量（示意）',800,740,38,INK,TM,al=.5)
def back90(F,t):
    g=C(F);q=g.c;o=ea((t-.7)/1.5)*11;g.rect(0,945,1080,10,CRM,1)
    for y in range(1886,1906):
        x=540+(y-1901+o)*110
        if -60<x<1140:g.rect(x-4,915 if y%5 else 890,8,70 if y%5 else 120,CRM,1);(g.tx(str(y),x,1060,46,CRM,AN,al=.5) if y in(1890,1895,1901) else None)
    poly(q,[(540,880),(500,810),(580,810)]);g.col(A,1);q.fill();g.tx(str(1901-int(round(o))),540,780,190,A,AN,al=.5)
    if t>2.6:g.tx('David Strang',540,1150,64,CRM,AN,al=.5,a=cl((t-2.6)*3))
def dry(F,t):
    g=C(F);q=g.c;x=330;p=ea(cl((t-2.6)/2.0));poly(q,[(x-170,700),(x+170,700),(x+130,1130),(x-130,1130)]);g.col(CRM,1);q.fill();q.save();poly(q,[(x-150,720),(x+150,720),(x+116,1112),(x-116,1112)]);q.clip();g.rect(x-170,760+290*p,340,400,BRN,1);q.restore()
    if p>0:
        for i in range(9):v=(t*.9+i/9)%1;g.dot(x-110+i*28,740-190*v,12+10*v,SKYB,.9*(1-v))
    arrow(g,q,540,920,650,920,ea((t-3.4)/.4),CRM)
    for i in range(int(60*ea((t-3.7)/.8))):r=(i*61)%150;a=i*2.4;g.dot(840+r*math.cos(a),1100-abs(math.sin(i))*(150-r)*.9,13,BRN,1)
    g.tx('水',330,560+0,1,CRM) if 0 else None;g.tx('拿掉水',330,1180,1,CRM) if 0 else None;g.tx('水',x+0,650,64,SKYB,BK,al=.5,a=cl((t-2.6)*3));g.tx('即溶粉',840,1180-250,60,CRM,BK,al=.5,a=cl((t-4)*3))
SKYB=hx('#A9D4E8')
def aroma(F,t,catch=False):
    g=C(F);q=g.c;put(F,CAN2,540,1030,560,0)
    g=C(F);q=g.c
    for i in range(16):
        v=(t*.45+i/16)%1;s=(-1)**i;x=540+s*(30+330*v*abs(math.sin(i*1.3)))+20*math.sin(t*3+i);y=760-250*v+(i%4)*26;q.save();q.translate(x,y);q.rotate(s*.5);q.new_path();q.move_to(0,-26);q.curve_to(24,4,18,24,0,24);q.curve_to(-18,24,-24,4,0,-26);g.col(A if i%3 else CRM,1-v);q.fill();q.restore()
def giveback(F,t):
    put(F,CAN,760,980,560,0,bk(t/.4));g=C(F);q=g.c;x,y=270,960
    g.rect(x-120,y-170,240,360,CRM,.45,40);g.rect(x-100,y-215,200,54,INK,1,12);q.new_path();n=10;rel=cl((t-2.9)/1.6)
    for i in range(n):
        inn=cl((t-.6-i*.12)/.5)
        if inn<=0:continue
        x0,y0=x-70+(i%4)*46,y+130-(i//4)*70+8*math.sin(t*3+i)
        r=cl(rel*1.8-i*.08);X=x0+(760-x0)*r;Y=(y0-420*(1-ea(inn)))+(660-y0)*r-260*math.sin(math.pi*r);
        if r<1:g.dot(X,Y,21,COF,1);g.dot(X-6,Y-6,6,CRM,.8)
    g.tx('先收',x,1200-20,1,INK) if 0 else None;g.tx('先收起來',x,700,52,INK,BK,al=.5,a=cl((t-.9)*3));g.tx('再還回去',560,640,52,COF,BK,al=.5,a=cl((t-3)*3))
NC='約 1910 年咖啡罐｜Missouri Historical Society｜公有領域'
C60=[(0,shot(COF,[(BOWL,300,900,330,-4,0,'pop'),(CAN,770,980,600,5,1.0,'R')],H('先做茶\n才做咖啡','',y=430,mx=150,**W),'樂燒茶碗，約 1750 年｜The Met｜CC0　'+NC,rays=.12)),
(3.82,shot(TEAL,(),H('芝加哥化學家','加藤サトリ，Satori Kato',y=430,mx=155,**W),'示意動畫',pre=lab,dots=.14)),
(8.64,shot(PAP,(),H('換成咖啡行嗎','美國咖啡商找上他',y=430,mx=150),'The Met｜CC0　Missouri Historical Society｜公有領域',pre=teatocof)),
(13.48,shot(INK,(),H('變成黏膏','油一混進去就完了',y=430,mx=175,**W),'示意動畫',pre=goo,dots=0)),
(18.78,shot(A,(),H('他的做法','4 月申請專利','1901',y=535,mx=175),'示意動畫',pre=steps,rays=.1)),
(27.06,shot(TEAL,(),H('免費試喝','水牛城泛美博覽會',y=430,mx=180,**W),'博覽會電塔，1901 年｜C. D. Arnold｜公有領域',pre=expo,rays=.1)),
(32.1,shot(PAP,(),H('沒賣起來','','1903',y=535,mx=180),'示意，曲線不是實際數字',pre=patent)),
(36.06,shot(INK,(),H('還有人更早','紐西蘭，1890 年',y=430,mx=165,**W),'示意動畫',pre=back90,dots=0)),
(41.42,shot(COF,(),H('煮好再拿掉水','專業點',y=430,mx=150,**W),'示意動畫',pre=dry,dots=.12)),
(46.32,shot(TEAL,(),H('香氣最會跑','藏在會揮發的油裡',y=430,mx=160,**W),'1904 年咖啡罐｜Missouri Historical Society｜公有領域',pre=aroma,rays=.1)),
(50.98,shot(A,(),H('先收再還','加藤的關鍵',y=430,mx=180),NC,pre=giveback,rays=.13))]
def seal(F,t,x,y,r,rot=0):
    if t<0:return
    g=C(F);q=g.c;k=bk(t/.4);q.save();q.translate(x,y);q.rotate(rot+.05*math.sin(t*2));q.scale(max(.02,k),max(.02,k))
    for i in range(20):q.save();q.rotate(i*math.pi/10);g.dot(0,-r,r*.17,TEAL,1);q.restore()
    g.dot(0,0,r,TEAL,1);q.new_path();q.arc(0,0,r*.84,0,7);g.col(CRM,1);q.set_line_width(r*.05);q.stroke();g.tx('公平',0,-r*.04,r*.52,CRM,BK,al=.5);g.tx('貿易',0,r*.52,r*.52,CRM,BK,al=.5);q.restore()
def bag(F,t,x,y,s=1,sl=True,c=BRN):
    g=C(F);q=g.c;k=bk(t/.4)*s if t>0 else 0
    if k<=0:return
    q.save();q.translate(x,y);q.scale(k,k);poly(q,[(-150,-230),(150,-230),(175,250),(-175,250)]);g.col(c,1);q.fill();g.rect(-156,-262,312,46,INK,1,6);g.rect(-110,-150,220,70,CRM,1,6);g.tx('咖啡',0,-94,56,INK,BK,al=.5);q.restore()
    if sl:seal(F,t-.35,x,y+70*s,88*s)
def java(F,t):
    g=C(F);q=g.c;p=cl((t-1.4)/1.8)
    for r in range(3):
        for i in range(8):
            x=90+i*130;y=760+r*120;k=(i+r*8)/24;cof=p*1.25>k+.1
            if cof:
                q.new_path();q.move_to(x,y+46);q.line_to(x,y-30);g.col(hx('#6B4A2A'),1);q.set_line_width(10);q.stroke()
                for a in(-1,1):
                    for j in range(2):q.save();q.translate(x,y-10+j*24);q.rotate(a*.9);q.scale(1,.42);g.dot(a*0,-0,0,INK,0);g.dot(a*30,0,30,hx('#3F7A4A'),1);q.restore()
                for a in(-14,12,0):g.dot(x+a,y-24+abs(a),9,COF,1)
            else:
                for a in(-2,-1,0,1,2):q.new_path();q.move_to(x,y+46);q.curve_to(x+a*4,y+10,x+a*9,y-14,x+a*15+4*math.sin(t*3+i),y-40);g.col(hx('#D9C25A'),1);q.set_line_width(7);q.stroke()
    lv=1-cl((t-1.9)/1.8);q.save();q.translate(870,1120);q.new_path();q.arc(0,0,110,0,3.1416);q.close_path();g.col(CRM,1);q.fill();q.save();q.scale(1,.35);g.dot(0,0,110,hx('#CFC3A2'),1);q.restore()
    if lv>.03:q.new_path();q.arc(0,0,92*lv,3.1416,0);q.close_path();g.col((1,1,1),1);q.fill()
    q.restore();g.tx('飯碗' if lv>.05 else '空了',700,1160,64,CRM if lv>.05 else COF,BK,al=.5)
def letter(F,t):
    g=C(F);q=g.c;P0=(210,1090);P1=(850,740);g.dot(*P0,20,INK,1);g.tx('瓦哈卡',P0[0],P0[1]+85,60,INK,BK,al=.5);g.dot(*P1,20,INK,1);g.tx('荷蘭',P1[0],P1[1]+150,60,INK,BK,al=.5);p=ea(cl((t-1.2)/2.6))
    f=lambda u:((1-u)**2*P0[0]+2*u*(1-u)*330+u*u*P1[0],(1-u)**2*P0[1]+2*u*(1-u)*600+u*u*P1[1])
    for i in range(30):
        if i/29<=p:g.dot(*f(i/29),8,COF,1)
    x,y=f(p);q.save();q.translate(x,y);q.rotate(-.35+.12*math.sin(t*6));g.rect(-85,-58,170,116,CRM,1,6);q.new_path();q.move_to(-85,-58);q.line_to(0,16);q.line_to(85,-58);g.col(INK,1);q.set_line_width(7);q.stroke();q.new_path();q.rectangle(-85,-58,170,116);q.stroke();q.restore()
def say(F,t):
    g=C(F);q=g.c
    for d,y,s,c,tc in((.8,760,'我們不需要施捨',INK,CRM),(2.45,1000,'我們不是乞丐',CRM,COF)):
        if t<d:continue
        k=bk((t-d)/.35);q.save();q.translate(540,y);q.rotate(-.03 if y<900 else .025);q.scale(k,k);g.rect(-430,-105,860,210,c,1,40);g.tx(s,0,36,104,tc,BK,al=.5);q.restore()
def make(F,t):
    g=C(F);q=g.c;p=cl((t-.2)/2.6);q.new_path();q.arc(540,910,215,-1.57,-1.57+6.283*p);g.col(TEAL,1);q.set_line_width(16);q.set_dash([26,16]);q.stroke();q.set_dash([]);a=-1.57+6.283*p
    if p<1:q.save();q.translate(540+215*math.cos(a),910+215*math.sin(a));q.rotate(.6);g.rect(-13,-190,26,150,A,1,4);poly(q,[(-13,-40),(13,-40),(0,0)]);g.col(INK,1);q.fill();q.restore()
    seal(F,t-3.1,540,910,215,-.08)
def shelf(F,t):
    g=C(F);q=g.c
    for r in(0,1):
        y=860+r*330;g.rect(0,y,1080,26,INK,1)
        for i in range(5):bag(F,t-.1-i*.12-r*.3,120+i*210,y-118,.44,(i+r*5)%5==2 or t>2.6,(BRN,hx('#7A2E22'),hx('#33413A'))[(i+r)%3])
    if t>3.3:put(F,'claus',560,960,480,-4,bk((t-3.3)/.4),1,0)
def p65(F,t):
    g=C(F);n=int(65*ea((t-.9)/1.6))
    for i in range(100):
        x=130+(i%10)*66;y=655+(i//10)*55;c=TEAL if i<n else INK;a=1 if i<n else .2;g.dot(x,y-11,11,c,a);g.rect(x-13,y+3,26,26,c,a,10)
    g.tx(f'{n}%',890,960,170,COF,AN,al=.5)
def floor(F,t,crash=False):
    g=C(F);q=g.c;g.rect(110,650,8,500,CRM,1);g.rect(110,1145,870,8,CRM,1);p=cl(t/2.0);fy=930
    f=lambda u:(790+60*math.sin(u*9)+40*math.sin(u*23)+(300*ea(cl((u-.45)/.4)) if crash else 90*u))
    q.new_path()
    for i in range(int(100*p)+1):u=i/100;(q.move_to if i==0 else q.line_to)(120+u*850,f(u))
    g.col(SKYB,1);q.set_line_width(12);q.stroke();k=ea((t-(1.0 if not crash else 0))/.5);q.new_path();q.move_to(120,fy);q.line_to(120+850*k,fy);g.col(A,1);q.set_line_width(18);q.stroke();g.tx('底價',900,fy-28,64,A,BK,al=.5,a=k);g.tx('市價',200,f(0)-60,50,SKYB,BK,al=.5,a=cl(t*3))
    if crash and t>1.2:q.new_path();q.arc(540,fy-6,26,0,7);arrow(g,q,900,1090,900,960,ea((t-1.2)/.4),CRM,14)
def last(F,t):
    put(F,'book',290,960,640,-8,bk(t/.4));g=C(F);q=g.c;arrow(g,q,500,960,600,960,ea((t-1.2)/.4));bag(F,t-1.6,810,940,1.0)
NB='《Max Havelaar》1860 年初版｜Enkidu1947｜公有領域'
C80=[(0,shot(COF,[('book',660,1010,800,7,1.6,'R')],H('標章的名字\n來自小說','',y=430,mx=145,**W),NB+'　標章為示意',rays=.12,post=lambda F,t:seal(F,t-.1,270,960,180,-.12))),
(6.58,shot(TEAL,[('book',800,1020,600,8,.3,'R'),('c80_mul_0',340,1130,980,0,0,'L')],H('MAX HAVELAAR','荷蘭作家 Multatuli','1860',y=535,mx=165,**W),'Multatuli，1864 年｜César Mitkiewicz｜公有領域　'+NB,rays=.1)),
(11.42,shot(INK,(),H('種到餓肚子','荷蘭統治下的爪哇',y=430,mx=165,**W),'示意動畫',pre=java,dots=0)),
(16.16,shot(A,(),H('遠方求助','墨西哥合作社 UCIRI',y=430,mx=180),'路線為示意',pre=letter,rays=.1)),
(21.28,shot(COF,(),H('他們說','',y=430,mx=180,**W),'大意',pre=say,dots=.12)),
(25.56,shot(PAP,(),H('做一張標章','van der Hoff 與 Roozen',y=430,mx=165),'標章為示意',pre=make)),
(30.16,shot(TEAL,(),H('進了超市','11 月 15 日','1988',y=535,mx=180,**W),'荷蘭親王收到標章咖啡，1988 年｜Rob Croes, Anefo｜CC0',pre=shelf,dots=0)),
(35.56,shot(A,(),H('六成五聽過','隔年初的荷蘭',y=430,mx=165),'示意動畫',pre=p65,rays=.08)),
(39.16,shot(INK,(),H('最低保證價','專業點',y=430,mx=165,**W),'示意，曲線不是實際價格',pre=floor,dots=0)),
(43.0,shot(PAP,(),H('每磅 2 美元','2026 年 12 月起，水洗阿拉比卡',y=430,mx=160),'公平貿易底價與社區津貼',pre=lambda F,t:(bag(F,t,300,930,1.0),tagp(F,t-1.9,'$2.00','每磅底價',770,800,COF,.82),tagp(F,t-4.6,'+20¢','社區津貼',790,1085,TEAL,.55)))),
(49.84,shot(INK,(),H('再低也照收','',y=430,mx=165,**W),'示意，曲線不是實際價格',pre=lambda F,t:floor(F,t*1.3,True),dots=0)),
(52.06,shot(COF,(),H('小說主角\n變成保證','',y=430,mx=150,**W),NB+'　標章為示意',pre=last,rays=.12))]
S={'c60':C60,'c80':C80}[EPX];DU={'c60':57.666667,'c80':58.166667}[EPX];NN={'c60':'q_ep60','c80':'q_ep80'}[EPX]
if __name__=='__main__':render('x',COF,S,CAP[EPX],f'/tmp/w/{NN}.mp4',f'/tmp/w/out_{EPX}p.mp4','COFFEE 101',DU,stills=f'/tmp/w/st_{EPX}p.jpg' if ST else None)
