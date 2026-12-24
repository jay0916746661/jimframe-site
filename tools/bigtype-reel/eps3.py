from eps2 import *
TT='Tango_Tang*';SW='Swing_Dance.webm';JB='Jitterbug.webm'
CSW='Evita Arce、Michael Jagger｜Swing_Dance.webm｜CC BY 3.0';CSL='Jitterbug，1940 年代｜State Library of NSW｜公有領域'
def words(ws,h=''):
    def d(g,t,T,A):
        if h:title(g,t,h,64,400,950,170)
        for i,(s,d0) in enumerate(ws):
            p=ea((t-d0)/.3);y=600+i*230;g.rect(64,y,952*p,195,[A,CRM,hx('#4F8F7A')][i%3],1,10);g.tx(s,104,y+142,130,INK if i%3!=2 else CRM,fam(s),a=p,mw=870)
    return N(d)
def tree(g,t,T,A):
    title(g,t,'同一條根',64,400,950,190)
    for i,(s,d0) in enumerate((('SWING',.2),('JITTERBUG',1.2),('JIVE',2.2))):
        p=ea((t-d0)/.35);y=1330-i*310;g.rect(540-350*p,y-120,700*p,170,[CRM,hx('#4F8F7A'),A][i],1,12);g.tx(s,540,y+10,120,INK,AN,al=.5,a=p,mw=620)
        if i:g.line([(540,y+190),(540,y+190-130*p)],CRM,10,p)
    g.tx('國際標準舞．拉丁組',540,560,50,CRM,BK,al=.5,a=ea((t-3.4)/.3))
def freeze(g,t,T,A):
    f=t>.75;p=0 if f else M.sin(t*13);
    for i in range(5):
        x=120+i*210;man(g,x,1300+(0 if f else -18*abs(M.sin(t*11+i))),1.15,CRM if i%2 else INK,rot=.16*p*(1 if i%2 else -1) if not f else (.14 if i%2 else -.14),lift=-120*(i%2),skirt=i%2==1)
    g.rise('FREEZE!',540,700,300,(t-.05)/.25,fam=AN,c=INK,al=.5,mw=960)
def shoes(g,t,T,A):
    title(g,t,'不用\n踢踏鞋',64,400,950,250,INK)
    q=g.c;q.new_path();q.move_to(250,1080);q.line_to(470,1080);q.curve_to(520,1190,700,1200,800,1240);q.curve_to(840,1260,840,1330,800,1330);q.line_to(250,1330);q.close_path();g.col(INK);q.fill();g.rect(690,1330,130,18,CRM);g.rect(250,1330,120,18,CRM)
    z=ea((t-.8)/.3);g.line([(180,1400),(180+720*z,1400-420*z)],CRM,30,1 if z>0 else 0)
def clock(g,t,T,A):
    q=g.c;title(g,t,'四點→七點',64,400,950,190);p=io((t-.3)/1.6);q.new_path();q.arc(540,960,360,0,7);g.col(CRM);q.fill()
    a0=-M.pi/2+4*M.pi/6;a1=a0+p*M.pi/2;q.new_path();q.move_to(540,960);q.arc(540,960,330,a0,a1);q.close_path();g.col(A);q.fill()
    for i in range(12):a=i*M.pi/6;g.line([(540+300*M.cos(a),960+300*M.sin(a)),(540+338*M.cos(a),960+338*M.sin(a))],INK,10)
    g.line([(540,960),(540+230*M.cos(a1),960+230*M.sin(a1))],INK,20);g.dot(540,960,22,INK)
def ticket(g,t,T,A):
    title(g,t,'一張門票',64,400,950,210,INK);p=ea((t-.2)/.4);g.rect(64,620,952*p,520,CRM,1,18)
    for i in range(9):g.dot(720,650+i*57,9,A,p)
    g.tx('THÉ DANSANT',110,760,84,INK,AN,a=p,mw=570);g.tx('含茶點',110,960,130,INK,BK,a=ea((t-.7)/.3));g.tx('4–7',780,920,120,A,AN,a=p,mw=210)
