from base import *
P=lambda i,n:f'影片：{n}｜Pexels'
# ── 圖解 ──
def boxcam(g,t,T,c):
    big(g,t,'光照到，就變硬',110,190,1100,110);g.rect(760,330,620,420,c,.16,10);g.box(760,330,620,420,c,8);g.dot(760,540,16,GD)
    q=g.c;p=io(t/1.6)
    g.rect(150,330,300,420,hx('#7FA6C0'),1,10);g.rect(180,560,110,190,INK,.75);g.rect(320,480,110,270,INK,.75);g.dot(390,400,34,GD);g.tx('窗外',300,815,44,c,BK,al=.5);g.tx('暗箱',1070,815,44,c,BK,al=.5)
    for y0,y1 in((360,700),(740,380)):g.line([(450,y0),(450+310*min(1,p*2),y0+(540-y0)*min(1,p*2))],GD,5,.9);p>.5 and g.line([(760,540),(760+580*(p-.5)*2,540+(y1-540)*(p-.5)*2)],GD,5,.9)
    k=ea((t-1.7)/1.2);g.rect(1340,370,28,340,hx('#B9B4A6'));g.rect(1340,370,28,170*k,INK);g.tx('金屬板',1500,440,44,GD,BK,a=k);g.tx('塗了瀝青',1500,500,36,c,TM,a=k)
def hours(g,t,T,c):
    big(g,t,'到底多久？',110,190,1100,130);p=ea((t-1.0)/.35);g.rect(110,300,800,480,c,.14*p,24);g.tx('8',400,700,300,c,AN,al=.5,a=p);g.tx('小時？',560,690,110,c,BK,a=p);g.tx('以前的說法',510,370,44,c,TM,al=.5,a=p)
    k=ea((t-3.6)/.35);g.rect(990,300,820,480,GD,k,24);g.tx('好幾天？',1400,630,190,INK,BK,al=.5,a=k);g.tx('館方後來的研究',1400,370,44,INK,TM,al=.5,a=k)
def wait20(g,t,T,c):
    big(g,t,'同一個表情',110,200,900,130);m=20*io((t-.6)/max(1.5,T-2.2));g.tx(f'{int(m)}',760,760,520,GD,AN,al=.5);g.tx('分鐘',1060,760,150,c,BK);x,y=1560,520;g.ring(x,y,190,c,14);a=-M.pi/2+m/20*2*M.pi;g.line([(x,y),(x+140*M.cos(a),y+140*M.sin(a))],GD,14);g.dot(x,y,16,GD)
def cut25(g,t,T,c):
    big(g,t,'曝光，一口氣縮短',110,190,1300,120);k=io((t-.3)/1.2);g.tx('本來',110,370,48,c,TM);g.rect(110,400,1700*k,140,c,1,16);k>.9 and g.tx('25 分鐘',1780,500,84,INK,BK,al=1)
    p=ea((t-3.0)/.4);g.tx('改良後',110,620,48,GD,TM,a=p);g.rect(110,650,1700*(2/25)*p,140,GD,1,16);g.tx('30 秒～2 分鐘',290,750,100,GD,BK,a=p)
