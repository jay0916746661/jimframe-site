"""@jimframe E03 新版（夜王＋兩個 ISO 起點）、H01 雙原生 ISO、H02 光圈快門 ISO：全部實拍影片＋真實照片"""
import sys;sys.path.insert(0,'/tmp/vv')
import jf10,rv
from jf10 import *
from rv import fframe,_fc,CK,low
from jf4 import *
import jf3
from jf3 import demo,bs,fx_,grain
from jf import top
_gy=np.arange(1920,dtype=np.float32)
SB=(1-.30*np.clip((420-_gy)/420,0,1)-.62*np.clip((_gy-820)/420,0,1))[:,None,None]
def vid(n,big='',sub='',ss=.5,draw=None,first=False,credit='',y=None,mx=160,gain=1.25,spd=1.):
    """滿版實拍，字壓在下三分之一"""
    def d(F,t,T,A):
        x=fframe(n,ss+t*spd);F[:,:,:3]=np.clip(x*(SB*min(1.05,_fc[n][5]*gain+.12)),0,255).astype(np.uint8);F[:,:,3]=255;g=CK(F);t2=t+(1 if first else 0)
        if big:
            k=big.count('\n');by,_=title(g,t2,big,64,y or (1110-k*150),950,mx)
            if sub:g.tx(sub,66,by+72,48,A,BK,a=ea((t2-.4)/.3),mw=940)
        if draw:draw(g,t,T,A)
        if credit:cred(g,credit,1452)
    d.clip=n;return d
def nums(L,foot=''):
    """[(小標, 大字, 起, 顏色)] 由上往下"""
    def f(g,t,T,A):
        n=len(L);y=470
        for i,(a,b,w,c) in enumerate(L):
            p=ea((t-w)/.3)
            if p>0:g.tx(a,64,y+i*330,60,CRM,BK,a=p);g.tx(b,64,y+i*330+200+(1-p)*30,210,A if c else CRM,AN if b.replace(',','').replace('/','').isdigit() else BK,a=p,mw=950)
        if foot:g.tx(foot,66,1452,30,CRM,TM,a=.75,mw=940)
    return f
GHC='Bautsch，2018｜CC0'
P37='華西街夜市｜Zairon｜CC BY-SA 4.0'
from jf2 import st,f1,u8,base as base_
def noisy(a,seed=1):
    def f():
        x=f1(base_('p37',.55,.45,1.25))*.92;r=np.random.default_rng(seed);h,w=x.shape[:2];n=r.normal(0,1,(h,w,3)).astype(np.float32);n=.55*n+.9*cv2.GaussianBlur(n,(0,0),1.1);return np.clip(x+n*a*(1.15-.6*x),0,1)
    return f
