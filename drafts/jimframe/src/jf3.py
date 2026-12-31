"""@jimframe 試驗片 B01–B10"""
import sys;sys.path.insert(0,'/tmp/vv')
import jf2
from jf2 import *
from jf2 import _d
bs=lambda k,fx=.5,fy=.5,z=1:(lambda:base(k,fx,fy,z))
fx_=lambda n,f:(lambda:st(n,f))
# ── 通用圖解
def big(txt,sub='',hd='',mx=430):
    def f(g,t,T,A):
        dk=True
        if hd:title(g,t+.1,hd,64,400,950,150,INK)
        g.rise(txt,540,960,min(mx,mx*950/g.tw(txt,fam(txt),mx)),t/.35,fam=fam(txt),c=INK,al=.5)
        if sub:g.tx(sub,540,1140,80,INK,BK,al=.5,a=ea((t-.4)/.3),mw=950)
    return f
def rows(hd,L,ts,foot='',c=None):
    def f(g,t,T,A):
        title(g,t+.1,hd,64,390,950,160);n=len(L);h=min(250,820//n-25)
        for i,(a_,b_) in enumerate(L):
            p=ea((t-ts[i])/.3);y=480+i*(h+25);on=c==i;g.rect(64,y,952*p,h,A if on or (c is None and i%2==0) else CRM,1,20);g.tx(a_,110,y+h*.5+34,96 if len(a_)<6 else 74,INK,BK,a=p,mw=430);g.tx(b_,975,y+h*.5+22,56,INK,TM,al=1,a=p,mw=430)
        if foot:g.tx(foot,1016,1440,34,CRM,TM,al=1,a=.75,mw=950)
    return f
def seq(L,t1=0):
    """同一鏡內換大字"""
    return note(*L)
SY='Sony α9 III｜昼落ち，2024｜CC0'
# ── B01
def two(g,t,T,A):
    title(g,t+.1,'平均出貨價',64,370,950,150);g.tx('每台，單位：日圓',64,450,46,CRM,TM,a=.8);b=1230
    for i,(y_,v,w,c) in enumerate((('2015',25016,1.3,CRM),('2025',93292,6.5,A))):
        p=io((t-w)/1.0);h=v/93292*600*p;x=110+i*470;g.rect(x,b-h,380,max(2,h),c,1 if t>w-.4 else 0,14);g.tx(cm(v*p),x+190,b-h-26,110,c,AN,al=.5,a=ea((t-w)/.2));g.tx(y_,x+190,b+90,84,CRM,AN,al=.5,a=ea((t-w+.6)/.3))
    g.tx('依 CIPA 出貨金額÷台數計算',1016,1440,34,CRM,TM,al=1,a=.75)
def mixd(g,t,T,A):
    title(g,t+.1,'便宜的消失了',64,390,950,150);k=io((t-1.6)/1.2)
    for i in range(12):
        r,c=divmod(i,4);x=170+c*245;y=640+r*230;ch=i not in(2,5,11);s=(1-k) if ch else 1
        if s>.02:q=g.c;q.save();q.translate(x,y);q.scale(s,s);g.rect(-85,-55,170,120,CRM if ch else A,1,16);g.rect(-55,-75,50,24,CRM if ch else A,1,6);g.dot(5,6,42,INK);g.dot(5,6,24,CRM if ch else A);q.restore()
    g.tx('■ 平價小相機',64,1330,54,CRM,BK,a=1-k*.6);g.tx('■ 較貴的機型',560,1330,54,A,BK);g.tx('示意，非實際比例',1016,1440,34,CRM,TM,al=1,a=.75)
B1=[(0,top('so0','十年\n貴了多少？','全球數位相機，平均一台',SY,(0,.05,1,1),first=True)),(2.8,N(big('+273%','十年後的平均價','平均'),'acc')),(6.22,N(two)),(15.34,note('先別罵','這裡很容易搞混',mx=290,y=760)),(18.42,N(mixd)),(24.22,N(rows('平均價變高',[('平均變貴','賣的機型變了'),('同一台相機','不一定漲這麼多')],[.1,1.6]))),(28.86,top('x0','你的第一台\n花了多少錢？','留言告訴我','Fujifilm X100VI｜昼落ち，2024｜CC0',(0,0,.62,.62)))]
K1=[(0,'十年，相機平均貴了多少？','How much pricier did cameras get in ten years?'),(2.9,'答案是，百分之兩百七十三','On average, 273%.'),(6.35,'二〇一五年，一台相機的平均出貨價','In 2015, the average shipment price'),(9.2,'大約兩萬五千日圓','was about ¥25,000.'),(11.65,'到了二〇二五年，超過九萬三千日圓','By 2025, over ¥93,000.'),(15.45,'但先別急著罵，這裡很容易搞混','But hold on. This is easy to misread.'),(18.55,'便宜的小相機，被手機取代了','Phones replaced the cheap compacts.'),(21.5,'剩下的，大多是比較貴的機型','What’s left is mostly pricier models.'),(24.35,'所以平均被拉高','So the average went up.'),(25.95,'不代表同一台相機，漲了這麼多','It doesn’t mean one model rose that much.'),(28.98,'你的第一台相機，花了多少錢？','What did your first camera cost?')]
# ── B02
def idc(g,t,T,A):
    title(g,t+.1,'內容憑證',64,370,950,150);g.rect(90,450,900,800,CRM,1,36);g.rect(90,450,900,120,A,1,36);g.rect(90,520,900,50,A);g.tx('照片身分證',540,540,70,INK,BK,al=.5);g.rect(140,620,300,300,INK,1,18);q=g.c;q.new_path();q.move_to(160,890);q.line_to(270,740);q.line_to(340,820);q.line_to(380,780);q.line_to(425,890);q.close_path();g.col(A);q.fill();g.dot(375,690,28,CRM)
    for i,(a_,b_,w) in enumerate((('拍攝','相機留下紀錄',.9),('編輯','用過哪些工具',4.1),('簽章','有沒有被動過',5.2))):
        p=ea((t-w)/.3);y=690+i*(110 if i<2 else 110);xx=480;g.dot(xx+20,y-22,20*p,A);g.tx(a_,xx+60,y,60,INK,BK,a=p);g.tx(b_,xx+210,y,48,INK,TM,a=p,mw=290)
    g.tx('示意畫面',1016,1440,34,CRM,TM,al=1,a=.75)
def oldn(F,t,T,A):
    bgi(F,'s/nuart.jpg','nuart');im_=cv2.resize(base('nuart',.7,.5),(860,764),interpolation=cv2.INTER_AREA);F[300:1064,110:970,:3]=im_;g=C(F);g.box(107,297,866,770,CRM,6);p=ea((t-1.9)/.25);q=g.c;q.save();q.translate(540,900);q.rotate(-.06);g.rect(-400,-85,800,170,hx('#D8432F'),p,14);g.tx('「剛剛發生！」',0,38,104,CRM,BK,al=.5,a=p);q.restore();g.tx('照片是真的，故事是假的',540,1180,70,CRM,BK,al=.5,a=ea((t-2.4)/.3),mw=950);cred(g,'示意，文字為虛構｜S. Dudley，2026｜CC BY 4.0',1412)
oldn.n=1
B2=[(0,top('so2','照片也有\n身分證了','以後可以查來歷',SY,(0,.02,1,.9),first=True)),(2.33,note('C2PA','一套公開的技術標準',mx=360,y=760)),(5.32,N(idc)),(12.53,note('有紀錄\n≠ 是真的','',mx=230,y=760)),(15.9,oldn),(19.72,N(rows('兩邊都要小心',[('有紀錄','故事可能是假的'),('沒紀錄','不代表是假照片')],[.1,.9]))),(23.63,B('win','你會想查\n它的來歷嗎？','留言告訴我','',credit='示意｜Mondo79｜CC BY-SA 2.0',fx=.5,fy=.5,**O))]
K2=[(0,'以後的照片，也會有身分證','Photos are getting ID cards.'),(2.45,'這套標準，叫做 C2PA','The standard is called C2PA.'),(5.45,'支援的相機，按下快門的時候','On supported cameras, each shot'),(7.7,'就會留下紀錄','leaves a record.'),(9.3,'後來用什麼工具修過，也有機會查得到','Later edits may show up too.'),(12.65,'可是有身分證，不代表故事是真的','But an ID doesn’t make the story true.'),(16.0,'一張真的舊照片','A real old photo'),(17.45,'還是可以配上假的新聞','can still carry a fake headline.'),(19.85,'反過來，沒有紀錄的照片','And a photo with no record'),(21.9,'也不代表就是假的','isn’t automatically fake.'),(23.75,'看到一張照片，你會想查它的來歷嗎？','Would you check where a photo came from?')]
# ── B03
def cnt36(g,t,T,A):
    title(g,t+.1,'常見一捲 36 張',64,390,950,140);k=int(max(0,(t-3.7)/.12));k=min(k,14)
    for i in range(36):
        r,c=divmod(i,6);x=64+c*161;y=460+r*140;u=i<k;g.rect(x,y,146,112,A if u else CRM,.25 if u else 1,8);g.tx(str(i+1),x+73,y+76,56,INK if not u else CRM,AN,al=.5,a=.4 if u else 1)
    g.tx(f'剩 {36-k} 張',540,1400,90,A,BK,al=.5,a=ea((t-3.6)/.2))
def waitf(g,t,T,A):
    title(g,t+.1,'等沖洗',64,390,950,220);q=g.c;n=['拍完','送沖洗','等…','收到照片']
    g.line([(140,850),(140+800*io(t/2.6),850)],A,14)
    for i,s in enumerate(n):p=ea((t-.1-i*.7)/.3);x=140+i*267;g.dot(x,850,40*p,CRM);g.dot(x,850,18*p,INK);g.tx(s,x,980,58,CRM,BK,al=.5,a=p)
B3=[(0,top('cart','看不到\n反而更好玩','為什麼有人又開始拍底片','示意：APS 底片｜Museo scienza tecnologia Milano｜CC BY-SA 4.0',(.0,.1,1,1),first=True)),(5.51,N(rows('拍不好的時候',[('手機','馬上重來'),('底片','看不到，也重來不了')],[.1,1.0],c=0))),(8.13,N(cnt36)),(14.26,note('多看\n一眼','按下去之前',mx=290,y=720)),(17.25,N(waitf)),(20.71,B('exp','拍壞的那張\n最像那一天','','',credit='過期底片拍的｜Salty Lens (Jonny)，2025｜CC BY 4.0',fx=.5,fy=.5,**O)),(24.11,top('lab','最後一張\n你會拍誰？','留言告訴我','Friedrich Haag｜CC BY-SA 4.0',(.05,.0,.95,1)))]
K3=[(0,'拍完看不到，反而更好玩','You can’t see the shot. That’s the fun.'),(2.55,'這是有些人，又開始拍底片的原因','It’s why some people are back on film.'),(5.6,'手機拍不好，馬上重來就好','On a phone, you just shoot again.'),(8.25,'可是一捲底片，常見的就是三十六張','A roll of film is often just 36 shots.'),(11.9,'每按一次，就少一次機會','Every click is one less chance.'),(14.4,'所以按下去之前，你會多看一眼','So you look a little longer first.'),(17.38,'拍完還要等沖洗，等到自己都快忘了','Then you wait, until you almost forget.'),(20.83,'有時候拍壞的那張，反而最像那一天','Sometimes the bad one feels most like that day.'),(24.23,'如果只剩最後一張，你會拍誰？','One frame left. Who gets it?')]
# ── B04
def shake(x,n=46,ang=.25):
    k=np.zeros((n,n),np.float32);cv2.line(k,(2,int(n/2-ang*n/2)),(n-3,int(n/2+ang*n/2)),1,2);k/=k.sum();return cv2.filter2D(x,-1,k)
b4a=bs('ye4',.5,.62);b4b=fx_('b4b',lambda:grain(shake(f1(b4a())),.08));b4g=fx_('b4g',lambda:grain(sat(f1(b4a()),.7)*1.08,.2))
def b4f():
    yy,xx=np.mgrid[0:DH,0:W];v=np.exp(-(((xx-540)/430)**2+((yy-560)/360)**2)).astype(np.float32)[:,:,None];return np.clip(f1(b4a())*(.28+1.5*v),0,1)
b4h=fx_('b4h',b4f)
def face(g,x,y,r,k,sm,A,c=CRM):
    g.dot(x,y,r,c);e=r*.13
    for s in(-1,1):
        if sm:g.line([(x+s*r*.36-e*1.4,y-r*.1),(x+s*r*.36,y-r*.24),(x+s*r*.36+e*1.4,y-r*.1)],INK,r*.09)
        else:g.dot(x+s*r*.36,y-r*.15,e,INK)
    q=g.c;q.new_path()
    if sm:q.arc(x,y+r*.18,r*.48,0,M.pi);q.close_path();g.col(INK);q.fill()
    else:q.arc(x,y+r*.12,r*.4,.35,M.pi-.35);g.col(INK);q.set_line_width(r*.09);q.stroke()
def pose(sm):
    def f(g,t,T,A):
        title(g,t+.1,'大家都在笑' if sm else '站好，微笑',64,390,950,170,INK if sm else CRM);q=g.c
        for z_ in (range(4) if sm else (0,)):
            q.save();j=(9*M.sin(t*21+z_*.8),7*M.cos(t*17+z_)) if sm else (0,0);q.translate(*j);q.push_group()
            for i in range(3):
                x=230+i*310;y=820+(28*M.sin(t*9+i*2) if sm else 0);face(g,x,y-(40 if i==1 else 0),150,0,sm,A,CRM);g.rect(x-150,y+170-(40 if i==1 else 0),300,330,[A,CRM,A][i] if not sm else INK,1,90)
            q.pop_group_to_source();q.paint_with_alpha(.38 if sm else 1);q.restore()
        g.tx('那天發生什麼事，都記得' if sm else '每個人都很好看',540,1420,66,INK if sm else A,BK,al=.5,a=ea((t-1.2)/.3),mw=950)
    return f
Y4='示範後製｜原圖：R96340，台灣街頭｜CC BY-SA 3.0'
B4=[(0,demo(b4a,b4b,'拍糊了\n先別刪','',.6,.7,credit=Y4,first=True)),(2.25,demo(b4b,b4b,'有人故意\n拍成這樣','',9,1,credit=Y4,zoom=.25)),(5.15,demo(b4a,b4b,'晃到的','',.05,.35,credit=Y4)),(6.05,demo(b4a,b4g,'顆粒很粗','',.05,.35,credit=Y4)),(7.35,demo(b4a,b4h,'直接閃光','',.05,.35,credit=Y4)),(9.05,N(rows('換了名字',[('以前','叫失誤'),('現在','叫風格')],[.1,1.3],c=1))),(12.4,note('看膩\n太精緻的','有媒體這樣解讀',mx=230,y=720)),(16.59,N(pose(False))),(19.88,N(pose(True),'acc')),(24.5,demo(b4a,b4b,'清楚的\n還是模糊的？','',0,1,'split',Y4,'清楚','模糊'))]
K4=[(0,'這張拍糊了，先別刪','Blurry shot? Don’t delete it yet.'),(2.35,'現在有人，還會故意拍成這樣','Some people do this on purpose now.'),(5.25,'晃到的','Shaky,'),(6.15,'顆粒很粗的','grainy,'),(7.45,'直接開閃光燈的','straight-on flash.'),(9.2,'以前叫失誤，現在變成一種風格','It used to be a mistake. Now it’s a style.'),(12.5,'有媒體的解讀是，大家看膩太精緻的照片了','Some media say we’re tired of polished photos.'),(16.7,'站好微笑的那張，每個人都很好看','In the posed one, everyone looks great.'),(20.0,'可是笑到相機都在晃的那張','But the one shaking with laughter?'),(22.4,'你會記得那天發生什麼事','You’ll remember what happened.'),(24.62,'如果只能留一張','If you could keep only one,'),(26.05,'你選清楚的，還是模糊的？','sharp or blurry?')]
# ── B05
def comp(x,s=.3,q=14):
    h,w=x.shape[:2];y=cv2.resize(x,(int(w*s),int(h*s)),interpolation=cv2.INTER_AREA);y=cv2.imdecode(cv2.imencode('.jpg',y,[1,q])[1],1);return cv2.resize(y,(w,h),interpolation=cv2.INTER_NEAREST)
s0=bs('sky',.35,.35);s1=fx_('s1',lambda:f1(comp(s0(),.4,14)));z0=lambda:st('z0',lambda:f1(base('sky',.12,.10,2.4)));z1=fx_('z1',lambda:f1(comp(z0(),.22,9)));s2=fx_('s2',lambda:f1(comp(comp(s0(),.4,14),.22,9)))
K_='壓縮效果為誇大示範｜原圖：Andrew Parlette｜CC BY 4.0'
def shrink(g,t,T,A):
    title(g,t+.1,'縮小，再壓縮',64,390,950,150);k=io((t-1.6)/.9);w=860-460*k;h=w*.75;g.rect(540-w/2,560,w,h,A if k>.9 else CRM,1,10);g.tx('1080' if k>.9 else '4000+',540,560+h/2+40,130*(1-.2*k),INK,AN,al=.5);g.tx('畫素寬',540,1330,64,CRM,BK,al=.5);g.tx('Instagram 說明中心：寬度上限 1080 畫素',1016,1440,34,CRM,TM,al=1,a=.75,mw=950)
def st3(n,ttl,sub,icon):
    def f(g,t,T,A):
        g.dot(170,420,100,INK);g.tx(n,170,485,180,A,AN,al=.5);title(g,t+.1,ttl,310,490,700,170,INK);g.tx(sub,66,640,58,INK,BK,a=ea((t-.4)/.3),mw=950);icon(g,t,A)
    return f
def ic1(g,t,A):
    p=ea((t-.2)/.4);g.rect(140,760,360,440,CRM,1,24);g.tx('原圖',320,1010,110,INK,BK,al=.5);g.rect(580,760,360,440,INK,.25,24);g.tx('轉傳圖',760,1010,96,INK,BK,al=.5,a=.5);z=ea((t-.7)/.3);g.line([(600,780),(600+320*z,780+400*z)],INK,20,z)
def ic2(g,t,A):
    k=io((t-.8)/.9);w=820-420*k;g.rect(540-w/2,1160-w*.62,w,w*.62,CRM,1,14);g.line([(540-w/2,1230),(540+w/2,1230)],INK,10);g.tx('1080' if k>.9 else '原尺寸',540,1160-w*.31+34,100,INK,AN if k>.9 else BK,al=.5)
def ic3(g,t,A):
    k=io((t-2.1)/.35);g.rect(100,800,880,260,CRM,1,36);g.tx('最高畫質上傳',150,960,78,INK,BK,mw=520);g.rect(730,865,200,120,INK,.25+.75*k,60);g.dot(790+80*k,925,48,CRM if k>.5 else (1,1,1));g.tx('選項名稱以你的 App 為準',980,1200,40,INK,TM,al=1,a=.8)
B5=[(0,demo(s1,s0,'傳上 IG\n為什麼變醜？','',0,1,'split',K_,'上傳後','原圖',first=True)),(2.85,N(shrink)),(7.67,demo(z0,z1,'一格一格','天空、暗部最明顯',.9,.6,credit=K_)),(11.48,demo(s1,s2,'先被壓過\n一次了','',2.3,.6,credit=K_,la='第一次',lb='第二次')),(15.85,N(st3('1','用原圖','不要用聊天室轉傳的那張',ic1),'acc')),(18.2,N(st3('2','先縮好','自己縮到 1080 寬再上傳',ic2),'acc')),(22.03,N(st3('3','開設定','到 IG 設定裡打開',ic3),'acc')),(26.1,demo(s1,s0,'先看畫質\n還是隨手發？','',0,1,'split',K_,'上傳後','原圖'))]
K5=[(0,'照片傳上 IG，為什麼就變醜了？','Why do photos look worse on Instagram?'),(2.97,'因為它會把你的照片','Because it shrinks your photo'),(4.35,'縮到一千零八十畫素寬，再壓縮','to 1080 pixels wide, then compresses it.'),(7.8,'天空、暗的地方，最容易出現一格一格','Skies and shadows turn blocky first.'),(11.6,'如果照片是通訊軟體傳來的','If it came through a chat app,'),(13.9,'等於已經先被壓過一次','it was already compressed once.'),(16.0,'所以第一步，用原圖','Step one: use the original file.'),(18.33,'第二步，自己先縮到一千零八十寬，再上傳','Two: resize to 1080 wide yourself.'),(22.15,'第三步，到 IG 的設定裡','Three: in Instagram’s settings,'),(24.2,'打開最高畫質上傳','turn on highest-quality uploads.'),(26.3,'你發照片，會先看畫質，還是隨手就發？','Do you check quality, or just post?')]
# ── B06
def foc(za,zb,big_,sub,t0=.3,d=.9,lab=''):
    def f(F,t,T,A):
        if 'ye3h' not in _d:g_=cv2.imread('s/ye3.jpg');s=1080*1.9/g_.shape[1];_d['ye3h']=cv2.resize(g_,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
        im_=_d['ye3h'];h,w=im_.shape[:2];z=za+(zb-za)*io((t-t0)/d);s=z/1.9;cx,cy=w*.5,h*.60;hh=h/1.9;o=np.full((DH,W,3),(15,17,19),np.uint8);y0=(DH-hh)/2;v=cv2.warpAffine(im_,np.float32([[s,0,540-s*cx],[0,s,hh*(.60 if z<1.02 else .60-.10*min(1,(z-1)/.4))-s*cy]]),(W,int(hh)),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);yy=int(max(0,y0));v=v[:DH-yy];o[yy:yy+len(v)]=v;F[:DH,:,:3]=o;panel(F);g=C(F)
        by,_=title(g,t+(1 if lab=='f' else .1),big_,64,1110,950,140 if '\n' not in big_ else 118) if '\n' not in big_ else title(g,t+(1 if lab=='f' else .1),big_,64,1040,950,118)
        if sub:g.tx(sub,66,1182,46,CRM,TM,a=ea((t-.4)/.3),mw=940)
        cred(g,'裁切模擬同一位置的視角｜原圖：CEphoto, Uwe Aranas，台北衡陽路｜CC BY-SA 3.0',1412)
    return f
def walk(g,t,T,A):
    title(g,t+.1,'用腳改變',64,390,950,190,INK);k=M.sin(max(0,t-1.7)*1.5);x=330+130*k;g.rect(760,720,200,480,INK,1,12);[g.rect(790+j*75,760+i*105,48,64,A,1,4) for i in range(4) for j in(0,1)];g.dot(x,860,62,A);g.rect(x-62,935,124,265,A,1,56);g.rect(x+40,900,80,54,INK,1,8);g.line([(64,1210),(1016,1210)],INK,10);g.tx('往前走 ←→ 往後退',540,1350,70,INK,BK,al=.5,a=ea((t-2.4)/.3))
def tri(F,t,T,A):
    bgi(F,'s/ye3.jpg','ye3');src=cv2.imread('s/ye3.jpg') if 'tri' not in _d else None
    if src is not None:
        h,w=src.shape[:2];_d['tri']=[cv2.resize(src[int(h*.60-h/z*.52):int(h*.60-h/z*.52)+int(h/z),int(w/2-w/z/2):int(w/2+w/z/2)] if z>1 else src,(375,290),interpolation=cv2.INTER_AREA) for z in(1,1.25,1.786)]
    g=C(F)
    for i,(n,w_) in enumerate((('28',0),('35',.7),('50',1.55))):
        if t>=w_:y=270+i*305;F[y:y+290,100:475,:3]=_d['tri'][i];g.tx(n,560,y+225,210,A if t<w_+.7 else CRM,AN);g.tx('mm',790,y+225,70,CRM,AN,a=.8)
tri.n=1
B6=[(0,foc(1,1,'站著不動\n換三種焦段','',lab='f')),(2.7,foc(1,1,'28mm','整條街都裝進來')),(5.53,foc(1,1.25,'35mm','少一點雜物，多一點重點')),(8.95,foc(1.25,1.786,'50mm','旁邊幾乎都被切掉')),(12.5,note('裝進多少','焦段改變的是這個',mx=230,y=760)),(16.57,N(walk,'acc')),(21.4,N(rows('順序',[('① 先選位置','站哪裡'),('② 再選焦段','用哪一顆')],[.1,2.0]))),(25.08,tri)]
K6=[(0,'站在同一個地方','Same spot,'),(1.0,'換三種焦段','three focal lengths.'),(2.82,'二十八，整條街都裝進來','28mm: the whole street fits.'),(5.65,'三十五，少一點雜物，多一點重點','35mm: less clutter, more subject.'),(9.07,'五十，旁邊的東西，幾乎都被切掉了','50mm: the sides are nearly gone.'),(12.62,'你站著不動，焦段改變的，是裝進多少東西','Standing still, it only changes what fits.'),(16.7,'想改變前後的距離感，要靠你的腳','To change depth, use your feet:'),(19.65,'往前走，或往後退','step in, or step back.'),(21.52,'所以先決定要站哪裡','So pick your spot first,'),(23.45,'再決定用哪一顆','then the lens.'),(25.2,'二十八、三十五、五十，你選哪一張？','28, 35 or 50. Which one?')]
# ── B07
def bloom(x,k=1.,c=1.):
    l=lum(x);m=np.clip((l-.55)/.45,0,1)**1.3*x;o=np.zeros_like(x)
    for s,w in((10,.5),(34,.55),(90,.7)):o+=w*cv2.GaussianBlur(m,(0,0),s)
    y=1-(1-np.clip(x,0,1))*(1-np.clip(o*k,0,1));return y*(1-.10*c)+.05*c
n0=bs('lamp',.62,.55);n1=fx_('n1',lambda:bloom(f1(n0()),.8));n2=fx_('n2',lambda:bloom(cv2.GaussianBlur(f1(n0()),(0,0),2.2),2.4,2.4))
d0=bs('ye0',.6,.45);d1=fx_('d1',lambda:bloom(f1(d0()),.12,.6))
L7='示範後製｜原圖：epSos.de，2009｜CC BY 2.0'
def filt(g,t,T,A):
    title(g,t+.1,'黑柔濾鏡',64,390,950,190);x=io((t-.8)/.8);g.dot(400,860,250,CRM);g.dot(400,860,200,INK);g.dot(400,860,120,A,.9);cx=900-500*x;q=g.c;g.ring(cx,860,262,A,26);g.dot(cx,860,250,(.5,.5,.52),.32)
    r=np.random.default_rng(3)
    for a_,b_ in zip(r.uniform(0,6.28,70),r.uniform(0,1,70)):g.dot(cx+235*b_**.5*M.cos(a_),860+235*b_**.5*M.sin(a_),4,INK)
    g.tx('裝在鏡頭前面',540,1290,72,CRM,BK,al=.5,a=ea((t-1.5)/.3));g.tx('示意圖',1016,1440,34,CRM,TM,al=1,a=.75)
B7=[(0,demo(n0,n1,'燈為什麼\n會發光？','',0,1,'split',L7,'沒裝','有裝',first=True)),(3.1,N(filt)),(6.48,demo(n0,n1,'光往外散開','',1.2,1.0,credit=L7)),(9.58,demo(n0,n1,'燈變柔\n對比變低','',.2,1,'slide',L7,'沒裝','有裝')),(13.13,N(rows('常拿來拍',[('夜景','燈光有氣氛'),('人像','皮膚比較柔')],[1.3,2.1]))),(16.58,demo(d0,d1,'白天差不多','沒有強光就不明顯',.2,1,'slide','示範後製｜原圖：DONGIE 829 EFUOA，台北西門｜CC0','沒裝','有裝')),(20.05,demo(n1,n2,'太強會膩','每盞燈都糊成一團',1.2,.7,credit=L7)),(24.45,demo(n1,n0,'你喜歡\n哪一種？','',0,1,'split',L7,'右','左'))]
K7=[(0,'晚上的燈，為什麼有人拍起來會發光？','Why do some night lights glow?'),(3.22,'差在鏡頭前面，多了一片黑柔濾鏡','It’s a black mist filter on the lens.'),(6.6,'它會讓很亮的光，往外散開一點','It spreads bright light outward.'),(9.7,'燈變柔了，整張的對比，也會變低一點','Lights soften, and contrast drops a bit.'),(13.25,'所以很多人，拿它來拍夜景，還有人像','People use it for nights and portraits.'),(16.7,'白天沒有強光的時候，差別就不太明顯','In daylight, you barely notice it.'),(20.17,'也不要買太強的','Don’t go too strong:'),(21.7,'每盞燈都糊成一團，看久會膩','every lamp turns to mush.'),(24.57,'左邊跟右邊，你喜歡哪一種？','Left or right?')]
# ── B08
CR=[(0,0,1,1),(.36,.62,.76,.94),(.02,.18,.64,.86)]
def cropv(i,big_,sub,first=False,ty=0):
    def f(F,t,T,A):
        if 'bk' not in _d:_d['bk']=cv2.imread('s/bike.jpg')
        im_=_d['bk'];h,w=im_.shape[:2];p=io((t-.25)/.8) if i else 0;a_=(0,0,1,1);b_=CR[i];r=[a_[j]+(b_[j]-a_[j])*p for j in range(4)];bw,bh=(r[2]-r[0])*w,(r[3]-r[1])*h;s=min(1000/bw,800/bh);v=cv2.resize(im_[int(r[1]*h):int(r[3]*h),int(r[0]*w):int(r[2]*w)],(int(bw*s),int(bh*s)),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC);bgi(F,im_,'bk');x=540-v.shape[1]//2;y=150+(800-v.shape[0])//2;F[y:y+v.shape[0],x:x+v.shape[1],:3]=v;g=C(F);t2=t+(1 if first else 0);x0=64
        if i or sub=='1':g.dot(120,1078,62,A);g.tx(str(i+1),120,1116,104,INK,AN,al=.5);x0=212
        if '\n' in big_:title(g,t2,big_,x0,1040,1010-x0,118)
        else:title(g,t2,big_,x0,1115,1010-x0,140)
        cred(g,'Robert Couse-Baker，2016｜CC BY 2.0｜裁切示範',1412)
    f.n=1;return f
def c3(ask):
    def f(F,t,T,A):
        bgi(F,'s/bike.jpg','bk');im_=_d.setdefault('bk',cv2.imread('s/bike.jpg'));h,w=im_.shape[:2];g=C(F);Q=['這條街','這個人','他一個人']
        for i,r in enumerate(CR):
            bw,bh=(r[2]-r[0])*w,(r[3]-r[1])*h;s=min(500/bw,290/bh);v=cv2.resize(im_[int(r[1]*h):int(r[3]*h),int(r[0]*w):int(r[2]*w)],(int(bw*s),int(bh*s)),interpolation=cv2.INTER_AREA);y=300+i*305;F[y:y+v.shape[0],60:60+v.shape[1],:3]=v;on=ask or t>[1.6,3.5,5.25][i];g.dot(650,y+145,62,A if on else CRM,1 if on else .35);g.tx(str(i+1),650,y+183,104,INK,AN,al=.5)
            if not ask:g.tx(Q[i],750,y+172,72,CRM,BK,a=1 if on else 0,mw=290)
            else:g.tx(['全部留著','只留人','留空白'][i],750,y+172,68,CRM,BK,mw=290)
    f.n=1;return f
B8=[(0,cropv(0,'三種裁法\n你選哪個？','',first=True)),(3.12,cropv(0,'全部留著','1')),(7.25,cropv(1,'人和路','')),(10.41,cropv(2,'大片空白','')),(14.45,note('照片一樣\n故事不同','',mx=230,y=740)),(17.48-1.3,c3(False)),(23.41,c3(True))]
K8=[(0,'同一張照片，三種裁法','One photo, three crops.'),(2.15,'你選哪一個？','Which one?'),(3.25,'一號，全部留著','One: keep it all.'),(5.0,'樹、房子、騎車的人','Tree, building, cyclist.'),(7.38,'二號，只留下人，跟他前面的路','Two: just him and the road ahead.'),(10.54,'三號，把人放到最角落','Three: push him into the corner,'),(12.9,'留一大片空白','and leave space.'),(14.57,'照片是同一張，可是故事不一樣','Same photo, different story.'),(17.62,'一號在說這條街','One is about the street.'),(19.48,'二號在說這個人','Two is about the person.'),(21.24,'三號，在說他一個人','Three is about being alone.'),(23.55,'留言一、二、三，告訴我你選哪個','Comment 1, 2 or 3.')]
# ── B09
def iso(k,fx,fy,z,lo,hi,name):
    b_=bs(k,fx,fy,z)
    def f():
        x=b_();hs=cv2.cvtColor(x,cv2.COLOR_BGR2HSV);m=cv2.inRange(hs,np.array(lo),np.array(hi));m=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)),(0,0),2.5).astype(np.float32)[:,:,None]/255;y=f1(x);return y*m+lum(y)*.75*(1-m)
    return fx_(name,f)
