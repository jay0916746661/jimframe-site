"""@jimframe 試驗片 A02 A03 A19 A20（大字色塊版型）"""
import sys;sys.path.insert(0,'/tmp/vv')
from jf import *
def note(big,s='',base='acc',mx=300,y=700):return N(lambda g,t,T,A:(lambda by:[g.tx(l,66,by+130+i*76,54,INK if base!='ink' else A,BK,a=ea((t-.4-i*.3)/.3),mw=940) for i,l in enumerate(s.split('\n'))])(title(g,t+.1,big,64,y,950,mx,INK if base!='ink' else CRM)[0]),base)
# ── A02
def flow(g,t,T,A):
    title(g,t+.1,'先暫存，再存檔',64,390,950,150)
    X=(190,540,890)
    for i,(s,e) in enumerate((('拍照',''),('記憶體','暫存'),('記憶卡','存檔'))):
        p=ea((t-.1-i*.7)/.35);x=X[i];g.rect(x-140,700,280,300*p,A if i==1 else CRM,1,20);g.tx(s,x,880,72,INK,BK,al=.5,a=p,mw=250);g.tx(e,x,1090,56,CRM,BK,al=.5,a=p)
    for k in range(5):
        u=((t*.75+k/5)%1);x=190+700*u;g.rect(x-32,590,64,48,A,1 if t>1.4 else 0,6);g.dot(x,614,12,INK,1 if t>1.4 else 0)
    g.line([(330,850),(400,850)],CRM,10,.8);g.line([(680,850),(750,850)],CRM,10,.8)
def b250(g,t,T,A):
    title(g,t+.1,'光是記憶體',64,390,950,170);p=io((t-1.5)/1.3);g.tx('Fujifilm 今年估計多花',64,560,56,CRM,TM);g.tx(f'+{int(250*p)}' if p>0 else '+0',64,960,400,A,AN);w=g.tw('+250',AN,400);g.tx('億',64+w+24,960,170,A,BK,a=ea((t-1.5)/.3));g.tx('日圓',66,1110,96,CRM,BK,a=ea((t-1.8)/.3));g.tx('2026 會計年度，據 Digital Camera World 報導',1016,1430,34,CRM,TM,al=1,a=.75,mw=950)
def y27(g,t,T,A):
    title(g,t+.1,'如果沒有好轉',64,390,950,150,INK);g.rise('2027',540,960,470,(t-2.4)/.4,fam=AN,c=INK,al=.5,mw=950);g.tx('Canon 會考慮調整價格',540,1130,78,INK,BK,al=.5,a=ea((t-3.2)/.3),mw=950);g.tx('還沒宣布哪些機型、漲多少',540,1330,50,INK,TM,al=.5,a=ea((t-3.6)/.3))
def four(g,t,T,A):
    title(g,t+.1,'都提醒過了',64,390,950,190)
    for i,s in enumerate(('Canon','Fujifilm','Sony','Nikon')):
        p=ea((t-(.1 if i<2 else .25+(i-2)*.55))/.3);y=490+i*205;g.rect(64,y,952*p,175,A if i>1 else CRM,1,18);g.tx(s,110,y+122,100,INK,AN,a=p);g.tx('成本上升',970,y+112,56,INK,BK,al=1,a=p)
def chip3(g,t,T,A):
    title(g,t+.1,'同一批晶片',64,390,950,170);p=ea(t/.3);q=g.c;g.rect(390,520,300,300,A,p,22);g.tx('晶片',540,695,92,INK,BK,al=.5,a=p)
    for i in range(5):
        for s in(-1,1):g.rect(415+i*56,500 if s<0 else 820,26,24,A,p,4)
    for i,(s,w) in enumerate((('AI',1.35),('手機',2.25),('相機',3.2))):
        e=ea((t-w)/.3);x=190+i*350;g.line([(540,850),(540+(x-540)*e,850+190*e)],CRM,14,e);g.rect(x-145,1050,290,230,CRM if i<2 else A,e,20);g.tx(s,x,1200,92,INK,BK,al=.5,a=e)
