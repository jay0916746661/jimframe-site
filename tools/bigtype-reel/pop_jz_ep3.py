from jz import *
def cymbal(g,q,x,y,r,sq,rot,c=None):
    c=c or GOLD;q.save();q.translate(x,y);q.rotate(rot);q.scale(1,max(.06,sq));g.dot(0,0,r,hx('#8E6A1E'),1);g.dot(0,-r*.03,r*.97,c,1)
    for k in(.84,.68,.52,.38):q.new_path();q.arc(0,0,r*k,0,7);g.col(hx('#8E6A1E'),.55);q.set_line_width(r*.018);q.stroke()
    g.dot(0,0,r*.2,hx('#F1C765'),1);g.dot(0,0,r*.04,NAV,1);q.restore()
def spincym(F,t):
    g=C(F);q=g.c;s=abs(math.cos(t*2.2));cymbal(g,q,540,900,290,.25+.7*s,t*.5)
    for i in range(3):v=(t*.8+i/3)%1;q.new_path();q.arc(540,900,300+220*v,0,7);g.col(GOLD,.45*(1-v));q.set_line_width(8);q.stroke()
def myth(F,t):
    """電影版：鈸飛向頭；打叉"""
    g=C(F);q=g.c;g.dot(810,800,88,SKY,1);g.rect(715,905,190,260,SKY,1,60);g.tx('Parker',810,1120,48,CRM,AN,al=.5)
    u=(t%1.9)/1.1;u=min(1,u);cymbal(g,q,170+500*u,1010-230*math.sin(u*1.9),105,.35+.5*abs(math.sin(t*9)),t*6)
    for i in range(3):g.rect(60+500*u-70-i*50,1010-230*math.sin(u*1.9)-20+i*22,70,8,CRM,.35)
    g.tx('電影裡的說法',300,690,50,GOLD,BK,al=.5)
def floorcym(F,t,x=False):
    """真實版：鈸掉在地上，噹一聲"""
    g=C(F);q=g.c;g.rect(0,1120,1080,6,CRM,.8);g.dot(850,800,84,SKY,1);g.rect(760,900,180,220,SKY,1,56);g.tx('Parker',850,1070,46,CRM,AN,al=.5)
    d=.9;u=cl(t/d)
    if u<1:cymbal(g,q,200+220*u,700+390*u*u,150,.3+.6*abs(math.sin(t*8)),t*3)
    else:
        v=t-d;w=math.exp(-v*1.6);cymbal(g,q,420,1095,165,.16+.12*w*abs(math.sin(v*16)),.16*w*math.sin(v*14))
        for i in range(4):
            z=(v-i*.18)
            if 0<z<1.6:q.new_path();q.arc(420,1090,150+300*z,3.1416,0);g.col(GOLD,.7*(1-z/1.6));q.set_line_width(10);q.stroke()
        g.tx('噹——',400,820-20*min(1,v),170*bk(v/.3),GOLD,BK,al=.5,a=cl(3.2-v) if not x else 1)
    if x and t>1.5:
        k=ea((t-1.5)/.3);q.new_path();q.arc(850,800,120,0,7);g.col(BUR,k);q.set_line_width(16);q.stroke();g.tx('沒有砸到頭',820,660,54,BUR if 0 else CRM,BK,al=.5,a=k)
def chords(F,t):
    """和弦往前走，他的音慢慢對不上"""
    g=C(F);q=g.c;L=['Dm7','G7','Cmaj7','A7'];n=int(t/.85)%4
    for i,s in enumerate(L):
        x=165+i*250;on=i==n;g.rect(x-108,640-(10 if on else 0),216,130,GOLD if on else CRM,1 if on else .16,16);g.tx(s,x,725-(10 if on else 0),58,NAV if on else CRM,AN,al=.5)
    for i in range(5):g.rect(60,850+i*52,960,4,CRM,.5)
    m=cl((t-1.6)/1.4)
    for i in range(7):
        x=110+i*145;bad=i>=3 and t>1.6+(i-3)*.25;y=1058-i*26+(m*70*math.sin(i*2.7+t*6) if bad else 0);r=.35*math.sin(t*7+i) if bad else 0
        if t<i*.28:continue
        q.save();q.translate(x,y);q.rotate(r);g.dot(0,0,27,BUR if bad else GOLD,1);g.rect(20,-118,8,118,BUR if bad else GOLD,1);q.restore()