nA=fx_('nA',noisy(.17,1));nB=fx_('nB',noisy(.055,2));nC=fx_('nC',noisy(.10,3))
E3=[(0,top('p35','夜王','其實大多在講錄影','台北，入夜的市場｜lumoplank｜CC0',(0,.1,1,.95),h=1100,first=True)),
(1.95,vid('mx44069','講的大多\n是錄影','',ss=1)),
(4.36,top('s3a','只有\n1,200 萬畫素','Sony α7S III','Henry Söderlund，2020｜CC BY 2.0',(0,.1,1,1),h=1100)),
(8.68,top('s3f','全片幅','中間那一片就是','Sony α7S III｜昼落ち，2020｜CC BY-SA 4.0',(.27,0,1,1),h=1100)),
(10.98,ai('一樣大的一片',[(0,'many2',dict(z0=1.02,z1=1.03,dy=95)),(1.6,'few2',dict(z0=1.03,z1=1.08,dy=95))],[('格子多，每格小',540,490,76,'c',BK,.5,.1,1.6),('格子少，每格大',540,490,76,'a',BK,.5,1.8,4.1),('收到的光比較多',540,490,76,'a',BK,.5,4.3,0)],foot='示意，格數為比例簡化')),
(16.8,vid('mx4108','很多人\n不知道','',ss=3)),
(18.58,vid('mx44076','ISO 有\n兩個起點','',ss=1)),
(21.0,vid('mx34562',ss=0,draw=nums([('第一個起點','640',2.2,0),('第二個起點','12,800',3.5,1)],'S-Log3 錄影時｜Philip Bloom、CineD 等實測'))),
(26.0,demo(nA,nB,'12,800\n反而乾淨','',.6,1.2,'split','示範後製，雜訊為模擬｜原圖：'+P37,'ISO 10,000','ISO 12,800')),
(29.54,vid('mx2371','雙原生 ISO','大家這樣叫，Sony 官方沒有',ss=.5)),
(34.66,vid('mx4331','不一定\n越低越乾淨','',ss=1)),
(38.5,vid('mx1294','最高\n敢開多少？','留言告訴我',ss=0))]
K3=[(0,'有些相機，被叫做夜王','Some cameras are called night kings.'),(1.95,'講的大多是錄影，不是拍照','Mostly for video, not photos.'),(4.36,'像 Sony 這台 A7S 三代','Take the Sony A7S III:'),(6.66,'只有一千兩百萬畫素','just 12 megapixels.'),(8.68,'它的感光元件是全片幅','Its sensor is full frame.'),(10.98,'一樣大的一片，切成比較少格','Same size, fewer squares,'),(13.6,'每一格就比較大','so each one is bigger'),(15.1,'收到的光就比較多','and catches more light.'),(16.8,'還有一個，很多人不知道','And here’s what many people miss:'),(18.58,'它的 ISO，有兩個起點','its ISO has two starting points.'),(21.0,'用 S-Log3 錄影的時候','Recording in S-Log3,'),(22.88,'一個在六百四，一個在一萬兩千八','one is 640, the other 12,800.'),(26.0,'所以開到一萬兩千八','So at 12,800,'),(27.75,'雜訊反而比一萬還少','there’s less noise than at 10,000.'),(29.54,'很多人把這個，叫做雙原生 ISO','Many call this dual native ISO.'),(32.5,'不過 Sony 官方，沒有這樣叫','Sony itself doesn’t.'),(34.66,'所以晚上錄影','So for night video,'),(36.22,'ISO 不一定是越低越乾淨','a lower ISO isn’t always cleaner.'),(38.5,'你晚上錄影，最高敢開到多少？','How high do you dare to go?')]
DB='BLK'
def amp(g,t,T,A):
    """訊號和雜訊一起放大"""
    k=1+1.7*io((t-.6)/2.4);q=g.c;import math as m
    for j,(c,al,n) in enumerate(((CRM,1,0),(A,.95,1))):
        P=[]
        for i in range(120):
            x=60+i*8;y=560-62*k*m.sin(i*.105+t*2.2)*(1 if not n else 1)
            if n:y+=13*k*(m.sin(i*3.1+t*17)+m.sin(i*5.7+t*29))
            P.append((x,y))
        if not n:g.line(P,(0,0,0),20,.35)
        g.line(P,c if n else CRM,5 if n else 12,al if n else .55)
def two(g,t,T,A):
    """兩條電路：亮的／暗的"""
    for i,(lab,sub_,w,c) in enumerate((('亮的地方','第一條電路',.15,CRM),('暗的地方','第二條電路',1.5,A))):
        p=io((t-w)/.7);y=640+i*300
        if p<=0:continue
        P=[(64,y),(330,y),(400,y-70),(690,y-70),(760,y),(1016,y)];L=[];tot=0
        seg=[((a[0]-b[0])**2+(a[1]-b[1])**2)**.5 for a,b in zip(P,P[1:])];d=sum(seg)*p;L=[P[0]]
        for a,b,l in zip(P,P[1:],seg):
            if d<=0:break
            u=min(1,d/l);L.append((a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u));d-=l
        g.line(L,(0,0,0),30,.4);g.line(L,c,12)
        for m_ in range(3):
            u=((t*.55+m_/3)%1)
            if p>=1:x=64+952*u;yy=y if x<330 or x>760 else (y-70 if 400<x<690 else (y-(x-330) if x<=400 else y-70+(x-690)));g.dot(x,yy,15,(1,1,1))
        g.tx(lab,64,y-52 if i==0 else y-52,78,c,BK,a=p);g.tx(sub_,1016,y+72,44,CRM,BK,al=1,a=p*.9)