X='昼落ち，2024｜CC0'
A02=[(0,top('x0','下一台相機\n會更貴？','有一部分，要怪 AI','Fujifilm X100VI｜'+X,(.36,.2,1,1),first=True)),(3.73,B('dc','AI 資料中心\n在搶記憶體','','',credit='示意｜PiDatacenters｜CC BY-SA 4.0',fx=.5,fy=.5,**O)),(7.04,top('ram','相機裡\n也有它','示意：老式記憶體晶片特寫','Raimond Spekking｜CC BY-SA 4.0',(.1,0,.95,1))),(9.91,N(flow)),(13.52,N(b250)),(18.36,N(y27,'acc')),(23.63,N(four)),(26.89,N(chip3)),(31.77,top('x2','現在換\n還是先用著？','留言告訴我','Fujifilm X100VI｜'+X,(.0,.0,1,1)))]
C02=[(0,'你的下一台相機變貴','If your next camera costs more,'),(1.94,'有一部分要怪 AI','AI is partly to blame.'),(3.9,'AI 資料中心，正在大量搶記憶體','AI data centers are buying up memory.'),(7.2,'相機裡面，剛好也要用記憶體','Cameras need memory too.'),(10.1,'拍完一張照片，要先暫存','Each photo is held in memory first,'),(11.9,'才寫進記憶卡','then written to the card.'),(13.7,'富士估計，光是記憶體','Fujifilm expects memory alone'),(15.6,'今年就多花兩百五十億日圓','to add ¥25 billion in costs this year.'),(18.5,'Canon 也說，如果情況沒有好轉','Canon says if things don’t improve,'),(21.1,'二〇二七年會考慮調整價格','it may adjust prices in 2027.'),(23.8,'Sony 跟 Nikon，也都提醒過成本上升','Sony and Nikon flagged rising costs too.'),(27.05,'所以同一批晶片','So the same chips are wanted by'),(28.4,'AI 要，手機要，相機也要','AI, phones, and cameras.'),(31.95,'你會趁現在換相機','Would you upgrade now,'),(33.4,'還是先用手上這台？','or keep the one you have?')]
# ── A03
def bars(g,t,T,A):
    title(g,t+.1,'今年前 8 個月',64,370,950,130);g.tx('全球出貨量，跟去年同期比',64,455,46,CRM,TM,a=.8);y0=640;g.line([(64,y0),(1016,y0)],CRM,6)
    for i,(s,v,w,c) in enumerate((('全部數位相機',3.2,2.8,CRM),('DSLR 單眼',35,5.0,A))):
        p=ea((t-w)/.7);x=110+i*470;h=v*17*p;g.tx(s,x+190,600,56,CRM,BK,al=.5,a=ea((t-w+.6)/.3),mw=400);g.rect(x,y0+6,380,max(1,h),c,p,0);g.tx(f'−{v*p:.1f}%' if v<10 else f'−{v*p:.0f}%',x+190,y0+h+150,130,c,AN,al=.5,a=p)
    g.tx('CIPA 統計，據 DCFever',1016,1450,34,CRM,TM,al=1,a=.75)
def up15(g,t,T,A):
    title(g,t+.1,'鏡頭拆不下來的',64,400,950,130,INK);p=io((t-2.2)/.9);g.tx(f'+{15.3*p:.1f}%',540,960,430,INK,AN,al=.5,mw=940);g.tx('小相機，約 169 萬台',540,1130,84,INK,BK,al=.5,a=ea((t-2.4)/.3),mw=950);g.tx('含長焦類單眼',540,1330,46,INK,TM,al=.5,a=.8)
def flash(g,t,T,A):
    k=max(0,1-abs(t-.75)/.3);title(g,t+.1,'閃光燈的味道',64,390,950,160);g.rect(240,620,600,420,CRM,1,40);g.dot(540,840,150,INK);g.dot(540,840,95,A);g.rect(690,660,110,70,(1,1,1),1,10);g.rect(300,580,130,50,CRM,1,10)
    q=g.c
    for i in range(12):
        a=i*M.pi/6+.2;r=90+330*k;g.line([(745+80*M.cos(a),695+80*M.sin(a)),(745+r*M.cos(a),695+r*M.sin(a))],A,12,k)
    g.rect(-400,-300,1900,2200,(1,1,1),.75*k)
