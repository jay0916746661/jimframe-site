"""@jimframe 試驗片 C01–C07"""
import sys;sys.path.insert(0,'/tmp/vv')
import jf3
from jf3 import *
from jf3 import _d
GRS='Ricoh GR IIIx｜Henry Söderlund，2021｜CC BY 2.0'
def ticket(g,x,y,s,A,txt,c=None,rot=0,a=1):
    q=g.c;q.save();q.translate(x,y);q.rotate(rot);g.rect(-300*s,-120*s,600*s,240*s,c or A,a,22);g.dot(-300*s,0,34*s,INK,a);g.dot(300*s,0,34*s,INK,a);g.tx(txt,0,34*s,96*s,INK,BK,al=.5,a=a,mw=500*s);q.restore()
# C01
def n1934(g,t,T,A):
    title(g,t+.1,'全球只做',64,390,950,170,INK);k=io((t-1.0)/.9);g.tx(f'{int(1934*k):,}'.replace(',','') if k<1 else '1934',540,900,470,INK,AN,al=.5,mw=950);g.tx('台',540,1050,110,INK,BK,al=.5,a=ea((t-1.7)/.3));g.tx('公司創立：1934 年',540,1330,72,INK,BK,al=.5,a=ea((t-2.9)/.3))
def lot(g,t,T,A):
    title(g,t+.1,'官方商城抽籤',64,390,950,150);r=np.random.default_rng(4)
    for i in range(9):
        c,rr=i%3,i//3;j=M.sin(t*6+i)*.05 if t<2.2 else 0;ticket(g,215+c*325,590+rr*190,.5,A,'？',CRM if i!=4 else A,j)
    g.tx('日本國內 90 台',540,1190,84,A,BK,al=.5,a=ea((t-1.2)/.3));g.tx('據 FUJIFILM 公告、デジカメ Watch，2024/2/27',1016,1440,34,CRM,TM,al=1,a=.75,mw=950)
def link(g,t,T,A):
    title(g,t+.1,'抽中之後',64,390,950,190);g.rect(110,520,860,560,CRM,1,30);g.rect(110,520,860,110,A,1,30);g.rect(110,580,860,50,A);g.tx('恭喜抽中',160,602,62,INK,BK);g.tx('請在期限內下單',160,740,64,INK,TM);p=ea((t-1.2)/.3);g.rect(160,830,760,170,INK,p,24);g.tx('前往付款 →',540,945,90,A,BK,al=.5,a=p);g.tx('示意畫面',1016,1440,34,CRM,TM,al=1,a=.75)
C1_=[(0,top('x1','買相機\n還要抽籤？','日本真的這樣賣過','Fujifilm X100VI 一般版｜昼落ち，2024｜CC0',(.42,.0,1,.9),first=True)),(5.1,note('X100VI\n限定版','2024 年，富士推出',mx=230,y=740)),(9.02,N(n1934,'acc')),(14.12,N(lot)),(17.0,N(link)),(20.0,note('付錢的\n資格','你抽到的是',mx=270,y=720)),(23.38,top('x3','排隊\n還是抽籤？','留言告訴我','Fujifilm X100VI 一般版｜昼落ち，2024｜CC0',(0,0,1,1)))]
L1=[(0,'買相機，居然還要抽籤？','A lottery, just to buy a camera?'),(2.48,'這件事，在日本真的發生過','It really happened in Japan.'),(5.22,'二〇二四年，富士推出 X100VI 的限定版','In 2024, Fujifilm made a limited X100VI.'),(9.14,'全球只做一千九百三十四台','Just 1,934 units worldwide,'),(11.85,'剛好是公司創立的年份','the year the company was founded.'),(14.24,'日本的官方商城，是用抽籤賣的','Its Japanese store sold them by lottery.'),(17.12,'抽中了，才會收到可以下單的連結','Winners got a link to order.'),(20.12,'所以你抽到的，其實是付錢的資格','So the prize was the right to pay.'),(23.5,'換成你，會想排隊，還是抽籤？','Line up, or enter the draw?')]
# C02
def three(g,t,T,A):
    title(g,t+.1,'三個問題',64,400,950,230,INK)
    for i in range(3):p=ea((t-.2-i*.25)/.3);g.dot(210+i*330,850,140*p,INK);g.tx(str(i+1),210+i*330,940,250*max(.01,p),A,AN,al=.5)