def practice(F,t):
    """唱片轉、針一直拉回去重聽"""
    g=C(F);q=g.c;x,y=430,900;g.rect(110,600,860,590,hx('#4A2A1C'),1,24);g.dot(x,y,262,INK,1)
    for r in range(110,255,18):q.new_path();q.arc(x,y,r,0,7);g.col(CRM,.13);q.set_line_width(3);q.stroke()
    a=t*3.4;g.dot(x,y,92,GOLD,1);q.save();q.translate(x,y);q.rotate(a);g.tx('BLUES',0,-34,34,NAV,AN,al=.5);g.rect(-4,40,8,36,NAV,.7);q.restore();g.dot(x,y,9,CRM,1)
    k=(t%1.5)/1.5;th=2.55+.28*k;q.save();q.translate(850,690);q.rotate(th);g.dot(0,0,44,CRM,1);g.rect(0,-9,330,18,CRM,1,8);g.rect(318,-24,62,48,BUR,1,8);q.restore()
    n=1+int(t/1.5);g.tx(f'第 {n*40} 遍',800,1140,1,CRM) if 0 else None;g.tx('再一遍',830,1130,60,GOLD,BK,al=.5,a=1-abs(k-.1)*1.0)
def nominees(F,t,L=None):
    """入圍名單信封，逐張翻開"""
    g=C(F);q=g.c;L=L or [('JUSTIN BIEBER',.0),('DRAKE',2.0),('MUMFORD & SONS',3.0),('FLORENCE + THE MACHINE',3.7),('ESPERANZA SPALDING',4.1)]
    for i,(s,d) in enumerate(L):
        p=ea((t-d)/.35)
        if p<=0:continue
        y=662+i*104;e=i==4;g.rect(110-600*(1-p),y,860,94,GOLD if e else CRM,1 if e else .93,14);z=min(58,58*760/max(1,g.tw(s,AN,58)));g.tx(s,540-600*(1-p),y+68,z,NAV,AN,al=.5)
def envelope(F,t):
    g=C(F);q=g.c;o=ea(cl((t-.2)/.5));y=960;up=ea(cl((t-.7)/.5));g.rect(210,y-240*up-60,660,330,CRM,1,10)
    if up>0:g.tx('ESPERANZA',540,y-240*up+62,100,BUR,AN,al=.5,a=up);g.tx('SPALDING',540,y-240*up+160,100,BUR,AN,al=.5,a=up)
    poly_(q,[(170,y-90),(540,y+110),(910,y-90),(910,y+230),(170,y+230)]);g.col(GOLD,1);q.fill();q.new_path();q.move_to(170,y+230);q.line_to(470,y+70);q.move_to(910,y+230);q.line_to(610,y+70);g.col(NAV,.3);q.set_line_width(5);q.stroke()
    if o<1:poly_(q,[(170,y-90),(540,y-90+200*(1-2*o)),(910,y-90)]);g.col(hx('#C98F24'),1);q.fill()
    if t>1.2:
        for i in range(44):v=(t-1.2)*.55+(i*.37)%1;v%=1;g.rect((i*97)%1060+10,560+640*v,14,22,(GOLD,TEA,BUR,CRM)[i%4],1-v*.6)
def wiki(F,t):
    """頁面被亂改：名字被塗改、游標亂跳（示意，不寫真實內容）"""
    g=C(F);q=g.c;g.rect(110,600,860,590,CRM,1,18);g.rect(110,600,860,64,INK,.16,18)
    for i in range(3):g.dot(150+i*38,632,11,(BUR,GOLD,TEA)[i],1)
    g.tx('Esperanza Spalding',150,745,60,INK,AN);g.rect(150,770,780,4,INK,.3)
    for i in range(6):
        y=805+i*58;w=(560,480,600,420,540,460)[i];g.rect(150,y,w,18,INK,.28);d=.5+i*.33
        if t>d:
            p=ea((t-d)/.2);g.rect(150,y-8,w*p,34,BUR,.85,4);g.tx('@#%&!?',170,y+20,34,CRM,AN,a=p)
    g.rect(765,800,165,210,INK,.15,8);x=540+300*math.sin(t*5.3);y=920+150*math.sin(t*7.1);poly_(q,[(x,y),(x,y+62),(x+15,y+47),(x+30,y+76),(x+42,y+70),(x+28,y+42),(x+48,y+42)]);g.col(INK,1);q.fill_preserve();g.col(CRM,1);q.set_line_width(4);q.stroke()
