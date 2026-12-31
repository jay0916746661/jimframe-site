"""@jimframe 試驗片 E01 E02 E06（看懂相機系列）"""
import sys;sys.path.insert(0,'/tmp/vv')
import jf3
from jf3 import *
big=jf3.big
TW=[(121.54,25.29),(121.95,25.10),(122.0,25.0),(121.85,24.85),(121.87,24.55),(121.65,24.1),(121.6,23.85),(121.5,23.4),(121.3,23.0),(121.05,22.7),(120.9,22.4),(120.86,21.92),(120.72,21.93),(120.66,22.3),(120.35,22.5),(120.25,22.7),(120.05,23.05),(120.1,23.4),(120.17,23.75),(120.4,24.1),(120.6,24.45),(120.85,24.75),(121.0,25.0),(121.25,25.13),(121.45,25.25)]
RD=[(121.52,25.07),(121.37,25.06),(121.24,24.97),(121.0,24.8),(120.82,24.5),(120.65,24.2),(120.52,24.07),(120.47,23.77),(120.4,23.5),(120.3,23.3),(120.25,23.0)]
def pt(p):return 330+(p[0]-121)*255+130,505+(25.3-p[1])*255
def tmap(end,hd,km,lab,t0,d,foot):
    def f(g,t,T,A):
        title(g,t+.1,hd,64,390,950,150);q=g.c;L=[pt(p) for p in TW];n=len(L);m=lambda i:((L[i%n][0]+L[(i+1)%n][0])/2,(L[i%n][1]+L[(i+1)%n][1])/2)
        q.new_path();q.move_to(*m(-1))
        for i in range(n):
            a,b=m(i-1),m(i);c=L[i];q.curve_to(a[0]+(c[0]-a[0])*2/3,a[1]+(c[1]-a[1])*2/3,b[0]+(c[0]-b[0])*2/3,b[1]+(c[1]-b[1])*2/3,*b)
        q.close_path();g.col(CRM,.22);q.fill()
        R=[pt(p) for p in RD[:end+1]];S=[M.dist(R[i],R[i+1]) for i in range(len(R)-1)];k=cl((t-t0)/d);left=sum(S)*k;P=[R[0]]
        for i,s in enumerate(S):
            u=min(1,left/s);P.append((R[i][0]+(R[i+1][0]-R[i][0])*u,R[i][1]+(R[i+1][1]-R[i][1])*u));left-=s
            if left<=0:break
        g.line(P,A,20);h=P[-1];g.dot(*h,26+9*M.sin(t*18),CRM,.35);g.dot(*h,20,CRM);x,y=R[0];g.dot(x,y,18,A);g.tx('台北',x+36,y+8,62,CRM,BK)
        x,y=R[-1];p=ea((t-t0-d)/.25);g.ring(x,y,34+40*(1-p),A,10,p);g.tx(lab,x-50,y+24,66,A,BK,al=1,a=p)
        g.tx(str(int(round(km*k))),1010,1120,210,A,AN,al=1);g.tx('公里',1010,1215,72,CRM,BK,al=1);g.tx(foot,1016,1440,34,CRM,TM,al=1,a=.75,mw=950)
    return f
def div(g,t,T,A):
    title(g,t+.1,'光，一秒跑',64,390,950,170,INK);p=ea((t-1.7)/.3);k=ea((t-3.5)/.3);g.tx('30 萬',540,790,330,INK,BK,al=.5,a=p,mw=900);g.tx('公里',540,900,72,INK,BK,al=.5,a=p)
    g.tx('÷ 1000',540,1060,110,INK,BK,al=.5,a=k);k=ea((t-4.4)/.3);g.rect(64,1130,952,250,INK,k,20);g.tx('≈ 300 公里',540,1310,150,A,BK,al=.5,a=k,mw=880)
