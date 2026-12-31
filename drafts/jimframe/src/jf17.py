"""@jimframe I01 日本手機快門聲、I02 拍立得、I03 齊柏林：實拍＋真實照片"""
import sys;sys.path.insert(0,'/tmp/vv')
import jf13,rv
from jf13 import vid,top,render,A
rv.OX.update({'mx40670':.42,'mx39759':.22,'mx43331':.12,'mx1062':.2,'mx42512':.12,'mx43324':.32,'mx4449':.3,'mx42108':.2,'mx4447':.4})
JS='Sharp J-SH04｜Morio，2011｜CC BY-SA 3.0'
I1=[(0,vid('p8207','日本的手機\n關不掉快門聲','',ss=0,first=True)),
(1.22,vid('mx4447','喀擦','幾乎每一台都會響',ss=0,mx=230)),
(3.45,vid('mx40670','開靜音\n也沒用','',ss=1)),
(5.5,vid('mx4453','法律\n規定的？','',ss=0)),
(8.0,vid('mx4451','不是','',ss=1,mx=230)),
(9.5,top('jsh','2000 年\n這台手機','',JS,(.02,0,.98,1),h=880)),
(13.1,top('jshb','J-SH04','背面那顆，就是它的鏡頭',JS,(.56,.12,1,.62),h=900)),
(15.3,vid('mx4401','從此\n關不掉','',ss=1)),
(17.95,vid('mx4454','怕有人\n偷拍','',ss=1)),
(20.35,vid('mx4383','廠商和電信\n自己決定的','',ss=0,gain=1.6)),
(23.5,vid('mx42108','沒有哪條法律\n這樣寫','',ss=0)),
(25.25,vid('mx4412','二十幾年\n沒有改','',ss=0,gain=1.5)),
(27.85,vid('mx4452','下次去日本','',ss=1)),
(29.4,vid('mx4109','喀擦','',ss=0,mx=230)),
(31.1,top('jshf','二十幾年前\n的一個決定','',JS,(.02,0,.6,.72),h=880)),
(34.0,vid('mx4449','該留著\n還是拿掉？','留言告訴我',ss=1))]
K1=[(0,'在日本賣的手機','Phones sold in Japan'),(1.22,'拍照幾乎都會喀擦一聲','almost always click when you shoot.'),(3.52,'開靜音，也沒有用','Silent mode won\'t stop it.'),(5.58,'很多人以為，這是法律規定的','Many think it\'s the law.'),(8.08,'其實不是','It isn\'t.'),(9.6,'二〇〇〇年，日本出了一台很紅的照相手機','In 2000, a hit camera phone came out:'),(13.16,'叫 J-SH04','the J-SH04.'),(15.36,'從那個時候開始，快門聲就關不掉','Since then, the sound can\'t be turned off.'),(17.98,'原因是怕有人偷拍','The worry was secret photos.'),(20.44,'這是手機廠商跟電信公司，自己決定的','Makers and carriers chose this themselves.'),(23.58,'沒有哪一條法律這樣寫','No law says so.'),(25.32,'結果二十幾年了，一直沒有改','Over 20 years later, it hasn\'t changed.'),(27.9,'所以下次去日本','So next time in Japan,'),(29.46,'聽到旁邊喀擦一聲','when you hear that click,'),(31.18,'那是二十幾年前，留下來的一個決定','it\'s a decision from over 20 years ago.'),(34.06,'你覺得這個聲音','Should this sound'),(35.44,'該留著，還是拿掉？','stay or go?')]
LG='Edwin Land，1971｜Bernard Gotfryd｜公有領域'
I2=[(0,vid('p3945','拍立得\n是誰想到的？','一個三歲小女孩問出來的',ss=1.2,first=True)),
(2.9,vid('mx39759','1943 年\n一家人去度假','',ss=0,credit='示意畫面')),
(5.65,vid('mx41282','爸爸幫她\n拍了一張','',ss=1,credit='示意畫面')),
(8.0,vid('mx43331','為什麼現在\n看不到？','',ss=0,spd=.6,credit='示意畫面')),
(10.9,vid('mx28901','要洗\n要等','',ss=0,gain=1.6)),
(14.2,top('land1','Edwin Land','Polaroid 創辦人',LG,(0,0,1,.85),h=900)),
(16.1,vid('mx1062','出去散步\n一直想','',ss=0,credit='示意畫面')),
(19.1,vid('mx86','不到\n一個小時','',ss=0,gain=1.5,credit='示意畫面')),
(21.65,top('land0','都想清楚了','相機跟底片該怎麼做',LG,(0,0,1,.64),h=900)),
(24.85,top('m95_3','第一台\n拍立得','Polaroid Land Camera Model 95','Joe Haupt｜CC BY-SA 2.0',(0,0,1,1),h=900)),
(27.15,top('jordan','波士頓的\n百貨公司','Jordan Marsh','Jordan Marsh 早年的街景｜City of Boston Archives｜CC BY-SA 2.0',(0,0,1,.85),h=900)),
(29.15,top('m95_4','56 台\n一天賣完','1948 年 11 月 26 日','Model 95｜OppidumNissenae｜CC BY-SA 4.0',(0,0,1,1),h=900)),
(31.5,vid('p8207','拍完馬上\n看得到','',ss=1)),
(34.5,vid('mx43324','有一個小孩\n不想等','',ss=6,credit='示意畫面')),
(37.5,vid('mx42512','你被問過\n傻問題嗎？','留言告訴我',ss=3))]
K2=[(0,'拍立得，是一個三歲小女孩問出來的','Instant photos began with a 3-year-old\'s question.'),(2.94,'一九四三年，一家人去度假','In 1943, a family was on vacation.'),(5.7,'爸爸幫她拍了一張照片','Dad took her photo.'),(8.08,'她問，為什麼我現在看不到？','She asked: why can\'t I see it now?'),(11.0,'那時候的照片，要拿去洗，要等','Back then, photos had to be developed.'),(14.28,'這個爸爸，叫 Edwin Land','Her dad was Edwin Land.'),(16.18,'他自己出去散步，一直想這個問題','He went for a walk, thinking it over.'),(19.18,'他後來說，不到一個小時','He later said that within an hour'),(21.7,'相機跟底片該怎麼做，他都想清楚了','he had worked out the camera and film.'),(24.94,'五年後，第一台拍立得','Five years later, the first one'),(27.22,'在波士頓的百貨公司開賣','went on sale at a Boston store.'),(29.22,'五十六台，一天就賣完','All 56 sold out in a day.'),(31.6,'現在手機拍完，馬上就看得到','Today, phones show it instantly.'),(34.6,'可是最早，是有一個小孩，不想等','But first, a child didn\'t want to wait.'),(37.56,'最近有沒有人，問過你一個很傻的問題？','Has anyone asked you a silly question lately?')]
RC='Rogan Chau，2016｜CC BY-SA 2.0'
CL='高寮大橋，花蓮｜Cho Hsun Lu｜CC BY 3.0'
TZ='齊柏林，2013｜施典志｜CC BY-SA 2.0'
def pic(k,big,sub,cr,crop,h=1100,first=False):return top(k,big,sub,cr,crop,h=h,first=first)
I3=[(0,pic('tk2','從天上\n拍台灣','','清水山，花蓮｜'+RC,(0,.05,1,.62),h=900,first=True)),
(1.4,vid('mx4193','房子\n拿去抵押','',ss=0,credit='示意畫面')),
(4.1,pic('chi0','齊柏林','1964–2017','齊柏林，2015｜Rico Shen｜CC BY-SA 3.0',(0,.05,1,.66),h=900)),
(5.55,pic('chi2','以前是\n公務員','國道新建工程局，負責採購',TZ,(.28,0,.95,1),h=900)),
(10.05,vid('mx4193','第一次\n上去空拍','',ss=3,credit='示意畫面')),
(12.3,pic('tk1','決定了\n一輩子的事','','花蓮海岸，從飛機上看｜'+RC,(.12,0,.85,1))),
(14.6,vid('mx4193','一小時\n15 萬','租直升機的價錢',ss=6,credit='示意畫面')),
(18.45,pic('tk3','飛了\n400 個小時','',CL,(0,0,1,1))),
(21.2,pic('chi4','《看見台灣》','2013 年上映','齊柏林記者會，2013｜tenz1225｜CC BY-SA 2.0',(.3,.05,1,1),h=900)),
(22.75,pic('tk0','第一次\n從天上看','','立霧溪口，花蓮｜'+RC,(.35,0,1,1))),
(27.5,pic('tk2b','2017 年 6 月\n花蓮','','清水山，花蓮｜'+RC,(0,.4,1,1))),
(32.85,pic('chi3','30 多萬張\n台灣的照片','他留下來的',TZ,(0,.03,1,.78),h=900)),
(35.7,pic('tk3b','很多人說\n台灣很小','',CL,(.35,.35,1,1))),
(38.75,pic('tk0b','你都\n看過了嗎？','','立霧溪口，花蓮｜'+RC,(.1,0,.75,1)))]
K3_=[(0,'為了從天上拍台灣','To film Taiwan from the sky,'),(1.48,'有一個人，把房子拿去抵押','one man mortgaged his house.'),(4.18,'他叫齊柏林','His name was Chi Po-lin.'),(5.64,'他以前是公務員','He was a civil servant,'),(7.34,'在國道新建工程局，負責採購','buying supplies for the freeway bureau.'),(10.14,'第一次跟著前輩上去空拍','On his first aerial shoot,'),(12.38,'他就決定，這是一輩子的事','he knew it was his life\'s work.'),(14.66,'可是直升機很貴','But helicopters are expensive:'),(16.42,'租一個小時，要十五萬','NT$150,000 an hour.'),(18.54,'他飛了四百個小時，拍成一部片','He flew 400 hours to make one film:'),(21.3,'叫《看見台灣》','Beyond Beauty: Taiwan from Above.'),(22.82,'很多人是看了這部片','For many, this film was'),(24.74,'才第一次從天上，看到自己住的地方','their first look at home from the sky.'),(27.6,'二〇一七年六月','In June 2017,'),(29.24,'他在花蓮空拍的時候','while filming over Hualien,'),(30.92,'飛機失事，離開了','he died in a helicopter crash.'),(32.92,'他留下三十多萬張，台灣的照片','He left over 300,000 photos of Taiwan.'),(35.82,'很多人說台灣很小','Many say Taiwan is small.'),(37.78,'他會反問','He would ask back:'),(38.84,'你都看過了嗎？','Have you seen it all?')]
EP={'i03':(I3,K3_,41.4),'i01':(I1,K1,38.2),'i02':(I2,K2,42.4)}
if __name__=='__main__':
    k=sys.argv[1];S,Cp,du=EP[k]
    if len(sys.argv)>2:render('jf',A,S,Cp,sys.argv[2],sys.argv[3],'JIMFRAME',du)
    else:render('jf',A,S,Cp,None,None,'JIMFRAME',du,stills=f'/tmp/st/{k}n.jpg')