def msgs(g,t,T,A):
    title(g,t+.1,'拿起手機',64,390,950,190);g.rect(290,480,500,860,CRM,1,56);g.rect(312,502,456,816,INK,1,42)
    for i,(s,w) in enumerate((('3 則新訊息',.5),('工作群組',.85),('有人按你讚',1.15),('限時特價',1.4),('你有未接來電',1.65))):
        p=ea((t-w)/.22);y=560+i*145+(1-p)*40;g.rect(330,y,420,122,A if i%2==0 else CRM,p,22);g.tx(s,540,y+78,46,INK,BK,al=.5,a=p,mw=390)
def cam(g,t,T,A):
    title(g,t+.1,'拿起相機',64,390,950,190,INK);g.rect(170,640,740,480,INK,1,46);g.rect(260,570,210,90,INK,1,18);z=1+.05*M.sin(t*3);g.dot(540,880,190*z,CRM);g.dot(540,880,130*z,A);g.dot(540,880,70*z,INK);g.dot(505,845,18,CRM);g.tx('你只能拍照',540,1330,120,INK,BK,al=.5,a=ea((t-.95)/.3))
A03=[(0,top('ph0','小相機\n反而大賣？','手機明明這麼會拍','示意：延吉街頭｜TurnOnTheNight｜CC BY-SA 4.0',(.2,.0,1,1),first=True)),(3.63,N(bars)),(11.14,N(up15,'acc')),(15.23,top('x1','年輕人\n也在買','Canon：這是很重要的一群買家','示意：Fujifilm X100VI｜'+X,(.0,.0,.62,1))),(19.04,top('car','直接\n就好看','示意：用濾鏡拍的底片色調','Catboy69，2026｜CC0',(.1,.1,.95,1))),(21.9,N(flash)),(24.45,note('更簡單\n的原因','',mx=230,y=760)),(26.44,N(msgs)),(29.16,N(cam,'acc')),(31.74,B('sun','上次帶相機\n是什麼時候？','留言告訴我','',credit='示意｜ThibautRe｜CC BY-SA 4.0',fx=.5,fy=.6,**O))]
C03=[(0,'手機這麼會拍','Phones take great photos,'),(1.47,'為什麼小相機反而大賣？','so why are compact cameras booming?'),(3.8,'今年前八個月','January to August this year,'),(5.15,'全球數位相機的出貨，少了百分之三','global camera shipments fell 3%.'),(8.65,'單眼相機，更是少了三成五','DSLRs dropped 35%.'),(11.3,'可是這種鏡頭拆不下來的小相機','But cameras with a built-in lens'),(13.6,'多了一成五','grew 15%.'),(15.4,'Canon 說，年輕人是很重要的一群買家','Canon says young people are key buyers.'),(19.2,'有人要的是直接就好看的顏色','Some want colors that look good right away.'),(22.05,'有人要的是閃光燈的味道','Some want that flash look.'),(24.6,'還有一個很簡單的原因','And there’s a simpler reason.'),(26.6,'拿起手機，你會先看到訊息','Pick up a phone, and you see messages.'),(29.3,'拿起相機，你只能拍照','Pick up a camera, and you just shoot.'),(31.9,'你最近一次拿相機出門，是什麼時候？','When did you last take a camera out?')]
# ── 示範照片處理
_d={};DH=960
def base(k,fx,fy,z=1):
    n=(k,fx,fy,z)
    if n not in _d:
        g=cv2.imread(f's/{k}.jpg');s=max(W/g.shape[1],DH/g.shape[0])*z;g=cv2.resize(g,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC);x=int(cl(fx*g.shape[1]-W/2,0,g.shape[1]-W));y=int(cl(fy*g.shape[0]-DH/2,0,g.shape[0]-DH));_d[n]=g[y:y+DH,x:x+W].copy()
    return _d[n]