def strings_(g,q,x,y,s,body,rot=0,bow=None,t=0):
    q.save();q.translate(x,y);q.rotate(rot);q.scale(s,s);g.rect(-13,-420,26,300,INK,1,8);q.new_path();q.arc(0,-438,26,0,7);g.col(body,1);q.set_line_width(14);q.stroke()
    q.new_path();q.move_to(0,-165);q.curve_to(120,-165,130,-50,74,-10);q.curve_to(66,10,70,30,88,50);q.curve_to(170,120,120,232,0,232);q.curve_to(-120,232,-170,120,-88,50);q.curve_to(-70,30,-66,10,-74,-10);q.curve_to(-130,-50,-120,-165,0,-165);g.col(body,1);q.fill()
    g.rect(-20,-130,40,190,INK,1,6);g.rect(-44,92,88,12,CRM,1)
    for i in range(4):g.rect(-13+i*8,-400,2.5,590,CRM,.9)
    if bow is not None:q.save();q.translate(150*math.sin(t*5),60);q.rotate(.12);g.rect(-260,-5,520,10,CRM,1,4);q.restore()
    q.restore()
def violinbass(F,t):
    g=C(F);q=g.c;p=ea(cl((t-2.4)/.6));strings_(g,q,300-40*p,930,.62,hx('#B5622A'),-.25,1,t);g.tx('5 歲　小提琴',280,1165,52,CRM,BK,al=.5)
    if p>0:strings_(g,q,790+500*(1-p),925,.92,hx('#8C4320'),.06);g.tx('十幾歲　貝斯',790,1172,52,GOLD,BK,al=.5,a=p)
def gap43(F,t):
    """1965 → 2008 年份跑動"""
    g=C(F);q=g.c;p=ea(cl((t-.3)/2.2));y=int(1965+43*p);g.rect(110,1010,860,8,CRM,.35);g.rect(110,1010,860*p,8,GOLD,1)
    for i in range(44):x=110+i*20;g.rect(x-2,990 if i%5 else 975,4,24 if i%5 else 54,GOLD if i/43<=p else CRM,1 if i/43<=p else .3)
    g.tx(str(y),540,900,270,GOLD,AN,al=.5);medal(F,t,150,1110,62,'1965');medal(F,t-2.5,930,1110,62,'2008',TEA)
def river(F,t):
    """琴鍵變成河"""
    g=C(F);q=g.c;n=22
    for i in range(n):
        x0=-20+i*52;w=46*math.sin(x0/170+t*1.8);y=860+w;h=330;poly_(q,[(x0,y),(x0+48,860+46*math.sin((x0+48)/170+t*1.8)),(x0+48,1230),(x0,1230)]);g.col(CRM,1);q.fill()
        if i%7 not in(2,6):g.rect(x0+34,y+2,30,150,INK,1,5)
    for L in range(3):
        q.new_path()
        for x in range(0,1101,20):(q.move_to if x==0 else q.line_to)(x,820-L*52+46*math.sin(x/170+t*1.8-L*.5))
        g.col((SKY,TEA,GOLD)[L],.95);q.set_line_width(20-5*L);q.stroke()
def shock(F,t):
    g=C(F);q=g.c
    for i in range(15):
        r=i//5;x=170+(i%5)*185+(r%2)*40;y=740+r*165;d=.5+((i*7)%15)*.05;k=bk((t-d)/.3) if t>d else 0;g.dot(x,y,56,(GOLD,TEA,SKY,BUR)[(i*3)%4],1)
        for s in(-1,1):g.dot(x+s*19,y-8,6+7*k,CRM,1);g.dot(x+s*19,y-8,5,INK,1)
        if k>0:q.save();q.translate(x,y+27);q.scale(1,1.25);g.dot(0,0,12*k,INK,1);q.restore()
        else:g.rect(x-16,y+24,32,6,INK,1,3)
        if k>0:g.tx('!',x+62,y-44,62*k,CRM,AN,al=.5)
