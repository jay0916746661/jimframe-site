"""O01 雪為什麼灰、O02 櫻花為什麼亂、O03 天燈為什麼糊、O04 暗淡藍點"""
import sys,os,json;sys.path[:0]=['/tmp/vv','/tmp/w']
import rv,cv2,numpy as np,math
from jf21 import T_,vid,render,A,Q
from jf22 import img,foot
from rv import CK,CRM,INK,BK,TM,ea,io,cl,fframe,cred,title,low
from al import al
ns={};exec(open('/tmp/w/o_txt.py').read(),ns);C=ns['C'];S={}
def put(F,a,crop,z=1.,h=1000,cx=.5,cy=.5):
    """照片裁切放大貼在上半部，z 為推近倍率"""
    hh,ww=a.shape[:2];x0,y0,x1,y1=[crop[0]*ww,crop[1]*hh,crop[2]*ww,crop[3]*hh];s=max(1080/(x1-x0),h/(y1-y0))*z;px,py=x0+(x1-x0)*cx,y0+(y1-y0)*cy
    src=a;d=1
    while s<.5:
        src=_half(src);s*=2;px/=2;py/=2
    return cv2.warpAffine(src,np.float32([[s,0,1080*cx-s*px],[0,s,h*cy-s*py]]),(1080,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
_hc={}
def _half(a):
    k=id(a)
    if k not in _hc:_hc[k]=(cv2.resize(a,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),a)
    return _hc[k][0]
def fin(F,x,h):
    F[:h,:,:3]=np.clip(x,0,255).astype(np.uint8);F[:,:,3]=255;low(F,h);g=CK(F);q=g.c;q.save();q.rectangle(0,h-330,1080,332);q.clip();g.grad(0,h,0,h-330,1,0);q.restore();return g
def ev(x,e,lift=0):
    y=x.astype(np.float32)*2**e
    return y+lift*(1-np.clip(y,0,255)/255)
def sld(g,p):
    """右邊的亮度滑桿：p=1 最亮、0 最暗"""
    g.line([(985,330),(985,800)],CRM,8,.6);Y=800-470*p;g.dot(985,Y,32,A)
    for i in range(8):a=i*math.pi/4;g.line([(985+44*math.cos(a),Y+44*math.sin(a)),(985+59*math.cos(a),Y+59*math.sin(a))],A,7)
def demo(k,crop,e0,e1,t0,d,T1,T2,cr,l0=0,l1=0,p0=None,p1=None,tap=None,h=1000):
    def f(F,t,T,A_):
        p=io(cl((t-t0)/d));x=ev(put(F,img(k),crop,1+.02*t,h),e0+(e1-e0)*p,l0+(l1-l0)*p);g=fin(F,x,h)
        if p0 is not None:sld(g,p0+(p1-p0)*p)
        if tap:
            X,Y=tap;q=ea((t-.15)/.25)
            for a,b in((-1,-1),(1,-1),(-1,1),(1,1)):r=90+40*(1-q);g.line([(X+a*r,Y+b*r),(X+a*(r-34),Y+b*r)],A_,7,q);g.line([(X+a*r,Y+b*r),(X+a*r,Y+b*(r-34))],A_,7,q)
        title(g,t+1 if t0>8 else t if t<t0+.1 else 9,T2 if p>.35 and T2 else T1,64,h-90,900,140);cred(g,cr,1412)
    return f
HH='合歡山，2018｜Huang Chung Yu｜CC BY-SA 4.0';CT='Bombaycats，2010｜CC BY-SA 3.0';SW='Dietmar Rabich，2021｜CC BY-SA 4.0'
def meter(F,t,T,A_):
    x=fframe('mx3323',t);F[:,:,:3]=(x*.5).astype(np.uint8);F[:,:,3]=255;g=CK(F);g.tx('相機以為',64,420,84,CRM,BK,a=ea(t/.3));g.tx('世界平均起來是',64,540,84,CRM,BK,a=ea((t-.8)/.3))
    for i in range(9):
        p=ea((t-1.3-i*.09)/.25);v=i/8;g.rect(64+i*106,620,98,230*p,(v,v,v),1,10)
    p=ea((t-2.7)/.35)
    if p>0:
        d=14*p
        for (a,b) in(((64+4*106-d,620-d),(64+4*106+98+d,620-d)),((64+4*106+98+d,620-d),(64+4*106+98+d,850+d)),((64+4*106+98+d,850+d),(64+4*106-d,850+d)),((64+4*106-d,850+d),(64+4*106-d,620-d))):g.line([a,b],A_,10,p)
        g.tx('中間的灰',540,990,110,A_,BK,al=.5,a=p)
    foot(g,'示意｜相機測光以 18% 中灰為準｜出處：Canon USA')
def duo(a,b,w,T1,cr,la,lb):
    """左右對照"""
    def f(F,t,T,A_):
        xa,xb=a(F),b(F);p=io(cl((t-w)/.6));X=int(1080-540*p);x=xa.copy();x[:,X:]=xb[:,X:];g=fin(F,x,1000);g.line([(X,0),(X,1000)],CRM,8,p)
        g.rect(44,410,370,94,(0,0,0),.6,12);g.tx(la,64,480,66,CRM,BK);g.tx(lb,600,480,66,A_,BK,a=ea((t-w-.2)/.3));title(g,t,T1,64,900,950,150);cred(g,cr,1412)
    return f
def pm(F,t,T,A_):
    F[:,:,3]=255;h=560;F[:h,:,:3]=np.clip(put(F,img('hh7'),(0,.2,1,1),1+.02*t,h).astype(np.float32)*1.08,0,255).astype(np.uint8);F[h:2*h+80,:,:3]=put(F,img('bk7'),(0,.0,1,.75),1+.02*t,h+80);low(F,2*h+80);g=CK(F);g.rect(0,h-5,1080,10,CRM,1)
    g.tx('白，加',64,500,170,A_,BK,a=ea((t-.6)/.3));g.tx('黑，減',1000,1130,150,A_,BK,al=1,a=ea((t-1.5)/.3));cred(g,HH+'；'+CT,1412)
S['o01']=[(0,demo('hh7',(.0,.15,.9,1),-1.15,-1.15,9,1,'雪為什麼\n是灰的？','',HH+'｜示意：調暗')),(1,vid('mx3335','不是雪髒','',ss=1,gain=1.15,credit=Q)),(2,meter),(3,demo('sw1',(.1,0,.9,1),.05,-1.1,1.9,1.3,'以為太亮','幫你調暗',SW,p0=.95,p1=.3)),(4,duo(lambda F:ev(put(F,img('hh7'),(.1,.15,1,1)),.12),lambda F:ev(put(F,img('hh7'),(.1,.15,1,1)),-1.15),.5,'白雪變灰雪',HH+'｜示意：調暗','眼睛看到的','拍出來的')),(5,demo('hh7',(0,.15,.9,1),-1.15,.12,2.,1.4,'點一下雪','亮度往上拉',HH,p0=.3,p1=.9,tap=(430,560))),(6,vid('mx34408','曝光補償\n+1 到 +2','用相機的話',ss=1,credit=Q)),(7,T_('bk11','反過來\n也一樣','','Sheila Sund，2013｜CC BY 2.0',(0,.05,.82,.95))),(8,demo('bk7',(0,0,1,1),0,.75,1.9,1.3,'以為太暗','黑貓變灰貓',CT+'｜示意：調亮',0,70)),(9,demo('bk7',(0,0,1,1),.75,-.05,.6,1.,'這時候','往下拉',CT,70,0,.9,.4)),(10,pm),(11,T_('hh2','你在台灣\n看過雪嗎？','留言告訴我','合歡山，2016｜Joe111xx｜CC BY-SA 4.0',(0,0,1,1)))]
Y3='陽明山，2018｜燈火闌珊處｜CC BY-SA 4.0'
def boxes(F,t,T,A_):
    h=1000;x=put(F,img('ym5'),(.18,.05,.85,.95),1+.02*t,h);g=fin(F,x,h)
    title(g,t,'樹枝、人頭\n全部拍進去',64,900,950,140);cred(g,'阿里山｜lienyuan lee｜CC BY 3.0',1412)
def zoom(F,t,T,A_):
    p=io(cl((t-1.2)/.7))*.5+io(cl((t-2.5)/.7))*.5;z=1+2*p;g=fin(F,put(F,img('ym3'),(.05,0,.95,1),z,1000,.42,.30),1000);g.tx(f'{z:.0f} 倍' if abs(z-round(z))<.06 else f'{z:.1f} 倍',1010,400,120,A_,BK,al=1);title(g,t,'退一步\n再放大',64,890,900,150);cred(g,Y3,1412)
S['o02']=[(0,T_('ym4','現場很美\n拍回來很亂','','Bellenion，2010｜CC BY-SA 3.0',(0,0,1,1),1050,True)),(1,vid('mx41180','眼睛\n會挑重點','手機不會',ss=1,credit=Q)),(2,boxes),(3,T_('ym2','只拍\n一小枝','','Wow4etkkk，2019｜CC BY-SA 4.0',(.02,0,.9,1))),(4,zoom),(5,T_('wl11','換一個\n背景','','武陵農場｜Woodford Yang｜CC BY 3.0',(0,.0,1,.7))),(6,demo('ym4',(.25,0,1,.62),0,.75,.9,1.4,'天空是白的','花就不見了','Bellenion，2010｜CC BY-SA 3.0')),(7,T_('skd','找暗的\n當背景','','Artsy Vibes，2017｜CC0',(.3,0,.95,1))),(8,T_('wl9','花在前面\n人在後面','','YangChen(TW)，2014｜CC BY 2.0',(.0,0,.95,1))),(9,T_('wl9b','像被花\n包起來','','YangChen(TW)，2014｜CC BY 2.0',(.18,.02,.68,.62))),(10,T_('wl7','2 月 13 日起\n開始管制','武陵到 3 月 1 日，司馬庫斯到 3 月 10 日','武陵農場，2018｜徐芳蘭｜CC BY 2.0',(0,.1,1,.85))),(11,T_('wl8','你想去\n哪裡看？','留言告訴我','武陵農場，2020｜Joyechen｜CC BY-SA 4.0',(.1,.05,.95,.9)))]
JM='2014 年平溪天燈節｜Jirka Matousek｜CC BY 2.0';VK='2023 年平溪天燈節｜鄭惠霙｜CC BY-SA 4.0';LN='2009 年平溪天燈節｜Lenovo-lin｜CC BY-SA 3.0'
def smear(k,crop,t0,d,mx,T1,cr,first=False):
    def f(F,t,T,A_):
        x=put(F,img(k),crop,1.06,1000).astype(np.float32);p=cl((t-t0)/d) if d else 1;n=18;o=np.zeros_like(x);w=0
        for i in range(n):
            q=i/(n-1)*p*mx;o+=cv2.warpAffine(x,np.float32([[1,0,q*.35+6*math.sin(q*.05)],[0,1,-q]]),(1080,1000),borderMode=cv2.BORDER_REPLICATE);w+=1
        o=o/w*(1+.7*p);g=fin(F,o,1000);title(g,t+(1 if first else 0),T1,64,890,950,150);cred(g,cr+'｜示意：故意弄糊',1412)
    return f
S['o03']=[(0,smear('sl6',(.1,.0,.9,.9),0,0,150,'為什麼\n糊成一團？',JM,True)),(1,smear('sl11',(.1,0,.9,.95),1.2,2.6,190,'快門慢\n天燈在動',JM)),(2,T_('sl1','2 月 20 日\n2 月 27 日','2027 平溪天燈節，十分、平溪',VK,(.0,.02,1,.95))),(3,T_('sl9','記三件事','','2009｜戴進元｜CC BY 4.0',(.1,0,.9,1))),(4,T_('sl0','1 還在手上\n就先拍','',LN,(.1,.3,.75,1))),(5,T_('sl3','火光\n照在臉上','',LN,(.1,.05,.9,1))),(6,demo('sl1',(.15,.5,.85,.95),1.9,0,1.2,1.2,'2 點天燈','亮度往下拉',VK,p0=.95,p1=.4,tap=(440,420))),(7,T_('sl1b','字才\n看得到','',VK,(.22,.56,.62,.9))),(8,T_('sl2','3 把人跟山\n拍進去','',VK,(.1,.0,.9,1))),(9,T_('sl11','才知道\n有多少','',JM,(.05,0,.95,1))),(10,T_('s25','你會寫\n哪一句？','留言告訴我','十分老街，2019｜Yue gowua YT｜CC BY-SA 4.0',(.15,.0,1,.95)))]
NJ='NASA／JPL-Caltech｜公有領域';DX,DY=.59427,.51947
def dot(z0,z1,t0,d,T1,circ=True,first=False,sub=''):
    def f(F,t,T,A_):
        z=z0*(z1/z0)**io(cl((t-t0)/d));a=img('pbd');hh,ww=a.shape[:2];s=1080/ww*z;h=1050;cx,cy=(540,460) if z1>1.5 else (1080*DX,h*DY)
        m=io(cl(math.log(z)/math.log(max(z1,1.01)))) if z1>1.5 else 0;ax=1080*DX*(1-m)+540*m;ay=h*DY*(1-m)+460*m
        x=cv2.warpAffine(a,np.float32([[s,0,ax-s*ww*DX],[0,s,ay-s*hh*DY]]),(1080,h),flags=cv2.INTER_LINEAR if z<8 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT);g=fin(F,x.astype(np.float32)*1.1,h)
        if circ:
            q=ea((t-.35)/.35);r=70+60*(1-q)
            for i in range(40):
                u,v=i/40*2*math.pi,(i+1)/40*2*math.pi
                if i/40<q:g.line([(ax+r*math.cos(u),ay+r*math.sin(u)),(ax+r*math.cos(v),ay+r*math.sin(v))],A_,6)
        title(g,t+(1 if first else 0),T1,64,930,950,160);g.tx(sub,66,1180,44,CRM,TM) if sub else None;cred(g,'暗淡藍點，1990（2020 重製）｜'+NJ,1412)
    return f
def pan(F,t,T,A_):
    a=img('vf0');hh,ww=a.shape[:2];h=1000;s=h/hh*.95;u=io(cl(t/max(T,.1)));x=cv2.warpAffine(a,np.float32([[s,0,-(s*ww-1080)*u],[0,s,20]]),(1080,h),flags=cv2.INTER_LINEAR);g=fin(F,x.astype(np.float32)*1.35,h);n=int(60*io(cl((t-.9)/1.5)));g.tx(f'{max(n,1)} 張',64,960,230,A_,BK);cred(g,'太陽系全家福，1990｜'+NJ,1412)
def px(F,t,T,A_):
    F[:,:,:3]=0;F[:,:,3]=255;a=img('pbd');hh,ww=a.shape[:2];x0,y0=int(ww*DX)-4,int(hh*DY)-4;h=1000;x=cv2.resize(a[y0-1:y0+8,x0:x0+9],(1080,1080),interpolation=cv2.INTER_NEAREST)[40:1040].astype(np.float32)*.55;g=fin(F,x,h)
    p=ea((t-.3)/.4);X,Y,W_=540,470,480*p
    g.rect(X-W_/2,Y-W_/2,W_,W_,(.05,.07,.12),1,4)
    for a_,b_ in(((-1,-1),(1,-1)),((1,-1),(1,1)),((1,1),(-1,1)),((-1,1),(-1,-1))):g.line([(X+a_[0]*W_/2,Y+a_[1]*W_/2),(X+b_[0]*W_/2,Y+b_[1]*W_/2)],CRM,7)
    g.tx('一個像素',540,190,60,CRM,BK,al=.5,a=p);q=ea((t-.9)/.4)
    for i in range(5):g.dot(X,Y,29+i*9,(.55,.75,1),.10*q)
    g.dot(X,Y,29*q,(.72,.86,1));g.tx('地球',X+62,Y+24,66,A_,BK,a=q);title(g,t,'不到\n一個像素',64,900,950,150);foot(g,'示意：地球約 0.12 個像素寬')
S['o04']=[(0,dot(1,1.,0,1,'你認識的\n每一個人',False,True,'都在這張照片裡')),(1,dot(1,7.,.9,1.6,'就是\n這個小點')),(2,T_('vg1','1990 年\n情人節','航海家一號，離地球 60 億公里',NJ,(.05,0,1,1))),(3,T_('vj1','行星\n早就拍完了','它在 1979 年拍的木星','NASA，1979｜公有領域',(0,0,1,1))),(4,T_('sg2','卡爾・薩根','天文學家，希望它回頭再拍一次','NASA／JPL，1980｜公有領域',(.2,.05,.8,1))),(5,T_('vf5','對著太陽\n很危險','同一天拍的，右邊就是太陽',NJ,(.35,.3,1,1))),(6,pan),(7,px),(8,vid('mx39770','34 分鐘後\n關掉相機','',ss=1,gain=1.3,credit=Q)),(9,T_('vg3','再也\n沒有打開','省下電，繼續往外飛',NJ,(.1,0,.95,1))),(10,vid('mx939','最後一張\n你會拍誰？','留言告訴我',ss=1,credit=Q))]
EP={}
for k in C:
    m=f'/tmp/w/n{k}.mp3';j=f'/tmp/w/{k}.json'
    if not os.path.exists(j):json.dump(al(m,C[k]),open(j,'w'),ensure_ascii=False)
    R,D=json.load(open(j));q=lambda i:max(0,R[i[0]][0]+i[1]) if isinstance(i,tuple) else (max(0,R[i][0]-.07) if i else 0);EP[k]=([(q(i),f) for i,f in S[k]],[tuple(r) for r in R],D)
if __name__=='__main__':
    k=sys.argv[1];s,c,du=EP[k]
    if len(sys.argv)>2:render('jf',A,s,c,sys.argv[2],sys.argv[3],'JIMFRAME',du)
    else:render('jf',A,s,c,None,None,'JIMFRAME',du,stills=f'/tmp/st/{k}n.jpg');print(du,[r[0] for r in c])
