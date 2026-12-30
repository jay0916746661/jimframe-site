from base import *
P=lambda n,x='':f'影片：{n}｜Pexels'+(f'（{x}）' if x else '')
# ── 圖解 ──
def sizes(g,t,T,c):
    big(g,t,'底片，縮小這麼多',110,190,1200,120);k=ea((t-.3)/.5);g.rect(250,290,780*k,563,c,.92,8);g.tx('玻璃板',640,560,70,INK,BK,al=.5,a=k);g.tx('13×18 公分',640,640,50,INK,BK,al=.5,a=k)
    p=ea((t-1.6)/.4);g.rect(1330,680,156*p,104,GD,1,4);g.tx('小底片',1410,600,60,GD,BK,al=.5,a=p);g.tx('24×36 公釐',1410,850,46,GD,BK,al=.5,a=p);g.tx('依實際比例',1810,905,26,c,TM,al=1,a=.7*p)
def strip(g,x,y,w,h,vert,c,off):
    g.rect(x,y,w,h,c,1,6);n=60
    for i in range(-2,n):
        if vert:
            yy=y+i*34+off%34
            if y<yy<y+h-20:g.rect(x+10,yy,18,20,INK,1,4);g.rect(x+w-28,yy,18,20,INK,1,4)
        else:
            xx=x+i*34+off%34
            if x<xx<x+w-20:g.rect(xx,y+10,20,18,INK,1,4);g.rect(xx,y+h-28,20,18,INK,1,4)
def cine(g,t,T,c):
    big(g,t,'電影底片，上下走',110,190,1100,120);x,y,w,h=1240,40,320,860;strip(g,x,y,w,h,1,c,t*60);o=(t*60)%170
    for i in range(-1,6):
        yy=y+i*170+o
        if yy>y-150 and yy+150<y+h+10:g.rect(x+44,max(y,yy),232,150 if yy>y else 150+yy-y,INK,1,6)
    g.box(x+36,390,248,168,GD,8);g.tx('18×24',500,560,190,GD,AN,al=.5,a=ea((t-2.2)/.3));g.tx('公釐',500,650,60,c,BK,al=.5,a=ea((t-2.3)/.3));g.line([(1630,300),(1630,640)],GD,10,ea(t/.5));g.line([(1600,600),(1630,645),(1660,600)],GD,10,ea(t/.5))
def side(g,t,T,c):
    big(g,t,'轉個方向，左右走',110,190,1300,120);x,y,w,h=110,300,1700,330;strip(g,x,y,w,h,0,c,-t*70);o=(-t*70)%380
    for i in range(-1,5):
        xx=x+i*380+o;a0=max(x,xx);b0=min(x+w,xx+360);b0>a0 and g.rect(a0,y+44,b0-a0,242,INK,1,6)
    p=ea((t-1.7)/.35);g.tx('24×36 公釐',110,800,130,GD,BK,a=p);q=ea((t-4.2)/.35);g.rect(1180,690,630,150,GD,q,16);g.tx('面積兩倍',1495,800,110,INK,BK,al=.5,a=q)
def enlarge(g,t,T,c):
    k=io((t-2.9)/1.4);im=ph('barnack/7',1200,772,crop=(.1,.03,1,1),cover=False);h,w=im.shape[:2];s=.13+.87*k;x=1230-w*s/2;y=490-h*s/2
    r=cv2.resize(im,(max(2,int(w*s)),max(2,int(h*s))),interpolation=cv2.INTER_AREA);neg=1-ea((t-3.2)/.8);r=r.copy();r[:,:,:3]=(r[:,:,:3]*(1-neg)+(255-r[:,:,:3])*neg).astype(np.uint8)
    X,Y=int(x),int(y);g.F[Y:Y+r.shape[0],X:X+r.shape[1]]=r;g.box(X,Y,r.shape[1],r.shape[0],GD,6)
    big(g,t,'拍的時候小',110,430,490,100);big(g,t-2.9,'看的時候大',110,600,490,100,GD) if t>2.9 else None;g.tx('巴納克拍攝，1920｜公有領域',110,860,24,c,TM,a=.8)
