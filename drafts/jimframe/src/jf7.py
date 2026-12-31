"""@jimframe E01–E09、F01 F02：數據段改 3D（three.js 算圖，tools 見 drafts/jimframe/src/3d）"""
import sys;sys.path.insert(0,'/tmp/vv')
import jf6
from jf6 import *
from jf5 import vf_,_v
big=jf3.big
def d3(n,hd,foot='',ss=0):
    def d(F,t,T,A):
        bg(F,INK);x=vf_('d3_'+n,t+ss)
        m=np.minimum(1,np.minimum(np.arange(790)/60.,(789-np.arange(790))/20.))[:,None,None];b0=F[405:1195,:,:3].astype(np.float32);F[405:1195,:,:3]=(x[:,:1080]*m+b0*(1-m)).astype(np.uint8);g=C(F);title(g,t+.1,hd,64,390,950,150)
        if foot:g.tx(foot,1016,1412,32,CRM,TM,al=1,a=.7,mw=950)
    d.n=1;return d
if 1:
    p,q=cv2.imread('/tmp/vv/s/p09.jpg'),cv2.imread('/tmp/vv/s/p23.jpg')
    def cr(a,x0,x1,y0):w=x1-x0;h=int(w*465/1080);return cv2.resize(a[y0:y0+h,x0:x1],(1080,465),interpolation=cv2.INTER_AREA)
    # 上 FX3、下 FX30
    two_=np.vstack([cr(p,230,1690,250),cr(q,230,1690,230)]);two_[463:467]=(210,232,243);cv2.imwrite('/tmp/vv/s/two.jpg',two_)
E1=[s for s in jf6.E1];E1[4]=(14.97,d3('tw1','差不多這麼遠','國道一號里程，台北到大灣交流道，路線為示意'));E1[6]=(22.3,d3('tw2','還是很遠','國道一號里程，台北到中壢交流道，路線為示意'))
E2=[s for s in jf6.E2];E2[2:4]=[(8.6,d3('slab','照比例排排看','手機：Samsung GN1，由畫素間距推算｜半片幅：Nikon Z50II'))]
E6=[s for s in jf6.E6];E6[4]=(10.8,d3('cams','不能換鏡頭的相機','全球一年出貨，CIPA 統計'))
HS='Henry Söderlund｜CC BY 2.0'
def ap(g,t,T,A):
    title(g,t+.1,'光圈，光多一倍',64,390,950,150)
    for x,r,n,w in((290,140,'f/4',.05),(780,198,'f/2.8',1.1)):
        p=ea((t-w)/.35);g.dot(x,820,235,CRM,.14);g.dot(x,820,r*p,A if r>150 else CRM);g.tx(n,x,1190,110,A if r>150 else CRM,AN,al=.5,a=p)
    g.tx('洞的面積差一倍',540,1340,60,CRM,TM,al=.5,a=ea((t-1.8)/.3))
