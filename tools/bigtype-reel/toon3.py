from toon2 import *
GOLD=hx('#F2B632');BLU=hx('#8CC7E8')
def bust(g,x,y,s,top,hair,k,t=0,mouth='smile',f=1,arm=None):
    q=g.c;q.save();q.translate(x,y);q.scale(s*f,s)
    shp(g,[(-170,250),(-150,90),(-60,50),(60,50),(150,90),(170,250)],top,k,12);shp(g,oval(0,-40,84,96),SK,k,11);shp(g,[(-94,-30),(-90,-130),(0,-164),(92,-128),(92,-40),(56,-92),(-50,-96)],hair,k,7,off=(0,0))
    g.dot(-28,-44,9,INK);g.dot(34,-44,9,INK);q.new_path()
    if mouth=='smile':q.arc(4,-10,30,.2,M.pi-.2)
    elif mouth=='sad':q.arc(4,26,28,M.pi+.3,-.3)
    if mouth in('smile','sad'):g.col(INK);q.set_line_width(9);q.stroke()
    else:shp(g,oval(4,6,20,10+14*abs(M.sin(t*13))),INK,k,3,off=(0,0),w=.8)
    if arm:limb(g,arm,top,34,k);g.dot(*arm[-1],36,INK);g.dot(*arm[-1],27,SK)
    q.restore()
def disc(g,x,y,r,a,lab,k,c=INK,ring=CRM):
    shp(g,oval(x,y,r,r,14),c,k,12,ln=INK if c is not INK else ring,off=(0,0),w=2);[g.ring(x,y,r*z,ring if c is INK else INK,3,a=.45) for z in(.86,.74,.62,.5)]
    g.dot(x,y,r*.36,lab);g.dot(x,y,r*.05,INK);[g.line([(x+r*z*M.cos(a+o),y+r*z*M.sin(a+o)) for z in(.42,.92)],ring if c is INK else CRM,7,.7) for o in(0,.16,M.pi)]
def note1(g,x,y,s,c,ln=INK):q=g.c;g.line([(x+26*s,y),(x+26*s,y-100*s),(x+66*s,y-78*s)],ln,9*s);g.dot(x,y,31*s,ln);g.dot(x,y,22*s,c)
def bolt(g,x,y,s,c,k):shp(g,[(x,y-80*s),(x-46*s,y+10*s),(x-6*s,y+4*s),(x-18*s,y+82*s),(x+46*s,y-16*s),(x+6*s,y-8*s)],c,k,8,off=(0,0),w=2)
T0=lambda t:(st(t),int(st(t)*12))
# ── 六弦 ep66
def ruined(g,t,T,A):
    t,k=T0(t);title(g,t,'音色毀了',64,400,950,230);body(g,k,hx('#B9B2A6'),540,1110,.9);z=ea((t-1.0)/.2)
    for i,(a,b,c) in enumerate(((250,820,A),(860,900,RED),(200,1130,TEAL),(890,1190,A))):
        if t>.2+i*.12:note1(g,a+10*M.sin(t*20+i),b+40*cl(t-.2),1.0,c,CRM);g.line([(a-44,b-90),(a+74,b+30)],RED,12)
    if z>0:g.line(wob([(470,1190),(420,1270),(480,1330),(400,1390)],k,9),RED,12);g.line(wob([(600,1200),(660,1280),(610,1340),(700,1400)],k,9),YEL,12);bolt(g,540,1330,.9+.2*(k%2),YEL,k)