def rocker(g,t,T,c):
    big(g,t,'意見很分歧',110,190,1100,130);L=[('太小了',470),('真的能放大嗎',590),('不習慣',710)];R=[('輕',470),('隨時帶著',590),('拍得很快',710)]
    g.rect(110,300,800,530,c,.14,24);g.rect(1010,300,800,530,GD,1,24);g.tx('擔心的人',510,385,54,c,BK,al=.5);g.tx('喜歡的人',1410,385,54,INK,BK,al=.5)
    for i,(s,y) in enumerate(L):g.tx(s,510,y+20,76,c,BK,al=.5,a=ea((t-.8-i*.7)/.3))
    for i,(s,y) in enumerate(R):g.tx(s,1410,y+20,76,INK,BK,al=.5,a=ea((t-1.1-i*.7)/.3))
    g.tx('內容為整理示意，非原話',1810,890,26,c,TM,al=1,a=.7)
def name(g,t,T,c):
    a=ea(t/.35);b=ea((t-.55)/.35);k=io((t-1.05)/.6);g.tx('LEI',330+(380*k),470,250,INK,AN,a=a);k<.98 and g.tx('TZ',720+180*k*0,470,250,INK,AN,a=a*(1-k));g.tx('CA',1120+(330+380+g.tw('LEI',AN,250)+8-1120)*k,470,250,INK,AN,a=b);k<.98 and g.tx('MERA',1390,470,250,INK,AN,a=b*(1-k));g.rect(330,540,1260*ea((t-1.2)/.5),12,INK);g.tx('徠卡，就是徠茲的相機',960,700,96,INK,BK,al=.5,a=ea((t-1.3)/.3))
def jump(g,t,T,c,late=0):
    big(g,t,'差一點點，就碰到水',110,190,1300,120) if not late else big(g,t,'早一點、晚一點，都不對',110,190,1500,120)
    g.rect(110,700,1700,130,hx('#3C6478'),1,8);X=lambda u:260+1400*u;Y=lambda u:660-300*M.sin(M.pi*u)
    pts=[(X(u),Y(u)) for u in np.linspace(0,1,60)];g.line(pts,c,3,.35)
    def shoe(x,y,col,a=1):
        g.c.save();g.c.translate(x,y);g.c.rotate(.18);g.rect(-70,-26,110,34,col,a,14);g.rect(-70,-70,46,60,col,a,10);g.rect(-74,4,122,12,col,a,4);g.c.restore()
    if not late:
        u=.12+.8*io(t/1.9);shoe(X(u),Y(u)-6,GD);p=ea((t-2.1)/.3);p>0 and (g.line([(X(.92)+110,Y(.92)+14),(X(.92)+110,700)],CRM,5,p),g.tx('就在這裡',X(.92)-40,430,66,CRM,BK,al=.5,a=p))
    else:
        for u,s,t0,col in((.92,'剛好',0,GD),(1.0,'太晚',.5,c),(.03,'太早',2.0,c)):
            p=ea((t-t0)/.3);shoe(X(u) if u<1 else X(.7),Y(u)-6 if u<1 else 716,col,p) if u!=1.0 else [g.ring(X(.66),716,40+k*46+20*M.sin(t*3),c,5,p*(1-k*.25)) for k in range(3)]
            g.tx(s,X(u) if u!=1.0 else X(.66),(Y(u)-120) if u!=1.0 else 620,64,col,BK,al=.5,a=p)
    g.tx('示意圖，非原作',1810,880,26,c,TM,al=1,a=.75)
def poster(g,t,T,c):
    big(g,t,'前面在跳，後面也在跳',110,190,1500,120);g.rect(110,700,1700,130,hx('#3C6478'),1,8)
    p=ea((t-.4)/.4);g.rect(1230,250,300,400,c,p,8);g.rect(1250,270,260,360,INK,p,4)
    def arc(x0,y0,w,h,col,t0,sz):
        k=ea((t-t0)/.7);U=np.linspace(0,1,40);n=max(2,int(40*k));g.line([(x0+w*u,y0-h*M.sin(M.pi*u)) for u in U[:n]],col,sz,1);g.dot(x0+w*U[n-1],y0-h*M.sin(M.pi*U[n-1]),sz*2,col)
    arc(260,650,760,260,GD,.3,10);t>1.3 and arc(1280,560,200,150,GD,1.3,7);g.tx('他',640,360,60,GD,BK,al=.5,a=ea((t-1)/.3));g.tx('舞者海報',1380,690-470+0,50,c,BK,al=.5,a=p) if 0 else g.tx('舞者海報',1660,460,50,c,BK,al=.5,a=p)
    g.tx('示意圖，非原作',1810,880,26,c,TM,al=1,a=.75)