def weigh(g,t,T,A):
    title(g,t+.1,'① 背多重？',64,390,950,170);k=M.sin(t*1.8)*.10-.13*io((t-1.8)/.6);q=g.c;g.rect(525,640,30,520,CRM);g.rect(380,1150,320,36,CRM,1,8);q.save();q.translate(540,650);q.rotate(k);g.rect(-390,-14,780,28,CRM,1,10);q.restore()
    for s,w,l in((-1,150,'小台'),(1,250,'大台')):
        x=540+s*380*M.cos(k);y=650+s*380*M.sin(k);g.line([(x,y),(x,y+90)],CRM,6);g.rect(x-w/2,y+90,w,w*.7,A if s<0 else CRM,1,18);g.dot(x,y+90+w*.35,w*.22,INK);g.tx(l,x,y+90+w*.7+80,60,CRM,BK,al=.5)
    g.tx('太重，最後都放家裡',540,1370,72,A,BK,al=.5,a=ea((t-1.9)/.3))
def edit2(g,t,T,A):
    title(g,t+.1,'② 想修圖嗎？',64,390,950,160)
    for i,(a_,b_,w) in enumerate((('想修','選彈性大的',1.0),('不想修','看直出顏色',2.4))):p=ea((t-w)/.3);y=520+i*330;g.rect(64,y,952*p,290,CRM if i==0 else A,1,24);g.tx(a_,110,y+120,110,INK,BK,a=p);g.tx(b_,110,y+225,72,INK,TM,a=p)
def what(g,t,T,A):
    title(g,t+.1,'③ 常拍什麼？',64,390,950,160)
    for i,(a_,b_,w) in enumerate((('小孩、貓','對焦要快',2.2),('吃飯、散步','小台就很夠',4.4))):p=ea((t-w)/.3);y=520+i*330;g.rect(64,y,952*p,290,A if i==0 else CRM,1,24);g.tx(a_,110,y+120,110,INK,BK,a=p);g.tx(b_,110,y+225,72,INK,TM,a=p)
C2_=[(0,top('g3x','第一台相機\n先別看規格','','示意：'+GRS,(.12,.1,.88,.95),first=True)),(2.35,N(three,'acc')),(4.1,N(weigh)),(9.3,N(edit2)),(15.38,N(what)),(22.65,note('再去看\n規格','答案出來之後',mx=270,y=720)),(25.18,top('so1','你最常拍\n什麼？','留言告訴我',SY,(0,.0,1,1)))]
L2=[(0,'買第一台相機，先別看規格','First camera? Skip the specs.'),(2.48,'先回答三個問題','Answer three questions.'),(4.22,'第一，你願意每天背多重？','One: how much will you carry daily?'),(6.84,'太重的，最後都會放在家裡','Too heavy, and it stays home.'),(9.42,'第二，拍完想不想修圖？','Two: do you want to edit?'),(11.88,'不想修，就先看直出的顏色','If not, look at its colors'),(14.4,'你喜不喜歡','straight out of camera.'),(15.5,'第三，你最常拍什麼？','Three: what do you shoot most?'),(17.73,'小孩跟貓，對焦要快','Kids and cats need fast focus.'),(19.9,'吃飯跟散步，小台的就很夠','Food and walks? Small is plenty.'),(22.78,'三個答案出來，再去看規格','Then go look at specs.'),(25.3,'你最常拍的，是什麼？','What do you shoot most?')]
# C03
def person(F,blur,dark=0):
    pass
def pbg(g,A,b,t):
    r=np.random.default_rng(6)
    for i in range(16):
        x=80+r.uniform(0,920);y=520+r.uniform(0,560);s=26+r.uniform(0,40);c=[A,CRM,hx('#8FA7B8')][i%3]
        if b>.02:g.dot(x,y,s*(1+1.6*b),c,.75-.4*b)
        else:g.rect(x-s,y-s,2*s,2*s,c,.75)