E3=[(0,top('p35','夜王\n畫素反而低','','台北，入夜的市場｜lumoplank｜CC0',(0,.1,1,.95),first=True)),(3.97,top('p07','只有\n1,200 萬畫素','Sony α7S III','昼落ち，2020｜CC BY-SA 4.0',(.05,0,1,1))),(8.7,note('手機的數字\n還比較高','',mx=200,y=780)),(11.05,top('a75a','可是這片\n是全片幅','','示意：Sony α7 V｜Zachariah Chou｜CC BY-SA 4.0',(.12,.05,.95,1))),(14.75,d3('wells','一樣大的一片','示意，格子數為比例簡化')),(23.15,note('拍照的話\n沒差那麼多','照片縮小來看的時候',mx=200,y=720)),(27.85,top('p33','先看\n元件多大','','饒河街夜市｜Felix Filnkoessl，2017｜CC BY-SA 2.0',(0,0,1,1))),(30.9,top('apert','再看\n光圈','','鏡頭裡的光圈葉片｜D-Kuru｜CC BY-SA 4.0',(0,.05,1,.95))),(32.8,N(ap)),(36.3,top('p37','雜訊\n還是手震？','你最怕哪個','華西街夜市｜Zairon｜CC BY-SA 4.0',(.1,0,.95,1)))]
K3=[(0,'有些相機被叫做夜王','Some cameras are called night kings,'),(1.8,'但是它的畫素，反而很低','yet they have fewer megapixels.'),(4.05,'像 Sony 這台 A7S 三代','Take the Sony A7S III:'),(6.58,'只有一千兩百萬畫素','just 12 megapixels.'),(8.8,'很多手機的數字，都比它高','Many phones claim more.'),(11.1,'可是它裡面那一片感光元件，是全片幅','But its sensor is full frame.'),(14.8,'一樣大的一片，切成比較少格','Same size, fewer squares,'),(16.84,'每一格就比較大','so each one is bigger.'),(18.28,'一格越大，收到的光就越多','A bigger square catches more light.'),(20.88,'晚上錄影的時候，特別有用','Great for video at night.'),(23.25,'不過如果是拍照，再把照片縮小來看','For photos viewed small, though,'),(26.46,'差別就沒那麼大了','the gap shrinks.'),(27.95,'所以想拍夜景，先看感光元件多大','For night shots, check sensor size first,'),(30.95,'再看鏡頭的光圈','then the lens aperture.'),(32.88,'光圈從四，開到二點八','From f/4 to f/2.8,'),(34.8,'進來的光就多一倍','you get twice the light.'),(36.4,'你晚上拍照，最怕雜訊，還是手震？','At night, which is worse: noise or shake?')]
def mp(g,t,T,A):
    title(g,t+.1,'畫素差 5 倍',64,390,950,150);n=int(max(0,(t-3.2)/.035))
    for i in range(61):
        r,c=divmod(i,9);x=430+c*66;y=520+r*66
        if i<n:g.rect(x,y,58,58,CRM,.9,6)
    m=int(max(0,(t-.3)/.06))
    for i in range(12):
        r,c=divmod(i,4);x=64+c*66;y=520+r*66
        if i<m:g.rect(x,y,58,58,A,1,6)
    g.tx('FX3',64,1090,90,A,AN,a=ea((t-.2)/.3));g.tx('1,200 萬',64,1180,62,A,BK,a=ea((t-.2)/.3));p=ea((t-3.1)/.3);g.tx('A7R V',430,1090,90,CRM,AN,a=p);g.tx('6,100 萬',430,1180,62,CRM,BK,a=p);g.tx('一格＝100 萬畫素',64,1330,48,CRM,TM,a=.8)