def rights(g,t,T,c):
    big(g,t,'照片是誰的？',110,190,1100,130,INK);g.rect(790,360,340,240,INK,1,10);g.rect(812,382,296,196,CRM,1,4);g.dot(890,450,26,INK);g.line([(830,560),(930,480),(990,530),(1040,490),(1095,560)],INK,8)
    p=ea((t-.9)/.4);g.line([(780,480),(780-250*p,480)],INK,12,p);g.tx('攝影師',340,515,110,INK,BK,al=.5,a=p);q=ea((t-2.8)/.35);g.tx('雜誌',1530,515,110,INK,BK,al=.5,a=.45);g.line([(1390,475),(1390+280*q,475)],hx('#A8322A'),14,q)
def weight(g,t,T,c):
    big(g,t,'全部都要自己背',110,190,1300,130);R=[('機身',0),('腳架',1),('玻璃板，一片一片',2)]
    for i,(s,_) in enumerate(R):p=ea((t-.3-i*.55)/.35);g.rect(110,300+i*180,(700+i*400)*p,140,GD if i==2 else c,1,14);g.tx(s,150,392+i*180,72,INK,BK,a=p)
def outro(g,t,T,c):
    big(g,t,'哪個地方\n你從來沒拍過？',110,500,1350,170,INK);g.tx('留言告訴我',116,640,60,INK,BK,a=ea((t-.6)/.3));g.tx('攝影這件事',116,800,54,INK,BK,a=ea((t-.9)/.3));g.rect(1480,330,340,230,INK,1,30);g.dot(1650,445,84,CRM);k=.5+.5*M.cos(t*1.6);g.dot(1650,445,26+44*k,INK);g.rect(1530,304,70,34,INK,1,8)
def ttl(F,t,T):
    F[:]=move(ph('eisen/0',W,H,1,.5,.6),W,H,.9+.04*t/T,1094,615);g=C(F);g.rect(0,0,W,H,INK,.58);big(g,t,'一台小相機',960,540,1600,250,al=.5);g.rect(660,600,600*ea((t-.3)/.6),12,GD);g.tx('怎麼把攝影師帶上街',960,710,76,GD,BK,al=.5,a=ea((t-.6)/.4));g.tx('攝影這件事',960,240,46,CRM,BK,al=.5,a=ea((t-.2)/.4));cr(g,pcred('eisen/0'))
