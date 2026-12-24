from vid import *
SV='After_Seben.webm';JM='Jam_Session*';NL='Nederl*';CS='《After Seben》1929，Savoy 舞者｜公有領域';CJ='《Jam Session》1942｜Library of Congress｜公有領域';CN='荷蘭職業舞蹈錦標賽 1948｜公有領域'
big=lambda n,s,sz=700,c=INK,s2='':N(lambda g,t,T,A:(g.rise(n,540,1080,sz,t/.4,c=c,fam=fam(n),al=.5,mw=960),g.tx(s,540,1270,100,c,BK,al=.5,a=ea((t-.35)/.3),mw=940),g.tx(s2,540,1370,52,c,TM,al=.5,a=ea((t-.8)/.3),mw=900) if s2 else None),'acc')
def man(g,x,y,s,c,rot=0,lift=0,skirt=False):
    q=g.c;q.save();q.translate(x,y);q.rotate(rot);q.scale(s,s);g.dot(0,-300,42,c)
    if skirt:q.new_path();q.move_to(-34,-240);q.line_to(34,-240);q.line_to(82,-60);q.line_to(-82,-60);q.close_path();g.col(c);q.fill()
    else:g.rect(-38,-245,76,170,c,1,30)
    g.line([(-20,-80),(-26,60)],c,30);g.line([(20,-80),(26,60)],c,30);g.line([(-34,-215),(-70,-110+lift)],c,22);g.line([(34,-215),(70,-110+lift)],c,22);q.restore()
def flip(g,t,T,A):
    """背靠背 → 從背上翻過去"""
    title(g,t,'背靠背' if t<2.85 else '翻過去',64,400,950,210);p=io((t-2.95)/1.75);base=1360;g.line([(80,base+4),(1000,base+4)],CRM,5,.5)
    b=io((t-2.4)/.6)*(1-io((t-4.4)/.5));q=g.c
    q.save();q.translate(490,base-95);q.rotate(.55*b);q.translate(-490,-(base-95));man(g,490,base-95,1.55,CRM);q.restore()
    a=M.pi*p;R=330;px=490+130*M.cos(0)*(1-p)-0;x=620-360*p;y=base-95-420*M.sin(a);man(g,x,y,1.55 if True else 1,A,rot=-2*M.pi*p,skirt=True)
    if 0<p<1:
        for i in range(1,5):
            pp=cl(p-i*.07);aa=M.pi*pp;g.dot(620-360*pp,base-300-420*M.sin(aa),26-i*4,A,.35-.06*i)
def nocred(g,t,T,A):
    title(g,t,'編舞的是他',64,400,950,180)
    for i,(k,v) in enumerate((('舞團',"WHITEY'S LINDY HOPPERS"),('編舞頭銜','沒掛名'))):
        y=640+i*300;p=ea((t-.2-i*.5)/.35);g.tx(k,64,y,48,A,BK,a=p);g.rect(64,y+40,952*p,130,CRM if i==0 else INK,1 if i==0 else 0)
        if i==0:g.tx(v,96,y+130,72,INK,AN,a=p,mw=880)
        else:g.box(66,y+42,948*p,126,A,5);g.tx(v,540,y+128,72,A,BK,al=.5,a=ea((t-1.3)/.3))