E1=[(0,top('p39','快門一按\n光到台南','千分之一秒，從台北出發','Jay Wennington，Unsplash｜CC0',(.1,0,1,1),first=True)),(3.2,N(big('1/1000','秒','相機上的'),'acc')),(6.45,note('眨眼\n都來不及','',mx=230,y=800)),(9.25,N(div,'acc')),(14.97,N(tmap(10,'差不多這麼遠',299,'台南',.9,2.9,'國道一號里程，台北到大灣交流道，路線為示意'))),(19.43,N(big('1/8000','秒','再快一點'),'acc')),(22.3,N(tmap(2,'還是很遠',37,'中壢',.5,1.7,'國道一號里程，台北到中壢交流道，路線為示意'))),(26.55,top('p31','你覺得很快\n光已經走遠','','台北，雨夜｜Meriboo｜CC0',(0,.05,1,1))),(30.95,top('p36','光跑到\n哪裡了？','下次按快門，猜猜看','台北館前路｜Stck w，2018｜CC BY-SA 4.0',(0,.2,1,.85)))]
K1=[(0,'千分之一秒，光可以從台北，跑到台南','In 1/1000 s, light goes from Taipei to Tainan.'),(3.35,'相機上寫的一千分之一，就是這麼短','That’s how short 1/1000 on your camera is,'),(6.6,'短到你連眨眼都來不及','too short to even blink.'),(9.4,'可是光，一秒可以跑將近三十萬公里','But light covers nearly 300,000 km a second.'),(12.62,'除以一千，還有三百公里','Divide by 1,000: still 300 km.'),(15.12,'差不多就是，從台北上國道一號','That’s about the freeway from Taipei'),(17.85,'一路開到台南','all the way to Tainan.'),(19.58,'那再快一點，八千分之一秒呢？','What about 1/8000?'),(22.45,'光還是跑了三十七公里','Light still travels 37 km,'),(24.6,'從台北，到中壢','from Taipei to Zhongli.'),(26.7,'所以你覺得很快的那一下','So what feels instant to you'),(28.3,'對光來說，已經走了很遠','is already a long trip for light.'),(31.1,'下次按快門的時候，猜猜看','Next time you press the shutter, guess:'),(33.1,'光跑到哪裡了？','where did the light get to?')]
# ── E02
SZ=[('手機',9.8,7.4,'9.8 mm','1 倍'),('半片幅',23.5,15.7,'23.5 mm','約 5 倍'),('全片幅',36,24,'36 mm','約 12 倍')]
def size(g,t,T,A):
    title(g,t+.1,'照比例畫',64,390,950,150);z=25.5;y1=1230
    for (n,w,h,mm,b),w_,c in reversed(list(zip(SZ,(0.1,4.25,99),(A,CRM,CRM)))):
        p=ea((t-w_)/.35);W_,H_=w*z,h*z
        if n=='全片幅':continue
        g.rect(64,y1-H_*p,W_,H_*p,c,.95 if n=='手機' else .8,8)
    p=ea((t-.1)/.35);g.tx('手機',64+125,y1-70,84,INK,BK,al=.5,a=p,mw=220);g.tx('9.8 mm',64+125,y1-18,46,INK,TM,al=.5,a=ea((t-2.6)/.3))
    p=ea((t-4.25)/.35);g.tx('半片幅',64+590,y1-300,100,INK,BK,al=.5,a=p,mw=330) if False else g.tx('半片幅',64+580,y1-290,96,INK,BK,al=1,a=p);g.tx('23.5 mm',64+580,y1-220,50,INK,TM,al=1,a=p)
    p=ea((t-6.3)/.3);g.tx('約 5 倍',1016,y1-90,112,A,BK,al=1,a=p,mw=310);g.tx('面積',1016,y1-215,60,CRM,BK,al=1,a=p)
    g.tx('手機：Samsung GN1（由畫素間距推算）｜半片幅：Nikon Z50II',1016,1440,34,CRM,TM,al=1,a=.75,mw=950)
