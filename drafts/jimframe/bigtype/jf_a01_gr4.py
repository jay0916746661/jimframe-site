"""@jimframe 試驗片｜A01 GR IV 又漲價（大字色塊版型，照片原色）"""
import sys;sys.path.insert(0,'/tmp/jl')
from rv import *
from eng import C
O=dict(tint=False,color=True)
cm=lambda v:f'{int(round(v)):,}'
def price(a,b,unit,head,foot,t0,d):
    def f(g,t,T,A):
        title(g,t+.15,head,64,380,950,150)
        p=io((t-t0)/d);v=a+(b-a)*p
        g.tx('原本',64,560,48,CRM,TM,a=.8);g.tx(cm(a),64,720,150,CRM,AN,a=.55);w=g.tw(cm(a),AN,150);g.line([(64,665),(64+w*ea((t-t0)/.35),665)],A,12,1 if t>t0 else 0)
        g.tx('現在' if 'NT' in unit else '新價',64,860,48,A,TM,a=ea((t-t0)/.3));sz=min(290,290*952/g.tw(cm(b),AN,330));g.tx(cm(v),64,1150,sz,A if p>0 else CRM,AN,a=1 if t>t0 else .15)
        g.tx(unit,64,1250,60,CRM,BK,a=ea((t-t0)/.3));g.tx(foot,1016,1430,34,CRM,TM,al=1,a=.75,mw=950)
    return f
def plus(g,t,T,A):
    title(g,t+.1,'一次多了',64,400,950,170,INK);g.rise('+28,000',540,950,420,t/.35,fam=AN,c=INK,al=.5,mw=960)
    sz=420*min(1,960/g.tw('+28,000',AN,420))
    g.tx('日圓，漲幅 13.2%',540,1130,92,INK,BK,al=.5,a=ea((t-.4)/.3),mw=950)
def wait_(g,t,T,A):
    title(g,t+.1,'還沒公布',64,420,950,230);n=int(t*3)%4
    g.rect(64,560,952,560,CRM,1,30);g.tx('台灣代理商',540,700,64,INK,BK,al=.5)
    for i in range(3):
        k=.5+.5*M.sin(t*6-i*.9);g.dot(400+i*140,880,28+16*k,INK if i!=1 else A)
    g.tx('查到 2026/12/30 為止',540,1060,48,INK,TM,al=.5,a=.85)
def cost(g,t,T,A):
    title(g,t+.1,'官方的理由',64,390,950,170)
    for i,(s,w) in enumerate((('原料',.6),('生產',1.85),('運送',2.2))):
        p=ea((t-w)/.55);x=64+i*330;h=(430+i*70)*p;g.rect(x,1200-h,290,h,A if i==0 else CRM,1,12)
        if p>.3:
            y=1200-h+90;q=g.c;g.line([(x+145,y+60),(x+145,y-20)],INK,14);g.line([(x+110,y+15),(x+145,y-22),(x+180,y+15)],INK,14)
        g.tx(s,x+145,1300,76,CRM,BK,al=.5,a=ea((t-w)/.25))
    g.tx('長條只是示意，官方沒公布比例',1016,1430,34,CRM,TM,al=1,a=.75)
def draw(g,t,T,A):
    title(g,t+.1,'還是要用抽的',64,390,950,170);hit=13;run=t<1.15;cur=int(t*17)%24 if run else hit
    for i in range(24):
        r,c=divmod(i,6);x=64+c*161;y=490+r*205;on=i==cur;z=1+(.12*ea((t-1.15)/.25) if on and not run else 0)
        q=g.c;q.save();q.translate(x+74,y+90);q.scale(z,z);g.rect(-74,-90,147,180,A if on else CRM,1 if on else .2,14);g.dot(-74,0,17,INK);g.dot(73,0,17,INK)
        if on and not run:g.tx('中',0,38,104,INK,BK,al=.5)
        else:g.tx('GR',0,24,60,INK if on else CRM,AN,al=.5,a=1 if on else .5)
        q.restore()
    g.tx('抽籤示意，非實際中籤率',1016,1430,34,CRM,TM,al=1,a=.75)
def cal(g,t,T,A):
    g.rect(150,300,780,900,CRM,1,34);g.rect(150,300,780,190,INK,1,34);g.rect(150,420,780,70,INK);g.tx('2027 年 1 月',540,425,88,CRM,BK,al=.5)
    p=ea((t-.05)/.35);g.tx('6',540,1090,620,INK,AN,al=.5,a=p);[g.dot(330+i*420,300,24,A) for i in(0,1)]
    g.tx('漲價＋抽籤報名，同一天',540,1330,76,INK,BK,al=.5,a=ea((t-1.2)/.3),mw=950)