def age(F,t):
    g=C(F);n=int(67-56*ea(cl((t-1.7)/1.1)));g.tx(str(n),540,1090,420,GOLD,AN,al=.5);g.tx('歲',850,1090,80,CRM,BK)
def sleeve(F,t):
    g=C(F);q=g.c;p=ea(cl((t-.7)/.7));x=420;g.dot(x+60+260*p,900,235,INK,1)
    for r in(200,165,130):q.new_path();q.arc(x+60+260*p,900,r,0,7);g.col(CRM,.16);q.set_line_width(3);q.stroke()
    g.dot(x+60+260*p,900,70,GOLD,1);g.rect(x-260,640,520,520,BUR,1,8)
    for i in range(5):
        q.new_path()
        for j in range(0,521,20):(q.move_to if j==0 else q.line_to)(x-260+j,980+i*30+16*math.sin(j/60+t*2+i*.6))
        g.col(GOLD,.9-.14*i);q.set_line_width(7);q.stroke()
    g.tx('GETZ',x,780,130,CRM,AN,al=.5);g.tx('GILBERTO',x,900,110,CRM,AN,al=.5)
def src(k,a):
    x=[z for z in MJ[k.split('/')[0]] if z['file'].rsplit('/',1)[1].rsplit('.',1)[0]==k.split('/')[1]][0];return a
NE='Esperanza Spalding，2009 年｜Pennello｜CC BY 2.0';NE2='Esperanza Spalding｜Heiko S｜CC BY 2.0';NP='Charlie Parker｜William P. Gottlieb｜公有領域';NC='爵士鼓｜Giovanni Decot Galgano｜CC BY-SA 4.0'
HH1='Herbie Hancock，2010 年｜Henryk Kotowski｜CC BY-SA 3.0';HH0='Herbie Hancock，2017 年｜Ice Boy Tell｜CC BY-SA 4.0'
S3={'j95':[(0,P('j95_es/1',H('她打敗了\n小賈斯汀','','',y=430,mx=150),NE2,fx=.42,fy=.42,z0=1.0,z1=1.25,tone=.15)),
(3.74,P('j95_es/0',H('ESPERANZA','彈大貝斯，同時唱歌',y=430,mx=165),NE,fx=.42,fy=.24,z0=1.0,z1=1.2,tone=.15)),
(7.9,D(nominees,H('最佳新人入圍','葛萊美獎','2011',y=500 if 0 else 535,mx=0.1+150),'2011 年葛萊美最佳新人入圍名單')),
(15.44,D(envelope,H('念出來的是她','',y=430,mx=165))),
(19.3,P('j95_es/0',H('史上第一個','拿下這個獎的爵士樂手',y=430,mx=175),NE,fx=.45,fy=.25,z0=1.3,z1=1.1,tone=.2,post=lambda F,t:medal(F,t-.5,850,1020,125,'最佳\n新人'))),
(22.1,D(wiki,H('粉絲氣炸了','跑去亂改她的百科頁面',y=430,mx=170))),
(26.36,D(violinbass,H('五歲就上團','',y=430,mx=180))),
(30.9,P('j95_es/1',H('二十歲當老師','柏克萊最年輕的老師之一',y=430,mx=160),NE2,fx=.5,fy=.5,z0=1.3,z1=1.05,tone=.3)),
(34.92,P('j95_es/1',H('爵士沒人聽？\n跟他說這晚','',y=430,mx=150),NE2,fx=.4,fy=.3,z0=1.35,z1=1.7,tone=.15))],
'j98':[(0,D(spincym,H('一片鈸的\n真假故事','',y=430,mx=150))),
(3.22,D(myth,H('丟向他的頭','電影《進擊的鼓手》',y=430,mx=175))),
(8.2,P('j98_cp/0',H('苦練一年','後來的 Charlie Parker',y=430,mx=180),NP,fx=.45,fy=.3,z0=1.0,z1=1.2)),
(12.98,D(lambda F,t:mapkc(F,t),H('真實的事','堪薩斯城','1937',y=535,mx=180))),
(17.1,D(chords,H('十六歲，亂了','彈錯和弦，也丟了拍子',y=430,mx=165))),
(21.46,D(floorcym,H('丟在地上','意思是：你下台吧',y=430,mx=180))),
(26.88,D(lambda F,t:floorcym(F,t+.0,True),H('沒砸向他','',y=430,mx=180))),
(29.48,D(practice,H('整個夏天','白天打工，抱著唱片練',y=430,mx=180))),
(33.76,P('j98_cp/0',H('換了一個人','',y=430,mx=170),NP,fx=.5,fy=.55,z0=1.35,z1=1.1)),
(36.84,P('j98_cy/0',H('那片鈸\n丟在地上','',y=430,mx=165),NC,fx=.3,fy=.5,z0=1.0,z1=1.25,tone=.2))]}
def mapkc(F,t):
    g=C(F);q=g.c;q.save();q.translate(540,900);z=1+.25*ea(t/3);q.scale(z,z)
    q.new_path();q.move_to(-460,-60);q.curve_to(-250,-90,-180,40,-20,10);q.curve_to(120,-20,200,70,460,20);g.col(SKY,1);q.set_line_width(34);q.stroke()
    for i in range(-4,5):g.rect(i*105-2,60,4,230,CRM,.25);
    for i in range(4):g.rect(-460,90+i*62,920,4,CRM,.25)
    q.restore();k=bk((t-.5)/.4) if t>.5 else 0;y=900-20*abs(math.sin(t*3))
    if k:g.dot(540,y-60,58*k,BUR,1);poly_(q,[(540-44*k,y-30),(540+44*k,y-30),(540,y+70*k)]);g.col(BUR,1);q.fill();g.dot(540,y-60,22*k,CRM,1);g.tx('KANSAS CITY',540,1110,92,GOLD,AN,al=.5,a=k)