def gear(g,t,T,A):pass
H1=[(0,vid('mx41160','ISO 開高\n一定比較髒？','',ss=0,first=True)),
(3.2,vid('mx41282','不一定','',ss=2,mx=230)),
(3.72,vid('mx34408','ISO 調高\n＝放大訊號','',ss=1)),
(7.86,vid('mx44054','雜訊\n也一起放大','',ss=0,draw=amp)),
(11.18,demo(nB,nA,'越高\n顆粒越多','',.4,1.2,'wipe','示範後製，雜訊為模擬｜原圖：'+P37)),
(13.34,top('gh5s','有些相機\n不一樣','','Panasonic LUMIX GH5S｜'+GHC,(.0,.12,1,1),h=1100)),
(14.94,vid('mx44051',ss=0,draw=two,gain=.95)),
(20.76,vid('mx2378','雙原生 ISO','兩個 ISO 起點',ss=1)),
(23.48,vid('mx2377',ss=1,draw=nums([('VariCam 35　起點一','800',2.6,0),('起點二','5,000',3.7,1)],'Panasonic 官方資料；畫面為示意，非 VariCam'),gain=1.)),
(28.58,demo(nA,nB,'5,000\n跟 800 差不多','',.3,1.0,'wipe','示範後製，雜訊為模擬｜原圖：'+P37,'一般相機','切到第二個')),
(31.46,vid('mx2026','像換檔','不是一直踩油門',ss=.3,mx=230)),
(34.36,vid('mx50989','不要停在\n4,000','',ss=0)),
(37.08,vid('mx50990','直接切\n5,000','反而比較乾淨',ss=0)),
(39.7,top('gh5s3','這台也有','GH5S：400 和 2,500','Panasonic LUMIX GH5S｜'+GHC,(.0,.1,1,1),h=1100)),
(40.94,vid('mx50635','你的相機\n有幾個起點？','留言告訴我',ss=1))]
KH1=[(0,'ISO 開高，畫面就一定比較髒嗎？','Does high ISO always mean a dirty image?'),(3.2,'不一定','Not always.'),(3.72,'一般的相機，ISO 調高，就是把訊號放大','Normally, raising ISO amplifies the signal.'),(7.86,'可是放大的時候','But as you amplify,'),(9.2,'雜訊也會一起變明顯','noise shows up too.'),(11.18,'所以越高，顆粒越多','Higher means grainier.'),(13.34,'有些相機不一樣','Some cameras are different.'),(14.94,'它的感光元件後面，有兩條電路','Behind the sensor are two circuits:'),(17.68,'一條給亮的地方，一條給暗的地方','one for bright scenes, one for dark.'),(20.76,'這個就叫雙原生 ISO','That’s dual native ISO.'),(23.48,'像 Panasonic 的電影機 VariCam','Panasonic’s VariCam cinema camera'),(25.82,'兩個起點，一個是八百，一個是五千','has two starting points: 800 and 5,000.'),(28.58,'切到五千，雜訊跟八百差不多','At 5,000, noise is close to 800.'),(31.46,'有點像開車換檔，不是一直踩油門','It’s shifting gears, not flooring it.'),(34.36,'所以光不夠的時候，不要停在四千','So in low light, don’t stop at 4,000.'),(37.08,'直接切到五千，反而比較乾淨','Go to 5,000. It’s cleaner.'),(39.7,'不是每一台都有','Not every camera has it.'),(40.94,'先查一下，你的相機有幾個起點？','How many does yours have?')]
H2=[(0,vid('mx34408','光圈、快門\nISO 差在哪？','',ss=1,first=True)),
(1.98,vid('mx2371','都能讓照片\n變亮','',ss=1)),
(4.1,vid('mx41282','為什麼\n要分三個？','',ss=2)),
(6.2,vid('mx50635','代價\n不一樣','',ss=1,mx=200)),
(8.9,vid('mx2374','光圈開大','背景變糊',ss=2.0,gain=1.6)),
(11.18,vid('mx43935','拍人、拍咖啡\n先調光圈','想讓主角跳出來',ss=0)),
(15.32,vid('dslow','快門放慢\n會動的就糊','',ss=0,credit='用實拍影片疊格，模擬慢快門')),
(18.22,vid('dfast','先顧快門','從 1/500 秒開始試',ss=2.5,mx=200)),
(23.14,vid('tr1','車燈變成線','放慢到好幾秒，相機要放穩',ss=0,gain=1.5,credit='用實拍影片疊格，模擬長曝光')),
(27.62,vid('nz1','ISO 開高\n顆粒變多','',ss=0,credit='顆粒為後製模擬')),
(29.94,vid('mx2482','所以\n最後才調','',ss=1)),
(31.66,vid('mx4331','還是太暗\n再加它','',ss=1)),
(35.1,vid('mx1247','記一句話','',ss=1,mx=200)),
(36.44,vid('mx4992','不會動\n先看光圈','',ss=0)),
(38.42,vid('mx51314','會動\n先看快門','',ss=1)),
(40.3,vid('nz1','太暗\n才加 ISO','',ss=4)),
(42.64,vid('mx44076','最常忘記\n哪一個？','留言告訴我',ss=1))]
KH2=[(0,'光圈、快門、ISO','Aperture, shutter, ISO:'),(1.98,'三個都能讓照片變亮','all three brighten a photo.'),(4.1,'那為什麼要分三個？','So why three?'),(6.2,'因為每一個，要付出的代價都不一樣','Because each one costs you something.'),(8.9,'光圈開大，背景會變糊','Open the aperture: the background blurs.'),(11.18,'拍人、拍咖啡','For people or coffee,'),(12.82,'想讓主角跳出來，先調它','start here to make them pop.'),(15.32,'快門放慢，會動的東西會糊掉','Slow the shutter: movement blurs.'),(18.22,'拍小孩、拍跳舞','For kids or dancing,'),(19.88,'先顧快門，可以從五百分之一秒開始試','shutter first. Try 1/500 s.'),(23.14,'想把車燈拍成一條線','Want light trails?'),(25.24,'就反過來，放慢到好幾秒','Go the other way: several seconds.'),(27.62,'ISO 開高，顆粒會變多','Raise ISO: more grain.'),(29.94,'所以它最後才調','So it comes last.'),(31.66,'前面兩個都到底了','When the other two are maxed out'),(33.28,'還是太暗，再加它','and it’s still dark, add ISO.'),(35.1,'記一句話就好','Just remember:'),(36.44,'不會動的，先看光圈','still subject, aperture first.'),(38.42,'會動的，先看快門','Moving subject, shutter first.'),(40.3,'還是太暗，才加 ISO','Still too dark? Then ISO.'),(42.64,'你最常忘記調的，是哪一個？','Which one do you forget most?')]
EP={'e03':(E3,K3,41.8),'h01':(H1,KH1,44.3),'h02':(H2,KH2,45.5)}
if __name__=='__main__':
    k=sys.argv[1];S,Cp,du=EP[k]
    if len(sys.argv)>2:render('jf',A,S,Cp,sys.argv[2],sys.argv[3],'JIMFRAME',du)
    else:render('jf',A,S,Cp,None,None,'JIMFRAME',du,stills=f'/tmp/st/{k}n.jpg')