# ── 吉魯巴
def relay(g,t,T,A):
    t,k=T0(t);title(g,t,'一路轉過來',64,400,950,190);P_=[(240,760),(560,1000),(820,1260)];N_=[('jitterbug','美國',RED),('jiruba','日本',YEL),('吉魯巴','台灣',TEAL)];u=cl((t-.9)/.9)+cl((t-2.1)/.9)
    for i in(0,1):
        a,b=P_[i],P_[i+1];n=int(20*cl(u-i));[g.dot(a[0]+(b[0]-a[0])*j/20,a[1]+(b[1]-a[1])*j/20-120*M.sin(M.pi*j/20),8,CRM,.8) for j in range(1,n)]
    for i,((x,y),(w,c_,c)) in enumerate(zip(P_,N_)):
        if u>=i-.05:shp(g,[(x-215,y+20),(x-120,y-40),(x+120,y-40),(x+215,y+20),(x+120,y+84),(x-120,y+84)],c,k+i,11);g.tx(w,x,y+38,50 if i<2 else 72,INK,BK,al=.5);g.tx(c_,x,y+142,50,CRM,BK,al=.5)
    i=min(1,int(u));w=u-i;a,b=P_[i],P_[i+1];x=a[0]+(b[0]-a[0])*w;y=a[1]+(b[1]-a[1])*w-120*M.sin(M.pi*w)-26;pair(g,x,y,.34,t,k)