def lensm(g,t,T,A):
    title(g,t+.1,'鏡頭的事',64,390,950,200);g.c.save();g.c.rectangle(64,460,952,720);g.c.clip();k=io((t-1.6)/1.0);g.rect(64,460,952,720,(.16,.15,.14));pbg(g,A,k,t);g.dot(540,790,130,CRM);g.rect(360,940,360,300,CRM,1,120);g.c.restore();g.tx('背景糊不掉、室內太暗',540,1310,72,CRM,BK,al=.5);g.tx('換大光圈鏡頭最有感',540,1420,62,A,BK,al=.5,a=ea((t-2.2)/.3))
def bodym(g,t,T,A):
    title(g,t+.1,'機身的事',64,390,950,200,INK);x=540+330*M.sin(t*2.6);l=x if t>2.0 else x-150*M.cos(t*2.6);g.rect(64,460,952,720,INK,1,20);g.dot(x,820,84,CRM);g.dot(x-52,742,28,CRM);g.dot(x+52,742,28,CRM);c=A if t>2.0 else (.9,.3,.2);b_=120
    for sx_ in(-1,1):
        for sy_ in(-1,1):g.line([(l+sx_*b_,820+sy_*b_-sy_*50),(l+sx_*b_,820+sy_*b_),(l+sx_*b_-sx_*50,820+sy_*b_)],c,12)
    g.tx('追不到、連拍不夠快',540,1310,76,INK,BK,al=.5)
def month(g,t,T,A):
    title(g,t+.1,'先拍滿一個月',64,390,950,150);k=int(max(0,(t-.4)/.075))
    for i in range(30):r,c=divmod(i,6);x=64+c*161;y=470+r*165;g.rect(x,y,146,146,A if i<k else CRM,1 if i<k else .2,12);(g.line([(x+40,y+76),(x+66,y+102),(x+110,y+48)],INK,14) if i<k else g.tx(str(i+1),x+73,y+92,56,CRM,AN,al=.5,a=.6))
C3_=[(0,top('lens','換機身\n還是換鏡頭？','同樣一筆錢','s58y｜CC BY 2.0',(.0,.0,1,1),first=True)),(3.2,note('卡在\n哪裡？','先看你現在',mx=290,y=720)),(5.6,N(lensm)),(9.48,N(bodym,'acc')),(13.9,N(rows('說不上來的話',[('機身','先不用換'),('鏡頭','先不用換')],[1.4,1.75]))),(17.0,N(month)),(19.9,top('bag','你最想換\n哪一個？','留言告訴我','James Petts｜CC BY-SA 2.0',(.1,.0,1,1)))]
L3=[(0,'同樣一筆錢','Same money:'),(1.18,'換機身，還是換鏡頭？','new body or new lens?'),(3.33,'先看你現在，卡在哪裡','First, what’s holding you back?'),(5.73,'背景糊不掉，室內太暗','No blur, too dark indoors?'),(7.98,'多半是鏡頭的事','Usually the lens.'),(9.6,'追不到會動的東西，連拍不夠快','Can’t track motion, bursts too slow?'),(12.4,'才是機身的事','That’s the body.'),(14.03,'如果都說不上來，可能兩個都不用換','Can’t say? Maybe change neither.'),(17.12,'先拿手上這顆，拍滿一個月再說','Shoot your current lens for a month.'),(20.03,'你現在最想換的，是哪一個？','Which would you change?')]
# C04
def a4(g,t,T,A):
    title(g,t+.1,'1200 萬畫素',64,390,950,160,INK);p=ea((t-.3)/.4);g.rect(200,470,680*p,480*1.0*p,INK,.22,8);q=ea((t-1.4)/.4);g.rect(255,515,570*q,403*q,CRM,q,6);g.tx('A4',540,770,170,INK,AN,al=.5,a=q);g.tx('印很細的 A4，還有剩',540,1090,78,INK,BK,al=.5,a=ea((t-2.2)/.3));g.tx('A4、300dpi 約需 870 萬畫素',540,1330,52,INK,TM,al=.5,a=ea((t-2.5)/.3))