w0=bs('ye2',.42,.7,1.05);w1=iso('ye2',.42,.7,1.05,(12,110,90),(32,255,255),'w1');w2=bs('ye1',.4,.55);w3=iso('ye1',.4,.55,1,(12,110,90),(32,255,255),'w3')
def swat(g,t,T,A):
    title(g,t+.1,'選一個顏色',64,390,950,170)
    for i,(c,s,w) in enumerate((('#D8432F','紅色',.15),('#F2B632','黃色',.85),('#2F6FD0','藍色',1.6))):p=ea((t-w)/.3);g.dot(210+i*330,850,150*p,hx(c));g.tx(s,210+i*330,1130,84,CRM,BK,al=.5,a=p)
GR9=[('ye0',.42,.80,.16),('ye1',.62,.62,.34),('ye2',.35,.80,.30),('ye3',.12,.92,.20),('ye1',.15,.50,.24),('ye4',.18,.70,.22),('ye0',.75,.78,.16),('ye3',.88,.92,.20),('ye3',.52,.93,.22)]
def nine(F,t,T,A):
    bgi(F,'s/ye2.jpg','ye2')
    if 'nine' not in _d:
        L=[]
        for k,x,y,s in GR9:
            g_=cv2.imread(f's/{k}.jpg');h,w=g_.shape[:2];r=int(w*s/2);X=int(cl(x*w,r,w-r));Y=int(cl(y*h,r,h-r));L.append(cv2.resize(g_[Y-r:Y+r,X-r:X+r],(300,300),interpolation=cv2.INTER_AREA))
        _d['nine']=L
    for i,v in enumerate(_d['nine']):
        if t>.15+i*.2:r,c=divmod(i,3);F[230+r*310:530+r*310,75+c*315:375+c*315,:3]=v
    g=C(F);cred(g,'示意｜DONGIE 829 EFUOA、Ounfs Robmmy 238（CC0）、CEphoto, Uwe Aranas、R96340（CC BY-SA 3.0）',1412)