# ── 范米格倫
def money(g,t,T,A):
    t,k=T0(t);n=int(165*cl(t/1.4));g.tx(f'{n}萬',64,440,230,INK,BK);g.tx('荷蘭盾',64+g.tw('165萬',BK,230)+30,440,96,CRM,BK)
    for i in range(int(27*cl(t/1.6))):
        x=190+(i%3)*300;y=1360-(i//3)*88;box(g,x-120,y-70,240,74,hx('#7FA36B') if i%2 else CRM,k+i%3,9);g.dot(x,y-33,20,INK);g.dot(x,y-33,12,GOLD)
def cell(g,t,T,A):
    t,k=T0(t);title(g,t,'一天牢都沒坐',64,400,950,170);box(g,190,490,700,860,hx('#4A4E57'),k,14);box(g,430,560,220,170,hx('#C9D7DE'),k,9);shp(g,[(270,1130),(810,1130),(810,1190),(270,1190)],hx('#8A5A34'),k,10);[g.line([(300+i*480,1190),(300+i*480,1290)],INK,16) for i in(0,1)]
    g.line(wob([(700,520),(830,520),(830,650)],k,1),CRM,3,.6);[g.line([(700+i*32,520),(830,520+i*32)],CRM,3,.5) for i in range(1,4)];u=ea((t-.3)/.5);[g.line([(250+i*97,496),(250+i*97,1344)],hx('#B9C0C8'),20) for i in range(7)]
    g.tx('空的',540,930,110*u+1,A,BK,al=.5)
# ── 毛公鼎
def nosale(g,t,T,A):
    t,k=T0(t);title(g,t,'不准賣',64,400,950,260);ding(g,540,900,1.05,k);z=ea((t-1.0)/.2)
    for f in(-1,1):g.line([(540+f*290*(1-j/12),700+j*30) for j in range(13)],hx('#B9C0C8'),20*z+.1)
    if z>0:box(g,450,1010,180,150,GOLD,k,12);g.ring(540,1010,52,INK,20);g.dot(540,1076,18,INK);g.rect(533,1080,14,44,INK)
    w=ea((t-3.2)/.25)
    if w>0:g.tx('將來要獻給國家',540,1390,76,A,BK,al=.5,a=w)
def jail(g,t,T,A):
    t,k=T0(t);title(g,t,'被日軍抓走',64,400,950,190,INK);box(g,210,500,660,620,hx('#2B3036'),k,14);bust(g,540,860,1.15,hx('#5A6570'),INK,k,t,'sad');u=ea((t-.4)/.3);[g.line([(276+i*88,506),(276+i*88,506+608*u)],hx('#B9C0C8'),22) for i in range(7)]
    ding(g,540,1310,.42,k);g.tx('只為了',250,1340,58,INK,BK,al=.5,a=ea((t-1.6)/.3));g.tx('這個鼎',830,1340,58,INK,BK,al=.5,a=ea((t-1.6)/.3))
# ── Lambada
def cover86(g,t,T,A):
    t,k=T0(t);g.tx('1986',64,440,270,INK,AN);bust(g,330,1000,1.35,YEL,hx('#5A3220'),k,t,'sing');g.line([(470,1110),(400,1020)],INK,30);g.dot(396,1010,40,INK);[note1(g,560+i*90,760-60*M.sin(t*4+i),1.0,[CRM,TEAL,YEL][i],INK) for i in range(3)]
    z=ea((t-1.6)/.18)
    if z>0:box(g,610,890,370,400,CRM,k,12);[g.line([(660,960+i*50),(930,960+i*50)],INK,6,.5) for i in range(3)];g.line([(690,1190),(760,1250),(900,1110)],hx('#2E8B57'),34);g.tx('合法翻唱',795,1370,70,INK,BK,al=.5)
def nolic(g,t,T,A):
    t,k=T0(t);title(g,t,'沒有授權',64,400,950,230);disc(g,330,860,230,t*3,RED,k);box(g,560,620,430,560,CRM,k,13);g.tx('授權書',775,730,84,INK,BK,al=.5);[g.line([(620,800+i*56),(930,800+i*56)],INK,6,.5) for i in range(3)];g.line([(620,1090),(930,1090)],INK,7);g.tx('簽名',620,1070,40,INK,BK);z=ea((t-.9)/.15)
    if z>0:g.tx('？',830,1078,120*z,RED,BK,al=.5)
    g.tx('Kaoma 的版本',330,1200,56,A,BK,al=.5)
# ── Savoy
def sheet(g,k,x=170,y=500,w=740,h=560,n=9,p=1):
    box(g,x,y,w,h,CRM,k,13)
    for r in range(2):
        [g.line([(x+50,y+190+r*200+i*24),(x+w-50,y+190+r*200+i*24)],INK,4,.4) for i in range(5)]
        for i in range(int(n*cl(p*2-r))):note1(g,x+95+i*68,y+276+r*200-(i*53%4)*24,.62,INK)
def write33(g,t,T,A):
    t,k=T0(t);g.tx('1933',64,440,240,INK,AN);p=cl((t-.3)/2.2);sheet(g,k,170,500,740,620,9,p);r=1 if p>=.5 else 0;u=(p*2)%1 if p<1 else 1;x=270+u*560;y=770+r*200;limb(g,[(1130,1330),(x+150,y+190)],hx('#2B3A55'),70,k);g.dot(x+130,y+170,62,INK);g.dot(x+130,y+170,51,SK);g.line([(x,y),(x+190,y+110)],INK,30);g.line([(x+24,y+14),(x+190,y+110)],YEL,18);g.tx('EDGAR SAMPSON',540,1330,96,INK,AN,al=.5)
def names(fix):
    def fn(g,t,T,A):
        t,k=T0(t);title(g,t,'其實是他' if fix else '作者欄寫著',64,400,950,200,INK if fix else CRM);sheet(g,k,150,480,780,840,9,1);g.tx('作曲',210,590,56,INK,BK)
        for i,(s,d) in enumerate((('GOODMAN',.6),('WEBB',1.4))):
            z=1 if fix else ea((t-d)/.2);x=520 if i==0 else 800
            if z>0:g.tx(s,x,592,84*z+.1,RED,AN,al=.5)
            if fix:u=ea((t-.3-i*.25)/.18);g.line([(x-(140 if i==0 else 90),592),(x-(140 if i==0 else 90)+(280 if i==0 else 180)*u,540)],INK,16) if u>0 else 0
        z=ea((t-.9)/.18) if fix else 0
        if z>0:q=g.c;q.save();q.translate(540,1230);q.rotate(-.05);box(g,-350,-90,700,150,YEL,k,12);g.tx('SAMPSON',0,34,130,INK,AN,al=.5);q.restore()
    return fn
# ── Bitches Brew
def plug(g,t,T,A):
    t,k=T0(t);title(g,t,'BITCHES\nBREW',64,400,950,230,INK);u=io((t-.5)/.5);y=1080
    g.line([(-200,y+120),(60,y+160),(200+130*u,y)],INK,26);box(g,200+130*u,y-62,150,124,INK,k,0);[g.rect(350+130*u,y-40+i*60,60,20,CRM) for i in(0,1)]
    box(g,560,y-120,110,240,CRM,k,12);[g.dot(596,y-30+i*60,11,INK) for i in(0,1)];shp(g,[(670,y-26),(850,y-34),(960,y-130),(1000,y-120),(1000,y+120),(960,y+130),(850,y+34),(670,y+26)],GOLD,k,13);[box(g,700+i*48,y-100,30,70,GOLD,k+i,8) for i in range(3)]
    if u>=1:[bolt(g,x,yy,1.0+.25*((k+i)%2),YEL,k+i) for i,(x,yy) in enumerate(((610,870),(860,830),(740,1290),(960,1330)))]
    g.tx('插電的，比原聲的多',540,1430,66,INK,BK,al=.5,a=ea((t-1.7)/.3))
def days3(g,t,T,A):
    t,k=T0(t);title(g,t,'錄音室，三天',64,400,950,170,INK)
    for i in(-1,1):
        x=540+i*230;shp(g,oval(x,800,190,190,14),CRM,k,13);g.dot(x,800,46,INK)
        for j in range(3):a=t*4+j*2.094;g.line([(x+66*M.cos(a),800+66*M.sin(a)),(x+146*M.cos(a),800+146*M.sin(a))],INK,40)
    g.line([(150,960),(330,1040),(750,1040),(930,960)],INK,12);box(g,450,1005,180,80,INK,k,0)
    for i in range(3):
        z=ea((t-3.4-i*.4)/.16);z=max(z,.0001);x=230+i*310;box(g,x-120,1130,240,240,[YEL,TEAL,CRM][i],k+i,12) if z>.01 else 0
        if z>.01:g.rect(x-120,1130,240,56,INK);g.tx(f'第{i+1}天',x,1310,72,INK,BK,al=.5)
def fans(g,t,T,A):
    t,k=T0(t);title(g,t,'兩種反應',64,400,950,220);w=ea((t-2.3)/.2);b=abs(M.sin(t*10))*18
    bust(g,290,960,1.12,hx('#6A5A8C'),hx('#C9C4BA'),k,t,'sad');g.dot(258,911,24,INK,0);g.ring(258,911,34,INK,7);g.ring(328,911,34,INK,7);bub(g,90,520,400,190,CRM,k,(270,790),ea((t-.4)/.2))
    if t>.6:g.tx('背叛爵士',290,640,78,INK,BK,al=.5)
    if w>0:
        bust(g,790,960-b,1.12*w,RED,INK,k,t,'smile',1,[(130,120),(210,20),(170,-130)]);bub(g,590,520,400,190,YEL,k,(800,770),w);g.tx('太讚了',790,640,86,INK,BK,al=.5)
        for i in(-1,1):g.line([(980+i*18,770-b),(980+i*26,710-b)],INK,24);g.line([(980+i*18,770-b),(980+i*26,714-b)],SK,12)
    g.tx('老樂迷',290,1330,64,A,BK,al=.5);g.tx('搖滾樂迷',790,1330,64,A,BK,al=.5,a=w)
def goldrec(g,t,T,A):
    t,k=T0(t);title(g,t,'第一張金唱片',64,400,950,170,INK);box(g,190,490,700,880,hx('#5A3A22'),k,14);box(g,240,540,600,780,CRM,k,8);disc(g,540,850,250,t*2.2,RED,k,GOLD);box(g,390,1160,300,100,GOLD,k,9);g.tx('MILES DAVIS',540,1230,52,INK,AN,al=.5);a=k%4;[g.line([(x-34,y),(x+34,y)],INK,9) or g.line([(x,y-34),(x,y+34)],INK,9) for i,(x,y) in enumerate(((150,560),(940,640),(140,1240),(950,1180))) if i==a or i==(a+2)%4]
# ── Spain
def metro(g,t,T,A):
    t,k=T0(t);f=t>1.45;title(g,t,'突然變快' if f else '前奏結束',64,400,950,220);ph=1.9*min(t,1.45)*2+max(0,t-1.45)*13;a=.55*M.sin(ph);shp(g,[(420,560),(660,560),(800,1330),(280,1330)],hx('#B5713A'),k,14);shp(g,[(450,640),(630,640),(700,1130),(380,1130)],CRM,k,10,off=(0,0));x,y=540+560*M.sin(a),1130-560*M.cos(a);g.line([(540,1130),(x,y)],INK,18);mx,my=540+360*M.sin(a),1130-360*M.cos(a);box(g,mx-44,my-34,88,68,RED,k,9);g.dot(540,1130,30,INK)
    if f:[note1(g,[130,930,200,900][i]+20*M.sin(t*15+i),[700,760,1080,1150][i]-30*abs(M.sin(t*13+i)),1.2,[A,TEAL,RED,CRM][i],CRM) for i in range(4)];[g.line([(60+(i%2)*860,880+i*60),(170+(i%2)*860,880+i*60)],A,10,.7) for i in range(4)]
def rec60(g,t,T,A):
    t,k=T0(t);g.tx('1960',64,440,260,INK,AN);box(g,120,560,560,560,RED,k,14);u=io((t-.4)/.6);disc(g,400+330*u,840,250,t*3,YEL,k);box(g,120,560,560,560,hx('#D9482B'),k,14);shp(g,oval(400,760,110,110),YEL,k,0,off=(0,0));shp(g,[(120,1000),(260,900),(400,980),(540,890),(680,990),(680,1120),(120,1120)],INK,k,0,off=(0,0));g.tx('SKETCHES OF SPAIN',540,1300,112,INK,AN,al=.5,mw=950)
# ── Rocky
def sat(g,t,T,A):
    t,k=T0(t);title(g,t,'全球直播',64,400,950,240);shp(g,oval(540,1240,400,190,14),hx('#3B7DB8'),k,14);[shp(g,p,hx('#6FB36B'),k,9,off=(0,0)) for p in([(300,1200),(410,1130),(490,1180),(430,1290),(320,1300)],[(610,1140),(740,1150),(810,1230),(720,1290),(630,1230)])]
    q=g.c;q.save();q.translate(760,660);q.rotate(.3+.06*M.sin(t*3));box(g,-60,-60,120,120,CRM,k,12);[box(g,f*170-85,-44,170,88,TEAL,k,10) for f in(-1,1)];q.restore()
    for i in range(3):a=((t*1.1+i/3)%1);g.c.new_path();g.c.arc(700,750,70+a*250,1.75,2.6);g.col(A,1-a*.8);g.c.set_line_width(15);g.c.stroke()
    z=ea((t-1.7)/.2)
    if z>0:box(g,90,640,420,330,INK,k,0);box(g,120,670,360,270,BLU,k,8);q.save();q.translate(300,870);q.rotate(.9);q.scale(.34,.34);body(g,k,hx('#FF5D8F'),0,0,1);q.restore();g.line([(240,640),(180,560)],CRM,9);g.line([(330,640),(400,556)],CRM,9)
def naming(g,t,T,A):
    t,k=T0(t);g.tx('1969',64,440,240,INK,AN);q=g.c;shp(g,[(90,1010),(300,960),(420,800),(700,640),(930,700),(980,860),(860,950),(700,960),(620,1090),(340,1150),(90,1130)],hx('#FF9EB8'),k,14);[(g.dot(520+i*88,720-i*30 if i<4 else 660,24,INK),g.dot(520+i*88,720-i*30 if i<4 else 660,14,CRM)) for i in range(5)];g.rect(-140,1010,240,120,hx('#8A5A34'));[g.line([(-140,1030+i*26),(90,1030+i*26)],INK,5) for i in range(4)]
    s='Rocky';p=int(len(s)*cl((t-1.0)/1.2)+.001);q.save();q.translate(470,960);q.rotate(-.18);g.tx(s[:p],0,0,150,hx('#2E6B3A'),BK);w=g.tw(s[:p],BK,150);g.line([(w+14,-10),(w+150,-180)],INK,30);g.line([(w+26,-24),(w+148,-174)],YEL,16);q.restore();g.tx('把名字寫上琴頭',540,1330,84,INK,BK,al=.5)
# ── Wolf / Tiger
def fancy(g,t,T,A):
    t,k=T0(t);title(g,t,'要最華麗的',64,400,950,200);body(g,k,hx('#B5531F'),540,1110,.9)
    for i,p in enumerate(MP):
        z=ea((t-.8-i*.18)/.15);x,y=gx(p,540,1110,.9)
        if z>0:shp(g,[(x,y-34*z),(x+28*z,y),(x,y+34*z),(x-28*z,y)],[GOLD,TEAL,CRM][i%3],k+i,8,off=(0,0),w=1.5)
    for i,(x,y) in enumerate(((210,700),(870,760),(180,1180),(900,1240),(300,560),(790,560))):
        r=(50 if (k//2+i)%3 else 24);g.line([(x-r,y),(x+r,y)],A,10);g.line([(x,y-r),(x,y+r)],A,10)
def hours(g,t,T,A):
    t,k=T0(t);n=int(2000*cl(t/1.5));g.tx(str(n),64,440,270,INK,AN);g.tx('小時',1016,440,110,CRM,BK,al=1);shp(g,oval(330,830,230,230,14),CRM,k,14);[g.line([(330+190*M.cos(i*M.pi/6),830+190*M.sin(i*M.pi/6)),(330+214*M.cos(i*M.pi/6),830+214*M.sin(i*M.pi/6))],INK,10) for i in range(12)];a=t*9;g.line([(330,830),(330+170*M.cos(a),830+170*M.sin(a))],INK,14);g.line([(330,830),(330+110*M.cos(a/12-1),830+110*M.sin(a/12-1))],RED,20);g.dot(330,830,20,INK)
    x=770+70*M.sin(t*12);shp(g,[(600,1060),(940,1060),(940,1190),(600,1190)],hx('#B5531F'),k,12);box(g,x-110,970,220,84,YEL,k,11);box(g,x-60,900,120,76,hx('#8A5A34'),k,11);r=np.random.default_rng(k);[g.dot(x+130+r.uniform(-30,90),1060-r.uniform(0,130),8,CRM) for _ in range(9)];g.rect(-140,1190,1360,24,INK);g.tx('花了 6 年',540,1370,100,INK,BK,al=.5,a=ea((t-.9)/.3))
def auction(g,t,T,A):
    t,k=T0(t);n=int(1100*cl((t-1.4)/1.6));g.tx(f'{n}萬+',64,440,190,INK,BK);g.tx('美元',64+g.tw('1100萬+',BK,190)+26,440,96,CRM,BK);q=g.c;q.save();q.translate(330,1060);q.rotate(-.12);body(g,k,hx('#B5531F'),0,0,.78);q.restore()
    for i in range(3):
        u=abs(M.sin(t*4+i*1.3));x=660+i*140;y=1060-170*u;limb(g,[(x,1400),(x,y+110)],[TEAL,RED,CRM][i],36,k+i);shp(g,oval(x,y,66,66),YEL,k+i,11,off=(0,0));g.tx(str(7+i*5),x,y+24,66,INK,AN,al=.5)
    g.rect(-140,1392,1360,14,INK)