def zoomp(F,t,T,A):
    if 'po' not in _d:_d['po']=cv2.imread('s/po.jpg')
    im_=_d['po'];h,w=im_.shape[:2];k=io((t-1.6)/1.7);z=5.2**k;cw,ch=w/z,min(h/z,w/z*DH/W);cx,cy=w*(.5+0*k),h*(.5-.03*k);cw=ch*W/DH;v=im_[int(cy-ch/2):int(cy+ch/2),int(cx-cw/2):int(cx+cw/2)];F[:DH,:,:3]=cv2.resize(v,(W,DH),interpolation=cv2.INTER_AREA if cw>W else cv2.INTER_CUBIC);panel(F);g=C(F);edge(g);title(g,t+.1,'可以裁' if t<4.6 else '裁掉一大半',64,1110,950,140);g.tx('拍太遠也救得回來',66,1182,46,CRM,TM,a=ea((t-2.4)/.3));cred(g,'原圖約 4,900 萬畫素｜Frank Schulenburg，2024｜CC BY-SA 4.0',1412)
def disk(g,t,T,A):
    title(g,t+.1,'代價：更占空間',64,390,950,140);k=io((t-.8)/1.4)
    for i,(s,v) in enumerate((('一般',.42),('高畫素',.95))):y=560+i*300;g.tx(s,64,y-24,64,CRM,BK);g.rect(64,y,952,170,CRM,.18,20);g.rect(64,y,952*v*k,170,CRM if i==0 else A,1,20)
    g.tx('同樣張數，硬碟用量示意',1016,1440,34,CRM,TM,al=1,a=.75)
C4_=[(0,demo(bs('po',.5,.5),bs('po',.5,.5),'畫素要多高\n才夠？','',9,1,credit='Frank Schulenburg，2024｜CC BY-SA 4.0',first=True)),(2.3,N(a4,'acc')),(6.55,note('手機上看\n用不完','',mx=230,y=760)),(9.1,zoomp),(15.2,N(disk)),(18.55,N(rows('先問自己',[('常裁切？','才需要'),('印很大張？','才需要')],[.3,1.6]))),(23.4,top('g3b','你的相機\n多少畫素？','留言告訴我','Ricoh GR IIIx｜MIKI Yoshihito，2024｜CC BY 2.0',(.05,.0,.95,1)))]
L4=[(0,'畫素，到底要多高才夠？','How many megapixels do you need?'),(2.42,'一千兩百萬畫素','12 megapixels'),(3.95,'印一張很細的 A4，還有剩','prints a crisp A4 with room to spare.'),(6.67,'放在手機上看，更是用不完','On a phone, it’s more than enough.'),(9.22,'那高畫素有什麼用？可以裁','So why go higher? Cropping.'),(12.18,'拍得太遠，裁掉一大半','Too far away? Cut most of it,'),(14.2,'還是清楚','and it’s still sharp.'),(15.33,'代價是檔案變大，硬碟更快就滿了','The cost: bigger files, fuller drives.'),(18.67,'如果你不常裁切，也不印很大張','If you rarely crop or print big,'),(21.3,'就不用為了畫素多付錢','don’t pay extra for pixels.'),(23.53,'你的相機，是多少畫素？','How many does yours have?')]
# C05
def camd(g,A,mark,t,c=CRM):
    g.rect(170,560,740,480,c,1,46);g.rect(260,490,210,90,c,1,18);g.dot(540,800,190,INK);g.dot(540,800,130,A);g.dot(540,800,70,INK);p=ea((t-.35)/.3)
    if mark=='paint':
        for x,y,r in((210,600,34),(245,575,24),(870,990,38),(845,1015,26),(300,500,20)):g.dot(x,y,r*p,hx('#8A7B52'))
    if mark=='scr':[g.line([(650+i*46,610+i*8),(650+i*46+120*p,600+i*8+60*p)],INK,5,.8) for i in range(4)]
    if mark=='dust':[g.dot(540+x,800+y,7*p,CRM) for x,y in((-40,-70),(72,38),(20,90))]