nine.n=1
Y9='示範後製｜原圖：Ounfs Robmmy 238，台北八德路｜CC0'
B9=[(0,demo(w0,w1,'連假只拍\n一種顏色','',1.8,.8,credit=Y9,first=True)),(3.25,note('先選好','出門之前',mx=290,y=760)),(5.82,N(swat)),(8.88,demo(w0,w1,'其他的\n先忍住','',.4,.8,credit=Y9)),(11.72,demo(w2,w3,'平常沒注意\n的東西','',1.0,1.0,credit='示範後製｜原圖：CEphoto, Uwe Aranas，台北成都路｜CC BY-SA 3.0')),(15.9,nine),(18.45,N(rows('不用這些',[('出國','不用'),('換相機','不用')],[.1,1.0]))),(20.74,demo(w0,w1,'你選\n什麼顏色？','',0,1,'split',Y9))]
K9=[(0,'連假不知道拍什麼？','Not sure what to shoot this holiday?'),(1.75,'只拍一種顏色','Shoot just one color.'),(3.38,'出門前，先選好一個顏色','Pick it before you head out.'),(5.95,'紅色，黃色，藍色，都可以','Red, yellow, blue. Any works.'),(9.0,'看到別的東西，先忍住不拍','See anything else? Hold back.'),(11.85,'走著走著，你會開始看到','As you walk, you’ll start to see'),(13.7,'平常都沒注意的東西','things you usually miss.'),(16.03,'拍滿九張，排成九宮格','Fill nine frames, make a grid.'),(18.58,'不用出國，也不用換相機','No trip or new camera needed.'),(20.87,'你會選什麼顏色？','Which color would you pick?'),(22.25,'留言，選了就去拍','Comment, then go shoot.')]
# ── B10
r0=bs('run',.62,.5);dk=lambda x:x*.13
rd=fx_('rd',lambda:dk(f1(r0())));
def rawup():x=f1(r0());n=np.random.default_rng(1).normal(0,.012,x.shape).astype(np.float32);return x*.98+n
def jpgup():
    y=u8(dk(f1(r0())));y=cv2.imdecode(cv2.imencode('.jpg',y,[1,42])[1],1);return f1(y)/.13