PX=L+'p3/px'
S=[
[("Going out for breakfast, would you bring a camera?|If it's heavy, probably not.",[('',PF('tpe/3','帶相機買早餐？','台北')),('如果它很重',PS('glass/2','很重呢？','老式木製相機',base='ink'))]),
("Over a hundred years ago, one man had the same problem.|His name was Barnack.",[('',PS('barnack/0','巴納克','',sub='Oskar Barnack'))]),
("Barnack was a precision mechanic in Germany who loved photographing landscapes.|But he had asthma.",[('',PS('barnack/1','精密技師','紀念碑，威茲拉爾',side=0)),('但是他有',PF('barnack/4','他有氣喘','巴特埃姆斯的巴納克紀念觀景台'))]),
("Common cameras of the day used 13 by 18 centimeter glass plates.|Body, tripod, plate after plate: all carried uphill on his back.",[('',PS('glass/0','13×18\n公分','約 1880 年的相機與底片匣（示意）')),('機身',D(weight))]),
("So he didn't ask how to take better pictures. He asked how to make the camera smaller.|Small enough to always have with him.",[('',PF('ur/3','讓相機變小','原型機複製品'))]),
("Here's the problem.|A smaller camera means smaller film.|Would the pictures get worse too?",[('',D(sizes))])],
[("In 1911, Barnack joined a company that made microscopes. It was called Leitz.",[('',PS('leitz2/0','顯微鏡公司','後來的 Leitz 顯微鏡',sub='Ernst Leitz, Wetzlar',base='crm'))]),
("His job involved movie cameras.|Movie film was narrow and long, with many frames on one roll.",[('',PF('cine2/4','電影機器','後來的電影放映機（示意）',fy=.45)),('電影底片又小',PF('strip/0','又小又長','現代 35 毫米底片（示意）'))]),
("In a movie camera, film runs up and down.|Each frame is about 18 by 24 millimeters.",[('',D(cine))]),
("Barnack turned it sideways.|Each frame became 24 by 36, exactly twice the area.",[('',D(side))]),
("We still use that size today.|It's what we call full frame.",[('',PF('s7_d/3','今天還在用','全片幅相機 Canon EOS R3'))]),
("Around 1913 the first prototype was ready.|It fit in the hand.",[('',PS('ur/0','約 1913','第一台原型機',sub='Ur-Leica'))]),
("His idea was simple: small negative, big picture.|Shoot small, then enlarge it for viewing.",[('',D(enlarge))]),
("Working on a bench doesn't mean working on the street.|So he took it outside.",[('',PF('ur/2','工作桌上可以','原型機複製品',z=(1.1,1.0))),('所以',PF('wetz/5','帶出去試試','威茲拉爾的 Eisenmarkt，現況'))])],
[("From 1914, Barnack used the prototype to photograph his town.",[('',PF('eisen/0','1914','巴納克拍攝，威茲拉爾 Eisenmarkt',z=(1.0,1.12)))]),
("In 1920 the town flooded.|Streets became rivers, and people passed by in boats.",[('',PF('barnack/7','1920，淹大水','巴納克拍攝，威茲拉爾',z=(1.14,1.0),crop=(.1,.04,1,1)))]),
("He walked into the flooded streets and shot a whole series.",[('',PF('barnack/7','他走了進去','巴納克拍攝，1920',crop=(.3,.3,.95,.95)))]),
("A big camera needs a tripod and people holding still.|A flood won't wait for you.",[('',PF('s2_e/0','請大家不要動','1893 年的攝影棚（示意）')),('但是水災',PF('barnack/7','水不會等你','巴納克拍攝，1920',crop=(.08,.5,.7,1.0)))]),
("A small camera can follow people.|One shot of the street, the next of a person, the next from another angle.",[('',VP('p8084','跟著人走',P('Annushka Ahuja','現代相機，示意'))),('這一張拍街道',PF('barnack/7','拍街道','巴納克拍攝，1920',crop=(.1,.0,.72,.62))),('下一張拍人',PF('barnack/7','拍人','巴納克拍攝，1920',crop=(.12,.52,.52,.98))),('再下一張',PF('barnack/6','換個角度','巴納克拍攝，1914',fy=.7))]),
("Those photos still exist today.",[('',PF('barnack/7','今天還看得到','巴納克拍攝，1920',z=(1.0,1.1),crop=(.1,.04,1,1)))]),
("But useful doesn't mean people will buy it.|Now came the hard part.",[('',PF('ur/1','好用，會有人買嗎？','原型機複製品'))])],
[("In 1923 the company made a small batch for photographers and dealers to try.|Later people called it the 0-Series.",[('',PF('ur/2','1923，試做一小批','原型機複製品（非零系列本機）')),('後來的人',PS('leica1/1','零系列','圖為 1927 年的後期型號（示意）',side=0,base='crm'))]),
("Opinions were divided.|Those used to big cameras couldn't believe such tiny film would enlarge into a good photo.",[('',D(rocker))]),
("You may know the feeling.|The new thing is easier, but the old one feels safer.",[('',V('p6271','你也有過嗎？',P('Ivan S','示意')))]),
("Some inside the company opposed production.|It was a huge investment, and no one knew if it would work.",[('',PF('micro/0','有人反對','後來的 Leitz 顯微鏡',z=(1.0,1.1))),('這是一筆',PF('leica1/2','沒人知道會不會成功','Leica I，1927'))]),
("In 1924, the owner decided: we're making it.",[('',PS('leica1/0','1924\n要做','Leica I，1927 年製',base='acc'))]),
("In 1925 it debuted at the Leipzig fair in Germany.|The name joined the company's name with the word camera.",[('',PF('leip/7','1925，萊比錫','萊比錫商展期間的街上，1925')),('名字',PF('leip/0','名字怎麼來的？','萊比錫商展，1925',fy=.4))]),
("Leitz plus camera: Leica.",[('',D(name,'acc'))])],
[("In 1932, French photographer Cartier-Bresson began using a Leica.",[('',PF('paris30/4','1932，巴黎','Boulevard Poissonnière，1932 年 8 月')),('開始用徠卡',PF('leica1/3','開始用徠卡','Leica I，1927'))]),
("Before that, he had used a bulkier box camera.|With a small one, he could walk the streets all day.",[('',PS('s5_b/2','箱型相機','布朗尼系列相機（同類，示意）',side=0,base='crm')),('換成小相機',V('p5168','整天在街上走',P('Bethany Ferr','示意')))]),
("That same year, behind a Paris train station, he took a photo that became famous.",[('',PF('paris30/4','車站後面','巴黎街上，1932（非該車站）',crop=(.0,.3,.6,.95)))]),
("A man leaps across standing water.|His heel is just about to touch it.",[('',D(jump))]),
("A moment later, the reflection breaks.|A moment earlier, he hasn't jumped yet.",[('',D(lambda g,t,T,c:jump(g,t,T,c,1)))]),
("On the wall behind is a dancer on a poster.|She happens to be leaping too.",[('',D(poster))]),
("You can't arrange a picture like this.|You just have to be there, camera in hand.",[('',PF('phone/7','沒辦法安排','阿姆斯特丹街上（示意）')),('你只能剛好',PF('paris30/4','剛好在那裡','巴黎，1932 年 8 月',crop=(.35,.2,1,.9)))]),
("The small camera didn't choose when to press the shutter.|It just kept him there.",[('',PF('leica1/5','它沒有幫他決定','Leica I，1927')),('它只是',V('p5168b','讓他一直在場',P('Bethany Ferr','示意')))])],
[("The camera travelled with photographers, and changed something else.",[('',PF('leica1/4','還改變了一件事','Leica I 加裝測距器，1927',fy=.62))]),
("In 1947, Cartier-Bresson and several photographers founded Magnum Photos.",[('',PS('leica1/6','1947','Leica I 背面，1927',base='ink',sub='Magnum Photos'))]),
("The rights to the pictures belong to the photographer, not the magazine.",[('',D(rights,'acc'))]),
("That gave photographers more say in where to go and what to shoot.",[('',V('p1924b','去哪裡，拍什麼',P('Sascha Fetterly')))]),
("Of course, one camera didn't do this alone.|Film, printing, magazines and many people all played a part.",[('',PF('leica1/7','不是只靠相機','Leica I，1927')),('底片',PF('leip/6','還有很多人','萊比錫，1925'))]),
("But the first step was simple: one man didn't want to carry such a heavy camera.",[('',PS('barnack/0','不想再背\n那麼重','Oskar Barnack',side=0))])],
[("Now there's a camera in your pocket.|Smaller and lighter than Barnack's.",[('',V('p8207','就在你口袋裡',P('Antoni Shkraba')))]),
("Weight is solved.|Do we shoot more?|We do.|Do we look closer?|Not necessarily.",[('',PF('s7_d/3','重量，解決了','現代相機')),('那我們拍得',PF('phone/1','拍得更多','')),('那看得更',PF('s8_b/3','看得更仔細嗎？','澀谷',z=(1.12,1.0)))]),
("Next time you get breakfast on the same route, try taking just one photo.",[('',PF('tpe/6','只拍一張','台北，早餐時間'))]),
("Of something you pass every day but have never stopped to see.",[('',PF('tpe/0','停下來看','台北，華山市場外'))]),
("It took someone more than ten years to shrink the camera.|For moments like this, when it's simply with you.",[('',PF('ur/0','花了十幾年','第一台原型機',crop=(.05,.35,.95,.98))),('為的就是',V('p6271','相機剛好在身上',P('Ivan S','示意')))]),
("Near your home, what do you pass every day but have never photographed?|Tell me in the comments.",[('',D(outro,'acc'))])]]
CHT=[None,('他把電影底片轉了一個方向','He turned the movie film sideways'),('一場水災，成了最好的考場','A flood became the best test'),('試用的人，不是都喜歡','Not every tester liked it'),('相機小了，人就走得進去','A smaller camera gets you closer'),('照片是誰的','Who owns a photograph?'),('你口袋裡的那一台','The one in your pocket')]
HUD=[[(3,'13×18','公分玻璃板')],[(0,'1911','進入徠茲'),(5,'1913','第一台原型機')],[(0,'1914','開始在街上拍'),(1,'1920','威茲拉爾水災')],[(0,'1923','零系列試做'),(4,'1924','決定量產'),(5,'1925','萊比錫亮相')],[(0,'1932','巴黎')],[(1,'1947','馬格蘭成立')],[]]