def seats(g,t,T,A):
    title(g,t,'座位拆掉\n擺茶桌',64,400,950,210);p=io((t-.8)/1.2)
    for r in range(4):
        for c in range(6):
            x=130+c*164;y=860+r*150
            if (r*6+c)/24<p:
                if (r+c)%3==0:g.dot(x,y,46,A);g.dot(x,y,14,CRM)
            else:g.rect(x-46,y-40,92,80,CRM,.55,14)
    g.tx('據說',66,770,46,A,BK,a=ea((t-.3)/.3))
def falls(g,t,T,A):
    title(g,t,'和弦\n一圈一圈\n往下走',64,370,950,190);L=['Cm7','F7','B♭','E♭','Am7♭5','D7','Gm']
    for i,s in enumerate(L):
        p=ea((t-.4-i*.45)/.3);x=70+i*118;y=960+i*76;g.rect(x,y-68,205*p,82,[A,CRM][i%2],1,8);g.tx(s,x+12,y-8,50,INK,'DejaVu Sans',a=p,mw=180)
def nolyric(g,t,T,A):
    title(g,t,'歌詞\n不准唱',64,400,950,240)
    for i in range(7):
        y=830+i*88;w=[820,640,900,560,860,700,480][i];g.rect(64,y,w,46,CRM,.8,6);p=ea((t-.7-i*.22)/.2);g.rect(50,y-10,(w+28)*p,66,A)
def callresp(g,t,T,A):
    title(g,t,'一問一答',64,400,950,210)
    for i,(s,x,al) in enumerate((('MINGUS 問',64,0),('鼓手答',1016,1),('MINGUS 問',64,0),('鼓手答',1016,1))):
        p=ea((t-.3-i*.55)/.25);w=600;y=590+i*215;g.rect(64 if not al else 1016-w*p,y,w*p,160,CRM if not al else A,1,30);g.tx(s,x+(40 if not al else -40),y+112,84,INK,BK,al=al,a=p,mw=520)
def drumkeys(g,t,T,A):
    title(g,t,'把鋼琴\n當鼓打',64,400,950,240);rng=np.random.default_rng(int(t*7));hit=set(rng.integers(0,14,5))
    for i in range(14):g.rect(64+i*68,930,64,470,A if i in hit else CRM,1,6)
    for i in range(13):
        if i%7 not in(2,6):g.rect(64+i*68+46,930,40,290,INK,1,4)
def years(g,t,T,A):
    g.rise('60+',540,900,560,t/.4,fam=AN,c=INK,al=.5,mw=960);g.tx('年',540,1090,170,INK,BK,al=.5,a=ea((t-.3)/.3));g.rect(64,1230,952*io((t-.4)/1.8),40,CRM)
def layers(g,t,T,A):
    title(g,t,'石頭自己\n長出的層次',64,400,950,190);cs=['#6B2F1E','#A65A32','#E9C9A0','#C9824E','#F0DCC0','#8A4628','#D9A878']
    for i,c in enumerate(cs):p=ea((t-.4-i*.28)/.4);g.rect(64,1430-(i+1)*98,952*p,90,hx(c),1,8)
def grad2(g,t,T,A):
    title(g,t,'上深．下淺',64,400,950,190);q=g.c
    for i in range(40):
        p=ea((t-.3-i*.025)/.2);k=i/39;c=[a*(1-k)+b*k for a,b in zip(hx('#5A2413'),hx('#F0D9BB'))];g.rect(190,560+i*20,700*p,21,c)
def pores(g,t,T,A):
    title(g,t,'毛孔\n一個一個刻',64,400,950,200);rng=np.random.default_rng(2);g.rect(64,760,952,640,hx('#8A4628'),1,40)
    n=int(230*cl((t-.3)/(T-1)))
    for i in range(230):
        x,y=rng.uniform(95,985),rng.uniform(790,1370)
        if i<n:g.dot(x,y,8,hx('#3B170B'))
