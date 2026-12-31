"""把剩下的自製 3D 段換成實拍影片＋真實照片，數字由程式疊上"""
import sys;sys.path.insert(0,'/tmp/vv')
import allep,jf13,shutil,os
from jf13 import *
from jf8 import NA
for a,b in(('moon2_2','moon2_2b'),('moon2_2','moon2_2c')):shutil.copy(f's/{a}.jpg',f's/{b}.jpg')
def route(b,km,c):
    def f(g,t,T,A):
        p=io((t-.3)/(T*.62));y=760;g.line([(110,y),(970,y)],(0,0,0),22,.4);g.line([(110,y),(970,y)],CRM,8,.45);g.line([(110,y),(110+860*p,y)],A,14)
        g.dot(110,y,20,CRM);g.dot(970,y,20,CRM);g.dot(110+860*p,y,30,A)
        g.tx('台北',64,y-60,72,CRM,BK);g.tx(b,1016,y-60,72,CRM,BK,al=1);g.tx(f'{int(km*p+.5)} 公里',540,600,190,A,BK,al=.5)
        g.tx(c,66,1452,30,CRM,TM,a=.75,mw=940)
    return f
def bars(L,foot):
    def f(g,t,T,A):
        for i,(n,v,w) in enumerate(L):
            p=io((t-w)/.7);y=520+i*200
            if p<=0:continue
            g.tx(n,64,y,70,A if i==0 else CRM,BK,a=p);g.rect(64,y+28,952,54,(0,0,0),.45,10);g.rect(64,y+28,952*v/L[0][1]*p,54,A if i==0 else CRM,1,10);g.tx(f'{v*p:.0f}%' if v==int(v) else f'{v*p:.1f}%',1016,y,80,A if i==0 else CRM,BK,al=1,a=p)
        g.tx(foot,66,1452,30,CRM,TM,a=.75,mw=940)
    return f
def sizes(g,t,T,A):
    k=25.4;x0=70;yb=1085
    for w,h,n,s,q,c in((36,23.9,'全片幅','36 mm，面積約 12 倍',8.2,CRM),(23.5,15.7,'半片幅','23.5 mm，面積約 5 倍',4.3,CRM),(9.8,7.4,'手機','9.8 mm',.2,A)):
        p=ea((t-q)/.45)
        if p<=0:continue
        W,H=w*k,h*k;y=yb-H;g.rect(x0,y,W*p,H,(0.10,0.12,0.13) if c!=A else A,.80 if c!=A else 1,6)
        for a,b in(((x0,y),(x0+W*p,y)),((x0,y),(x0,yb)),((x0+W*p,y),(x0+W*p,yb)),((x0,yb),(x0+W*p,yb))):g.line([a,b],c,6)
        if c==A:g.tx(n,x0+W/2,yb-85,66,INK,BK,al=.5,a=p)
        else:g.tx(n,x0+20,y+66,58,c,BK,a=p);g.tx(s.split('，')[1],x0+W-20,y+66,46,A,BK,al=1,a=p)
    q=max((x for x in((8.2,'36 mm'),(4.3,'23.5 mm'),(.2,'9.8 mm')) if t>=x[0]),default=None)
    if q:g.tx('寬 '+q[1],64,420,120,CRM,BK,a=ea((t-q[0])/.3))
    g.tx('手機：Samsung GN1，由畫素間距推算｜半片幅：Nikon Z50II｜照實際比例',66,1452,28,CRM,TM,a=.75,mw=940)