S3['j93']=[(0,D(gap43,H('等了 43 年','',y=430,mx=185),'葛萊美年度專輯')),
(5.56,D(lambda F,t:sleeve(F,t),H('上一張','波薩諾瓦的名盤','1965',y=535,mx=185))),
(8.56,P('j93_hh/1',H('HERBIE HANCOCK','River: The Joni Letters',y=430,mx=150),HH1,fx=.42,fy=.4,z0=1.05,z1=1.3,tone=.1)),
(13.08,D(river,H('多半是她的歌','Joni Mitchell',y=430,mx=165))),
(16.05,P('j91_nj/0',H('找來唱的人','Norah Jones、Tina Turner',y=430,mx=175),'Norah Jones｜Yaffa Phillips｜CC BY-SA 2.0',fx=.42,fy=.4,z0=1.0,z1=1.25,tone=.25)),
(19.27,P('a_joni/0',H('本人也來了','Joni Mitchell 唱了一首',y=430,mx=170),'Joni Mitchell，1983 年｜Capannelle｜CC BY 2.0',fx=.5,fy=.35,z0=1.0,z1=1.15,tone=.25)),
(22.07,D(lambda F,t:nominees(F,t,[('KANYE WEST',1.9),('AMY WINEHOUSE',2.5),('FOO FIGHTERS',3.1),('VINCE GILL',3.4),('HERBIE HANCOCK',.1)]),H('對手很強','年度專輯入圍','2008',y=535,mx=180),'2008 年葛萊美年度專輯入圍名單')),
(26.81,D(shock,H('全場愣住','',y=430,mx=185))),
(30.05,D(age,H('67 歲那年','11 歲就上台彈鋼琴',y=430,mx=175))),
(33.91,P('j93_hh/0',H('兩個版本\n都聽聽看','',y=430,mx=160),HH0,fx=.45,fy=.42,z0=1.3,z1=1.05,tone=.1))]
DU3={'j93':39.8,'j95':41.266667,'j98':44.0}