def twelve(g,t,T,A):
    title(g,t+.1,'全片幅',64,390,950,190);z=952/36;y=490;k=int(max(0,(t-1.7)/.16)+(1 if t>1.7 else 0));p=ea((t-.05)/.3);g.rect(64,y,952*p,24*z,CRM,.8,8)
    for i in range(12):
        r,c=divmod(i,4)
        if i<k:g.rect(64+c*238+5,y+r*8*z+5,228,8*z-10,A,1,8);g.tx(str(i+1),64+c*238+119,y+r*8*z+140,100,INK,AN,al=.5)
    g.tx('36 mm',540,1200,64,CRM,BK,al=.5,a=p);g.tx('一格＝一片手機元件的面積',540,1320,62,A,BK,al=.5,a=ea((t-2)/.3),mw=950);g.tx('36×24 mm ÷ 72 mm²，約 12 倍',1016,1440,34,CRM,TM,al=1,a=.75)
def rain(g,t,T,A):
    title(g,t+.1,'同樣的光',64,390,950,190);r=np.random.default_rng(4);yb=1180
    for x,w,n in((110,150,'手機'),(400,560,'全片幅')):
        h=w*.67;g.rect(x,yb-h*0-24,w,34,A,1,8);g.tx(n,x+w/2,yb+100,74,CRM,BK,al=.5)
    for i in range(130):
        x=r.uniform(70,1010);v=r.uniform(520,760);y=470+(r.uniform(0,690)+v*t)%690;hit=110<x<260 or 400<x<960;g.line([(x,y),(x,y+30)],A if hit else CRM,7,.95 if hit else .22)
    n=cl((t-.8)/(T-1.2));g.tx('越大片，收到越多',540,1400,66,A,BK,al=.5,a=ea((t-2.1)/.3))
E2=[(0,top('p05','裡面這片\n差了 12 倍','手機，跟全片幅相機','示意：全片幅與小型相機｜根川孝太郎｜CC BY-SA 4.0',(0,0,1,1),first=True)),(4.25,top('p02','它叫\n感光元件','光進來，就落在它上面','Canon EOS RP｜Islander61｜CC BY-SA 4.0',(.1,.05,.95,1))),(8.6,N(size)),(16.7,N(twelve)),(21.45,N(rain)),(26.42,top('p32','晚上拍\n比較吃香','','台北，雨後的夜市｜lumoplank｜CC0',(0,0,1,1))),(29.1,top('p08','但是\n比較重','相機跟鏡頭，通常也比較大','Sony α7S III｜Henry Söderlund｜CC BY 2.0',(.12,.08,.9,.95))),(33.55,top('p03b','看畫素\n還是看這片？','留言告訴我','Sony 感光元件，CP+ 2014｜456 Photo｜CC BY 2.0',(0,0,1,1)))]
K2=[(0,'手機跟全片幅相機','Between a phone and a full-frame camera,'),(1.75,'裡面有一片東西，差了十二倍','one part inside differs 12 times.'),(4.4,'那一片叫感光元件','It’s called the image sensor.'),(6.56,'光進來，就落在它上面','Light comes in and lands on it.'),(8.72,'拿一顆三星的手機元件來比','Take one Samsung phone sensor:'),(11.22,'寬度不到一公分','under 1 cm wide.'),(12.88,'半片幅，兩公分多','APS-C is over 2 cm,'),(14.94,'面積大概是它的五倍','about 5 times the area.'),(16.82,'全片幅，將近三點六公分','Full frame is about 3.6 cm,'),(19.72,'面積是它的十二倍','12 times the area.'),(21.58,'光圈跟快門都一樣的時候','At the same aperture and shutter speed,'),(23.68,'這一片越大，收到的光就越多','a bigger sensor collects more light.'),(26.54,'所以晚上拍，大片的比較吃香','So at night, bigger has the edge.'),(29.24,'但是大片的，相機跟鏡頭','But the camera and lenses'),(31.8,'通常也比較大、比較重','are usually bigger and heavier.'),(33.66,'買相機的時候，你先看畫素','Buying a camera, do you check megapixels'),(36.04,'還是先看這一片？','or this first?')]
# ── E06
def drop(g,t,T,A):
    title(g,t+.1,'不能換鏡頭的相機',64,390,950,130);g.tx('全球一年出貨',64,470,46,CRM,TM,a=.8);b=1230
    for i,(y_,v,w,s) in enumerate((('2010',10858,2.2,'1.09 億台'),('2025',244,7.0,'244 萬台'))):
        p=io((t-w)/.9);h=v/10858*600*p;x=110+i*470;g.rect(x,b-h,380,max(3,h),A if i else CRM,1 if t>w-.1 else 0,8);g.tx(s,x+190,b-h-28,92,A if i else CRM,BK,al=.5,a=ea((t-w-.1)/.3),mw=400);g.tx(y_,x+190,b+90,84,CRM,AN,al=.5,a=ea((t-(.1 if i==0 else 5.0))/.3))
    g.tx('CIPA 統計',1016,1440,34,CRM,TM,al=1,a=.75)