E4=[(0,top('p09','相機裡面\n有電風扇','','Sony FX3｜'+HS,(.12,.1,.88,.95),first=True)),(2.4,d3('fan','真的有','示意模型，位置為簡化')),(8.5,d3('stack','拍照跟錄影','示意動畫')),(14.45,note('太熱\n就會關機','',mx=230,y=800)),(17.05,top('p10','錄影用的\n先顧散熱','還有可以錄多久','Sony FX3｜TurnOnTheNight，2025｜CC BY-SA 4.0',(0,0,1,1))),(21.2,top('p13','拍照用的\n先顧畫素','','Sony α7R V｜PantheraLeo1359531｜CC BY 4.0',(.05,.05,.95,1))),(24.25,N(mp)),(31.5,top('p14','看你\n要拍什麼','','Panasonic LUMIX S5II｜'+HS,(.1,.05,.95,.95))),(35.1,top('a7cb','拍照、錄影\n各佔幾成？','留言告訴我','Sony α7C II｜'+HS,(.1,.1,.95,1)))]
K4=[(0,'有些相機裡面，真的有裝電風扇','Some cameras really have a fan inside.'),(2.5,'像 Sony 的 FX3，就有一台','The Sony FX3 is one.'),(5.45,'為什麼要裝？','Why?'),(6.6,'因為錄影會很燙','Because video runs hot.'),(8.6,'拍照，按一下就結束了','A photo is one click and done.'),(10.42,'錄影，一秒可能要處理六十張','Video can mean 60 frames a second,'),(13.02,'而且一直不能停','nonstop.'),(14.55,'太熱的話，相機會自己關機','Too hot, and it shuts itself off.'),(17.1,'所以錄影用的相機，會先顧散熱','So video cameras put cooling first,'),(19.98,'顧可以錄多久','and recording time.'),(21.3,'拍照用的相機，常常會先顧畫素','Photo cameras often put pixels first.'),(24.35,'FX3 拍照是一千兩百萬畫素','The FX3 shoots 12-megapixel photos.'),(27.44,'同一家的 A7R 五代，六千一百萬','Sony’s own A7R V: 61.'),(30.48,'差了五倍','Five times more.'),(31.6,'所以不是哪一台比較好','So neither is better.'),(33.56,'是你要拿來拍什麼','It’s about what you shoot.'),(35.2,'你買相機，拍照跟錄影，各佔幾成？','What’s your photo-to-video split?')]
E9=[(0,top('shin1','日本第一名\n是 Kodak','賣最好的小相機','示意：新宿的相機店｜Dick Thomas Johnson｜CC BY 2.0',(0,.05,1,.75),first=True)),(5.15,note('2025\n實際賣掉的','不是評審打分數',mx=230,y=720)),(8.4,d3('podium','小相機排行','BCN AWARD 2026，固定鏡頭相機')),(18.9,note('喜歡攝影\n的人呢？','',mx=230,y=800)),(21.55,top('mapc','東京\nMap Camera','一家很有名的相機店','示意：新宿｜Basile Morin｜CC BY-SA 4.0',(.1,.05,.95,1))),(25.1,top('a75b','9 個月\n8 次第一','Sony α7 V，新機每月排行','Zachariah Chou｜CC BY-SA 4.0',(.1,.05,.95,1))),(29.5,top('a7ca','二手第一\n常常是它','Sony α7C II','昼落ち，2023｜CC0',(0,0,1,1))),(33.2,note('先看\n是誰在買','',mx=290,y=800)),(36.55,top('shin0','你那台\n有上榜嗎？','留言告訴我','新宿｜Dick Thomas Johnson｜CC BY 2.0',(0,0,1,1)))]
K9=[(0,'日本賣最好的小相機','Japan’s best-selling compact camera'),(1.7,'不是 Sony，也不是 Canon','isn’t Sony, and isn’t Canon.'),(3.6,'是 Kodak','It’s Kodak.'),(5.25,'這是二〇二五年','These are 2025 figures:'),(6.9,'日本店家實際賣掉的數量','units actually sold in Japanese stores.'),(8.5,'小相機這一類','Among compacts,'),(9.92,'Kodak 拿了百分之二十四，第一名','Kodak took first with 24%.'),(12.58,'第二名是 Fujifilm','Fujifilm came second.'),(14.68,'裡面大概有六成，是可以印照片的','About 60% of that was one that prints:'),(17.16,'instax mini Evo','the instax mini Evo.'),(19.0,'那喜歡攝影的人，都買什麼？','So what do photo lovers buy?'),(21.65,'東京有一家很有名的相機店','There’s a famous camera shop in Tokyo,'),(23.6,'叫 Map Camera','Map Camera.'),(25.2,'Sony A7 五代，上市九個月','In nine months, the Sony A7 V'),(27.58,'就拿了八次新機第一名','topped its new-camera chart eight times.'),(29.6,'二手第一名','Its used-camera No. 1'),(30.84,'常常是同一家的 A7C 二代','is often Sony’s A7C II.'),(33.3,'所以看排行榜之前，先看是誰在買','So before trusting a chart, see who’s buying.'),(36.65,'你手上那台，有上榜嗎？','Did yours make the list?')]
def rr(g,t,T,A):
    title(g,t+.1,'差在這裡',64,390,950,170,INK);w=g.tw('A7',AN,430);x=540-(w+190)/2;g.tx('A7',x,980,430,INK,AN);p=ea((t-1.3)/.25);z=230*(1.6-.6*p);g.tx('R',x+w+20,980,z,hx('#D8432F'),AN,a=p)