ru=fx_('ru',rawup);ju=fx_('ju',jpgup)
def veg(g,t,T,A):
    title(g,t+.1,'RAW 是生菜',64,390,950,160);G_=(.36,.62,.30)
    for i,(x,y,r) in enumerate(((330,860,150),(440,780,150),(560,860,160),(430,930,140))):g.dot(x,y,r*ea((t-.1-i*.08)/.3),G_,.85+.05*i)
    q=g.c;p=ea((t-.4)/.3);g.col(hx('#E2703A'),p);q.new_path();q.move_to(720,700);q.line_to(900,700);q.line_to(810,1080);q.close_path();q.fill();[g.line([(810,700),(810+d,600)],G_,18,p) for d in(-60,0,60)]
    for i,s in enumerate(('自己洗','自己煮')):z=ea((t-1.35-i*.75)/.25);g.rect(130+i*430,1180,390,150,CRM if i==0 else A,z,20);g.tx(s,325+i*430,1285,84,INK,BK,al=.5,a=z)
def salt(g,t,T,A):
    title(g,t+.1,'都還能調',64,390,950,200,INK)
    for i,s in enumerate(('亮度','白平衡','對比')):y=640+i*220;g.tx(s,64,y+26,72,INK,BK);k=.5+.33*M.sin(t*2.2+i*1.7);g.rect(360,y-10,640,20,INK,.35,10);g.dot(360+640*k,y,46,INK);g.dot(360+640*k,y,20,A)