def ok(ttl,mark,sub=''):
    def f(g,t,T,A):
        title(g,t+.1,ttl,64,390,950,180);camd(g,A,mark,t);p=ea((t-.75)/.2);g.dot(880,1150,130*p,(.30,.62,.36));g.line([(820,1150),(865,1195),(945,1105)],CRM,24,p);g.tx('可以',64,1250,130,CRM,BK,a=p)
        if sub:g.tx(sub,64,1360,52,CRM,TM,a=p)
    return f
RD=hx('#D8432F')
def bad(ttl,kind,sub):
    def f(g,t,T,A):
        title(g,t+.1,ttl,64,390,950,170,INK);g.rect(140,470,800,620,CRM,1,16);p=io((t-.6)/.6);q=g.c;q.save();q.rectangle(140,470,800,620);q.clip()
        if kind=='sensor':g.rect(140,470,800,620,hx('#BCD3E2'));g.dot(780,620,70,A);q.new_path();q.move_to(140,1090);q.line_to(400,780);q.line_to(560,930);q.line_to(720,800);q.line_to(940,1090);q.close_path();g.col(hx('#6F8F5F'));q.fill();g.line([(300,540),(300+430*p,540+260*p)],INK,9);g.line([(620,560),(620+40*p,560+200*p)],INK,6)
        else:
            g.dot(540,780,280,INK);g.dot(540,780,250,hx('#31465A'));r=np.random.default_rng(8)
            for i in range(9):
                a=r.uniform(0,6.28);x,y=540+230*M.cos(a),780+230*M.sin(a)
                for j in range(5):b_=a+M.pi+r.uniform(-.8,.8);L_=r.uniform(50,190)*io((t-.3)/2.4);g.line([(x,y),(x+L_*.6*M.cos(b_)+12,y+L_*.6*M.sin(b_)),(x+L_*M.cos(b_),y+L_*M.sin(b_))],CRM,3.5,.8)
        q.restore();z=ea((t-.9)/.2);g.dot(900,1090,110*z,RD);g.line([(855,1045),(945,1135)],CRM,22,z);g.line([(945,1045),(855,1135)],CRM,22,z);g.tx(sub,64,1290,66,INK,BK,a=z,mw=760);g.tx('示意圖',1016,1440,34,INK,TM,al=1,a=.75)
    return f
def wall(g,t,T,A):
    title(g,t+.1,'付錢前試拍',64,390,950,170);g.rect(140,460,800,600,(.93,.93,.92),1,10);p=ea((t-3.4)/.4)
    for x,y,r in((330,620,13),(610,560,9),(760,840,15),(450,900,8)):g.dot(x,y,r*p,(.25,.25,.25));g.ring(x,y,48*p+.1,RD,7,p)
    for i,(s,w) in enumerate((('縮小光圈',.6),('對著白牆',2.05),('找髒點',3.5))):z=ea((t-w)/.25);g.rect(64+i*322,1130,306,140,A if i==2 else CRM,z,18);g.tx(s,217+i*322,1220,62,INK,BK,al=.5,a=z,mw=290)
