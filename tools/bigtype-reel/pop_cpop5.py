"""咖啡 tp18、ep59、ep81、tp19、ep61 剪貼動畫版。python3 cpop5.py t18|c59|c81|t19|c61 [s]"""
import sys
_E5=sys.argv[1];_S5=sys.argv[2:];sys.argv=['x','c60']
exec(open('/tmp/vv/c6080p.py').read().split("C60=[(0,")[0])
from caps_c5 import CAP
import os
EPX=_E5;ST=bool(_S5);GRN=hx('#7C9A4E');DRK=hx('#3A2418');WD=hx('#8A5A33')
def mk(k,i,n,c=(0,0,1,1),w=900,b=26):
    if k not in MM or len(MM[k])<=i:return False
    im=cv2.imread(MM[k][i]['file']);h,W0=im.shape[:2];im=im[int(c[1]*h):int(c[3]*h),int(c[0]*W0):int(c[2]*W0)];im=cv2.resize(im,(w,int(w*im.shape[0]/im.shape[1])),interpolation=3)
    if b:im=cv2.copyMakeBorder(im,b,b,b,b,cv2.BORDER_CONSTANT,value=(228,238,244))
    cv2.imwrite(S_+n+'.png',np.dstack([im,np.full(im.shape[:2],255,np.uint8)]));return True
mk('c61_ad',0,'n_gw',(.02,.01,.98,.99),b=0);mk('c59_ar',1,'n_wall');mk('c18_st',0,'n_st0');mk('c18_st',1,'n_st1');mk('c59_ar',0,'n_shelf')
def bean(q,g,x,y,r,rot=0,c=BRN,coat=0):
    q.save();q.translate(x,y);q.rotate(rot)
    if coat>0:q.save();q.scale(1,.72);g.dot(0,0,r*(1+.3*coat),CRM,.92);q.restore()
    q.save();q.scale(1,.68);g.dot(0,0,r,c,1);q.restore();q.new_path();q.move_to(-r*.85,0);q.curve_to(-r*.3,-r*.3,r*.3,r*.3,r*.85,0);g.col(INK,.55);q.set_line_width(max(2,r*.11));q.stroke();q.restore()
def mixc(a,b,m):return tuple(np.array(a[:3])*(1-m)+np.array(b[:3])*m)
def steam(g,q,x,y,t,n=3,c=CRM,s=1.):
    for i in range(n):
        v=(t*.5+i/n)%1;q.new_path()
        for j in range(12):Y=y-j*13*s-60*v*s;X=x+(i-(n-1)/2)*52*s+16*s*math.sin(j*.6+t*3+i);(q.move_to if j==0 else q.line_to)(X,Y)
        g.col(c,.75*math.sin(math.pi*v));q.set_line_width(12*s);q.set_line_cap(1);q.stroke()
def cup(g,q,x,y,s=1.,c=CRM,liq=BRN,foam=None):
    q.save();q.translate(x,y);q.scale(s,s);q.new_path();q.arc(150,10,62,-1.5,1.6);g.col(c,1);q.set_line_width(28);q.stroke();q.new_path();q.move_to(-160,-90);q.line_to(160,-90);q.curve_to(150,60,110,120,60,130);q.line_to(-60,130);q.curve_to(-110,120,-150,60,-160,-90);g.col(c,1);q.fill();q.save();q.translate(0,-90);q.scale(1,.24);g.dot(0,0,160,c,1);g.dot(0,0,140,foam or liq,1);q.restore();q.save();q.translate(0,150);q.scale(1,.14);g.dot(0,0,220,c,1);q.restore();q.restore()
def tree(g,q,x,y,s,t,c=None):
    q.save();q.translate(x,y);q.scale(s,s);g.rect(-11,-30,22,130,hx('#6B4A2A'),1);a=8*math.sin(t*1.7+x)
    for dx,dy,r in((-46,-60,58),(46,-64,60),(0,-120,70),(0,-50,62)):g.dot(dx+a,dy,r,c or hx('#4E8B57'),1)
    q.restore()