R10='示範後製｜原圖：Mondo79｜CC BY 2.0'
B10=[(0,demo(ju,ru,'RAW 和 JPG\n差在哪？','',0,1,'split',R10,'JPG 硬拉','RAW 拉亮',first=True)),(3.38,top('bento','JPG\n是便當','打開就能吃','鐵路便當｜Marek Ślusarczyk (Tupungato)｜CC BY 3.0',(0,.0,1,1))),(7.57,N(veg)),(10.64,N(salt,'acc')),(14.26,demo(rd,ru,'RAW 拉亮','細節還在',1.8,.8,credit=R10)),(18.1,demo(rd,ju,'JPG 硬拉','色塊、雜訊跑出來',.9,.7,credit=R10,zoom=.5)),(21.74,N(rows('怎麼選',[('平常隨手拍','JPG 就很夠'),('光線很難','再開 RAW')],[.1,2.6]))),(27.0,demo(ju,ru,'你平常拍\n哪一種？','',0,1,'split',R10,'JPG 硬拉','RAW 拉亮'))]
K10=[(0,'RAW 跟 JPG，差在生菜跟便當','RAW vs JPG: groceries vs a lunch box.'),(3.5,'JPG 是便當，相機幫你煮好了','JPG is cooked for you by the camera.'),(6.3,'打開就能吃','Open and eat.'),(7.7,'RAW 是生菜，要自己洗，自己煮','RAW is raw veg. You wash, you cook.'),(10.76,'麻煩，可是鹹了淡了，都還能調','More work, but you can still adjust it.'),(14.38,'像這張拍得太暗','Take this dark shot.'),(15.97,'用 RAW 拉亮，細節還在','Brighten the RAW, detail stays.'),(18.23,'用 JPG 硬拉，就容易出現色塊跟雜訊','Push the JPG, and it falls apart.'),(21.87,'平常隨手拍，JPG 就很夠了','For everyday shots, JPG is plenty.'),(24.6,'光線很難的時候，再打開 RAW','Tricky light? Switch on RAW.'),(27.12,'你平常，是拍哪一種？','Which do you shoot?')]
EP={'b01':(B1,K1,31.8),'b02':(B2,K2,27.2),'b03':(B3,K3,27.2),'b04':(B4,K4,28.8),'b05':(B5,K5,30.3),'b06':(B6,K6,29.1),'b07':(B7,K7,27.4),'b08':(B8,K8,26.9),'b09':(B9,K9,24.6),'b10':(B10,K10,29.3)}
if __name__=='__main__':
    k=sys.argv[1];S,Cp,du=EP[k]
    if len(sys.argv)>2:render('jf',A,S,Cp,sys.argv[2],sys.argv[3],'JIMFRAME',du)
    else:
        render('jf',A,S,Cp,None,None,'JIMFRAME',du,stills=f'st{k}.jpg');a=cv2.imread(f'st{k}.jpg');cv2.imwrite(f'st{k}.jpg',np.hstack([cv2.resize(cv2.imread(f'st{k}.jpg0.png'),(300,533)),a])[:460])