def who(g,t,T,A):
    title(g,t,'誰做的？',64,400,950,210)
    for i,(k,v,d0) in enumerate((('層次','天然',.1),('顏色','工匠',1.9),('毛孔','工匠',2.4))):
        p=ea((t-d0)/.3);y=560+i*280;g.rect(64,y,952*p,230,CRM if i==0 else A,1,14);g.tx(k,110,y+160,130,INK,BK,a=p);g.tx(v,970,y+160,130,INK,BK,al=1,a=p)
CJ45='倫敦舞廳，1945｜英國資訊部 D 23830｜公有領域';CJK='曼非斯，1939｜Marion Post Wolcott／LOC｜公有領域'
S11=[(0,V('jive45','美國大兵\n帶來的舞','倫敦舞廳，1945','',first=True,tint=True,fx=.45,fy=.7,z=1.5,credit=CJ45)),(3.12,VV(SW,83,3.6,'JIVE','起點在美國','1930s',tint=False,credit=CSW+'｜示意',fx=.5)),
(6.24,V('juke','非裔美國人\n在跳','','',tint=True,fx=.45,fy=.5,credit=CJK)),(9.12,words([('JIVE',.1),('黑人俚語',1.0)],'名字哪來的')),(12.42,big('1940','左右，美軍到了歐洲',560)),
(15.84,V('slnsw','LINDY HOP\nJITTERBUG','跟著軍人過了海','',tint=False,fx=.55,fy=.5,credit=CSL)),(18.78,VV(JB,24.3,3.4,'年輕人\n馬上迷上','','',credit='Jitterbug.webm｜CC BY 3.0｜示意',fx=.5)),(21.72,N(tree)),
(28.38,V('jit','你也以為\n是拉丁舞？','留言告訴我','',tint=False,fx=.55,fy=.6,credit='Jitterbug 舞者｜NYWT&S／LOC｜公有領域'))]
C11=[(0,'美國大兵，把搖擺舞帶到了歐洲','American GIs brought swing dancing to Europe.'),(3.12,'Jive 起源於 1930 年代的美國','Jive began in 1930s America,'),(6.24,'最早是非裔美國人在跳','first danced by African Americans.'),(9.12,'名字來自黑人俚語','Its name comes from Black slang.'),(12.42,'1940 年左右，美軍到了歐洲','Around 1940, US troops came to Europe'),(15.84,'帶來 Lindy Hop 和 jitterbug','with the Lindy Hop and jitterbug.'),(18.78,'歐洲的年輕人馬上迷上','Young Europeans were hooked.'),(21.72,'英國人叫它 Jive，後來進了國標拉丁組','The British called it Jive; it later joined ballroom’s Latin section,'),(25.2,'但它的根，是搖擺舞','but its roots are in swing.'),(28.38,'你也以為它是拉丁舞嗎？','Did you think it was a Latin dance?')]
CTP='Mark Mendonca & Upbeat｜Joe Mabel｜CC BY-SA 3.0｜踢踏示意';CAJ='加州舞蹈節 2025｜Rosiestep｜CC BY-SA 4.0'
S12=[(0,VV(SW,90.5,3.4,'全場一起跳\n的那段','SHIM SHAM','',first=True,tint=False,credit=CSW+'｜示意',fx=.5)),(2.9,V('tap','原本是\n踢踏舞','','',tint=True,fx=.5,fy=.45,credit=CTP)),(6.0,big('1927','Leonard Reed、Willie Bryant',560)),(9.9,words([('GOOFUS',.1),('SHIM SHAM',1.6)],'最早的名字')),
(12.9,V('toy','踢踏舞界\n的國歌','','',tint=True,fx=.5,fy=.4,credit='踢踏舞者 Toy & Wing，1940 年代｜公有領域｜示意')),(15.42,V('frankie','FRANKIE\nMANNING','改編成搖擺舞版本','1980s',tint=False,fx=.5,fy=.42,credit='本人，2008 年｜Rich Werden｜CC BY-SA 2.0')),(18.78,N(shoes,'acc')),
(21.9,VV(SW,141,3.4,'全世界\n都在跳','swing 舞會','',tint=True,credit=CSW+'｜示意',fx=.5)),(24.96,N(freeze,'acc')),(28.5,B('aj2','下次音樂響\n就跟上去','收藏起來','',tint=False,ty=780,fx=.42,fy=.5,credit=CAJ))]
C12=[(0,'舞會上大家一起跳的那段','That line everyone does at a swing dance'),(2.9,'原本是踢踏舞，叫 Shim Sham','was once a tap routine: the Shim Sham.'),(6.0,'1927 年，由 Leonard Reed 和 Willie Bryant 編出','Created in 1927 by Leonard Reed and Willie Bryant,'),(9.9,'最早叫 Goofus','it was first called Goofus,'),(12.2,'後來被稱為踢踏舞界的國歌','later the national anthem of tap.'),(15.42,'1980 年代中期，Frankie Manning 改編它','In the mid-1980s, Frankie Manning adapted it'),(18.78,'不用踢踏鞋也能跳','so you could dance it without tap shoes.'),(21.9,'現在全世界的 swing 舞會都在跳','Now swing dances everywhere do it.'),(24.96,'聽到有人喊 Freeze','When someone shouts “Freeze!”'),(26.76,'全場就一起定格','the whole floor stops.'),(28.5,'收藏起來，下次音樂響就跟上去','Save this, and join in next time.')]
CTG='《The Tango of To-Day》，1914｜公有領域';CTT='《Tango Tangles》1914｜公有領域'
S13=[(0,B('tango14','下午喝茶\n就去跳舞','THÉ DANSANT','',first=True,ty=820,fx=.5,fy=.25,z=1.0,credit=CTG)),(3.0,V('tea43','茶舞','thé dansant，法文','',tint=False,fx=.4,fy=.6,credit='茶舞示意：伯恩茅斯，1943｜英國資訊部｜公有領域')),(6.06,N(clock)),(9.06,VV(TT,60,4,'TANGO\n進了巴黎','','1910 前後',tint=True,credit=CTT+'｜示意',fx=.5)),
(12.72,V('tango14','倫敦\n也瘋了','','1913–14',tint=False,fx=.5,fy=.22,z=1.05,credit=CTG)),(15.6,V('thames','SAVOY\nHOTEL CECIL','都辦起 tango teas','',tint=True,fx=.2,fy=.35,credit='泰晤士河堤岸，倫敦｜Library of Congress｜公有領域')),(20.34,N(ticket,'acc')),
(23.0,VV(TT,14,3.5,'職業舞者\n帶你跳','','',tint=False,credit=CTT+'｜示意',fx=.5,fy=.55,z=1.5)),(26.1,N(seats)),(29.34,B('tea41','你也\n想去嗎？','留言告訴我','',tint=True,ty=780,fx=.5,fy=.5,credit='倫敦，1941｜英國資訊部 D 2974｜公有領域'))]
C13=[(0,'以前的人，下午喝茶就去跳舞','People once went dancing at teatime.'),(3.0,'法文叫 thé dansant，茶舞','In French: thé dansant, the tea dance.'),(6.06,'時間是下午四點到七點','It ran from four to seven.'),(9.06,'1910 年前後，tango 進了巴黎','Around 1910, tango reached Paris.'),(12.72,'1913 到 1914 年，倫敦也瘋了','By 1913–14, London had gone mad for it too.'),(15.6,'Savoy 和 Hotel Cecil 都辦起 tango teas','The Savoy and the Hotel Cecil held tango teas.'),(20.34,'一張門票，就包含茶點','One ticket included tea,'),(23.0,'還有職業舞者帶著客人跳','and professional dancers led the guests.'),(26.1,'據說有劇院把座位拆掉，擺上茶桌','Theatres reportedly pulled out seats for tea tables.'),(29.34,'如果現在還有，你也想去嗎？','If it still existed, would you go?')]
J77=[(0,V('evans','人人會彈\n的法國歌','AUTUMN LEAVES','',first=True,fx=.45,fy=.35,credit='Bill Evans｜公有領域')),(5.22,V('kosma','JOSEPH\nKOSMA','寫下旋律的人','',tint=False,fx=.5,fy=.25,credit='Fortepan／Szalay Zoltán｜CC BY-SA 3.0')),(8.7,big('1946','《Les Portes de la nuit》',560,INK,'法國電影，用了這首歌')),
(13.32,N(lambda g,t,T,A:(title(g,t,'枯葉',64,760,950,330),g.tx('Les Feuilles mortes',66,900,72,A,TM,a=ea((t-.4)/.3)),[g.dot(130+i*160+60*M.sin(t*2+i),1000+((t*170+i*97)%440),20,A,.9) for i in range(6)]))),(16.14,V('mercer','JOHNNY\nMERCER','寫了英文歌詞','',tint=True,fx=.45,fy=.3,credit='William P. Gottlieb，1946–48｜公有領域')),
(20.22,N(lambda g,t,T,A:(g.rise('NO.1',540,860,520,t/.4,c=INK,fam=AN,al=.5,mw=950),g.tx('Roger Williams 鋼琴版',540,1030,72,INK,BK,al=.5,a=ea((t-.4)/.3)),g.tx('美國排行榜，1955',540,1140,58,INK,TM,al=.5,a=ea((t-.8)/.3))),'acc')),
(25.32,N(falls)),(30.3,V('evans','BILL\nEVANS TRIO','經典的三重奏版本','1959',tint=False,fx=.45,fy=.3,credit='Bill Evans｜公有領域')),(35.1,B('kosma','從電影院\n飄進俱樂部','下次聽 Autumn Leaves','',ty=780,fx=.55,fy=.2,credit='Fortepan／Szalay Zoltán｜CC BY-SA 3.0'))]
C77=[(0,'每個學爵士的人都會彈的 Autumn Leaves','Autumn Leaves, the tune every jazz student plays,'),(3.0,'原本是一首法國歌','was first a French song.'),(5.22,'旋律是 Joseph Kosma 寫的','Joseph Kosma wrote the melody.'),(8.7,'一九四六年，一部法國電影用了這首歌','In 1946 it was used in a French film.'),(13.32,'法文歌名的意思是「枯葉」','The French title means “dead leaves.”'),(16.14,'後來 Johnny Mercer 寫了英文歌詞','Johnny Mercer later wrote the English lyrics.'),(20.22,'一九五五年，Roger Williams 的鋼琴版','In 1955, Roger Williams’ piano version'),(23.1,'拿下美國排行榜第一名','went to number one in the US.'),(25.32,'它的和弦一圈一圈往下走，很好即興','Its chords circle downward, ideal for improvising.'),(30.3,'一九五九年，Bill Evans 三重奏的版本成了經典','The Bill Evans Trio’s 1959 version became a classic.'),(35.1,'下次聽到它，想想這首歌','Next time you hear it, think how it drifted'),(38.4,'從巴黎的電影院，飄進了爵士俱樂部','from a Paris cinema into the jazz clubs.')]
CMG='Charles Mingus，1976｜Tom Marcello｜CC BY-SA 2.0'
J78=[(0,B('mingus','歌詞\n被拿掉了','FABLES OF FAUBUS','',first=True,ty=820,fx=.5,fy=.55,credit=CMG)),(3.9,V('faubus','ORVAL\nFAUBUS','阿肯色州州長','1957',tint=False,fx=.5,fy=.25,credit='公有領域')),(7.0,V('nine','九個\n黑人學生','國民兵擋著，不讓他們進學校','',tint=True,fx=.5,fy=.4,credit='Little Rock Nine 與紐約市長 Wagner，1958｜LOC｜公有領域')),
(10.62,V('mingus','CHARLES\nMINGUS','貝斯手，寫了一首曲子罵他','',tint=False,fx=.5,fy=.4,credit=CMG)),(15.0,N(lambda g,t,T,A:(title(g,t,'FABLES\nOF\nFAUBUS',64,560,950,290,INK),g.tx('歌詞點名嘲笑州長',66,1400,56,INK,BK,a=ea((t-2.0)/.3))),'acc')),(20.34,N(nolyric)),
(23.94,V('mingus','MINGUS\nAH UM','只留下樂器','1959',tint=True,fx=.5,fy=.5,z=1.3,credit=CMG)),(27.96,big('1960','換一家小唱片公司，再錄一次',560)),(31.98,N(callresp)),(36.12,words([('ORIGINAL',.1),('FAUBUS',.5),('FABLES',.9)],'改了曲名')),(39.24,V('ark','想起\n沒唱的字','下次聽到沒有歌詞的版本','',tint=False,fx=.45,fy=.5,credit='Little Rock，1957｜US Army｜公有領域'))]
C78=[(0,'這首曲子的歌詞，被唱片公司整段拿掉','The record company cut every word of this tune.'),(3.9,'一九五七年，阿肯色州長 Orval Faubus','In 1957, Arkansas governor Orval Faubus'),(7.0,'派國民兵，擋住九個黑人學生上學','sent the National Guard to block nine Black students.'),(10.62,'貝斯手 Charles Mingus 寫了一首曲子罵他','Bassist Charles Mingus wrote a tune to mock him:'),(15.0,'曲名叫 Fables of Faubus','Fables of Faubus.'),(16.92,'歌詞直接點名嘲笑州長','The lyrics ridiculed him by name.'),(20.34,'一九五九年錄音時，公司不准他唱歌詞','In 1959 the label wouldn’t let him sing them,'),(23.94,'所以專輯 Mingus Ah Um 裡，只有樂器','so on Mingus Ah Um it’s instrumental.'),(27.96,'一九六零年，他換到小唱片公司再錄一次','In 1960 he re-recorded it for a small label,'),(31.98,'和鼓手一問一答，把歌詞全唱出來','trading the lyrics with his drummer.'),(36.12,'曲名改成 Original Faubus Fables','He called it Original Faubus Fables.'),(39.24,'下次聽到沒有歌詞的版本，想想少了什麼','When you hear it without words, think of what’s missing.')]
CC1='Cecil Taylor，1984｜Gampe｜CC BY-SA 4.0';CC2='Cecil Taylor｜Marek Lazarski｜CC BY-SA 4.0';CC3='Cecil Taylor｜michael hoefner｜CC BY 3.0'
J79=[(0,V('ctd','先不要\n找旋律','聽他的鋼琴','',first=True,tint=True,fx=.42,fy=.5,credit=CC2)),(3.06,V('cte','CECIL\nTAYLOR','紐約','1929',tint=False,fx=.4,fy=.4,credit=CC3)),(6.78,V('piano','六歲\n開始學琴','後來讀波士頓的音樂學院','',tint=True,fx=.5,fy=.5,credit='鋼琴示意｜FingerWiki｜CC BY-SA 4.0')),(10.74,V('stock','BARTÓK\nSTOCKHAUSEN','他也聽這些作曲家','',tint=False,fx=.55,fy=.35,credit='Karlheinz Stockhausen，1980｜Rob Croes／Anefo｜CC0')),
(15.6,words([('JAZZ',.1),('ADVANCE',.5)],'第一張專輯，1956')),(18.96,N(drumkeys)),(21.18,B('ctd','手掌\n和前臂','都壓上琴鍵','',tint=False,ty=780,fx=.5,fy=.5,z=1.35,credit=CC2)),(23.94,N(years,'acc')),(28.02,V('cte','京都賞','','2013',tint=True,fx=.42,fy=.4,z=1.2,credit=CC3)),(30.84,V('ct84','先聽力氣\n和速度','下次聽自由爵士','',tint=True,fx=.8,fy=.5,credit=CC1))]
C79=[(0,'聽他的鋼琴，先不要找旋律','When you hear him play, don’t look for a melody.'),(3.06,'Cecil Taylor，一九二九年生在紐約','Cecil Taylor, born in New York in 1929,'),(6.78,'六歲學琴，後來讀波士頓的音樂學院','took up piano at six and studied in Boston.'),(10.74,'他也聽 Bartók 和 Stockhausen','He also listened to Bartók and Stockhausen.'),(15.6,'一九五六年，錄了第一張專輯 Jazz Advance','He recorded his first album, Jazz Advance, in 1956.'),(18.96,'他彈琴像在打鼓','He played the piano like drums,'),(21.18,'手掌和前臂都會壓上琴鍵','using his palms and forearms.'),(23.94,'這樣的彈法，他堅持了六十多年','He kept at it for over sixty years.'),(28.02,'二零一三年，他拿到京都賞','In 2013 he won the Kyoto Prize.'),(30.84,'下次聽自由爵士，先聽力氣和速度','With free jazz, listen first for energy and speed.')]
CP='國立故宮博物院｜Chainwit.｜CC BY 4.0';CG='國立故宮博物院｜Gary Todd｜CC0';K=dict(tint=False,color=True)
M42=[(0,B('stone','這塊肉\n咬不動','看起來好像能吃','',first=True,ty=820,fx=.5,fy=.5,credit=CG,**K)),(3.54,V('pork4','是石頭','肉形石','',fx=.45,fy=.45,credit=CP,**K)),(5.34,V('stone','掌心大','高不到七公分','',fx=.5,fy=.5,z=1.1,credit=CG,**K)),(8.88,N(layers)),(12.66,B('pork4','肥肉\n和瘦肉','其實是石頭的層次','',ty=820,fx=.42,fy=.4,z=1.25,credit=CP,**K)),
(17.94,V('pork4','醬色\n是染的','工匠上的顏色','',fx=.45,fy=.12,z=1.7,credit=CP,**K)),(20.94,N(grad2)),(23.28,N(pores)),(26.94,N(who)),(31.5,big('8萬+','人，兩週內去看',560,CRM,'2014，九州國立博物館')),(37.26,V('pork3','2016\n舊金山','亞洲藝術博物館也展過','',fx=.6,fy=.6,credit='台北故宮展場｜'+CP.split('｜',1)[1],**K)),(42.66,B('pork4','還算\n神作嗎？','知道顏色是染的以後','',ty=820,fx=.45,fy=.45,z=1.0,credit=CP,**K))]
C42=[(0,'故宮這塊東坡肉，看起來好像能吃','This braised pork looks good enough to eat.'),(3.54,'其實是一塊石頭','It’s actually a stone,'),(5.34,'只有掌心大，高不到七公分','palm-sized, under seven centimetres tall.'),(8.88,'它本來就是一塊天然分層的石頭','It began as a naturally banded stone,'),(12.66,'一層一層，像肥肉和瘦肉','its layers like fat and lean meat.'),(17.94,'上面的醬色，是工匠染的','The soy-sauce colour was dyed by a craftsman,'),(20.94,'上面深，下面淺','darker on top, lighter below.'),(23.28,'連毛孔，都是一個一個刻的','Even the pores were made one by one.'),(26.94,'層次是老天給的','Nature gave it the layers;'),(28.8,'顏色和毛孔，是人做的','people added the colour and pores.'),(31.5,'2014 年在九州國立博物館展兩週','Two weeks at the Kyushu National Museum in 2014'),(34.6,'八萬多人去看','drew over 80,000 visitors.'),(37.26,'2016 年，又到了舊金山亞洲藝術博物館','In 2016 it went to San Francisco’s Asian Art Museum.'),(42.66,'知道顏色是染的，你覺得還算神作嗎？','Now you know it’s dyed, is it still a masterpiece?')]
SD,JZ='SOCIAL DANCE 101','JAZZ 101'
E3={'s11':(OR,S11,C11,'b2_11_jive.mp4',SD),'s12':(TE,S12,C12,'b2_12_shimsham.mp4',SD),'s13':(RD,S13,C13,'b2_13_teadance.mp4',SD),'j77':(hx('#D9772B'),J77,C77,'jazz_ep77.mp4',JZ),'j78':(hx('#C8323A'),J78,C78,'jazz_ep78.mp4',JZ),'j79':(hx('#3E8FC0'),J79,C79,'jazz_ep79.mp4',JZ),'m42':(hx('#C2622F'),M42,C42,'mh42.mp4','ART 101')}
if __name__=='__main__':
    k=sys.argv[1];A,S,Cc,src,tag=E3[k];du=float(subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration','-of','csv=p=0',src]).decode().strip().strip(','));render(k,A,S,Cc,src,f'out_{k}.mp4',tag,du,stills=f'st_{k}.jpg' if len(sys.argv)>2 else None)