def f1(a):x=a.astype(np.float32)/255;return x
def u8(x):return (np.clip(x,0,1)*255).astype(np.uint8)
def lum(x):return (x@np.float32([.114,.587,.299]))[:,:,None]
def lift(x):return .105+x*.875
def tone(x):
    l=lum(x);h=np.clip((l-.45)/.4,0,1);s=np.clip((.5-l)/.45,0,1);return x+h*np.float32([-.12,.015,.085])+s*np.float32([.075,.035,-.055])
def desat(x):l=lum(x);return l+(x-l)*.66
def grain(x,a=.06):
    r=np.random.default_rng(2).normal(0,1,(DH*2//3,W*2//3)).astype(np.float32);r=cv2.resize(cv2.GaussianBlur(r,(0,0),.7)*1.5,(W,DH),interpolation=cv2.INTER_CUBIC)[:,:,None];return x+r*a*(1-.5*lum(x))
def shadows(x,k=1.):l=lum(x);b=cv2.GaussianBlur(l,(0,0),40)[:,:,None];return x*(1+k*2.1*np.clip(.42-b,0,1)/.42)
def highs(x,k=1.):l=lum(x);b=cv2.GaussianBlur(l,(0,0),30)[:,:,None];return x*(1-k*.35*np.clip(b-.45,0,1)/.55)
def sat(x,k):l=lum(x);return l+(x-l)*k
def sharp(x,k):return x+k*(x-cv2.GaussianBlur(x,(0,0),2.2))
def st(name,fn):
    if name not in _d:_d[name]=u8(fn())
    return _d[name]
def panel(F):
    F[DH-1:,:,:3]=[int(INK[2]*255),int(INK[1]*255),int(INK[0]*255)];F[:,:,3]=255
def edge(g):
    q=g.c;q.save();q.rectangle(0,DH-90,W,91);q.clip();g.grad(0,DH,0,DH-90,1,0);q.restore()
def demo(a,b,big,sub='',t0=.3,d=.8,mode='wipe',credit='',la='',lb='',zoom=0,num='',first=False):
    def f(F,t,T,A):
        P,Q=a(),b();p=io((t-t0)/d) if mode!='split' else .5
        if mode=='slide':p=.5+.40*M.sin((t-t0)*2.0)
        c=int(W*p);o=P.copy();o[:,:c]=Q[:,:c]
        if zoom:z=1+zoom*io(t/T*1.2);o=cv2.warpAffine(o,np.float32([[z,0,540-z*540],[0,z,DH/2-z*DH/2]]),(W,DH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        F[:DH,:,:3]=o;panel(F);g=C(F);edge(g)
        if 0<p<1:g.rect(c-4,0,8,DH-40,CRM)
        for s_,x,al in((lb,40,0),(la,1040,1)):
            if s_ and 0<p<1:w=g.tw(s_,BK,50);xx=x if not al else x-w-40;g.rect(xx,DH-190,w+40,84,A if s_==lb else CRM,1,12);g.tx(s_,xx+20,DH-130,50,INK,BK)
        t2=t+(1 if first else 0);x0=64
        if num:g.dot(120,1078,62,A);g.tx(num,120,1116,104,INK,AN,al=.5);x0=212
        L=big.split('\n');sz=min(118 if len(L)>1 else 140,min(140*(1010-x0)/max(1,g.tw(l,fam(l),140)) for l in L));y=(1040 if len(L)>1 else 1110)
        by,_=title(g,t2,big,x0,y,1010-x0,sz)
        if sub and len(L)==1:g.tx(sub,x0+2,by+72,46,CRM,TM,a=ea((t2-.4)/.3),mw=1010-x0)
        cred(g,credit,1412)
    return f
LK='示範後製｜原圖：台北 101／世貿站，迷惘的人生｜CC BY-SA 2.0'
ly=lambda:st('ly0',lambda:np.clip(f1(base('mrt',.48,.5))*1.0-.01,0,1))
lyS=lambda:st('lyS',lambda:shadows(f1(ly()),1.7));lyH=lambda:st('lyH',lambda:highs(shadows(f1(ly()),1.7),1.5))
lyP=lambda:st('lyP',lambda:sharp(sat(highs(shadows(f1(ly()),1.7)),1.35),1.6));lyX=lambda:st('lyX',lambda:sharp(sat(highs(shadows(f1(ly()),1.7)),1.35),3.6))
lyF=lambda:st('lyF',lambda:sat(highs(shadows(f1(ly()),1.7)),1.2))
def merge(F,t,T,A):
    bg(F,INK);im_=ly();w,h=630,560;s=cv2.resize(im_,(w,h),interpolation=cv2.INTER_AREA);p=io((t-2.3)/.8)
    for i in range(5):
        e=ea((t-.25-i*.32)/.3)
        if e<=0:continue
        x=int(50+i*88*(1-p)+175*p);y=int(250+i*58*(1-p)+130*p+(1-e)*80);o=cv2.convertScaleAbs(s,alpha=[.45,.8,1.2,1.8,2.6][i]) if p<.98 else cv2.resize(lyF(),(w,h),interpolation=cv2.INTER_AREA);F[y:y+h,x:x+w,:3]=o;F[y:y+4,x:x+w,:3]=230;F[y+h-4:y+h,x:x+w,:3]=230;F[y:y+h,x:x+4,:3]=230;F[y:y+h,x+w-4:x+w,:3]=230
    g=C(F);g.tx('連拍好幾張' if p<.5 else '合成一張',540,1190,110,CRM if p<.5 else A,BK,al=.5);cred(g,LK,1412)
merge.n=1
def sli(ttl,sub,get,v0,v1,t0):
    def f(F,t,T,A):
        k=io((t-t0)/1.1);P,Q=get();F[:DH,:,:3]=cv2.addWeighted(P,1-k,Q,k,0);panel(F);g=C(F);edge(g);yy=985;g.rect(64,yy-10,952,20,CRM,.35,10);x=64+952*(v0+(v1-v0)*k);g.rect(64,yy-10,x-64,20,A,1,10);g.dot(x,yy,38,A);g.dot(x,yy,15,INK)
        by,_=title(g,t+.1,ttl,64,1140,950,118);g.tx(sub,66,by+58,46,CRM,TM,a=ea((t-.3)/.3),mw=940);cred(g,LK,1412)
    return f
A19=[(0,demo(lyP,ly,'一看就是\n手機拍的？','',0,1,'split',LK,'手機感','自然',first=True)),(3.0,note('它太\n努力了','不是畫質差',mx=290,y=720)),(5.95,merge),(9.93,demo(ly,lyS,'暗的拉亮','',.15,.7,credit=LK)),(11.4,demo(lyS,lyH,'亮的壓暗','',.15,.7,credit=LK)),(12.9,demo(ly,lyF,'每個角落\n都看得清楚','',.1,1.1,credit=LK)),(15.0,demo(lyF,ly,'光和影\n也變平了','',.2,.5,'slide',LK,'變平','原本')),(17.2,demo(lyF,lyX,'邊緣變硬','銳化過頭，誇大示範',.9,.7,credit=LK,zoom=.9)),(20.7,sli('亮度往下拉','拍之前就做',lambda:(lyF(),ly()),.72,.38,1.7)),(24.6,sli('銳利度調低','修圖的時候',lambda:(lyP(),lyF()),.8,.3,.9)),(27.45,B('tokyo','最假的\n是哪裡？','留言告訴我','',credit='示意：東京街頭，2008｜Eliazar Parra Cardenas｜CC BY 2.0',fx=.45,fy=.5,**O))]
C19=[(0,'為什麼手機照片，一看就是手機拍的？','Why do phone photos look like phone photos?'),(3.1,'不是畫質差，是它太努力了','Not bad quality. It just tries too hard.'),(6.05,'手機拍一張，常常是連拍好幾張','One shot is often several,'),(8.6,'再合成一張','merged into one.'),(10.05,'暗的地方拉亮','Dark areas go up,'),(11.45,'亮的地方壓下來','bright areas come down.'),(13.0,'每個角落都看得清楚','Every corner is clear,'),(14.85,'可是光跟影子，也變平了','but light and shadow go flat.'),(17.35,'接著它還會銳化','Then it sharpens,'),(19.05,'邊緣就變得硬硬的','and edges turn harsh.'),(20.85,'想讓它自然一點，拍之前，先把亮度往下拉','For a natural look, lower exposure first.'),(24.75,'修圖的時候，銳利度再調低一點','Then ease off the sharpness.'),(27.6,'你的手機拍出來，最假的是哪裡？','What looks fakest on your phone?')]
TK='示範後製｜原圖：{}'
_c0='';t0=lambda:base('tp0',.5,.24)
q1=lambda:st('q1',lambda:lift(f1(t0())));q2=lambda:st('q2',lambda:tone(lift(f1(t0()))));q3=lambda:st('q3',lambda:desat(tone(lift(f1(t0())))));q4=lambda:st('q4',lambda:grain(desat(tone(lift(f1(t0()))))))
qx=lambda:st('qx',lambda:grain(sat(tone(tone(tone(tone(.2+f1(t0())*.72)))),1.0),.17))
def a20(cr):
    return [(0,demo(t0,q4,'底片感\n四個步驟','',0,1,'split',cr,'原圖','調完',first=True)),(2.4,demo(t0,t0,'先看原圖','',9,1,credit=cr)),(3.7,demo(t0,q1,'黑色拉淡','不要全黑',1.0,.8,credit=cr,num='1')),(6.85,demo(q1,q2,'亮偏暖\n暗偏青','',1.0,.9,credit=cr,num='2')),(10.95,demo(q2,q3,'顏色收一點','',.9,.7,credit=cr,num='3')),(13.6,demo(q3,q4,'最後加顆粒','像細沙，放大看',1.1,.6,credit=cr,num='4',zoom=.8)),(17.55,demo(q4,qx,'全部\n拉到滿','就假了，誇大示範',1.2,.7,credit=cr)),(21.0,note('沒有\n標準答案','每一款底片，顏色都不一樣',mx=230,y=760)),(25.0,demo(t0,q4,'再比一次','',.3,1,'slide',cr,'原圖','調完')),(27.7,demo(t0,q4,'哪一步\n差最多？','留言告訴我 1、2、3、4',.2,1,'split',cr,'原圖','調完'))]
C20=[(0,'底片感，其實可以拆成四步','The film look comes down to four steps.'),(2.5,'先看原圖','Here’s the original.'),(3.8,'第一步，把最黑的地方，拉淡一點','One: lift the darkest blacks.'),(6.95,'第二步，亮的地方偏暖','Two: warm the highlights,'),(9.35,'暗的地方偏青','cool the shadows.'),(11.05,'第三步，顏色收一點，不要太豔','Three: pull the color back.'),(13.7,'第四步，最後才加顆粒','Four: add grain last,'),(16.2,'像細沙就好','fine, like sand.'),(17.65,'很多濾鏡看起來假','Many filters look fake'),(19.2,'是因為每一步都拉到滿','because every step is maxed out.'),(21.1,'真的底片，每一款顏色也不一樣','Real film stocks all differ,'),(23.75,'沒有標準答案','so there’s no single answer.'),(25.1,'再比一次，原圖，跟調完的','One more time: before and after.'),(27.85,'你覺得哪一步，差最多？','Which step changes it most?')]
CR20=json.load(open('cr20.json')) if os.path.exists('cr20.json') else '?'
A20=a20(CR20)
EP={'02':(A02,C02,35.6),'03':(A03,C03,35.3),'19':(A19,C19,30.7),'20':(A20,C20,30.2)}
if __name__=='__main__':
    k=sys.argv[1];S,Cp,du=EP[k]
    if len(sys.argv)>2:render('jf',A,S,Cp,sys.argv[2],sys.argv[3],'JIMFRAME',du)
    else:
        render('jf',A,S,Cp,None,None,'JIMFRAME',du,stills=f'st{k}.jpg');a=cv2.imread(f'st{k}.jpg');cv2.imwrite(f'st{k}.jpg',np.hstack([cv2.resize(cv2.imread(f'st{k}.jpg0.png'),(300,533)),a]))