def house(g,q,x,y,w,h,c,t=0):
    g.rect(x-w/2,y-h,w,h,c,1,4)
    for i in range(int(h//62)):
        for j in range(int(w//56)):g.rect(x-w/2+18+j*56,y-h+20+i*62,26,30,A if (i*3+j+int(x))%3 else CRM,1,3)
def plane(g,q,x,y,s,r=0):
    q.save();q.translate(x,y);q.rotate(r);q.scale(s,s);q.new_path();q.move_to(190,0);q.curve_to(170,-36,120,-36,60,-36);q.line_to(-150,-30);q.line_to(-190,-96);q.line_to(-228,-96);q.line_to(-206,-6);q.curve_to(-150,30,60,34,120,30);q.curve_to(170,26,186,14,190,0);g.col(CRM,1);q.fill();poly(q,[(40,0),(-70,120),(-112,120),(-50,0)]);g.col(COF,1);q.fill()
    for i in range(7):g.dot(-90+i*32,-12,7,INK,1)
    q.restore()
def bars(g,L,t,y0=1120,H_=440,w=190):
    n=len(L)
    for i,(v,lab_,val,c,d) in enumerate(L):
        x=540+(i-(n-1)/2)*(w+150);p=bk((t-d)/.6) if t>d else 0;h=max(0,H_*v*p);g.rect(x-w/2,y0-h,w,h,c,1,8);g.tx(lab_,x,y0+62,50,g._ink,BK,al=.5)
        if p>.1:g.tx(val,x,y0-h-24,74,c if c!=INK else INK,AN,al=.5)
def G(F,ink=INK):g=C(F);g._ink=ink;return g,g.c
# ── tp18 富錦街
def nomrt(F,t):
    put(F,'n_st0',560,930,540,-3+1.5*math.sin(t),bk(t/.4));g,q=G(F);k=bk((t-.5)/.4) if t>.5 else 0
    if k:
        q.save();q.translate(210,1060);q.rotate(-.12);q.scale(k,k);g.dot(0,0,118,CRM,1);g.dot(0,0,104,hx('#2B6CB0'),1);g.tx('捷運',0,26,74,CRM,BK,al=.5);p=ea((t-1)/.25);q.new_path();q.move_to(-80,-80);q.line_to(-80+160*p,-80+160*p);g.col(RED,p);q.set_line_width(24);q.stroke();q.restore()
    if t>2:
        for i in range(5):x=1150-((t-2)*330-i*130);(cup(g,q,x,1150-14*abs(math.sin(t*7+i)),.28,CRM) if x<1150 else None)
def loan(F,t):
    g,q=G(F);g.rect(0,1130,1080,70,GRN,1)
    for i in range(6):
        d=1.3+i*.28;p=bk((t-d)/.45) if t>d else 0
        if p>0:house(g,q,110+i*172,1132,132,(190,250,200,250,190,250)[i]*p,(COF,TEAL,WD)[i%3],t)
    for i in range(7):
        if t>2.8+i*.1:tree(g,q,30+i*172,1090,.5*bk((t-2.8-i*.1)/.3),t)
    tagp(F,t-.9,'$5M','美元貸款',800,800,COF,.72) if t<5.4 else stamp(F,t-5.6,'示範社區',560,790,104,-.06,COF)
def airport(F,t):
    g,q=G(F);g.rect(0,1130,1080,70,GRN,1)
    for i in range(5):house(g,q,120+i*210,1132,120,150,(COF,WD,TEAL)[i%3],t)
    plane(g,q,-200+1500*cl(t/5.2),740+40*math.sin(t),1.25,-.07);q=g.c;q.new_path();q.move_to(40,935);q.line_to(1040,935);g.col(INK,ea((t-1.5)/.4));q.set_line_width(8);q.set_dash([26,18]);q.stroke();q.set_dash([]);g.tx('高度、密度都有限制',540,915,1,INK) if 0 else None
def parks(F,t):
    g,q=G(F)
    for r in range(3):
        for c in range(8):
            i=r*8+c
            if i<22 and t>i*.06:tree(g,q,110+c*124,800+r*165,.62*bk((t-i*.06)/.35),t)
    stamp(F,t-2.0,'每人約 3 坪',560,960,100,-.06,TEAL)
def comp(F,t):
    g,q=G(F)
    for i in range(20*6):
        x=75+(i%20)*49;y=670+(i//20)*78;p=cl((t-i*.008)*5);hot=i%20<1 and t>3.0;g.rect(x,y,38,56,COF if hot else INK,p,5)
        for k in(0,1):g.rect(x+8+k*14,y+10,8,10,A if hot else CRM,p*.9)
    g.tx('約 4,500 家公司',300,1180,54,INK,BK,al=.5,a=cl((t-1.4)*3));g.tx('設計、影視 220 家',790,1180,54,COF,BK,al=.5,a=cl((t-3.5)*3))
def table(F,t,mv=False):
    g,q=G(F);n=25;y=980;dx=0
    g.rect(90,y-18,900,46,WD,1,8);g.rect(130,y+26,26,160,WD,1);g.rect(924,y+26,26,160,WD,1)
    for i in range(n):
        up=i%2==0;x=120+i*35;d=.3+i*.11;k=bk((t-d)/.3) if t>d else 0
        if k<=0:continue
        yy=(y-78 if up else y+98);c=(COF,TEAL,A,INK)[i%4];g.dot(x,yy-34*k,21*k,c,1);g.rect(x-21*k,yy-10,42*k,58*k,c,1,18)
    for i in range(6):cup(g,q,190+i*140,y-32,.13,CRM)
    g.tx(str(min(25,max(0,int((t-.3)/.11)+1))),540,800,170,A,AN,al=.5);g.tx('人',680,800,66,CRM,BK,al=.5)
def film_(F,t):
    g,q=G(F);put(F,'n_st1',540,930,470,2,1);g,q=G(F)
    for y in(660,1165):
        g.rect(0,y-34,1080,68,INK,1)
        for i in range(16):x=(i*84-t*120)%1344-84;g.rect(x,y-18,44,36,CRM,1,6)
    k=ea(cl((t-.3)/.25))*.0 if t<.3 else max(0,1-(t-.3)/.3);q.save();q.translate(230,800);q.rotate(-.1);g.rect(-130,-30,260,150,INK,1,10);g.tx('36',0,80,104,CRM,AN,al=.5);q.translate(-130,-34);q.rotate(-.5*k);g.rect(0,-46,260,44,INK,1,6);[poly(q,[(20+i*64,-46),(50+i*64,-46),(34+i*64,-2),(4+i*64,-2)]) or g.col(CRM,1) or q.fill() for i in range(4)];q.restore()
def flat(F,t):
    """小白 vs 拿鐵：杯子剖面"""
    g,q=G(F)
    for s,(x,nm,w,h,milk,fo) in enumerate(((290,'小白咖啡',230,250,.58,.05),(780,'拿鐵',260,420,.72,.14))):
        y=1120;k=cl((t-.3-s*.5)/1.6);g.rect(x-w/2-12,y-h-12,w+24,h+24,CRM,1,22);L=[(70/h,DRK),(milk,hx('#C79A6B')),(fo,(1,1,1))];yy=y
        for i,(fr,c) in enumerate(L):
            hh=h*fr*cl(k*3-i)*(.92);g.rect(x-w/2,yy-hh,w,hh,c,1);yy-=hh
        g.tx(nm,x,1190-4,56,CRM,BK,al=.5)
    if t>5:stamp(F,t-5.2,'奶泡薄',290,800,78,-.12,COF)
def move(F,t):
    g,q=G(F);g.rect(0,1000,1080,120,INK,1)
    for i in range(8):g.rect((i*170-t*0)%1360-60,1055,90,10,CRM,1)
    for i in range(3):tree(g,q,140+i*400,965,.8,t);tree(g,q,330+i*400,1195,.01,t)
    p=ea(cl((t-1.9)/1.2));x=300+460*p;y=930+230*p-120*math.sin(math.pi*p);g.rect(x-190,y-36,380,34,WD,1,6);g.rect(x-165,y-4,18,72,WD,1);g.rect(x+147,y-4,18,72,WD,1);[cup(g,q,x-110+i*110,y-44,.2,CRM) for i in range(3)]
    g.tx('對街',820,1000-60,60,INK,BK,al=.5,a=cl((t-2.6)*3))
def shade_(F,t):
    g,q=G(F)
    for i in range(9):g.dot(70+i*120,735+25*math.sin(i*2),130,hx('#4E8B57') if i%2 else hx('#3F7A4A'),1)
    for i in range(12):v=(t*.25+i/12)%1;q.save();q.translate((i*191)%1080+40*math.sin(v*9+i),740+470*v);q.rotate(v*8+i);q.scale(1,.45);g.dot(0,0,18,GRN,1-v);q.restore()
    cup(g,q,540,1010,1.05*bk(t/.5),CRM,BRN,(1,.96,.88));steam(g,q,540,880,t)
# ── ep59
def pan(F,t):
    g,q=G(F);m=cl(t/5);g.rect(0,1150,1080,50,INK,1)
    for i in range(9):h=50+30*math.sin(t*9+i*2);poly(q,[(330+i*48,1150),(354+i*48,1150-h),(378+i*48,1150)]);g.col(A if i%2 else COF,1);q.fill()
    a=-.05+.05*math.sin(t*5);q.save();q.translate(540,1030);q.rotate(a);g.rect(230,-26,360,36,INK,1,14);q.save();q.scale(1,.3);g.dot(0,0,290,INK,1);g.dot(0,-14,256,hx('#55504A'),1);q.restore()
    for i in range(20):
        r=(i*53)%210;an=i*2.4+t*.3;burn=i==7;c=mixc(GRN,BRN,cl(m*1.5-.1+(i%5)*.06)) if not burn else mixc(GRN,INK,cl(m*3-.6));jump=abs(math.sin(t*5+i*1.1))*(36 if not burn else 10);bean(q,g,r*math.cos(an),r*.3*math.sin(an)-18-jump,34,an,c)
    q.restore()
    if t>4.3:
        for i in range(5):v=(t*.6+i/5)%1;g.dot(520+50*math.sin(v*7+i),930-250*v,26+60*v,INK,.5*(1-v))
        stamp(F,t-5.6,'整鍋苦',800,800,96,.1)
def coat(F,t):
    g,q=G(F);k=ea(cl((t-1.3)/1.4));bean(q,g,540,880,225,-.25+.06*math.sin(t*2),BRN,k)
    for i in range(10):
        v=(t*.8+i/10)%1;x=120+i*95
        if t<2.8:g.rect(x,620+190*v,22,22,CRM,1-v,3)
    if k>.5:
        for i in range(8):a=i*.785+t*.4;r=300+18*math.sin(t*4+i);arrow(g,q,540+(r+95)*math.cos(a),930+.72*(r+95)*math.sin(a),540+(r+30)*math.cos(a),930+.72*(r+30)*math.sin(a),1,CRM,8) if 0 else star(F,t,[(540+290*math.cos(i*.785),880+185*math.sin(i*.785),38)])
    g,q=G(F);g.tx('蛋白＋糖',540,1180,70,CRM,BK,al=.5,a=cl((t-1.4)*3))
def crate(F,t):
    g,q=G(F);p=cl((t-2.3)/1.6);x=540+ (900*ea(p) if t>2 else 0);g.rect(0,1150,1080,8,INK,1)
    q.save();q.translate(x,0);g.rect(-270,860,540,290,WD,1,6)
    for i in range(4):g.rect(-270,860+i*74,540,7,INK,.5)
    g.tx('ARBUCKLES’',0,1030,92,CRM,AN,al=.5)
    q.restore()
    for i in range(14):
        d=i*.11;u=cl((t-d)/.4)
        if 0<u<1:g.rect(150+i*58,620+260*u*u,74,104,A if i%2 else CRM,1,6)
    g.tx(f'{int(100*cl(t/1.6))} 包',540,760,120,INK,BK,al=.5) if t<2.2 else None
    if t>2.2:arrow(g,q,260,780,820,780,ea((t-2.2)/.5),COF,26);g.tx('西部',540,720,72,COF,BK,al=.5)
def candy(F,t,lead=0):
    g,q=G(F);q.save();q.translate(540,930);q.rotate(-.5+.12*math.sin(t*3));k=bk(t/.4);q.scale(k,k);q.new_path();q.rectangle(-330,-46,660,92);q.save();q.clip()
    g.rect(-330,-46,660,92,CRM,1)
    for i in range(12):x=-420+i*80+(t*40)%80;poly(q,[(x,-50),(x+38,-50),(x+78,50),(x+40,50)]);g.col(RED,1);q.fill()
    q.restore();q.new_path();q.rectangle(-330,-46,660,92);g.col(INK,1);q.set_line_width(7);q.stroke();q.restore()
    for i in range(8):a=i*.785+t*.5;g.dot(540+390*math.cos(a),930+250*math.sin(a),12+5*math.sin(t*5+i),CRM,1)
def mill(F,t):
    g,q=G(F);a=t*7;g.rect(330,900,420,270,WD,1,12);g.rect(300,1160,480,36,INK,1,8);g.rect(430,1010,220,110,INK,.35,8);g.dot(540,1065,16,A,1);poly(q,[(400,900),(680,900),(610,780),(470,780)]);g.col(hx('#9A6A2A'),1);q.fill()
    hx_,hy=540+210*math.cos(a),730+46*math.sin(a);q.new_path();q.move_to(540,780);q.line_to(540,730);q.line_to(hx_,hy);g.col(INK,1);q.set_line_width(20);q.stroke();g.rect(hx_-17,hy-78,34,80,COF,1,12)
    for i in range(12):v=(t*1.3+i/12)%1;g.dot(470+(i*37)%140,1120+55*v,6,DRK,1-v)
    if t<2.0:
        k=bk((t-.5)/.3) if t>.5 else 0;q.save();q.translate(300,690);q.scale(max(.01,k),max(.01,k));g.rect(-215,-76,430,140,CRM,1,36);poly(q,[(-120,60),(-50,60),(-130,120)]);g.col(CRM,1);q.fill();g.tx('誰要糖？',0,26,92,COF,BK,al=.5);q.restore()
    else:
        for i in range(5):
            s=(-1)**i;u=ea(cl((t-2.1-i*.15)/.4));x=540+s*(620-330*u)+i*8*s;y=930+i*50;q.save();q.translate(x,y);q.rotate(-s*.25);g.rect(-s*140-120,-25,240,50,(COF,TEAL,INK,A,RED)[i],1,24);g.dot(s*-10,0,38,hx('#E8BE93'),1);q.restore()
def coupon(F,t):
    g,q=G(F);p=cl((t-.4)/1.3);q.save();q.translate(540,760);q.rotate(-.04);g.rect(-300,-110,600,210,CRM,1,8);q.new_path();q.rectangle(-280,-90,560,170);g.col(COF,1);q.set_line_width(7);q.set_dash([22,14]);q.stroke();q.set_dash([]);q.new_path()
    for i in range(60):x=-210+i*7;(q.move_to if i==0 else q.line_to)(x,10+34*math.sin(i*.55)*math.cos(i*.13))
    g.col(INK,1);q.set_line_width(8);q.stroke()
    if p<1:sx=-280+560*p;o=.35*abs(math.sin(t*14));[(q.save(),q.translate(sx,-90),q.rotate(z*o),g.rect(0,-7,110,14,INK,1,6),g.dot(-34,z*26,26,INK,1),g.dot(-34,z*26,13,CRM,1),q.restore()) for z in(-1,1)]
    q.restore()
    for i,(s,d) in enumerate((('剃刀',2.5),('手帕',3.1),('婚戒',3.9))):
        if t<d:continue
        k=bk((t-d)/.35);x=220+i*320;q.save();q.translate(x,1040);q.scale(k,k);g.dot(0,0,128,(TEAL,COF,INK)[i],1)
        if i==0:q.rotate(-.5);g.rect(-76,-14,92,28,WD,1,10);g.rect(12,-34,84,40,CRM,1,6)
        elif i==1:q.rotate(.2);g.rect(-62,-62,124,124,CRM,1,6);[g.dot(-32+a*32,-32+b*32,8,RED,1) for a in range(3) for b in range(3)]
        else:q.new_path();q.arc(0,18,48,0,7);g.col(A,1);q.set_line_width(17);q.stroke();poly(q,[(-28,-58),(28,-58),(0,-22)]);g.col(CRM,1);q.fill()
        q.restore();g.tx(s,x,1200-4,50,INK,BK,al=.5)
def oxid(F,t):
    g,q=G(F);m=cl(t/4.5);bean(q,g,540,940,210,-.2,mixc(BRN,hx('#6F675F'),m))
    for i in range(18):v=(t*.5+i/18)%1;a=i*2.4;r=150+370*v;g.dot(540+r*math.cos(a),940+r*.6*math.sin(a),13*(1-v*.5),A,(1-v)*(1-.6*m))
    for i in range(8):
        a=i*.785+t*.6;r=330-90*ea(cl((t-1)/1.5));x,y=540+r*1.25*math.cos(a),930+r*.75*math.sin(a);g.dot(x-15,y,23,SKYB,1);g.dot(x+15,y,23,SKYB,1);g.tx('O₂',x,y+10,26,INK,AN,al=.5)
def shield(F,t):
    g,q=G(F);bean(q,g,540,940,190,-.2,BRN,1)
    for i in range(10):
        a=i*.628+.2;v=(t*.8+i*.13)%1;r=(470-205*min(1,v*1.7)) if v<.6 else 265+300*(v-.6);x,y=540+r*1.15*math.cos(a),940+r*.78*math.sin(a);g.dot(x-15,y,23,SKYB,1);g.dot(x+15,y,23,SKYB,1);g.tx('O₂',x,y+10,26,INK,AN,al=.5)
def keep(F,t):
    g,q=G(F)
    for s,(x,c,nm,d) in enumerate(((290,GRN,'生豆',.0),(790,BRN,'熟豆',1.1))):
        k=bk((t-d)/.4) if t>d else 0
        if not k:continue
        q.save();q.translate(x,930);q.scale(k,k);g.rect(-165,-200,330,400,CRM,.5,36);g.rect(-140,-250,280,64,INK,1,12)
        for i in range(24):bean(q,g,-112+(i%5)*56,160-(i//5)*62,33,i*1.1,c if s==0 else mixc(BRN,hx('#8C847A'),cl((t-1.6)/1.5)))
        q.restore();g.tx(nm,x,1190,60,INK,BK,al=.5)
    stamp(F,t-.6,'耐放',290,760,88,-.12,TEAL);stamp(F,t-1.7,'怕空氣',790,760,80,.1)
# ── ep81
def fall(F,t):
    put(F,'c81_bag_0',300,960,600,-5,bk(t/.4));g,q=G(F);q.new_path();p=cl((t-.3)/2.0);f=lambda u:700+30*math.sin(u*14)+430*ea(cl((u-.35)/.5))
    for i in range(int(60*p)+1):u=i/60;(q.move_to if i==0 else q.line_to)(520+u*480,f(u))
    g.col(CRM,1);q.set_line_width(22);q.set_line_join(1);q.stroke();g.dot(520+p*480,f(p),26,A,1)
def sign(F,t):
    g,q=G(F);q.save();q.translate(540,900);q.rotate(-.03);g.rect(-290,-260,600,540,INK,.3,8);g.rect(-300,-270,600,540,CRM,1,8);g.tx('國際咖啡協定',0,-165,74,INK,BK,al=.5)
    for i in range(4):g.rect(-230,-110+i*46,(460,400,440,300)[i],10,INK,.25)
    for s,(x,n,d) in enumerate(((-150,'產地國',.7),(150,'消費國',1.9))):
        p=cl((t-d)/.8);q.new_path()
        for i in range(int(40*p)+1):X=x-90+i*4.6;(q.move_to if i==0 else q.line_to)(X,145+30*math.sin(i*.6+s)*math.cos(i*.17))
        g.col((COF,TEAL)[s],1);q.set_line_width(9);q.stroke();g.rect(x-105,186,210,4,INK,.6);g.tx(n,x,236,42,INK,BK,al=.5)
    q.restore()
def quota(F,t):
    """水閘：價格低就關小"""
    g,q=G(F);cl_=ea(cl((t-2.4)/1.4));op=1-.78*cl_;g.rect(60,760,960,300,hx('#4A4038'),1,18);q.save();q.rectangle(60,760,960,300);q.clip()
    for i in range(70):
        v=((i*97)%960+t*190)%960;y=790+(i*41)%250;x=60+v
        if x>540 and abs(y-910)>150*op:y=910+(y-910)*op
        bean(q,g,x,y,20,i+t,BRN if i%3 else WD)
    q.restore();h=300*(1-op);g.rect(508,700,64,60+h/2,CRM,1,6);g.rect(508,1060-h/2,64,60+h/2,CRM,1,6);g.tx('各國出口量',300,1180,54,CRM,BK,al=.5);k=cl(t/1.5-.9);q.new_path();arrow(g,q,800,640,800,720,cl((t-1.8)/.4),COF,20);g.tx('價格',690,715,60,COF if 1 else A,BK,al=.5,a=cl((t-1.5)*3))
def tug(F,t):
    g,q=G(F);a=.16*math.sin(t*1.6);poly(q,[(540,930),(470,1150),(610,1150)]);g.col(INK,1);q.fill();q.save();q.translate(540,930);q.rotate(a);g.rect(-400,-14,800,28,INK,1,10)
    for s,c,n in((-1,BLU,'美國'),(1,RED,'蘇聯')):q.save();q.translate(s*330,-14);g.dot(0,-95,98,c,1);g.tx(n,0,-72,66,CRM,BK,al=.5);q.restore()
    x=170*math.sin(t*1.6-.6);q.translate(x,-70);q.rotate(t*.0);bean(q,g,0,0,66,x*.02,BRN);q.restore();g.tx('咖啡國',540,1195,54,INK,BK,al=.5)
def breakup(F,t):
    g,q=G(F);o=ea(cl((t-3.7)/.35))*90
    for s in(-1,1):
        q.save();q.translate(540+s*o,960);q.rotate(s*o*.0012);poly(q,[(0,-40),(s*410,-40),(s*410,40),(0,40)] if not o else [(0,-40),(s*410,-40),(s*410,40),(s*14,40),(-s*16,14),(s*14,-10)]);g.col(WD,1);q.fill();g.rect(s*330-15,40,30,170,WD,1);q.restore()
    for d,x,s,n,c in((.1,275,'不肯減配額','巴西',GRN),(1.9,800,'要更好的豆子','美國',BLU)):
        k=bk((t-d)/.35) if t>d else 0
        if k:q.save();q.translate(x,760);q.scale(k,k);g.rect(-235,-85,470,150,CRM,1,30);poly(q,[(-30,60),(30,60),(0,110)]);g.col(CRM,1);q.fill();g.tx(s,0,18,66,INK,BK,al=.5);q.restore();g.tx(n,x,1185,54,c if 0 else CRM,BK,al=.5)
    stamp(F,t-3.9,'破局',540,960,130,-.1)
def pause(F,t):
    g,q=G(F);q.save();q.translate(340,920);q.rotate(-.05);g.rect(-220,-240,450,500,INK,.3,14);g.rect(-230,-250,450,500,CRM,1,14);g.rect(-230,-250,450,110,RED,1,14);g.tx('7 月',-5,-170,76,CRM,BK,al=.5);g.tx('4',-5,170,340,INK,AN,al=.5);q.restore()
    k=bk((t-1.8)/.35) if t>1.8 else 0
    if k:q.save();q.translate(800,920);q.scale(k,k);g.dot(0,0,170,COF,1);g.rect(-70,-85,48,170,CRM,1,8);g.rect(22,-85,48,170,CRM,1,8);q.restore()
def low39(F,t):
    g,q=G(F);p=ea(cl((t-1.4)/1.0));v=.77-.38*p;g.tx(f'${v:.2f}',540,1010,300,A,AN,al=.5);g.tx('不到' if p>.95 else '',540,720,70,CRM,BK,al=.5)
    for i in range(12):y=640+((i*83+t*260)%540);poly(q,[(70+(i%2)*900-18,y),(70+(i%2)*900+18,y),(70+(i%2)*900,y+30)]);g.col(COF,.8);q.fill()
    stamp(F,t-3.8,'30 年新低',540,1115,92,-.05,COF)
def retail(F,t):
    g,q=G(F);p=ea(cl((t-.3)/1.0));p2=ea(cl((t-2.4)/1.4))
    h=300*(1-.5*p);g.rect(190,1120-h,230,h,WD,1,8);q.new_path();q.rectangle(190,820,230,300);g.col(INK,.5);q.set_line_width(5);q.set_dash([14,12]);q.stroke();q.set_dash([]);g.tx('產地收入',305,1185,56,INK,BK,al=.5);g.tx('少一半',305,1120-h-20 if 0 else 790,70,COF,BK,al=.5,a=p)
    h=200+267*p2;g.rect(660,1120-h,230,h,TEAL,1,8);g.tx('零售市場',775,1185,56,INK,BK,al=.5);g.tx(f'{int(300+400*p2)} 億',775,1120-h-22,92,TEAL,BK,al=.5)
def ticker(F,t):
    g,q=G(F);g.rect(90,680,900,330,INK,1,18);g.tx('COFFEE “C”',130,770,70,A,AN);g.tx('NEW YORK',950,770,50,CRM,AN,al=1);q.save();q.rectangle(110,800,860,190);q.clip();q.new_path()
    for i in range(90):x=110+i*10;y=895+50*math.sin((i+t*9)*.19)+28*math.sin((i+t*9)*.53);(q.move_to if i==0 else q.line_to)(x,y)
    g.col(TEAL,1);q.set_line_width(10);q.stroke();q.restore()
    if t>3.2:g.tx(f'{int(37500*ea((t-3.3)/.7)):,} 磅',540,1160,120,INK,BK,al=.5)
def diff(F,t):
    g,q=G(F);g.rect(90,925,900,10,CRM,1);g.tx('C 價格',380,905,48,CRM,BK,al=.5)
    for i,(n,x,s,d,c) in enumerate((('巴西',230,1,.1,COF),('哥倫比亞',560,-1,1.9,TEAL),('肯亞',850,-1,2.7,TEAL))):
        p=bk((t-d)/.4) if t>d else 0
        if not p:continue
        arrow(g,q,x,935 if s>0 else 920,x,(935 if s>0 else 920)+s*130*min(1,p),1,c,34);g.tx(n,x,1185 if s>0 else 740,64,CRM,BK,al=.5);g.tx('扣' if s>0 else '加',x+95,1020 if s>0 else 850,76,c,BK,al=.5)
def farmer(F,t):
    g,q=G(F);p=ea(cl((t-.3)/.8));cup(g,q,300,1000,.95,CRM);steam(g,q,300,880,t,c=CRM);tagp(F,t-.5,'+10','咖啡店漲價',300,790,COF,.01) if 0 else None;arrow(g,q,300,760,300,680,p,A,24) if 0 else None
    for i in range(6):
        k=cl((t-.3-i*.1)*4);q.save();q.translate(560-0,1120-i*26);q.scale(1,.32);g.dot(0,0,74,A if i%2 else hx('#F1C765'),k);q.restore()
    g.tx('店家',560,1195,52,CRM,BK,al=.5)
    if t>1.5:
        q.save();q.translate(860,1120);q.scale(1,.32);g.dot(0,0,74,A,1);q.restore();g.tx('農民',860,1195,52,CRM,BK,al=.5);g.tx('？',860,1040,190*bk((t-1.9)/.3) if t>1.9 else .1,A,BK,al=.5)
# ── tp19
def drum(g,q,x,y,s,t,c=INK,fire=True):
    q.save();q.translate(x,y);q.scale(s,s);poly(q,[(-60,-330),(110,-330),(60,-210),(-10,-210)]);g.col(WD,1);q.fill();g.rect(-210,-210,420,260,c,1,40);g.dot(-30,-80,104,CRM,1);g.dot(-30,-80,86,hx('#4A2A18'),1);q.save();q.new_path();q.arc(-30,-80,86,0,7);q.clip()
    for i in range(14):a=t*4+i*.5;r=34+(i*17)%44;bean(q,g,-30+r*math.cos(a),-80+r*math.sin(a),19,a,mixc(GRN,BRN,cl(.4+(i%3)*.3)))
    q.restore();g.rect(-170,50,340,90,c,1,8);g.rect(-190,140,44,60,c,1);g.rect(146,140,44,60,c,1);g.rect(210,-120,70,30,c,1);g.rect(250,-320,30,230,c,1)
    if fire:
        for i in range(5):h=34+16*math.sin(t*12+i*2);poly(q,[(-90+i*36,122),(-74+i*36,122-h),(-58+i*36,122)]);g.col(A if i%2 else COF,1);q.fill()
    for i in range(4):v=(t*.6+i/4)%1;g.dot(265+30*math.sin(v*5+i),-330-170*v,18+36*v,CRM,.6*(1-v))
    q.restore()
def shopf(g,q,x,y,s,c):
    q.save();q.translate(x,y);q.scale(s,s);g.rect(-100,-150,200,150,CRM,1,4);g.rect(-112,-196,224,52,c,1,6);g.rect(-82,-122,84,90,hx('#F3D58A'),1,4);g.rect(26,-122,54,122,INK,1,4);q.restore()
def everystore(F,t):
    g,q=G(F)
    for i in range(3):
        k=bk((t-i*.3)/.4) if t>i*.3 else 0
        if k:shopf(g,q,200+i*340,1160,1.45*k,(COF,TEAL,INK)[i])
    for i in range(3):
        if t>1.6+i*.25:drum(g,q,160+i*340,1090,.34*bk((t-1.6-i*.25)/.35),t,INK,False)
def adman(F,t):
    g,q=G(F)
    for i,(s,x,y,c,r) in enumerate((('廣告',250,760,COF,-.1),('20 年',760,800,INK,.08))):
        k=bk((t-.5-i*.9)/.4) if t>.5+i*.9 else 0
        if k:q.save();q.translate(x,y);q.rotate(r);q.scale(k,k);g.rect(-190,-105,380,200,c,1,24);g.tx(s,0,36,120,CRM,BK,al=.5);q.restore()
    g.tx('cama',540,1120,200*bk(t/.35),COF,AN,al=.5)
def first(F,t):
    g,q=G(F);g.rect(0,1160,1080,40,INK,1);shopf(g,q,540,1162,2.3*bk((t-.3)/.5) if t>.3 else .01,COF);g,q=G(F);g.tx('第一家',540,755,60,CRM,BK,al=.5,a=cl((t-1)*3))
def flop(F,t):
    g,q=G(F);L=[('果醋',.1,TEAL),('餐廳',1.5,COF),('假帳',2.5,INK)]
    for i,(s,d,c) in enumerate(L):
        if t<d:continue
        k=bk((t-d)/.35);dr=max(0,t-d-.9);x=210+i*330;q.save();q.translate(x,790+min(70,dr*60));q.rotate(min(.22,dr*.25)*(-1)**i);q.scale(k,k);g.rect(-135,-90,270,170,c,1,20);g.tx(s,0,28,96,CRM,BK,al=.5);q.restore()
    if t>3.9:n=int(300*ea((t-3.9)/.6));g.tx(f'−{n} 萬',540,1130,160,COF,BK,al=.5)
def takeout(F,t):
    g,q=G(F);g.rect(0,1160,1080,40,INK,1)
    for i in range(5):house(g,q,110+i*215,1162,170,(360,460,400,500,380)[i],(INK,TEAL,hx('#4A4038'))[i%3])
    for i in range(6):
        x=(i*220+t*260)%1320-120;y=1060-16*abs(math.sin(t*6+i));poly(q,[(x-54,y-80),(x+54,y-80),(x+40,y+90),(x-40,y+90)]);g.col(CRM,1);q.fill();g.rect(x-60,y-104,120,28,COF,1,8);g.rect(x-50,y-30,100,56,COF,1)
def pick(F,t):
    g,q=G(F)
    for i in range(40):x=130+(i%8)*117;y=690+(i//8)*96;bad=i in(11,22,29);d=1+((11,22,29).index(i)*.5 if bad else 0);u=ea(cl((t-d)/.4)) if bad else 0;bean(q,g,x,y-500*u,42,i*1.3+.1*math.sin(t*3+i),INK if bad else GRN)
def roastlive(F,t):drum(*G(F),470,990,1.0,t);g,q=G(F);stamp(F,t-1.1,'3 天內用完',640,720,84,.06,COF)
def grow(F,t,a=101,b=None):
    g,q=G(F);n=a if b is None else int(a+(b-a)*ea(cl(t/1.6)));p=ea(t/1.6) if b is None else 1
    for i in range(int(n*p)):x=80+(i%20)*49;y=665+(i//20)*46;g.rect(x-16,y,32,24,CRM,1,2);g.rect(x-19,y-11,38,13,COF if i<101 else TEAL,1,3)
    g.tx(f'{int(n*p)}{"+" if b else ""} 家',540,1140 if n<120 else 1180,(160 if n<120 else 104),CRM,BK,al=.5)
def exam(F,t):
    g,q=G(F);q.save();q.translate(540,900);q.rotate(.03);g.rect(-280,-240,560,520,CRM,1,10);g.tx('烘焙評比',0,-140,80,INK,BK,al=.5)
    for i,s in enumerate(('香氣','甜度','均勻')):
        g.tx(s,-220,-30+i*95,58,INK,BK);p=ea(cl((t-.4-i*.35)/.5));g.rect(-60,-68+i*95,280,34,INK,.15,17);g.rect(-60,-68+i*95,280*(.9-.1*i)*p,34,TEAL,1,17)
    q.restore();stamp(F,t-1.6,'通過',720,1080,120,-.15)
def shrink(F,t):
    g,q=G(F);k=1.05-.45*ea(cl((t-1.9)/.8));drum(g,q,520,1160-200*k,k,t,INK);q.new_path();q.rectangle(250,690,560,480);g.col(CRM,ea(cl((t-2.6)/.4)));q.set_line_width(10);q.set_dash([24,16]);q.stroke();q.set_dash([])
def defect(F,t):
    g,q=G(F)
    for i,(n,c,d) in enumerate((('正常',GRN,0),('黑豆',INK,1.9),('發酵豆',hx('#9A4B2A'),2.5))):
        k=bk((t-d)/.4) if t>d else 0
        if k:bean(q,g,200+i*340,880,120*k,-.3+.05*math.sin(t*3+i),c);g.tx(n,200+i*340,1080,64,INK,BK,al=.5)
    if t>3.3:
        for i in(1,2):x=200+i*340;p=ea((t-3.3)/.25);q.new_path();q.move_to(x-110,770);q.line_to(x-110+220*p,770+220*p);q.move_to(x+110,770);q.line_to(x+110-220*p,770+220*p);g.col(RED,1);q.set_line_width(26);q.stroke()
def gram(F,t):
    g,q=G(F);g.rect(230,1050,620,130,INK,1,18);g.rect(330,1080,420,72,hx('#CFE3C0'),1,8);g.tx(f'{int(350*ea(cl((t-.8)/1.0)))} g',540,1142,72,INK,AN,al=.5);poly(q,[(170,1030),(910,1030),(960,990),(120,990)]);g.col(CRM,1);q.fill()
    n=int(46*cl((t-.5)/1.3))
    for i in range(n):r=i//12;bean(q,g,230+(i%12)*56+(r%2)*26,970-r*44,32,i*1.7,GRN)
    if t>3.5:g.tx('0',540,800,250*bk((t-3.5)/.35),COF,AN,al=.5);g.tx('顆瑕疵豆',790,800,62,INK,BK,al=.5,a=cl((t-3.8)*3))
def fresh(F,t):
    g,q=G(F);cup(g,q,720,1030,.85,CRM);steam(g,q,720,920,t);drum(g,q,260,1010,.6,t,INK)
# ── ep61
def george(F,t):
    put(F,'n_gw',300,940,640,-5,bk(t/.4));g,q=G(F);k=bk((t-2.3)/.35) if t>2.3 else 0;cup(g,q,770,1060,.72*bk((t-.5)/.4) if t>.5 else .01,CRM);steam(g,q,770,980,t) if t>1 else None
    if k:q.save();q.translate(790,730);q.scale(k,k);q.rotate(.05);g.rect(-235,-80,470,150,INK,1,34);g.tx('來杯喬治！',0,22,80,CRM,BK,al=.5);q.restore()
def notpres(F,t):
    g,q=G(F)
    for i,(s1,s2,c,d) in enumerate((('總統','George Washington',INK,.2),('發明家','1871 年，比利時',COF,2.4))):
        k=bk((t-d)/.4) if t>d else 0
        if not k:continue
        x=290+i*500;q.save();q.translate(x,900);q.scale(k,k);q.rotate(-.04+i*.08);g.rect(-215,-240,430,500,CRM,1,10);g.dot(0,-90,82,hx('#E8BE93'),1)
        if i==0:[g.dot(z*76,-62+j*34,30,(.97,.97,.97),1) for z in(-1,1) for j in range(3)];g.dot(0,-160,62,(.97,.97,.97),1);g.dot(0,-90,66,hx('#E8BE93'),1)
        else:g.rect(-80,-176,160,50,INK,1,20);g.rect(-45,-62,90,16,INK,1,8);q.new_path();q.arc(-28,-98,19,0,7);q.new_sub_path();q.arc(28,-98,19,0,7);g.col(INK,1);q.set_line_width(6);q.stroke()
        if i==0:g.dot(-22,-92,7,INK,1);g.dot(22,-92,7,INK,1)
        g.tx(s1,0,110,92,c,BK,al=.5);g.tx(s2,0,175,40,INK,TM,al=.5);q.restore()
    if t>1.3:p=ea((t-1.3)/.25);q=g.c;q.new_path();q.move_to(110,700);q.line_to(110+360*p,700+400*p);g.col(RED,1);q.set_line_width(30);q.stroke()
def lamp(F,t):
    g,q=G(F);o=cl((t-2.5)/.3);fl=.8+.2*math.sin(t*11)
    if o<1:
        for r in(260,200,150):g.dot(300,850,r*fl,A,.16*(1-o))
    poly(q,[(215,1180),(385,1180),(350,1040),(250,1040)]);g.col(WD,1);q.fill();g.rect(240,1000,120,44,INK,1,6);q.new_path();q.move_to(250,1000);q.curve_to(190,900,230,820,262,700);q.line_to(338,700);q.curve_to(370,820,410,900,350,1000);q.close_path();g.col(CRM,.55);q.fill()
    if o<1:q.new_path();q.move_to(300,780);q.curve_to(360,880,350,960,300,970);q.curve_to(250,960,240,880,300,780);g.col(A,1-o);q.fill()
    else:[g.dot(300+20*math.sin(t*2+i),690-((t*50+i*25)%80),14+i*7,CRM,.35) for i in range(4)]
    k=bk((t-2.5)/.35) if t>2.5 else 0
    if k:
        for i in range(12):a=i*.5236+t*.3;q.new_path();q.move_to(780+190*math.cos(a),850+190*math.sin(a));q.line_to(780+250*math.cos(a),850+250*math.sin(a));g.col(A,1);q.set_line_width(14);q.stroke()
        g.dot(780,850,150*k,hx('#FFE9A8'),1);g.rect(722,985,116,110,INK,1,14);[g.rect(716,1005+i*28,128,8,CRM,.5) for i in range(3)]
def potp(F,t):
    g,q=G(F);q.save();q.translate(470,960);S_V=hx('#C9CDD0');q.new_path();q.arc(-230,-10,100,1.2,5.0);g.col(S_V,1);q.set_line_width(30);q.stroke();poly(q,[(190,60),(350,-150),(390,-140),(230,140)]);g.col(S_V,1);q.fill();q.new_path();q.move_to(-170,-190);q.line_to(170,-190);q.curve_to(260,20,250,150,170,210);q.line_to(-170,210);q.curve_to(-250,150,-260,20,-170,-190);g.col(S_V,1);q.fill();g.rect(-185,-225,370,44,hx('#9DA3A7'),1,12);g.dot(0,-250,28,INK,1)
    for i in range(34):g.dot(330+(i*23)%76,-160+(i*13)%38,7,BRN,cl((t-.8-i*.03)*4))
    q.restore();v=ea(cl((t-2.1)/.5))
    if v>0:q.new_path();q.arc(830,800,130*v,0,7);g.col(COF,1);q.set_line_width(18);q.stroke();q.new_path();q.move_to(922,892);q.line_to(922+90*v,892+90*v);q.set_line_width(30);q.stroke()
    if t>3.2:stamp(F,t-3.3,'據說',200,720,80,-.15,COF)
def factory(F,t):
    g,q=G(F);g.rect(0,1160,1080,40,INK,1);k=bk((t-.2)/.5) if t>.2 else .01;q.save();q.translate(540,1160);q.scale(.86,.86*k);g.rect(-400,-250,800,250,hx('#8C3A28'),1);[poly(q,[(-400+i*200,-250),(-400+i*200,-350),(-200+i*200,-250)]) or g.col(hx('#8C3A28'),1) or q.fill() for i in range(4)];g.rect(230,-500,80,260,hx('#6B2A1C'),1);[g.rect(-350+i*120,-170,70,80,A,1,4) for i in range(6)];q.restore()
    for i in range(6):v=(t*.4+i/6)%1;g.dot(772+130*v+14*math.sin(v*8+i),715-50*v,24+34*v,CRM,.7*(1-v))
    for i in range(6):x=(i*210+t*170)%1260-90;y=1145;g.rect(x-44,y-118,88,112,COF,1,8);g.rect(x-48,y-130,96,20,CRM,1,4);g.rect(x-32,y-84,64,46,CRM,1,4)
def gas(F,t):
    g,q=G(F);g.rect(0,1120,1080,90,hx('#5A4A38'),1);k=1-cl((t-1.3)/.8);poly(q,[(340,1120),(380,960),(700,960),(740,1120)]);g.col(INK,1);q.fill();q.save();q.translate(540,955);q.scale(1,.28);g.dot(0,0,175,INK,1);g.dot(0,0,150,BRN,1);q.restore();steam(g,q,540,900,t,3,CRM) if k>0 else None
    if k>0:[(poly(q,[(430+i*46,1150),(452+i*46,1150-60*k),(474+i*46,1150)]),g.col(A,1),q.fill()) for i in range(5)]
    p=ea(cl((t-.9)/2))
    for i in range(26):x=-260+((i*131)%1080)*1.0*p+p*170+30*math.sin(t+i);y=800+(i*67)%330;g.dot(x,y,100+(i%4)*24,hx('#C9B23C'),.3*p)
    stamp(F,t-2.9,'不能煮',640,800,110,-.08)
def demand(F,t):
    g,q=G(F,INK);bars(g,[(1,'美軍每天想買','37,000',COF,1.7),(6/37,'全美每天產量','6,000',INK,4.9)],t,1115,400,230)
    g.tx('磅',540,760,60,INK,BK,al=.5,a=.0)
def soldier(F,t):
    g,q=G(F);q.save();q.translate(430,930);q.rotate(-.05);g.rect(-310,-230,640,470,INK,.3,6);g.rect(-320,-240,640,470,CRM,1,6)
    for i,s in enumerate(('等戰爭結束','','我要去布魯克林')):
        n=int(len(s)*cl((t-.3-i*.8)/.7));g.tx(s[:n] if i!=1 else '',-270,-130+(i if i==0 else i-.5 if i==1 else 1)*110,76,INK,BK)
    g.tx('拜訪「士兵之友」'[:int(8*cl((t-2.7)/.7))],-270,90,68,COF,BK);q.restore();cup(g,q,850,1090,.55,CRM);steam(g,q,850,1030,t,2)
def clump(F,t):
    g,q=G(F);m=ea(cl((t-2.6)/1.2))
    for i in range(150):
        x=150+(i*71)%780;y=1130-((i*37)%200)*(1-abs(x-540)/520);j=(i%5);cx,cy=(260,420,560,700,830)[j],(1070,1010,1080,990,1080)[j];X=x*(1-m)+(cx+((i*13)%70-35))*m;Y=y*(1-m)+(cy+((i*29)%70-35))*m;g.dot(X,Y,9+14*m,BRN if i%3 else DRK,1)
    for i in range(12):
        v=(t*.9+i/12)%1
        if t>1.2:x=110+i*80;y=630+260*v;q.new_path();q.move_to(x,y-26);q.curve_to(x+22,y+4,x+16,y+22,x,y+22);q.curve_to(x-16,y+22,x-22,y+4,x,y-26);g.col(SKYB,1-v);q.fill()
def forms(F,t):
    g,q=G(F)
    for i,(s,d) in enumerate((('棒狀',.9),('錠劑',1.6),('膠囊',2.3))):
        k=bk((t-d)/.3) if t>d else 0
        if not k:continue
        x=210+i*330;q.save();q.translate(x,720);q.scale(k,k);g.dot(0,0,105,CRM,1);q.rotate(.5)
        if i==0:g.rect(-16,-76,32,152,BRN,1,6)
        elif i==1:g.dot(0,0,54,BRN,1);g.rect(-50,-4,100,8,INK,.6)
        else:g.rect(-32,-74,64,148,BRN,1,32);g.rect(-32,-74,64,74,COF,1,32)
        q.restore();g.tx(s,x,872,46,INK,BK,al=.5)
        if t>2.9:p=ea((t-2.9-i*.08)/.2);q.new_path();q.move_to(x-80,640);q.line_to(x-80+160*max(0,p),640+160*max(0,p));g.col(RED,cl(p*5));q.set_line_width(20);q.stroke()
    k=bk((t-3.0)/.4) if t>3 else 0
    if k:q.save();q.translate(540,1050);q.rotate(-.05+.03*math.sin(t*3));q.scale(k,k);g.rect(-210,-125,420,250,CRM,1,8);q.new_path();q.move_to(-210,-125);q.line_to(0,20);q.line_to(210,-125);g.col(INK,1);q.set_line_width(7);q.stroke();q.new_path();q.rectangle(-210,-125,420,250);q.stroke();g.tx('1/4 oz',0,100,72,COF,AN,al=.5);q.restore()
def sachet(F,t):
    g,q=G(F)
    for i in range(3):
        k=bk((t-.1-i*.2)/.4) if t>.1+i*.2 else 0
        if k:q.save();q.translate(250+i*290,930);q.rotate(-.12+i*.12+.03*math.sin(t*3+i));q.scale(k,k);g.rect(-72,-240,144,480,(INK,A,TEAL)[i],1,8);[g.rect(-72+j*16,-240+z*458,8,22,CRM,.8) for j in range(9) for z in(0,1)];g.dot(0,-20,50,CRM,1);bean(q,g,0,-20,30,.4,BRN);q.restore()
AR='Arbuckles’ Ariosa 咖啡｜Wesley Fryer｜CC BY-SA 2.0';WL='Ariosa 老廣告牆｜Don O’Brien｜CC BY 2.0';FJ='富錦街｜玄史生｜公有領域';FJ1='民生東路、富錦街口，2015 年｜玄史生｜CC0';BG='墨西哥咖啡麻布袋｜Almonroth｜CC BY-SA 3.0';GW='G. Washington 咖啡廣告，1919 年｜New York Tribune｜公有領域';SI='示意動畫'
def X(c,big,sub='',nt=SI,pre=None,yr='',mx=165,dk=True,**k):return shot(c,(),H(big,sub,yr,y=535 if yr else 430,mx=mx,**(W if dk else {})),nt,pre=pre,**k)
SS=dict(
t18=[(0,X(TEAL,'沒有捷運\n還專程來','',FJ,nomrt,mx=150,rays=.1)),(4.16,X(PAP,'民生社區','五百萬美元貸款規劃',pre=loan,yr='1967',dk=False,mx=175)),(13.64,X(SKYB,'不能蓋太密','松山機場就在旁邊',pre=airport,dk=False)),(17.96,X(A,'二十多座公園','',pre=parks,dk=False,mx=160)),(21.82,X(PAP,'設計人聚集','報導統計',pre=comp,yr='2011',dk=False,mx=170)),(27.56,X(COF,'接手老咖啡館','建築師楊啟鉉',FJ,yr='2007',mx=155,pre=lambda F,t:put(F,'n_st0',540,930,500,2+math.sin(t),bk(t/.4)),rays=.1)),(32.48,X(INK,'一張大長桌','',pre=table,dots=0)),(35.62,X(TEAL,'第36個故事','在這條街取景',FJ1,film_,mx=160)),(40.04,X(COF,'小白咖啡','專業點',pre=flat,mx=180,dots=.12)),(49.86,X(A,'搬到對街','繼續營業',pre=move,yr='2024',dk=False,mx=180)),(54.14,X(TEAL,'挑一家\n坐樹蔭下','',pre=shade_,mx=150))],
c59=[(0,X(COF,'150 年前的\n新鮮事','',AR,lambda F,t:put(F,'n_shelf',560,960,520,-3+math.sin(t*1.3),bk(t/.4)),mx=150,rays=.12)),(5.24,X(PAP,'自己在家炒','買回來的是生豆',pre=pan,dk=False)),(12.68,X(TEAL,'先烘好再賣','匹茲堡，亞伯克兄弟',AR,yr='1865',pre=lambda F,t:put(F,'c59_ar_0',540,960,540,-5+2*math.sin(t*2),bk(t/.4)),rays=.1)),(17.54,X(COF,'裹一層糖衣','',pre=coat,dots=.12)),(21.74,X(A,'一箱一百包','一磅一包',pre=crate,dk=False)),(25.12,X(TEAL,'附一根薄荷棒','誰磨豆，糖就歸誰',pre=candy,mx=155,rays=.1)),(29.08,X(PAP,'搶著磨豆','據說，廚子喊一聲就好',pre=mill,dk=False,mx=180)),(33.24,X(A,'簽名換禮物','',pre=coupon,dk=False)),(37.86,X(INK,'香氣會跑掉','專業點',pre=oxid,dots=0)),(42.62,X(TEAL,'糖殼擋空氣','',pre=shield,rays=.08)),(47.62,X(A,'生豆、熟豆','',pre=keep,dk=False)),(50.12,X(COF,'保鮮之戰\n從糖殼開始','',WL,lambda F,t:put(F,'n_wall',560,970,540,4+math.sin(t),bk(t/.4)),mx=150,rays=.12))],
c81=[(0,X(COF,'協定停擺\n價格崩盤','',BG+'　曲線為示意',fall,mx=150,rays=.1)),(4.7,X(TEAL,'簽下協定','',pre=sign,yr='1962',mx=180)),(8.94,X(INK,'用配額控價','價格太低，就少出口',pre=quota,dots=0)),(14.12,X(PAP,'怕倒向蘇聯','部分學者的看法',pre=tug,dk=False)),(18.04,X(TEAL,'談不攏','',pre=breakup,mx=185)),(23.52,X(A,'配額暫停','',pre=pause,yr='1989',dk=False,mx=180)),(27.12,X(PAP,'腰斬的價格','每磅平均，停擺前後五年','ICO 平均指標價',lambda F,t:bars(G(F)[0],[(1,'前五年','$1.34',TEAL,.9),(.77/1.34,'後五年','$0.77',COF,3.4)],t,1115,400,230),dk=False)),(32.54,X(INK,'還在跌','每磅生豆','ICO 平均指標價',low39,yr='2001',mx=185,dots=0)),(37.86,X(PAP,'兩種命運','','FAO 統計，美元',retail,dk=False,mx=180)),(43.68,X(A,'紐約說了算','專業點','曲線為示意',ticker,dk=False)),(49.16,X(INK,'扣價和加價','',pre=diff,dots=0)),(53.06,X(COF,'你多付的錢\n不一定到產地','',pre=farmer,mx=150,dots=.12))],
t19=[(0,X(COF,'每家店都有\n烘豆機','',pre=everystore,mx=150,rays=.12)),(4.02,X(PAP,'創辦人何炳霖','做了快二十年廣告',pre=adman,dk=False,mx=155)),(8.7,X(TEAL,'第一家店','台北金山南路',pre=first,yr='2004',mx=180)),(14.48,X(A,'一路踩坑','',pre=flop,dk=False,mx=180)),(19.64,X(COF,'主打外帶','和平東路辦公區',pre=takeout,yr='2006',mx=180)),(24.26,X(TEAL,'門口手挑','',pre=pick,mx=180)),(26.4,X(A,'現場烘','','示意動畫',roastlive,dk=False,mx=185)),(29.26,X(INK,'全台 101 家','每年多約二十家',pre=grow,yr='2017',dots=0)),(33.84,X(TEAL,'加盟要考試','','評比項目為示意',exam)),(36.38,X(INK,'超過 170 家','報導說',pre=lambda F,t:grow(F,t,101,170),yr='2023',dots=0)),(40.5,X(COF,'機器變小了','還是留在每家店',pre=shrink,yr='2025')),(45.12,X(PAP,'挑掉瑕疵豆','專業點',pre=defect,dk=False)),(50.88,X(A,'一顆都不行','精品標準',pre=gram,dk=False)),(56.7,X(TEAL,'這杯可能\n幾天前才烘','',pre=fresh,mx=150,rays=.1))],
c61=[(0,X(TEAL,'大兵說\n來杯喬治','',GW,george,mx=150,rays=.1)),(4.08,X(A,'不是總統','',pre=notpres,dk=False,mx=180)),(9.9,X(INK,'被電燈打敗','先做煤油燈罩',pre=lamp,dots=0)),(14.12,X(PAP,'壺邊的粉末','',pre=potp,dk=False)),(18.28,X(COF,'推出即溶','',GW,lambda F,t:put(F,'n_gw',540,930,560,4*math.sin(t*1.5),bk(t/.4)),yr='1909',mx=180,rays=.12)),(21.14,X(A,'布魯克林設廠','',pre=factory,dk=False,yr='1910',mx=155)),(23.78,X(INK,'毒氣來了','野戰廚房停擺',pre=gas,mx=180,dots=0)),(28.24,X(PAP,'想買六倍','每天，單位：磅',pre=demand,yr='1918',dk=False,mx=180)),(36.3,X(TEAL,'士兵的信','','大意',soldier,mx=180)),(40.84,X(A,'一受潮就結塊','專業點',pre=clump,dk=False,mx=155)),(45.68,X(PAP,'最後選信封','',pre=forms,dk=False)),(51.9,X(COF,'即溶小包的\n老祖宗','',pre=sachet,mx=150,rays=.12))])
DU={'t18':60.733333,'c59':55.166667,'c81':59.1,'t19':64.466667,'c61':56.4}[EPX];NN=dict(t18='q_tp18',c59='q_ep59',c81='q_ep81',t19='q_tp19',c61='q_ep61')[EPX]
if __name__=='__main__':render('x',COF,SS[EPX],CAP[EPX],f'/tmp/w/{NN}.mp4',f'/tmp/w/out_{EPX}p.mp4','COFFEE 101',DU,stills=f'/tmp/w/st_{EPX}p.jpg' if ST else None)