C5_=[(0,top('grd','二手相機\n什麼能忍？','哪些小毛病沒關係','示意：GR Digital IV｜M Starte，2015｜CC BY-SA 2.0',(.1,.2,.72,1),first=True)),(2.77,N(ok('外殼掉漆','paint'))),(4.6,N(ok('小刮傷','scr'))),(6.42,N(ok('一兩顆灰塵','dust','通常拍不出來'))),(10.6,note('這兩個\n要小心','',mx=230,y=760)),(12.68,N(bad('感光元件刮傷','sensor','每張都可能有痕跡'),'acc')),(16.28,N(bad('鏡頭發霉','mold','可能越放越嚴重'),'acc')),(19.57,N(wall)),(24.64,top('g3c','你買過\n二手相機嗎？','留言告訴我','示意：GR III｜之乎，2021｜CC BY-SA 4.0',(.0,.0,1,1)))]
L5=[(0,'二手相機，哪些毛病可以忍？','Used camera: which flaws are fine?'),(2.9,'外殼掉漆，可以','Worn paint? Fine.'),(4.73,'小刮傷，可以','Small scratches? Fine.'),(6.55,'鏡頭裡有一兩顆灰塵','A speck or two in the lens?'),(8.32,'通常拍不出來，也可以','Rarely shows. Fine.'),(10.73,'但是這兩個，要小心','But watch for these two.'),(12.8,'感光元件有刮傷','A scratched sensor'),(14.37,'每一張都可能有痕跡','can mark every photo.'),(16.4,'鏡頭發霉，放著可能會越來越嚴重','Lens fungus can keep spreading.'),(19.69,'付錢之前，把光圈縮小','Before paying, stop down'),(21.8,'對著白牆拍一張','and shoot a white wall.'),(23.2,'髒點就看得到','Any spots will show.'),(24.76,'你買過二手相機嗎？','Ever bought used?')]
# C06 畫一張不對稱的臉
def mug(g,cx,cy,s,fl,A,nose=1.,sm=1):
    q=g.c;q.save();q.translate(cx,cy);q.scale(s*(-1 if fl else 1),s);HR=hx('#2B2420')
    g.rect(-120,170,240,190,hx('#E3B48F'),1,60);g.rect(-230,300,460,260,A,1,110);q.save();q.scale(1,1.18);g.dot(0,0,200,hx('#F0C6A2'));q.restore()
    q.new_path();q.move_to(-212,20);q.curve_to(-230,-260,120,-330,214,-60);q.curve_to(160,-120,60,-170,-60,-150);q.curve_to(-120,-130,-190,-60,-212,20);q.close_path();g.col(HR);q.fill()
    g.dot(-78,-10,17,HR);g.dot(80,-18,17,HR);g.line([(-118,-58),(-80,-72),(-42,-60)],HR,11);g.line([(44,-78),(84,-92),(122,-70)],HR,11);g.dot(118,58,9,HR)
    g.rect(-24*nose,-6,48*nose,86*nose,hx('#DDA47C'),1,24*nose);q.new_path();q.move_to(-66,128);q.curve_to(-30,170,40,172,84,112);g.col(HR);q.set_line_width(12);q.set_line_cap(1);q.stroke();q.restore()
def duo(la,lb,big_,ask=False):
    def f(g,t,T,A):
        title(g,t+(1 if ask else .1),big_,64,380,950,170)
        for i,(s,fl) in enumerate(((la,False),(lb,True))):x=290+i*500;g.rect(x-225,520,450,640,CRM,.14,24);q=g.c;q.save();q.rectangle(x-225,520,450,640);q.clip();mug(g,x,800,.78,fl,A);q.restore();g.rect(x-150,1185,300,96,A if i else CRM,1,16);g.tx(s,x,1252,60,INK,BK,al=.5,mw=280)
    return f
def flip(g,t,T,A):
    title(g,t+.1,'左右相反',64,390,950,200);k=M.cos(min(M.pi,max(0,(t-1.2)/.8)*M.pi));q=g.c;g.rect(240,470,600,720,CRM,.14,30);q.save();q.rectangle(240,470,600,720);q.clip();q.translate(540,790);q.scale(max(.03,abs(k)),1);q.translate(-540,-790);mug(g,540,790,1.05,k<0,A);q.restore();g.tx('鏡子裡' if k<0 else '別人看到的',540,1310,84,A if k<0 else CRM,BK,al=.5)
def half(g,t,T,A):
    title(g,t+.1,'沒有人完全對稱',64,390,950,135);q=g.c
    for i,(m_,s) in enumerate(((0,'左臉拼起來'),(1,'右臉拼起來'))):
        x=290+i*500;g.rect(x-225,480,450,680,CRM,.14,24)
        for fl in(0,1):q.save();q.rectangle(x-225 if fl==0 else x,480,225,680);q.clip();mug(g,x,780,.82,bool(fl)^bool(m_),A);q.restore()
        g.tx(s,x,1250,60,CRM if i==0 else A,BK,al=.5,mw=430)