_t={}
def top(k,big,sub,credit,crop,h=930,first=False):
    def d(F,t,T,A):
        bg(F,INK)
        if k not in _t:
            a=cv2.imread(f's/{k}.jpg');hh,ww=a.shape[:2];a=a[int(crop[1]*hh):int(crop[3]*hh),int(crop[0]*ww):int(crop[2]*ww)];f=max(W/a.shape[1],h/a.shape[0])*1.1;_t[k]=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_AREA if f<1 else cv2.INTER_CUBIC)
        a=_t[k];z=(1+.08*t/T)/1.1;ih,iw=a.shape[:2];F[:h,:,:3]=cv2.warpAffine(a,np.float32([[z,0,540-z*iw/2],[0,z,h/2-z*ih/2]]),(W,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        g=C(F);q=g.c;q.save();q.rectangle(0,h-230,W,232);q.clip();g.grad(0,h,0,h-230,1,0);q.restore();q.save();q.rectangle(0,0,W,300);q.clip();g.grad(0,0,0,300,.35,0);q.restore();t2=t+(1 if first else 0)
        by,_=title(g,t2,big,64,930,950,160)
        g.tx(sub,66,by+76,44,CRM,TM,a=ea((t2-.4)/.4),mw=940);cred(g,credit,1412)
    return d
PS='Sergiy Galyonkin｜CC BY-SA 4.0'
SH=[(0,top('box','才過半年\n又要漲價','RICOH GR IV｜人稱街拍神機','Fabe56｜CC BY-SA 4.0',(.1,.12,.86,1),first=True)),
(3.45,V('ps1','1 月 6 日起','日本官方價調漲。這張就是 GR IV 拍的','2027',credit=PS,fx=.5,fy=.55,**O)),
(6.25,N(price(211800,239800,'日圓（含稅）','標準版',"出處：RICOH IMAGING STORE",1.6,1.2))),
(10.5,N(plus,'acc')),
(12.4,B('nm','上一次\n是 7 月','台灣也沒躲過','',credit='示意：台北夜市｜lumoplank｜CC0',fx=.45,fy=.5,**O)),
(14.2,N(price(41900,45900,'NT$ 建議售價','台灣，貴 4,000','GR IV 標準版｜2026/7/1 代理商公告，據 UDN 報導',.7,1.0))),
(16.65,B('t101','這次台灣\n會不會跟？','','',credit='張思弦，2008｜CC BY 2.0',fx=.5,fy=.45,**O)),
(18.4,N(wait_)),
(19.95,N(cost)),
(22.42,B('ship','運送\n也變貴','','',credit='示意：貨櫃船 Hanjin Taipei｜Photocapy｜CC BY-SA 2.0',fx=.45,fy=.4,**O)),
(23.85,V('yodo','在日本','想買官方商店的標準版','',credit='示意：新宿的相機店｜Dick Thomas Johnson｜CC BY 2.0',fx=.5,fy=.35,**O)),
(25.8,N(draw)),
(27.82,N(cal,'acc')),
(30.55,B('ps2','現在買\n還是再等？','留言告訴我','',credit='用 GR IV 拍的｜'+PS,fx=.35,fy=.5,**O))]
CP=[(0,'這台街拍神機','This street-photography favorite'),(1.3,'才過半年，又要漲價了','is getting pricier again, six months on.'),(3.6,'RICOH GR IV','The RICOH GR IV.'),(5.05,'日本一月六號起','In Japan, from January 6,'),(6.4,'從二十一萬一千八','from ¥211,800'),(8.05,'漲到二十三萬九千八日圓','to ¥239,800.'),(10.6,'一次多了兩萬八','That’s ¥28,000 more.'),(12.5,'上一次漲價是七月','The last increase was in July,'),(14.3,'台灣當天就跟著漲了四千塊','and Taiwan went up NT$4,000 the same day.'),(16.75,'這次台灣會不會跟？','Will Taiwan follow this time?'),(18.5,'代理商還沒公布','The distributor hasn’t said.'),(20.05,'官方說，原料變貴','RICOH says materials cost more,'),(21.85,'生產跟運送也變貴','and so do production and shipping.'),(23.95,'而且在日本的官方商店','And at RICOH’s own store in Japan,'),(25.9,'標準版還是要用抽的','the standard model is still sold by lottery.'),(27.9,'下一輪報名，剛好也是一月六號','The next round opens January 6, too.'),(30.65,'換成你，會現在買，還是再等等？','Would you buy now, or wait?'),(33.35,'留言告訴我','Tell me in the comments.')]
A=hx('#E3B75B');DU=35.0
if __name__=='__main__':
    if sys.argv[1]=='s':render('jf',A,SH,CP,None,None,'JIMFRAME',DU,stills='st.jpg')
    else:render('jf',A,SH,CP,sys.argv[1],sys.argv[2],'JIMFRAME',DU)
