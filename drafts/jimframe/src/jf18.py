"""@jimframe J01 桌布、J02 地球升起、J03 咖啡壺：實拍＋真實照片"""
import sys;sys.path.insert(0,'/tmp/vv')
import jf17,rv,os
from jf17 import vid,top,render,A
rv.OX.update({'mx1527':.42,'mx41584':.45,'mx41537':.62,'mx49701':.75,'mx42523':.5,'mx4991':.62,'mx4988':.5,'mx193':.3,'mx88004':.52,'mx205':.75,'mx4433':.45,'mx4305':.25,'mx4081':.4})
Q='示意畫面'
J1=[(0,vid('mx4070','你可能看過\n幾千次','Windows XP 的那張桌布',ss=1,first=True,credit='示意畫面，不是原圖')),
(2.5,top('xpdesk','Windows XP\n的桌布','','Ebgundy，2008｜CC BY 3.0',(.02,.3,.42,.8),h=900)),
(4.8,top('xphill','藍天配\n綠色山坡','','示意，在日本拍的相似風景｜Raita Futo｜CC BY 2.0',(.2,0,.8,1),h=900)),
(7.6,vid('mx29993','是電腦\n畫的？','',ss=1,credit=Q)),
(9.6,vid('mx1527','用底片\n拍的','',ss=2,credit=Q)),
(11.8,top('orear','Charles O\'Rear','拍下這張照片的攝影師','Andrew (bunnie) Huang｜CC BY-SA 3.0',(.2,.05,.85,.8),h=900)),
(14.85,vid('mx41584','開車去\n找女朋友','',ss=0,credit=Q)),
(16.45,vid('mx41537','路過\n一片山坡','加州 Sonoma',ss=0,credit=Q)),
(18.4,vid('mx4075','雨剛停\n草特別綠','',ss=0,credit=Q)),
(20.65,vid('mx41571','停在\n路邊','',ss=4,credit=Q)),
(22.15,vid('mx50635','拍幾張\n就走了','',ss=1,credit=Q)),
(23.7,vid('mx2408','微軟\n買下來','',ss=1,credit=Q)),
(26.35,vid('mx4401','最多人看過\n的照片之一','',ss=1,credit=Q)),
(29.75,vid('mx26112','沒有要拍\n什麼大作','',ss=1)),
(32.35,vid('mx42523','他只是\n停了車','',ss=1.5,credit=Q)),
(34.45,vid('mx4070','你上一次\n停下來拍照？','留言告訴我',ss=5))]
K1=[(0,'這張照片，你可能看過幾千次','You may have seen this photo thousands of times.'),(2.58,'就是 Windows XP 的桌布','The Windows XP wallpaper:'),(4.92,'藍天，配綠色的山坡','blue sky, green hill.'),(7.72,'很多人以為，是電腦畫的','Many think a computer made it.'),(9.66,'其實是用底片拍的','It was shot on film.'),(11.86,'一九九六年，攝影師 Charles O\'Rear','In 1996, photographer Charles O\'Rear'),(15.0,'開車去找女朋友','was driving to see his girlfriend.'),(16.52,'路過加州的一片山坡','He passed a hill in California.'),(18.44,'雨剛停，草特別綠','After the rain, the grass was so green.'),(20.74,'他把車停在路邊','He pulled over,'),(22.2,'拍了幾張，就走了','took a few shots, and left.'),(23.78,'後來，微軟把這張照片買下來','Later, Microsoft bought it.'),(26.44,'它變成全世界，最多人看過的照片之一','It became one of the most viewed photos ever.'),(29.84,'那天他沒有要拍什麼大作','He wasn\'t after a masterpiece.'),(32.4,'他只是，停了車','He just stopped the car.'),(34.52,'你上一次為了拍照停下來，是什麼時候？','When did you last stop for a photo?')]
EP={'j01':(J1,K1,39.0)}
if os.path.exists('/tmp/vv/jf18b.py'):exec(open('/tmp/vv/jf18b.py').read())
if __name__=='__main__':
    k=sys.argv[1];S,Cp,du=EP[k]
    if len(sys.argv)>2:render('jf',A,S,Cp,sys.argv[2],sys.argv[3],'JIMFRAME',du)
    else:render('jf',A,S,Cp,None,None,'JIMFRAME',du,stills=f'/tmp/st/{k}n.jpg')