def nosy(g,t,T,A):
    title(g,t+.1,'拿太近',64,390,950,220,INK);k=io((t-1.6)/.9);q=g.c;g.rect(190,470,700,720,INK,.16,30);q.save();q.rectangle(190,470,700,720);q.clip();mug(g,540,810,1.0+.14*k,False,INK,1+1.1*k);q.restore();g.tx('離鏡頭近的，會被放大',540,1330,70,INK,BK,al=.5,a=ea((t-2.2)/.3))
def back(g,t,T,A):
    title(g,t+.1,'退後，用 2 倍',64,390,950,150);k=io((t-2.0)/.8);mug(g,830,760,.62,False,A,1.9-.9*k);x=560-430*k;g.line([(x+70,770),(640,770)],CRM,6,.5);g.rect(x-50,660,100,200,CRM,1,18);g.dot(x+20,700,16,INK);g.tx('2×' if k>.5 else '1×',x,960,100,A if k>.5 else CRM,AN,al=.5);g.tx('手伸長，或退後一步',540,1290,76,CRM,BK,al=.5)
C6_=[(0,N(duo('自拍','鏡子','哪個才像你？',True))),(3.25,N(flip)),(6.36,note('看了\n一輩子','早就習慣鏡子裡那個',mx=290,y=720)),(9.45,N(duo('別人看到的','你看到的','照片是這個'))),(12.46,N(half)),(16.8,N(nosy,'acc')),(21.33,N(back)),(25.27,note('朋友早就\n看習慣了','你覺得怪的那張',mx=230,y=740)),(29.0,N(duo('照片','鏡子','你喜歡哪個？')))]
L6=[(0,'自拍，跟鏡子裡的你，為什麼不像？','Why don’t selfies match the mirror?'),(3.37,'因為鏡子裡的你，是左右相反的','Your mirror self is flipped.'),(6.48,'你看了一輩子，早就習慣那一個','You’ve seen that one all your life.'),(9.57,'照片裡的，才是別人看到的你','Photos show what others see.'),(12.58,'臉本來就不會完全對稱','No face is perfectly symmetrical,'),(14.45,'一反過來，就覺得怪','so flipped, it feels off.'),(16.92,'還有，手機拿太近','Also, hold it too close'),(18.8,'離鏡頭近的鼻子，會被放大','and your nose looks bigger.'),(21.46,'手伸長一點，或是退後','Stretch your arm or step back,'),(23.5,'用兩倍去拍，會自然很多','and use 2×.'),(25.39,'你覺得怪的那張','The one you find odd?'),(27.5,'朋友早就看習慣了','Your friends are used to it.'),(29.2,'你比較喜歡，哪一個你？','Which you do you like?')]
# C07
def far(g,t,T,A):
    title(g,t+.1,'放得太遠',64,390,950,200);g.rect(90,520,400,640,CRM,.18,20);g.box(90,520,400,640,CRM,8);[g.line([(100,520+i*160),(480,520+i*160)],CRM,5) for i in(1,2,3)];p=ea((t-.2)/.3);g.rect(200,575,170,95,A,p,14);g.dot(285,625,32,INK,p);g.tx('防潮箱',290,1250,64,CRM,BK,al=.5)
    q=ea((t-1.7)/.3);g.rect(620,760,380,400,CRM,.18,20);g.box(620,760,380,400,CRM,8);g.line([(620,960),(1000,960)],CRM,5);g.rect(760,1020,100,70,A,q,8);g.rect(790,1006,40,16,A,q,3);g.tx('另一個抽屜',810,1250,64,CRM,BK,al=.5,mw=400)