F1=[(0,top('two','這兩台\n差在哪？','上面 FX3，下面 FX30','Sony FX3、FX30｜'+HS+'（拼接）',(0,0,1,1),first=True)),(2.9,d3('twin1','外面一樣')),(7.2,note('貴在\n看不到的地方','',mx=230,y=800)),(10.35,d3('twin2','裡面不一樣','示意模型')),(14.4,top('a71','2013\n第一代 A7','','Jürgen Matern｜CC BY-SA 3.0',(.05,0,.95,1))),(19.45,N(rr,'acc')),(22.6,note('外殼共用\n比較省','有評論這樣分析',mx=230,y=720)),(26.35,top('fxb','先不要\n急著羨慕','搞不好，是便宜的那一台','Sony FX30｜Solomon203｜CC BY-SA 4.0',(0,.05,1,.95))),(32.0,top('fxc','貴的那台\n要不一樣嗎？','留言告訴我','Sony FX30 背面｜Macflies｜CC BY-SA 4.0',(.05,0,.95,1)))]
KF1=[(0,'這兩台 Sony 相機，長得幾乎一模一樣','These two Sony cameras look nearly identical.'),(3.0,'可是一台一千八百美金','One was $1,799.'),(5.2,'另外一台，三千九百','The other, about $3,900.'),(7.26,'貴在哪裡？貴在你看不到的地方','Why? It’s the part you can’t see.'),(10.4,'把外殼打開，裡面那一片','Open them up, and the sensor'),(12.5,'一台大，一台小','is big in one, small in the other.'),(14.44,'這也不是第一次了','It wasn’t the first time.'),(16.04,'二〇一三年，Sony 推出 A7，跟 A7R','In 2013, Sony launched the A7 and A7R.'),(19.52,'外殼一樣，前面只多了一個小小的 R','Same body, plus one tiny R.'),(22.64,'有評論說，外殼可以共用，就省下很多錢','Reviewers say sharing a body saves money.'),(26.4,'所以下次看到別人的相機','So next time you see someone’s camera,'),(28.3,'先不要急著羨慕','hold the envy.'),(30.1,'搞不好，是便宜的那一台','It may be the cheap one.'),(32.06,'如果是你，你會希望貴的那台','Would you want the pricey one'),(34.3,'長得不一樣嗎？','to look different?')]
F2=[(0,top('ph3','讓它\n停在空中','一個學生的宿舍實驗','示意：空拍機｜Peter van der Sluijs｜CC BY-SA 3.0',(.12,.1,.95,1),first=True)),(4.75,N(big('2006','他開了一家公司','DJI'),'acc')),(8.2,note('先賣\n零件','讓直升機飛得穩',mx=290,y=720)),(12.4,top('ph1','2013\nPhantom','','Biswarup Ganguly｜CC BY 3.0',(.05,0,.95,1))),(15.1,top('ph2','一般人\n也能飛','','英國海邊｜Russel Wills｜CC BY-SA 2.0',(.25,.05,1,.95))),(18.0,d3('drone','風一吹就晃','示意模型',2.6)),(24.4,top('pk1','把本事\n帶回地上','第一代 Osmo Pocket','Jedesto｜CC BY-SA 4.0',(0,0,1,.9))),(27.35,top('pk3','手掌大','鏡頭自己會保持平穩','Osmo Pocket 3｜N509FZ，2025｜CC BY-SA 4.0',(.2,0,1,1))),(29.85,d3('ten','每 10 台攝影機')),(36.65,top('ph4','只做\n一件事','不要晃','United Soybean Board｜CC BY 2.0',(0,0,1,1))),(41.3,note('你會的事\n還能用在哪？','留言告訴我',mx=230,y=720))]
KF2=[(0,'有一個學生，在宿舍裡','In a dorm room, a student'),(1.8,'想讓直升機自己停在空中','wanted a helicopter to hover by itself.'),(4.85,'二〇〇六年，他開了一家公司，叫 DJI','In 2006, he started a company: DJI.'),(8.3,'一開始賣的，是讓直升機飛得穩的零件','It first sold parts that kept helicopters steady.'),(12.5,'二〇一三年，他們推出 Phantom','In 2013 came the Phantom.'),(15.2,'一般人也可以把相機送上天','Now anyone could put a camera in the sky.'),(18.1,'可是在天上，風一吹就晃','But up there, wind shakes everything.'),(20.24,'所以他們一直在練一件事','So they kept working on one thing:'),(22.54,'就是讓畫面不要晃','a picture that doesn’t shake.'),(24.45,'後來，他們把這個本事，帶回地上','Then they brought that skill down to earth,'),(27.4,'變成一支手掌大的 Osmo Pocket','in the palm-sized Osmo Pocket.'),(29.9,'二〇二五年，日本店家賣掉的攝影機','Of camcorders sold in Japan in 2025,'),(33.3,'十台裡面，有六台多是 DJI','over 6 in 10 were DJI.'),(36.7,'從天上到地上，它一直在做同一件事','From sky to ground, one job all along:'),(40.02,'就是不要晃','don’t shake.'),(41.4,'你會的事情裡，有沒有哪一件','Is there something you’re good at'),(43.76,'換個地方也很好用？','that would work somewhere else?')]
EP={'e01':(E1,K1,35.2),'e02':(E2,K2,38.2),'e06':(E6,K6,38.4),'e03':(E3,K3,40.6),'e04':(E4,K4,39.5),'e09':(E9,K9,39.5),'f01':(F1,KF1,36.8),'f02':(F2,KF2,46.3)}
if __name__=='__main__':
    k=sys.argv[1];S,Cp,du=EP[k]
    if len(sys.argv)>2:render('jf',A,S,Cp,sys.argv[2],sys.argv[3],'JIMFRAME',du)
    else:render('jf',A,S,Cp,None,None,'JIMFRAME',du,stills=f'st{k}.jpg')