def rolls(g,t,T,A):
    if 'rl' not in _R:
        a=cv2.imread('s/film1_1.jpg');h,w=a.shape[:2];s=250/h;a=cv2.resize(a,(int(w*s),250),interpolation=cv2.INTER_AREA);m=(a.min(2)<236).astype(np.uint8)*255
        c,_=cv2.findContours(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE);m[:]=0;cv2.drawContours(m,[max(c,key=cv2.contourArea)],-1,255,-1);_R['rl']=(a,cv2.GaussianBlur(cv2.erode(m,np.ones((3,3),np.uint8)),(0,0),1).astype(np.float32)[...,None]/255)
    a,m=_R['rl'];h,w=a.shape[:2]
    for i in range(10):
        ap=ea((t-.15-i*.09)/.25);go=0 if i==0 else ea((t-4.55-(9-i)*.16)/.3);k=ap*(1-go)
        if k<=.01:continue
        x=int(60+(i%5)*196);y=int(480+(i//5)*290+go*60);r=_F[0][y:y+h,x:x+w,:3];w2=min(w,1080-x);r=r[:,:w2];r[:]=(r*(1-m[:,:w2]*k)+a[:,:w2]*m[:,:w2]*k).astype(np.uint8)
_R={};_F=[None]
def vidF(n,fn,big='',sub='',**kw):
    d0=vid(n,big,sub,**kw)
    def d(F,t,T,A):d0(F,t,T,A);_F[0]=F;fn(CK(F),t,T,A)
    return d
def ten(g,t,T,A):
    for i in range(10):
        p=ea((t-.3-i*.07)/.25);on=i<6 and t>3.5+i*.18;x=150+(i%5)*195;y=600+(i//5)*220
        if p>0:g.dot(x,y,74*p+4,(0,0,0),.45);g.dot(x,y,70*p,A if on else CRM,1 if on else .75)
    g.tx('10 台裡，6 台多',64,1010,110,A,BK,a=ea((t-4.6)/.3),mw=950);g.tx('2025 日本店家賣的攝影機，DJI 佔 64.7%｜BCN AWARD 2026',66,1452,28,CRM,TM,a=.75,mw=940)
def cnt(g,t,T,A):
    n=int(60*cl((t-.3)/1.));g.tx(str(n),540,760,420,A,AN,al=.5);g.tx('張／秒',540,860,70,CRM,BK,al=.5)
R={'e01':{14.97:[(14.97,vid('tr1',ss=0,gain=.75,draw=route('台南',299,'國道一號里程，台北到大灣交流道｜畫面為示意')))],22.3:[(22.3,vid('mx2026',ss=1,draw=route('中壢',37,'國道一號里程，台北到中壢交流道｜畫面為示意')))]},
'e02':{8.6:[(8.6,vid('mx44076',ss=0,gain=.8,draw=sizes))]},
'e04':{2.4:[(2.4,top('p10b','真的有','藏在機身裡','Sony FX3｜TurnOnTheNight，2025｜CC BY-SA 4.0',(.08,.12,.62,.85),h=1100)),(5.45,vid('mx44069','為什麼\n要裝？','因為錄影會很燙',ss=1))],8.5:[(8.5,vid('mx2371','拍照\n按一下','',ss=1)),(10.42,vid('mx44061',ss=1,draw=cnt)),(13.02,vid('mx1512','一直\n不能停','',ss=1))]},
'e09':{8.4:[(8.4,vid('mx4437',ss=0,draw=bars([('Kodak',24,1.4),('Fujifilm',13.9,4.0),('Kenko Tokina',13.3,6.4)],'BCN AWARD 2026，固定鏡頭相機，日本店家銷售量')))]},
'f02':{29.85:[(29.85,vid('mx4401',ss=0,draw=ten))]},
'g01':{13.35:[(13.35,top('moon2_2b','一個決定','底片拆下來，帶走','Apollo 11 登月小艇｜'+NA,(0,.1,1,1),h=1100)),(17.36,top('moon3_0','相機\n留在那裡','','Harrison Schmitt，Apollo 17｜NASA｜公有領域',(0,0,1,.95),h=1100)),(19.26,top('moon3_3','改帶\n月球的石頭','','Charles Duke，Apollo 16｜NASA｜公有領域',(0,0,1,1),h=1100))],22.15:[(22.15,top('moon2_2c','一共留下\n12 台','數字：Hasselblad 官網','Apollo 11 登月小艇｜'+NA,(.15,.05,.85,.75),h=1100))]},
'g09':{3.05:[(3.05,vidF('p7206b',rolls,ss=0,gain=.8,big='',draw=lambda g,t,T,A:(g.tx('2000 年，底片高峰' if t<4.4 else '十年，少了九成',64,400,96,CRM if t<4.4 else A,BK,mw=950),g.tx('1 卷代表 1 成需求',66,1452,30,CRM,TM,a=.75))))],14.55:[(14.55,vid('p1027',ss=1,draw=nums([('底片材料裡的膠原蛋白','約一半',1.2,1)],'Fujifilm 說法')))]}}
EP={}
for k,q in R.items():
    S,Cp,du=allep.ready(k);o=[]
    for s in S:
        h=[v for t,v in q.items() if abs(s[0]-t)<.06];o+=h[0] if h else [s]
    assert len(o)==len(S)+sum(len(v)-1 for v in q.values()),k;EP[k]=(o,Cp,du)
if __name__=='__main__':
    k=sys.argv[1];S,Cp,du=EP[k]
    if len(sys.argv)>2:render('jf',A,S,Cp,sys.argv[2],sys.argv[3],'JIMFRAME',du)
    else:render('jf',A,S,Cp,None,None,'JIMFRAME',du,stills=f'/tmp/st/{k}n.jpg')