def wires(g,t,T,c):
    big(g,t,'馬自己按下快門',110,180,1200,110);n=12;hxp=140+1700*cl((t-1.2)/(T-1.9))
    g.line([(90,700),(1830,700)],c,8)
    for i in range(n):
        x=170+i*144;hit=hxp>x;a=1 if hit else .75;g.rect(x-46,330,92,70,GD if hit else c,a,10);g.dot(x,365,20,INK);g.line([(x,400),(x,700)] if not hit else [(x,400),(x+24,470)],GD if hit else c,4,.9)
        d=(hxp-x)/1700*(T-1.9)
        if 0<d<.18:g.dot(x,365,130*(1-d/.18),CRM,.55)
    # 馬：用原片剪影
    im=vframe('muy',(t*1.0)%20);s=im[150:1010,60:1860];lum=s[:,:,:3].mean(2);m=(lum<115).astype(np.uint8)*255;m=cv2.resize(m,(300,144),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    x0=int(cl(hxp-150,0,W-300));y0=560;R=g.F[y0:y0+144,x0:x0+300,:3];col=np.array([c[2],c[1],c[0]])*255;R[:]=(R*(1-m[...,None])+col*m[...,None]).astype(np.uint8)
    g.tx('示意圖：馬的剪影取自 Muybridge 原作',110,830,28,c,TM,a=.8)
def feet(F,t,T):
    im=ph('s4_a/0',1920,1184,cover=False);h,w=im.shape[:2];k=io((t-.9)/1.0);z=1/1.09+(2.55-1/1.09)*k;cx=w/2+(w*.375-w/2)*k;cy=h*.44+(h*.135-h*.44)*k;F[:]=move(im,W,H,z,cx,cy);g=C(F);shade(g);g.rect(90,870,120*ea((t-.1)/.4),10,GD);big(g,t,'會。四腳離地。' if t>.9 else '答案是？',86,838,1300,150,d=.95 if t>.9 else .1);cr(g,pcred('s4_a/0','《The Horse in Motion》，1878'))
def oneMin(g,t,T,c):
    big(g,t,'一分鐘，在等什麼？',110,190,1300,120,INK);p=ea((t-.4)/.3);g.tx('按快門',110,360,50,INK,BK);g.rect(110,390,14,150,INK);g.tx('最快 1/60 秒',150,490,72,INK,BK,a=p)
    k=io((t-2.2)/max(1,T-3.2));g.tx('等照片出現',110,640,50,INK,BK,a=ea((t-2)/.3));g.rect(110,670,1700,130,INK,.18,16);g.rect(110,670,1700*k,130,INK,1,16);g.tx(f'{int(60*k)} 秒',1780 if k>.3 else 420,765,80,GD if k>.3 else INK,BK,al=1)
def roll(g,t,T,c):
    big(g,t,'每張照片，自帶暗房',110,190,1300,120);k=cl((t-.3)/(T-.8));x=300+1000*k;g.rect(x-700,520,900,26,c);g.rect(x-700,556,900,26,GD);q=g.c
    for y,s in((448,1),(654,-1)):
        g.dot(1000,y,72,c);a=t*3*s;g.line([(1000-50*M.cos(a),y-50*M.sin(a)),(1000+50*M.cos(a),y+50*M.sin(a))],INK,10)
    x>1000-200 and g.rect(1000,547,max(0,min(x+200,1800)-1000),9,hx('#6FA9A0'));g.tx('滾輪',1000,360,46,c,BK,al=.5);g.tx('底片',150,500,42,c,TM);g.tx('相紙',150,640,42,GD,TM);g.tx('藥水被壓平，夾在中間',1100,760,50,c,BK,a=ea((t-1.4)/.4))
def pix(F,t,T):
    a=cv2.imread(PC['s2_a/1'][0],0);hh,ww=a.shape;a=a[int(hh*.1):int(hh*.1)+ww,:][:, :];n=cv2.resize(a,(100,100),interpolation=3);b=cv2.resize(n,(800,800),interpolation=0);bg(F,INK);F[80:880,1010:1810]=cv2.cvtColor(b,cv2.COLOR_GRAY2BGRA);g=C(F);k=int(cl((t-.2)/.9)*100);g.rect(1010,80+8*k,800,800-8*k,INK);g.box(1010,80,800,800,GD,6);big(g,t,'100×100',110,470,800,230);g.tx('個像素，黑白',114,570,80,CRM,BK,a=ea((t-.4)/.3));g.tx('用 1839 年的自拍，模擬這個解析度（示意）',114,660,34,CRM,TM,a=.8)
def slow23(g,t,T,c):
    big(g,t,'慢的不是拍',110,190,1300,130);g.tx('拍一張',110,340,50,c,BK);p=ea((t-.5)/.2);g.rect(110,370,12,130,GD,p);g.tx('0.05 秒',150,475,110,GD,BK,a=p);k=io((t-2.4)/max(1,T-3.4));g.tx('存進磁帶',110,620,50,c,BK,a=ea((t-2.2)/.3));g.rect(110,650,1700,140,c,.15,16);g.rect(110,650,1700*k,140,GD,1,16);k>.05 and g.tx(f'{int(23*k)} 秒',1780 if k>.3 else 500,752,90,INK if k>.3 else GD,BK,al=1)
def wave(g,t,T,c):
    big(g,t,'只能猜',110,200,900,150);g.rect(110,280,1700,560,hx('#12302A'),1,24)
    for i in range(1,10):g.line([(110+170*i,280),(110+170*i,840)],c,1,.2)
    for i in range(1,4):g.line([(110,280+140*i),(1810,280+140*i)],c,1,.2)
    X=np.linspace(130,1790,420);k=int(420*cl(t/1.2));f=lambda x:560+120*M.sin(x/55+t*5)*(.5+.5*M.sin(x/230-t))+40*M.sin(x/17+t*9);k>2 and g.line([(x,f(x)) for x in X[:k]],hx('#7DE0A8'),6)
def tl(g,t,T,c):
    big(g,t,'快要兩百年',110,170,1300,120);R=[('1827','好幾天',1),('1840','20 分鐘',.70),('1870s','幾分之一秒',.36),('1948','1/60 秒',.25),('2021','1/64000 秒',.02)];n=len(R)
    for i,(y,s,v) in enumerate(R):
        p=ea((t-.4-i*.55)/.5);yy=250+i*122;g.tx(y,110,yy+72,64,c,AN,a=p);g.rect(330,yy,1100*v*p,92,GD if i==n-1 else c,1,12);g.tx(s,330+1100*v+30,yy+68,60,GD if i==n-1 else c,BK,a=p)
    g.tx('長度為示意，非等比例',1810,880,26,c,TM,al=1,a=.7)
def kitchen(g,t,T,c):
    big(g,t,'媽媽的廚房',110,200,1000,150,INK);g.rect(110,760,1700,24,INK);
    for i,(x,h) in enumerate(((260,150),(420,210),(560,120))):p=ea((t-.2-i*.15)/.3);g.rect(x,760-h*p,100,h*p,INK,1,12);g.rect(x+10,760-h*.6*p,80,h*.6*p-10,hx('#A8452F') if i==1 else CRM,1,8)
    p=ea((t-.8)/.3);g.rect(800,660,360,100,INK,p,14);g.rect(820,640,320,24,CRM,p,4);g.rect(1320,300,400,300,INK,1,10);g.rect(1340,320,360,260,hx('#22344A'),1,6);g.dot(1600,390,36,CRM);[g.dot(1390+i*47,360+(i*53)%170,4,CRM) for i in range(5)];g.tx('白天上班，晚上做實驗',1520,680,46,INK,BK,al=.5,a=ea((t-1)/.3))
def outro(g,t,T,c):
    big(g,t,'你最想留下\n哪一個瞬間？',110,520,1400,190,INK);g.tx('留言告訴我',116,640,60,INK,BK,a=ea((t-.6)/.3));g.tx('攝影這件事',116,800,54,INK,BK,a=ea((t-.9)/.3));g.rect(1500,330,300,300,INK,1,40);g.dot(1650,480,100,CRM);k=.5+.5*M.cos(t*1.6);g.dot(1650,480,30+60*k,INK)
def ttl(F,t,T):
    F[:]=move(ph('s1_a/2',W,H,1,.5,.5),W,H,.9+.04*t/T,1094,615);g=C(F);g.rect(0,0,W,H,INK,.55);big(g,t,'抓住一瞬間',960,560,1600,280,al=.5);g.rect(660,620,600*ea((t-.3)/.6),12,GD);g.tx('從好幾天，到六萬四千分之一秒',960,720,58,GD,BK,al=.5,a=ea((t-.6)/.4));g.tx('攝影這件事',960,250,46,CRM,BK,al=.5,a=ea((t-.2)/.4));cr(g,pcred('s1_a/2'))
def shoe(F,t,T):
    im=ph('s2_b/1',1920,1379,cover=False);h,w=im.shape[:2];k=io(t/2.2);z=1+2.6*k;x,y=.205*w,.79*h;cx=cl(w/2+(x-w/2)*k,W/2/z,w-W/2/z);cy=cl(h/2+(y-h/2)*k,H/2/z,h-H/2/z);F[:]=move(im,W,H,z,cx,cy);g=C(F);shade(g);p=ea((t-2.2)/.4);g.ring((x-cx)*z+W/2,(y-cy)*z+H/2,150+60*(1-p),GD,10,p);big(g,t,'只留下一個人影',86,838,1300,150);g.rect(90,870,120*ea((t-.1)/.4),10,GD);cr(g,pcred('s2_b/1','巴黎聖殿大道，1838'))
# ── 每句：(英文, [(起點字,畫面)...]) ──
ILL='示意'
S=[
[("Your phone takes a photo in under a second.|Two hundred years ago, one photo could take days.",[('',V('p8207','不到一秒',P(0,'Antoni Shkraba'))),('但是兩百年前',PS('s1_a/2','好幾天','1827 年前後',base='ink'))]),
("This film follows one question: how long did it take us to catch a single moment?",[('',V('p1199','','影片：Caleb Minear｜Pexels'))]),
("France, 1827.|Niépce put a bitumen-coated metal plate in a dark box and aimed it out his window.",[('',PF('s1_c/0','1827，法國','尼埃普斯的家（現況）')),('尼埃普斯',PS('niepce/0','尼埃普斯','後人依畫像製版',sub='Nicéphore Niépce')),('放進暗箱',PS('s1_b/1','暗箱','暗箱原理的古畫（示意）',side=0))]),
("Where light hit, the bitumen hardened.|Where it didn't, it washed away.|Roofs and walls slowly settled onto the plate.",[('',D(boxcam)),('屋頂和牆壁',PF('s1_a/0','一點一點留下來','加強對比的版本',z=(1.14,1.0)))]),
("The photo still exists, at a university in Texas.|The roofs are blurry, but light and dark are still there.",[('',PF('s1_d/0','德州大學','Harry Ransom Center')),('你仔細看',PF('s1_a/2','屋頂還在','原件',z=(1.0,1.14)))]),
("How long was the exposure?|People used to say eight hours.|Later research suggests several days.|Nobody knows for sure.",[('',D(hours)),('真正的答案',PF('s1_a/4','沒有人知道','展示中的原件'))]),
("He had captured images as early as 1816.|But they wouldn't stay.|He spent over ten years on one problem: making light stay.",[('',PS('s1_b/3','1816','暗箱與工具，18 世紀百科全書插圖',side=1,base='crm')),('所以他前後',PF('s1_c/2','十多年','以他命名的路'))]),
("A house doesn't move, so it can wait.|But how do you photograph a person?",[('',PF('s1_c/4','房子可以等','尼埃普斯的家（現況）')),('那如果',VP('p7728','人呢？','影片：Monstera Production｜Pexels（現代相機，示意）'))])],
[("Imagine a friend asks you to hold one expression for twenty minutes.|You'd ask: are you done yet?",[('',D(wait20))]),
("In 1839, Daguerre revealed the daguerreotype.|The image sits on a metal plate, in remarkable detail.",[('',PS('s2_b/2','1839','達蓋爾，1844 年',sub='Louis Daguerre')),('影像直接',PS('s2_d/1','銀版相機','1839 年的銀版相機',side=0,base='crm'))]),
("A busy Paris boulevard.|There were people and carriages, but anything moving nearly vanished.",[('',PF('s2_b/1','人都消失了','巴黎聖殿大道，1838',z=(1.14,1.0)))]),
("Only one figure remains, bottom left.|He is said to have stopped for a shoeshine.",[('',shoe)]),
("The Met holds an 1840 portrait of a young man.|He may have held still for twenty to thirty minutes.",[('',PS('morse/0','1840','Samuel F. B. Morse 拍攝，大都會藝術博物館藏')),('館方認為',PS('s2_e/0','坐著不動','1893 年的攝影棚（示意）',side=0))]),
("Meanwhile in Philadelphia, a thirty-year-old whose family sold lamps…",[('',PF('s2_d/0','費城，賣燈的人','早期銀版相機（示意）',fy=.55))]),
("In autumn 1839 he set up a camera in the yard, stepped in front, and stood still for ten to fifteen minutes.",[('',PS('s2_a/1','站著\n不動','Robert Cornelius 自拍，1839',side=1))]),
("Messy hair, untidy collar.|One of the earliest selfies we can still see.",[('',PF('s2_a/1','最早的自拍之一','Robert Cornelius，1839',fy=.36,z=(1.0,1.12)))]),
("The next year he improved the plates with a scientist.|From as long as twenty-five minutes down to thirty seconds to two minutes.",[('',PS('goddard/0','改良感光板','Paul Beck Goddard，1839',side=0)),('本來可能',D(cut25))]),
("Portraits finally hurt less.|But shooting out on the street was another matter.",[('',PS('s2_d/3','沒那麼痛苦了','攝影師與相機，約 1860',base='acc')),('但是要走到',VP('p8084','走到街上','影片：Annushka Ahuja｜Pexels（示意）'))])],
[("1855: British photographer Fenton heads to the war in Crimea.",[('',PS('fenton/0','1855','芬頓自拍，1852',sub='Roger Fenton'))]),
("This is his van.|It looks like a cargo cart, but inside is a darkroom.|That's his assistant on top.",[('',PF('s3_a/2','這是他的車','《The Artist’s Van》，1855（修復版）',fy=.52)),('其實裡面',PS('s3_a/0','移動暗房','《The Artist’s Van》，1855',side=0))]),
("Why bring a darkroom?|Because of the wet plate.|Coat the glass, then shoot and develop before it dries.",[('',V('p7206b','為什麼？','影片：Tima Miroshnichenko｜Pexels（現代暗房，示意）')),('玻璃板塗上',V('coll','趁它還是濕的','影片：Surprizi｜CC BY-SA 4.0｜Wikimedia Commons'))]),
("Too late, and it was useless.|So wherever the photographer went, the darkroom followed.",[('',PF('s3_b/2','慢了就不能用','現代濕版示範',cred=1)),('所以攝影師',V('p1027','暗房跟著走','影片：Ron Lach｜Pexels（現代暗房，示意）'))]),
("The van once belonged to a wine merchant.|Fenton converted it, tested it around Britain, and sailed the next February.",[('',PS('s3_a/4','本來是酒商的','1855 年報紙上的這輛車',side=1,base='crm')),('隔年二月',PF('s3_d/0','搭船出發','巴拉克拉瓦港，芬頓拍攝，1855'))]),
("He photographed the camps and the harbor.|But fast movement was still out of reach.",[('',PF('s3_d/2','軍營與港口','騎兵營地，芬頓拍攝，1855')),('但是當時',PF('s3_d/1','拍不到快的動作','龍騎兵營地，芬頓拍攝，1855'))]),
("What if the plate could be prepared ahead, with no rush?",[('',V('p7206a','不用趕時間？','影片：Tima Miroshnichenko｜Pexels（現代暗房，示意）'))])],
[("In 1871 came a new plate that no longer had to be wet.|A few years later, factories mass-produced them.",[('',PS('maddox/0','1871','Richard Leach Maddox',sub='乾版')),('幾年之後',PS('berry/0','工廠大量生產','後來的乾版照片，約 1914–1920 年代（示意）',side=0))]),
("No more darkroom on the road.|Exposure fell to a fraction of a second.",[('',V('p4890','幾分之一秒','影片：José Lizardo｜Pexels（現代鏡頭，示意）'))]),
("One question the eye couldn't answer: do all four feet of a running horse leave the ground?",[('',PF('s4_a/8','眼睛看不出來','邁布里奇，1870 年代末')),('馬在跑的時候',V('muy','四腳會離地嗎？','Eadweard Muybridge 原作動畫｜公有領域｜Wikimedia Commons'))]),
("California, 1878.|Muybridge lined up cameras along the track and stretched wires across it.",[('',PS('s4_b/3','1878，加州','邁布里奇',sub='Eadweard Muybridge')),('排了一整排',D(wires))]),
("As the horse hit each wire, the shutter fired itself.",[('',V('muy2','碰到線，就拍','Eadweard Muybridge 原作動畫｜公有領域｜Wikimedia Commons'))]),
("It was a racehorse.|Twelve frames froze every stride.",[('',PF('s4_a/0','十二格','《The Horse in Motion》，1878',z=(1.14,1.0),fy=.4))]),
("The answer is yes.|And it happens with the legs tucked under, not stretched out.",[('',feet)]),
("Until then, photography asked people not to move.|From here, cameras could see what eyes can't.",[('',PF('s2_e/0','請不要動','1893 年的攝影棚（示意）',cred=1)),('從這時候開始',V('bee','看到看不到的','影片：Emile van Wijk、Joris Schaap｜CC BY-SA 3.0（現代高速攝影）'))]),
("So when could ordinary people take their own photos?",[('',V('p5168','那普通人呢？','影片：Bethany Ferr｜Pexels（示意）'))])],
[("At twenty-four, Eastman worked in a bank.|He wanted to travel, so he bought a camera.",[('',PS('s5_a/2','銀行員','伊士曼（年長後的肖像）',sub='George Eastman'))]),
("It turned out he'd need a whole kit, even a tent.",[('',PF('s3_b/1','連帳篷都要帶','現代濕版示範（示意）'))]),
("The trip was cancelled.|But he fell in love with photography.",[('',PF('s5_a/8','卻迷上攝影','船上的伊士曼，1890',fy=.5,z=(1.0,1.08)))]),
("Bank by day, and by night, experiments in his mother's kitchen.",[('',D(kitchen,'acc'))]),
("In 1888 he launched the Kodak camera.|Inside: no glass, but a full roll of light-sensitive paper.|Transparent film came a year later.",[('',PS('press/0','1888','柯達相機廣告，1889')),('裡面裝的',PS('s5_a/9','一整卷','伊士曼的相機專利圖，1888',side=0,base='crm')),('隔年',PF('strip/0','透明底片','LoMit（現代彩色底片，示意）'))]),
("In 1900 came the cheaper Brownie.|Trips, birthdays, kids growing up: anyone could press the shutter.",[('',PF('s5_b/2','布朗尼相機','布朗尼系列相機')),('旅行',PS('s5_c/1','自己按快門','柯達廣告，1914',base='acc')),('普通人',PF('s5_d/3','','1940 年代的彩色幻燈片'))]),
("In 1935, Kodak released color film.|Movies first, regular cameras a year later.",[('',PF('s5_d/0','彩色','倫敦，Kodachrome 彩色底片')),('隔年',PF('s5_d/2','一般相機也能用','1940 年代的 Kodachrome'))]),
("One thing hadn't changed.|You still had to wait.|For the roll to finish, for the prints to come back.",[('',V('p1027b','還是要等','影片：Ron Lach｜Pexels（示意）')),('等照片洗好',V('p8297','等照片洗好','影片：RDNE Stock project｜Pexels（示意）'))])],
[("New York, February 1947.|At a science meeting, Land demonstrated a new way to take pictures.",[('',PF('land1/0','1947，紐約','Edwin Land，1971 年留影'))]),
("About a minute after the shot, he peeled two sheets apart. There was the photo.",[('',PF('polar/4','撕開，就在裡面','現代拍立得（示意）'))]),
("The next November, the first instant camera went on sale.",[('',PS('s6_a/0','第一台\n拍立得','Polaroid Land Camera Model 95',base='crm'))]),
("Here's a common mix-up: one minute was not the exposure.",[('',PF('s6_a/1','一分鐘不是曝光','Model 95，MIT Museum',fy=.55))]),
("The shutter was fast, up to a sixtieth of a second.|The minute was you, waiting for the picture.",[('',D(oneMin,'acc'))]),
("Rollers inside spread the chemicals between two sheets.|So every photo carried its own tiny darkroom.",[('',D(roll))]),
("From then on, you could show someone the photo right away.",[('',PS('polar/2','馬上給你看','美國第一夫人 Betty Ford 使用拍立得，1970 年代')),('馬上拿給',V('p4463','','影片：Luna Lovegood｜Pexels（示意）'))]),
("And next, photos wouldn't even need paper.",[('',V('p3945','連紙都不用了','影片：cottonbro studio｜Pexels（示意）'))])],
[("In 1975, a Kodak engineer built a prototype digital camera.",[('',PS('s7_a/0','1975','1975 年原型機的手繪圖',side=1,base='crm')),('做出了一台',PS('sasson/0','柯達工程師','Steven Sasson，2010 年留影',side=0))]),
("Black and white, just 100 by 100 pixels.|Any phone photo today has over a thousand times more.",[('',pix),('你現在的手機',V('p8207b','一千倍以上',P(0,'Antoni Shkraba')))]),
("Taking a shot took 0.05 seconds.|Saving it to tape took twenty-three.",[('',D(slow23))]),
("And it had no screen.|The tape went into another machine to show the photo on a TV.",[('',PF('s7_c/3','存在磁帶裡','卡式錄音機（示意）')),('要把磁帶',PF('tv/5','接上電視才看得到','1970 年代的電視（示意）'))]),
("That December they first saw a person on the screen:|a young technician who worked next door.",[('',PF('tv/3','第一次看到人像','老電視（示意）'))]),
("For almost a year before that, they could only read numbers on instruments and guess.",[('',D(wave))]),
("Shooting was already fast.|The slow part was saving and viewing.",[('',PF('s7_b/1','慢的是怎麼存','CCD 感光元件（示意）'))]),
("Later it all went into one body.|Some cameras today reach 1/64,000 of a second.",[('',PS('dcs/0','裝進一台\n機器','早期的數位相機 Kodak DCS',side=0)),('現在有些相機',PF('s7_d/3','1/64000 秒','Canon EOS R3'))]),
("From several days to 1/64,000 of a second.|It took us almost two hundred years.",[('',D(tl))])],
[("So is faster always better?|Not really.",[('',V('cup','越快越好？','影片：Pittigrilli｜CC BY-SA 4.0（高速攝影）'))]),
("A fast shutter hangs water in mid-air.|A slow one turns it into mist.",[('',PF('s7_e/1','停在半空中','高速快門')),('快門很慢',PF('s8_b/4','變成一片霧','30 秒長曝光'))]),
("People on the street can be a clear face, or just a shadow.",[('',PF('s8_b/3','','澀谷')),('也可以只是',PF('ghost/3','一道影子','長曝光',fy=.6))]),
("Two centuries ago, we waited because we had to.|Today, waiting is a choice.",[('',PF('s1_a/0','以前，沒辦法','1827 年前後')),('今天',V('p1924','今天，可以選','影片：Sascha Fetterly｜Pexels'))]),
("The engineer who built that digital camera later loved walking in the woods with one.",[('',V('p3659','走進樹林','影片：Peter Fowler｜Pexels（示意，非本人）'))]),
("Sometimes, he said, he took no photos, but by going slowly he saw what he would have missed.",[('',PF('s8_c/0','走得慢，看得到','匈牙利的森林（示意）'))]),
("So next time you pick up a camera, don't press yet.|Ask yourself: how long do I want to stay with this?",[('',V('p6271','先不要急著按','影片：Ivan S｜Pexels（示意）')),('這個畫面',V('osa','你想停留多久？','影片：darwinfish105｜CC BY 3.0｜Wikimedia Commons'))]),
("What about you: which moment would you keep?|Tell me in the comments.",[('',D(outro,'acc'))])]]
CHT=[None,('請你二十分鐘不要動','Please hold still for twenty minutes'),('把暗房裝上馬車','A darkroom on wheels'),('馬在跑的時候，腳有沒有離地','Do a horse\'s feet leave the ground?'),('媽媽廚房裡的實驗','An experiment in mom\'s kitchen'),('一分鐘，照片就在手上','A photo in your hand in one minute'),('拍很快，存要二十三秒','Fast to shoot, 23 seconds to save'),('如果可以選，你想留多久','If you could choose, how long?')]
# 右上：年份與曝光時間
HUD=[[(2,'1827','好幾天')],[(1,'1839','20–30 分鐘'),(8,'1840','30 秒–2 分鐘')],[(0,'1855','趁濕，拍完就沖')],[(1,'1870s','幾分之一秒')],[(4,'1888','一般人也能拍')],[(0,'1947','快門 1/60 秒，等 1 分鐘')],[(0,'1975','0.05 秒，存 23 秒'),(7,'2021','1/64000 秒')],[]]
CLIPS=dict(p8207=('px_8207253.mp4',1,1),p8207b=('px_8207253.mp4',6,1),p1199=('px_11999580.mp4',14,1),p7728=('px_7728592.mp4',2,0),p8084=('px_8084892.mp4',1,0),p7206b=('px_7206550.mp4',2,1),p7206a=('px_7206155.mp4',6,1),coll=('cm/media-fetch/Collodion_on_clear_glass.ogv',3,1),p1027=('px_10273770.mp4',4,1),p4890=('px_4890410.mp4',1.2,1),muy=('cm/media-fetch/Muybridge_race_horse.webm',0,1),bee=('cm/media-fetch/Bee_in_ultra_slow_motion.webm',27,1),p5168=('px_5168110.mp4',1,1),p1027b=('px_10276468.mp4',.5,1),p8297=('px_8297929.mp4',0,1),p4463=('px_4463412.mp4',0,1),p3945=('px_3945493.mp4',0,1),cup=('cm/media-fetch/Ultra_slow-motion_video_of_glass_tea_cup_smashed_on_concrete_floor.webm.1080p.vp9.webm',1.6,1),muy2=('cm/media-fetch/Muybridge_race_horse.webm',8,1),p1924=('px_19242422.mp4',0,1),p3659=('px_3659870.mp4',3,1),p6271=('px_6271206.mp4',0,1),osa=('cm/media-fetch/'+[f for f in os.listdir(L+'v/cm/media-fetch') if 'Osaka' in f][0],70,1))