E6=[(0,top('ix2','手機取代\n相機了嗎？','','Canon IXUS 950 IS｜Gerolsteiner91｜CC BY-SA 2.5',(0,0,1,1),first=True)),(2.1,note('一大半\n已經換了','',mx=230,y=800)),(4.95,top('p26','2007\n1 月 9 日','第一代 iPhone，發表當天的現場','ArnoldReinhold｜CC BY-SA 4.0',(.1,0,.9,1))),(8.5,N(big('20 年','到今天，剛好','',mx=400),'acc')),(10.8,N(drop)),(19.2,note('少了\n9 成 8','十五年之間',mx=290,y=720)),(20.55,top('p12','能換鏡頭的\n還有 700 萬台','2025 年，全球出貨','Sony α7R V｜Henry Söderlund｜CC BY 2.0',(.15,.1,.9,1))),(25.0,top('ip6','隨手拍\n歸手機','','第一代 iPhone｜Andrew，2008｜CC BY-SA 2.0',(0,.05,1,.75))),(27.15,top('p38','這些\n還是相機','拍鳥、拍比賽、拍婚禮','示意：音樂節的攝影師｜DanielPenfield，2018｜CC BY-SA 4.0',(0,.0,1,.62))),(31.2,top('ix7','小相機\n又回來了','2024、2025，出貨連兩年增加','Canon IXUS 100 IS｜BenGrantham｜CC BY 2.0',(.18,.05,.88,1))),(34.15,top('ix6','上次帶相機\n是什麼時候？','留言告訴我','Canon IXUS 100 IS｜BenGrantham｜CC BY 2.0',(.2,.05,.9,1)))]
K6=[(0,'手機什麼時候會取代相機？','When will phones replace cameras?'),(2.2,'其實，已經取代一大半了','They already have, mostly.'),(5.06,'二〇〇七年一月九號，第一代 iPhone 發表','The first iPhone was unveiled January 9, 2007.'),(8.62,'到今天，剛好二十年','Exactly 20 years ago today.'),(10.92,'二〇一〇年，不能換鏡頭的相機','In 2010, fixed-lens cameras'),(13.65,'全世界出貨一億多台','shipped over 100 million units.'),(15.8,'到了二〇二五年，剩下兩百四十幾萬台','By 2025, about 2.4 million.'),(19.32,'少了九成八','Down 98%.'),(20.66,'可是，能換鏡頭的相機','But interchangeable-lens cameras'),(23.0,'同一年還有七百萬台','still shipped 7 million that year.'),(25.1,'隨手拍，手機接走了','Phones took over snapshots.'),(27.26,'拍鳥、拍比賽、拍婚禮','For birds, sports, weddings,'),(29.64,'很多人還是拿相機','many still use a camera.'),(31.3,'而且這兩年，小相機又賣得比較好了','And small cameras are selling better again.'),(34.26,'你上一次特地帶相機出門','When did you last take a camera out'),(36.55,'是什麼時候？','on purpose?')]
EP={'e01':(E1,K1,35.2),'e02':(E2,K2,38.2),'e06':(E6,K6,38.4)}
if __name__=='__main__':
    k=sys.argv[1];S,Cp,du=EP[k]
    if len(sys.argv)>2:render('jf',A,S,Cp,sys.argv[2],sys.argv[3],'JIMFRAME',du)
    else:
        render('jf',A,S,Cp,None,None,'JIMFRAME',du,stills=f'st{k}.jpg')