CLIPA=dict(fx=.52,fy=.5)
SD8=[(0,VV(SV,14,4.5,'誰先把舞伴\n拋上天？','','LINDY HOP',first=True,credit=CS,fx=.5,fy=.45,z=1.0)),
(3.4,VV(SV,24,4.6,'還沒有\n空中動作','那時候，腳都在地上','1935 以前',tint=False,credit=CS,fx=.5,fy=.45,z=1.0)),
(7.08,B('savoy','SAVOY','紐約 Harlem 的舞廳','1935',ty=880,credit='Dayton Brandfield《The Savoy》1935–43｜公有領域',fx=.6,fy=.5)),
(10.1,V('frankie','FRANKIE\nMANNING','準備參加一場比賽','',tint=False,fx=.5,fy=.42,credit='本人，2008 年｜Rich Werden｜CC BY-SA 2.0')),
(12.9,VV(SV,104,3.4,'SHORTY\nSNOWDEN','舞伴 Big Bea','對手',tint=True,credit=CS+'，有他參演',fx=.75,fy=.45,z=1.12)),
(15.55,N(flip)),(21.5,N(lambda g,t,T,A:(title(g,t,'第一個\n空中動作',64,760,950,260,INK),g.tx('公認的 Lindy Hop aerial',66,1160,56,INK,BK,a=ea((t-.5)/.3))),'acc')),
(24.55,N(nocred)),(28.95,VV(SV,18.2,5.2,'下次看到\n就想起他','收藏起來','',credit=CS,fx=.5,fy=.45,z=1.0))]
SD8C=[(0,'第一個把舞伴拋上天的人，是誰？','Who was the first to throw his partner into the air?'),(3.4,'在那之前，Lindy Hop 還沒有任何空中動作','Before him, Lindy Hop had no aerials.'),(7.08,'1935 年，Harlem 的 Savoy 舞廳','1935, the Savoy Ballroom in Harlem.'),(10.1,'Frankie Manning 準備參加一場舞蹈比賽','Frankie Manning was entering a contest.'),(12.9,'對手是 Shorty Snowden 和 Big Bea','His rivals: Shorty Snowden and Big Bea.'),(15.55,'他和舞伴 Frieda Washington 背靠背','He and Frieda Washington stood back to back.'),(18.36,'一個翻身，就把她從自己背上翻過去','One roll, and he flipped her over his back.'),(21.5,'這被認為是第一個 Lindy 空中動作','It’s considered the first Lindy aerial.'),(24.55,'後來他幫 Whitey’s Lindy Hoppers 編舞','He later choreographed for Whitey’s Lindy Hoppers,'),(27.0,'卻沒掛上編舞頭銜','never officially credited.'),(28.95,'收藏起來，下次看到拋舉就會想起他','Save this, and think of him next time you see an aerial.')]
# Strayhorn
def drip(g,t,T,A):
    g.rise('1967',64,560,430,t/.4,fam=AN,c=CRM,mw=950);g.tx('食道癌，住進醫院',66,680,64,A,BK,a=ea((t-.5)/.3))
    g.rect(470,800,140,240,CRM,.9,26);g.rect(485,880,110,146,A,1,14);g.line([(540,1040),(540,1100)],CRM,8)
    for i in range(3):
        p=(t*.8+i/3)%1;g.dot(540,1110+p*p*300,13,A,1-p*.6)
    g.line([(80,1440),(1000,1440)],CRM,5,.4)