def door(g,t,T,A):
    title(g,t+.1,'放在門口',64,390,950,200,INK);g.rect(120,470,360,720,INK,1,12);g.dot(440,850,18,A);g.rect(540,930,430,36,INK,1,8);g.rect(570,966,30,224,INK);g.rect(910,966,30,224,INK);p=ea((t-.9)/.35);y=930-150*p;g.rect(600,y+(1-p)*-200,200,150,INK,p,20);g.dot(700,y+80+(1-p)*-200,46,CRM,p);z=ea((t-1.7)/.3);g.ring(880,868,30,INK,12,z);g.line([(880,898),(880,926)],INK,14,z);g.tx('跟鑰匙放一起',540,1330,84,INK,BK,al=.5,a=z)
def onep(g,t,T,A):
    title(g,t+.1,'今天的目標',64,390,950,180);g.rise('1',540,1080,600,t/.35,fam=AN,c=A,al=.5);g.tx('張就好',540,1290,110,CRM,BK,al=.5,a=ea((t-.9)/.3))
def more(g,t,T,A):
    title(g,t+.1,'然後就會有',64,390,950,180)
    for i in range(9):
        p=ea((t-.2-(0 if i==0 else 1.2+i*.09))/.25);r,c=divmod(i,3);x=90+c*310;y=460+r*265;g.rect(x,y,280*p,240*p,A if i==0 else CRM,p,14)
        if p>.9:g.dot(x+200,y+70,24,INK);q=g.c;q.new_path();q.move_to(x+20,y+215);q.line_to(x+110,y+100);q.line_to(x+170,y+165);q.line_to(x+205,y+135);q.line_to(x+260,y+215);q.close_path();g.col(INK);q.fill()
C7_=[(0,top('g3c','買了相機\n卻不拿出門？','','示意：GR III｜之乎，2021｜CC BY-SA 4.0',(.0,.0,1,1),first=True)),(2.45,note('可能\n不是懶','是它放得太遠',mx=270,y=720)),(5.98,N(far)),(9.66,note('想到\n就累了','出門前',mx=290,y=720)),(12.05,N(door,'acc')),(15.52,N(rows('先準備好',[('電池','先充好'),('鏡頭','只留一顆')],[.1,1.45]))),(18.44,N(onep)),(21.04,N(more)),(23.95,top('g3x','你的相機\n放在哪裡？','留言告訴我','示意：'+GRS,(.12,.1,.88,.95)))]
L7_=[(0,'買了相機，卻很少拿出門？','Bought a camera, rarely take it out?'),(2.58,'很可能不是你懶，是它放得太遠了','You’re not lazy. It’s just too far away.'),(6.1,'相機在防潮箱，電池在另一個抽屜','Camera in a cabinet, battery in a drawer.'),(9.78,'出門前想到，就累了','Tiring before you even leave.'),(12.17,'試試看，把它放在門口','Try keeping it by the door,'),(14.14,'跟鑰匙放一起','next to your keys.'),(15.65,'電池先充好，鏡頭只留一顆','Battery charged, one lens only.'),(18.56,'今天的目標，只拍一張就好','Today’s goal: just one photo.'),(21.16,'拍完一張，常常就會有第二張','One often leads to another.'),(24.08,'你的相機，現在放在哪裡？','Where’s your camera right now?')]
EP={'c01':(C1_,L1,26.6),'c02':(C2_,L2,27.6),'c03':(C3_,L3,22.9),'c04':(C4_,L4,26.1),'c05':(C5_,L5,26.9),'c06':(C6_,L6,31.8),'c07':(C7_,L7_,26.6)}
if __name__=='__main__':
    k=sys.argv[1];S,Cp,du=EP[k]
    if len(sys.argv)>2:render('jf',A,S,Cp,sys.argv[2],sys.argv[3],'JIMFRAME',du)
    else:
        render('jf',A,S,Cp,None,None,'JIMFRAME',du,stills=f'st{k}.jpg');a=cv2.imread(f'st{k}.jpg');cv2.imwrite(f'st{k}.jpg',np.hstack([cv2.resize(cv2.imread(f'st{k}.jpg0.png'),(300,533)),a])[:460])