def cells(g,t,T,A):
    title(g,t,'BLOOD\nCOUNT',64,560,950,360,CRM);n=int(60*cl((t-.4)/(T-1.6)));rng=np.random.default_rng(4)
    for i in range(60):
        x,y=64+(i%12)*86+20,1110+(i//12)*66;g.dot(x,y,24 if i<n else 9,A if i<n else CRM,1 if i<n else .3)
    g.tx('血球計數',1016,1035,60,A,BK,al=1,a=ea((t-2.2)/.3))
CSH='Billy Strayhorn 本人，1946–48｜William P. Gottlieb｜公有領域'
J4=[(0,B('sh','在病床上\n寫的一首歌','','',first=True,ty=800,fx=.5,fy=.4,credit=CSH+'｜非病床')),(3.85,V('sh58','BILLY\nSTRAYHORN','作曲家、鋼琴手','',tint=False,fx=.6,fy=.3,credit='Carl Van Vechten，1958｜公有領域')),
(5.45,V('duo','搭檔\nDUKE ELLINGTON','合作了將近三十年','',fx=.35,fy=.4,credit='左起 Strayhorn、Ellington，1946｜公有領域')),(8.6,N(drip)),(11.7,N(cells)),
(17.0,B('sh','送去給\n樂團','最後的作品之一','',tint=False,ty=780,fx=.3,fy=.75,z=1.5,credit=CSH)),(21.05,big('51','歲，同年五月過世')),
(24.2,VV(JM,54,3.2,'DUKE\nELLINGTON','很快帶著樂團進錄音室','',tint=False,credit=CJ,fx=.52,fy=.45)),(26.75,VB(JM,154.5,3,'錄了一整張','他的曲子','',ty=880,credit=CJ,fx=.5,fy=.5)),
(28.75,N(lambda g,t,T,A:(title(g,t,'AND HIS\nMOTHER\nCALLED\nHIM BILL',64,620,950,300,INK),),'acc')),(32.6,V('hodges','JOHNNY\nHODGES','薩克斯風，吹主旋律','',tint=False,fx=.75,fy=.55,z=1.15,credit='William P. Gottlieb｜Library of Congress｜公有領域')),
(35.6,B('sh','想想\n那雙手','下次聽 Blood Count','',ty=720,fx=.35,fy=.85,z=1.9,credit=CSH))]
J4C=[(0,'有一首爵士曲，是作曲家躺在病床上寫的','One jazz tune was written by a composer lying in a hospital bed.'),(3.85,'他是 Billy Strayhorn','He was Billy Strayhorn,'),(5.45,'和 Duke Ellington 合作了將近三十年','Duke Ellington’s partner for nearly thirty years.'),(8.6,'一九六七年，他因為食道癌住進醫院','In 1967 he was in hospital with esophageal cancer.'),(11.7,'他在病床上寫了一首曲子，叫 Blood Count','From his bed he wrote a piece called Blood Count.'),(15.1,'意思是血球計數',''),(17.0,'他把譜送去給樂團','He sent the score to the band;'),(18.85,'這是他最後的作品之一','it was among his last works.'),(21.05,'同年五月他過世，只有五十一歲','He died that May, at just fifty-one.'),(24.2,'Ellington 很快帶著樂團進錄音室','Ellington soon took the band into the studio'),(26.75,'錄了一整張他的曲子','to record an album of his music.'),(28.75,'專輯名字叫 And His Mother Called Him Bill','The album: And His Mother Called Him Bill.'),(32.6,'薩克斯手 Johnny Hodges 吹主旋律','Johnny Hodges played the melody on alto sax.'),(35.6,'下次聽 Blood Count，想想病床上寫譜的那雙手','Next time you hear it, think of the hands writing in that bed.')]
# Quickstep
def fam3(g,t,T,A):
    title(g,t,'還有三個祖先',64,400,950,170)
    for i,s in enumerate(('SHAG','PEABODY','ONE-STEP')):
        p=ea((t-[.95,1.75,2.4][i])/.3);g.rect(64,560+i*230,952*p,195,[A,CRM,hx('#4F8F7A')][i],1,10);g.tx(s,104,560+i*230+150,150,INK,AN,a=p)
def bpm(g,t,T,A):
    g.rise('48–52',540,760,360,t/.4,fam=AN,c=CRM,al=.5,mw=950);g.tx('每分鐘幾小節',540,880,72,A,BK,al=.5,a=ea((t-.3)/.3));b=t*50/60*4
    for i in range(4):on=int(b)%4==i;g.dot(220+i*213,1150,(80 if on else 40)*(1-.3*(b%1) if on else 1),A if i==0 and on else CRM,1 if on else .35)
    g.tx('示意速度',1016,1420,30,CRM,TC,al=1,a=.6)
def y27(g,t,T,A):
    g.rise('1927',540,900,560,t/.4,c=INK,fam=AN,al=.5);g.tx('正式定下標準舞步',540,1040,84,INK,BK,al=.5,a=ea((t-.4)/.3))
    for i in range(8):
        p=ea((t-.6-i*.2)/.15);x=130+i*117;y=1290+(-50 if i%2 else 50);g.rect(x-22,y-52,44*p,76*p,INK,1,22);g.rect(x-18,y+32,36*p,30*p,INK,1,14)
SD9=[(0,VB(NL,96,4,'狐步\n跳快了','就變成另一支舞','',first=True,ty=800,credit=CN,fx=.5)),(2.55,V('lip','QUICKSTEP','快步舞','',tint=True,fx=.5,fy=.3,credit='Wilma Lippens，1983｜Yolanl｜CC BY 4.0')),
(6.25,VB(NL,5,4.2,'1920s','在英國的舞廳裡成型','',tint=False,ty=900,credit=CN+'，示意',fx=.5)),(9.35,VV(NL,101,8,'FOXTROT','越跳越快','',credit=CN,fx=.5,sp=(.8,2.6))),
(12.5,B('ch27','CHARLESTON','混進當時最紅的爵士舞','1927',tint=False,ty=900,fx=.55,fy=.5,z=1.05,credit='Agence Rol／BnF，1927｜公有領域')),(15.5,N(fam3)),(19.2,N(y27,'acc')),(22.35,N(bpm)),
(25.45,VB(NL,62,4,'像在飛','整個舞池都是跑道','',ty=900,credit=CN,fx=.5)),(28.55,VB(NL,30,5.2,'下次看國標\n就認得它','收藏起來','',tint=False,ty=760,credit=CN,fx=.5,z=1.1))]
SD9C=[(0,'狐步跳快了，就變成另一支舞','Speed up the foxtrot, and you get a new dance.'),(2.55,'這支舞叫 Quickstep，中文叫快步舞','It’s called the Quickstep.'),(6.25,'1920 年代，它在英國的舞廳裡成型','It took shape in 1920s England.'),(9.35,'舞者把原本優雅的 foxtrot 跳得更快','Dancers took the foxtrot faster,'),(12.5,'再混進當時最紅的爵士舞 Charleston','and mixed in the hit dance of the day, the Charleston.'),(15.5,'它的祖先還有 shag、peabody 和 one-step','Its ancestors also include shag, peabody and one-step.'),(19.2,'1927 年，它被正式定下標準舞步','In 1927, it was standardized.'),(22.35,'每分鐘要跳 48 到 52 小節的音樂','It’s danced at 48 to 52 bars per minute.'),(25.45,'所以看起來，舞者像在整個舞池上飛','That’s why it looks like flying across the floor.'),(28.55,'收藏起來，下次看國標比賽就認得它','Save this, and you’ll spot it at the next competition.')]
# Paso
def march(g,t,T,A):
    title(g,t,'行軍',64,440,950,260);g.tx('西班牙步兵的快速節奏',66,540,54,A,BK,a=ea((t-.4)/.3))
    for r in range(3):
        for i in range(7):
            x=(i*180+t*150+r*60)%1260-90;b=abs(M.sin(t*6.2+i*.0));k=M.sin(t*6.2);y=1330-r*0-(2-r)*210;g.dot(x,y-150-b*10,24,CRM,.4+.3*r);g.rect(x-22,y-122-b*10,44,80,CRM,.4+.3*r,18);g.line([(x,y-50),(x+36*k,y+16)],CRM,14,.4+.3*r);g.line([(x,y-50),(x-36*k,y+16)],CRM,14,.4+.3*r)
def bull(g,t,T,A):
    q=g.c;p=ea(t/.4);g.col(INK,p);q.new_path();q.arc(540,860,170,0,7);q.fill();q.set_line_width(56);q.set_line_cap(1)
    for s in(-1,1):q.new_path();q.move_to(540+s*140,790);q.curve_to(540+s*330,800,540+s*360,640,540+s*320,540);q.stroke()
    q.new_path();q.move_to(390,900);q.line_to(690,900);q.line_to(630,1120);q.line_to(450,1120);q.close_path();q.fill();g.dot(500,1060,16,A);g.dot(580,1060,16,A)
    z=ea((t-.9)/.25);g.line([(190,1180),(190+700*z,1180-660*z)],CRM,34,1 if z>0 else 0);g.tx('從來不是牛',540,1370,120,CRM,BK,al=.5,a=z)
SP=[(0,B('sur','法國人\n跳出來的？','西班牙的音樂','',first=True,ty=800,fx=.4,fy=.35,z=1.02,credit='Sergey Surkov、Melia，2010｜Елена Зайчиковна｜CC BY-SA 3.0')),(3.05,B('wdsf','PASO\nDOBLE','西班牙文是「雙步」','',tint=False,ty=780,fx=.6,fy=.5,credit='WDSF 世界賽，2015｜Ailura｜CC BY-SA 3.0 at')),(5.95,N(march)),
(9.45,V('alg','和鬥牛\n連在一起','《Algabeño》樂譜封面，1908','19 世紀',tint=True,fx=.45,fy=.42,z=1.15,credit='Casa Dotesio／BNE｜CC BY-SA 4.0')),(12.55,B('alg','鬥牛士\n進場','樂隊就奏起它','',tint=False,ty=800,fx=.37,fy=.38,z=1.45,credit='Casa Dotesio／BNE，1908｜CC BY-SA 4.0')),
(15.25,big('1930s','透過法國舞蹈學校走紅',460)),(18.65,V('sur','男生\n＝鬥牛士','','',tint=True,fx=.42,fy=.2,z=1.3,credit='Sergey Surkov，2010｜Елена Зайчиковна｜CC BY-SA 3.0')),(20.6,V('siv','女生\n＝斗篷','他手上揮動的那一塊','',tint=False,fx=.6,fy=.45,z=1.05,credit='Kristina Raczova，2012｜Ailura｜CC BY-SA 3.0')),(23.2,N(bull,'acc')),
(25.7,B('wdsf','你以為\n她演牛嗎？','留言告訴我','',ty=760,fx=.45,fy=.4,z=1.15,credit='WDSF 世界賽，2015｜Ailura｜CC BY-SA 3.0 at'))]
SPC=[(0,'西班牙的音樂，法國人跳出來的舞？','Spanish music, but a dance made by the French?'),(3.05,'Paso Doble，西班牙文是「雙步」','Paso Doble means “double step” in Spanish.'),(5.95,'它最早是西班牙步兵的快速行軍節奏','It began as a fast march for Spanish infantry.'),(9.45,'到了 19 世紀，才和鬥牛連在一起','Only in the 19th century did it join the bullfight.'),(12.55,'鬥牛士進場的時候，樂隊就奏起它','It played as the matadors entered the ring.'),(15.25,'1930 年代，它透過法國舞蹈學校走紅','In the 1930s, French dance schools made it popular.'),(18.65,'舞裡的男生，是鬥牛士','In the dance, the leader is the matador.'),(20.6,'女生通常是他手上揮動的斗篷','The follower is usually his cape.'),(23.2,'但女生從來都不是那頭牛','But the follower is never the bull.'),(25.7,'你一直以為女生演的是牛嗎？','Did you think she was playing the bull?')]
# Napoleon
def ladder(g,t,T,A):
    title(g,t,'本人不肯來',64,400,950,180) if t<2.6 else title(g,t-2.6,'兒子上梯子',64,400,950,180);p=ea((t-.2)/.5)
    for s in(-1,1):g.line([(540+s*110,1440),(540+s*70,1440-800*p)],INK,22)
    for i in range(8):
        if i/8<p:g.line([(540-108+i*5,1400-i*100),(540+108-i*5,1400-i*100)],INK,16)
    k=io((t-2.9)/1.5)
    if t>2.7:
        x,y=540,1430-560*k;q=g.c;g.dot(x,y-330,50,CRM);g.rect(x-48,y-270,96,190,CRM,1,34);g.line([(x-20,y-90),(x-34,y)],CRM,34);g.line([(x+20,y-90),(x+30,y-40)],CRM,34);g.line([(x-34,y-240),(x-100,y-150)],CRM,24);r=ea((t-4.5)/.4);g.line([(x+34,y-240),(x+130,y-150-230*r)],CRM,24)
def alps(g,t,T,A):
    title(g,t,'都帶兵\n翻過去',64,400,950,190);q=g.c;g.col(CRM,.9);q.new_path();q.move_to(0,1460);[q.line_to(x,y) for x,y in((180,1120),(300,1220),(540,800),(700,1010),(820,930),(1080,1240),(1080,1460))];q.close_path();q.fill()
    P=[(0,1440),(180,1100),(300,1200),(540,780),(700,990),(820,910),(1080,1220)]
    for i,(n,c) in enumerate((('漢尼拔',INK),('查理曼',A),('拿破崙',hx('#3A6DB5')))):
        s=cl((t-.5-i*.35)/2.4)*6;j=min(5,int(s));f=s-j;x=P[j][0]+(P[j+1][0]-P[j][0])*f;y=P[j][1]+(P[j+1][1]-P[j][1])*f;g.dot(x,y-26,30,A if i!=1 else hx('#E2A33B'))
        g.tx(n,min(max(x,110),970),y-76,44,CRM,BK,al=.5)
CD='大衛《拿破崙越過阿爾卑斯山》｜公有領域';CL='德拉羅什，1850，沃克美術館｜公有領域'
AN5=[(0,B('david','他騎的\n不是這匹','名畫裡是戰馬','',first=True,tint=False,color=True,ty=820,fx=.45,fy=.4,credit=CD)),(3.8,B('delaroche','是騾子','','',tint=False,color=True,ty=880,fx=.5,fy=.5,credit=CL)),
(7.0,V('pass','大聖伯納\n山口','帶兵進攻義大利北部','1800.5',tint=False,color=True,fx=.5,fy=.4,credit='Photochrom Print Collection｜公有領域')),(14.4,V('david','國王\n訂的畫','西班牙卡洛斯四世，找了畫家大衛','',tint=False,color=True,fx=.45,fy=.25,z=1.1,credit=CD)),
(19.25,B('david','冷靜地\n騎烈馬','拿破崙自己的要求','',tint=False,color=True,ty=800,fx=.55,fy=.2,z=1.6,credit=CD)),(23.95,N(ladder,'acc')),
(29.8,V('rocks','漢尼拔\n查理曼','刻在腳下的石頭上','',tint=False,color=True,fx=.5,fy=1,z=1,credit=CD+'局部')),(33.3,N(alps)),(36.35,split('david','delaroche','畫裡','真實',dict(fx=.5,fy=.35),dict(fx=.5,fy=.42),.1,CL)),
(41.2,V('delaroche','另一個\n版本','畫家德拉羅什','1850',tint=False,color=True,fx=.5,fy=.33,credit=CL)),(44.7,B('delaroche','有嚮導\n牽著走','','',tint=False,color=True,ty=840,fx=.62,fy=.55,z=1.5,credit=CL)),
(48.4,split('david','delaroche','宣傳','寫實',dict(fx=.45,fy=.3,z=1.1),dict(fx=.5,fy=.35,z=1.1),2.0,CD+'；'+CL)),(51.95,split('david','delaroche','騎戰馬','騎騾子',dict(fx=.5,fy=.5),dict(fx=.55,fy=.6),3.5,CD+'；'+CL))]
AN5C=[(0,'名畫裡，拿破崙騎著躍起的戰馬過山','In the famous painting, Napoleon rides a rearing warhorse.'),(3.8,'但他真正騎的，是一頭騾子','In reality, he rode a mule.'),(7.0,'1800年5月，拿破崙帶兵翻越','In May 1800, Napoleon led his army'),(9.95,'阿爾卑斯山的大聖伯納山口','over the Great St Bernard Pass'),(12.5,'進攻義大利北部','to invade northern Italy.'),(14.4,'西班牙國王卡洛斯四世，向畫家大衛訂了這幅畫','King Charles IV of Spain commissioned it from David.'),(19.25,'拿破崙的要求是：','Napoleon’s request:'),(20.6,'把他畫成「冷靜地騎在烈馬上」','“calm, on a fiery steed.”'),(23.95,'他卻不肯來當模特兒','But he refused to sit,'),(25.9,'大衛只好讓自己的兒子，爬上梯子擺姿勢','so David had his own son pose on a ladder.'),(29.8,'腳下的石頭，刻著漢尼拔和查理曼的名字','The rocks bear the names of Hannibal and Charlemagne,'),(33.3,'他們也都帶兵翻過阿爾卑斯山','who also led armies over the Alps.'),(36.35,'真實的過山，天氣晴朗','The real crossing: fine weather,'),(39.0,'拿破崙騎的是騾子','and Napoleon on a mule.'),(41.2,'1850年，德拉羅什畫了另一個版本','In 1850, Delaroche painted another version:'),(44.7,'拿破崙騎著騾子，由當地嚮導牽著走','Napoleon on a mule, led by a local guide.'),(48.4,'同一趟路，一幅是宣傳，一幅是寫實','Same journey: one is propaganda, the other realism.'),(51.95,'你比較想看哪一個拿破崙？','Which Napoleon would you rather see:'),(54.1,'騎戰馬的，還是騎騾子的？','on the warhorse, or on the mule?')]
# Carmen
def late(g,t,T,A):
    title(g,t,'唱在拍子\n後面一點',64,400,950,190);b=t*1.5
    g.tx('拍子',64,840,44,CRM,BK);g.tx('她',64,1120,44,A,BK)
    for i in range(6):
        x=150+i*150;on=b>i;g.dot(x,920,40,CRM,1 if on else .25);o2=b>i+.38;g.dot(x+60,1200,52,A,1 if o2 else .2)
        g.line([(x,965),(x,1290)],CRM,3,.25)
J6=[(0,B('carmen','合寫的歌\n被偶像錄了','','',first=True,ty=820,fx=.5,fy=.35,credit='Carmen McRae，1960｜Associated Booking Corp.｜公有領域')),(4.05,V('carmen','CARMEN\nMcRAE','生在紐約哈林區','1920',tint=False,fx=.5,fy=.3,credit='Associated Booking Corp.，1960｜公有領域')),
(8.85,V('bil46','認識了\nBILLIE','八歲學琴，十七歲遇見她','17 歲',tint=True,fx=.25,fy=.4,credit='Billie Holiday，1946｜William P. Gottlieb｜公有領域')),(12.95,B('bil','DREAM\nOF LIFE','Billie 錄下她合寫的歌','1939',tint=False,ty=820,fx=.5,fy=.4,credit='Billie Holiday，1947｜William P. Gottlieb｜公有領域')),
(16.7,V('piano','先當\n鋼琴手','在 Benny Carter 等人的樂團','',tint=True,fx=.5,fy=.5,credit='鋼琴示意｜FingerWiki｜CC BY-SA 4.0')),(20.7,B('bil','最大的\n影響','她一直這樣說 Billie','',ty=800,fx=.55,fy=.3,z=1.35,credit='Billie Holiday，1947｜William P. Gottlieb｜公有領域')),
(23.65,N(late)),(28.25,V('monk','CARMEN\nSINGS MONK','一整張 Thelonious Monk 的歌','1990',tint=True,fx=.5,fy=.35,credit='Thelonious Monk，1947｜William P. Gottlieb｜公有領域')),(33.65,B('carmen','想想\n那首歌','被前輩錄下的早年作品','',tint=False,ty=800,fx=.5,fy=.33,z=1.25,credit='Associated Booking Corp.，1960｜公有領域'))]
J6C=[(0,'她年輕時寫的一首歌','A song she wrote as a young woman'),(1.7,'被 Billie Holiday 錄成了唱片','was recorded by Billie Holiday.'),(4.05,'她是歌手 Carmen McRae','She was singer Carmen McRae,'),(6.2,'一九二零年生在紐約哈林區','born in Harlem, New York, in 1920.'),(8.85,'她八歲學鋼琴，十七歲認識了 Billie Holiday','She studied piano at eight and met Billie Holiday at seventeen.'),(12.95,'一九三九年，Billie 錄下她寫的 Dream of Life','In 1939 Billie recorded her song Dream of Life.'),(16.7,'她先當鋼琴手，在 Benny Carter 等人的樂團裡工作','She first worked as a pianist, in bands such as Benny Carter’s.'),(20.7,'她一直說，Billie 是她最大的影響','She always named Billie as her biggest influence.'),(23.65,'她唱歌咬字很清楚','Her diction was crystal clear,'),(25.75,'常常故意唱在拍子後面一點','and she often sang a little behind the beat.'),(28.25,'一九九零年，她出了一整張 Thelonious Monk 的歌','In 1990 she released a whole album of Monk’s tunes,'),(31.45,'叫 Carmen Sings Monk','Carmen Sings Monk.'),(33.65,'下次聽她唱歌','Next time you hear her,'),(35.05,'想想那首被前輩錄下的早年作品','think of the early song her idol recorded.')]
RD,BL,GR,TE,OR=map(hx,('#D9482B','#2E78B8','#B5382A','#2F8F83','#E2A33B'))
E={'sd8':(RD,SD8,SD8C,'b2_08_frankie.mp4','SOCIAL DANCE 101',33.514),'j4':(hx('#C8323A'),J4,J4C,'jazz_ep74.mp4','JAZZ 101',41.3),'sd9':(TE,SD9,SD9C,'b2_09_quickstep.mp4','SOCIAL DANCE 101',33.1),'sp':(hx('#C8323A'),SP,SPC,'b2_10_pasodoble.mp4','SOCIAL DANCE 101',29.4333),'an':(hx('#B5382A'),AN5,AN5C,'mh50.mp4','ART 101',57.6667),'j6':(hx('#D08A2E'),J6,J6C,'ep76_fix.mp4','JAZZ 101',39.7)}
if __name__=='__main__':
    k=sys.argv[1];A,S,Cc,src,tag,du=E[k];render(k,A,S,Cc,src,f'out_{k}.mp4',tag,du,stills=f'st_{k}.jpg' if len(sys.argv)>2 else None)
