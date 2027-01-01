"""2027 題材四支：N01 日全食、N02 第一張照片回家、N03 元宵節三顆星、N04 翻拍老照片"""
import sys,os,json;sys.path[:0]=['/tmp/vv','/tmp/w']
import jf21,rv,cv2,numpy as np,math
from jf21 import T_,vid,top,render,A,Q
from rv import CK,CRM,INK,BK,TM,AN,ea,io,cl,fframe,cred,title
from al import al
ns={};exec(open('/tmp/w/n_txt.py').read(),ns);C=ns['C'];S={}
rv.OX.update({'mx924':.62,'mx556':.75,'mx4305':.40,'mx4853':.55,'mx4656':.5,'mx4644':.5,'mx4764':.5,'mx42031':.5,'mx4390':.6,'mx4083':.5,'mx4149':.55,'mx4433':.5})
def img(k,_c={}):
    if k not in _c:_c[k]=cv2.imread(f'/tmp/vv/s/{k}.jpg')
    return _c[k]
def foot(g,s):g.tx(s,66,1452,28,CRM,TM,a=.75,mw=940)
# 月亮遮太陽＋計時
def cover(g,t,T,A_):
    p=io(cl(t/1.5));cx,cy,r=540,560,215
    for k in range(10,0,-1):g.dot(cx,cy,r+k*16,(1,.93,.78),.035+.05*cl((p-.9)/.1))
    g.dot(cx,cy,r,(1,.82,.36));g.dot(cx-470*(1-p),cy-130*(1-p),r+6,(.05,.06,.09))
    s=int(383*io(cl((t-1.5)/1.3)));
    if t>1.4:g.tx(f'{s//60} 分 {s%60:02d} 秒',540,1020,170,A_,BK,al=.5)
    foot(g,'示意動畫｜最長 6 分 23 秒，埃及路克索附近')
def exp84(g,t,T,A_):
    n=int(84*cl((t-1.9)/1.4));g.tx('曝光',64,560,90,CRM,BK,a=ea((t-1.7)/.3))
    if t>1.8:g.tx(f'{n} 秒',64,820,270,A_,BK,mw=950)
def bars(g,t,T,A_):
    for y,l,v,w,c in((560,'那次天黑',176,.2,CRM),(860,'光是拍一張',84,1.1,A_)):
        p=io(cl((t-w)/.7))
        if p<=0:continue
        g.tx(l,64,y,64,c,BK,a=p);g.rect(64,y+36,952,70,(0,0,0),.5,12);g.rect(64,y+36,952*v/176*p,70,c,1,12);g.tx(f'{int(v*p)} 秒',1016,y,92,c,BK,al=1,a=p)
    foot(g,'1851 年 7 月 28 日，柯尼斯堡｜出處：Astronomy、AcHA 2005')
def anno(F,t,T,A_):
    a=img('gr0');h0=290;H_=int(1080*a.shape[0]/a.shape[1]);rv.bgi(F,a,'gr0');F[:,:,:3]=(F[:,:,:3]*.35).astype(np.uint8);F[h0:h0+H_,:,:3]=cv2.resize(a,(1080,H_),interpolation=cv2.INTER_AREA);g=CK(F)
    for w,x,y,tx,ty,s in((.35,.56,.47,590,1180,'穀倉屋頂'),(2.,.10,.28,64,1180,'房子'),(2.9,.345,.42,330,1180,'梨樹')):
        p=ea((t-w)/.35)
        if p<=0:continue
        X,Y=1080*x,h0+H_*y;g.line([(tx+70,ty-62),(tx+70+(X-tx-70)*p,ty-62+(Y-ty+62)*p)],A_,7);g.dot(X,Y,17*p,A_);g.dot(X,Y,8*p,CRM);g.tx(s,tx,ty,70,A_ if w<1 else CRM,BK,a=p)
    foot(g,'Niépce，約 1827｜1952 年強化過的版本｜公有領域')
# 2/20 20:00 台北往東看（ephem 算的仰角、方位）
def sky(F,t,T,A_):
    x=fframe('mx4148',2+t*.5);F[:,:,:3]=np.clip(x*.62,0,255).astype(np.uint8);F[:,:,3]=255;g=CK(F);k=68;mx,my=620,600
    P=[('月亮',0,0,0),('木星',-1.4,5.1,.5),('火星',-4.9,-4.5,1.)]
    J,M=[(mx+x*k,my-y*k) for _,x,y,_ in P[1:]]
    p=io(cl((t-1.3)/.9));g.line([J,(J[0]+(mx-J[0])*min(1,p*2),J[1]+(my-J[1])*min(1,p*2))],CRM,4,.55 if p>0 else 0)
    if p>.5:q=p*2-1;g.line([(mx,my),(mx+(M[0]-mx)*q,my+(M[1]-my)*q)],CRM,4,.55)
    for i in range(6):g.dot(mx,my,66+i*16,(1,.97,.88),.06)
    g.dot(mx,my,60,(.99,.97,.90));g.tx('月亮',mx+100,my+22,66,CRM,BK,a=ea((t-.1)/.3))
    for (X,Y),n,c,w in((J,'木星',(1,.97,.86),.5),(M,'火星',(1,.56,.32),1.)):
        e=ea((t-w)/.3)
        for i in range(4):g.dot(X,Y,20+i*9,c,.13*e)
        g.dot(X,Y,15*e,c);g.tx(n,X+52,Y+22,66,c,BK,a=e)
    g.tx('2 月 20 日 晚上 8 點',64,1075,84,A_,BK,a=ea((t-.2)/.4),mw=950);g.tx('台北，往東邊看',66,1155,50,CRM,BK,a=ea((t-.5)/.4));foot(g,'位置用星曆計算，月亮大小有放大')
def dusk(F,t,T,A_):
    x=fframe('mx4839',t);F[:,:,:3]=(x*.8).astype(np.uint8);F[:,:,3]=255;g=CK(F);X,Y=600,520;p=ea((t-.4)/.5)
    for i in range(7):g.dot(X,Y,20+i*11,(1,.98,.9),.10*p)
    g.dot(X,Y,19*p,(1,.98,.92));g.dot(X+46,Y-24,9*ea((t-.9)/.4),(1,.45,.22))
    g.tx('金星',X-190,Y+22,62,CRM,BK,a=p);g.tx('火星',X+84,Y-26,62,(1,.62,.4),BK,a=ea((t-.9)/.4))
    title(g,t,'11 月 25 日\n傍晚',64,960,950,150);g.tx('往西南邊看，比月亮的寬度還近',66,1200,48,A_,BK,a=ea((t-.5)/.3),mw=940);foot(g,'示意圖，亮度與距離用星曆計算')
def expo(F,t,T,A_):
    """同一顆月亮，把亮度往下拉"""
    p=io(cl((t-1.5)/1.4));x=fframe('mx4305',20+t);s=x.astype(np.float32);b=cv2.GaussianBlur(s,(0,0),42);s=s*(3.4-2.5*p)+b*(4.5*(1-p));F[:,:,:3]=np.clip(s,0,255).astype(np.uint8);F[:,:,3]=255;g=CK(F)
    g.line([(930,420),(930,1000)],CRM,8,.55);Y=450+500*p;g.dot(930,Y,34,A_)
    for i in range(8):a_=i*math.pi/4;g.line([(930+46*math.cos(a_),Y+46*math.sin(a_)),(930+62*math.cos(a_),Y+62*math.sin(a_))],A_,7)
    title(g,t,'亮度往下拉' if t>1.35 else '太亮，變成一團',64,1130,950,150);foot(g,'示意：同一段月亮影片，調整亮度')
def phone(g,x,y,w,h,a,c=CRM):
    q=g.c;q.save();q.translate(x,y);q.rotate(a);g.rect(-w/2,-h/2,w,h,c,1,16);g.rect(-w/2+8,-h/2+6,w-16,h-12,INK,1,10);q.restore()
def flat(F,t,T,A_):
    """側面看：手機跟照片平行"""
    x=fframe('mx3977',t);F[:,:,:3]=(x*.75).astype(np.uint8);F[:,:,3]=255;g=CK(F);p=ea((t-2.)/.5);a=.38*(1-p);yy=620
    g.rect(150,1030,780,26,A_,1,6);g.tx('照片',150,1130,62,A_,BK,a=ea((t-.2)/.3));e=ea((t-1.1)/.35)
    if e>0:
        phone(g,540,yy,520,54,a);g.tx('手機',150,yy-80,62,CRM,BK,a=e)
        for X in(330,540,750):g.line([(X,yy+50),(X,1010)],CRM,5,.5*p)
        if p>.5:g.tx('平行',800,840,74,A_,BK,a=p)
    foot(g,'從側面看的示意圖')
def put(F,k,Q4,sh=1):
    a=img(k);h,w=a.shape[:2];M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(Q4));o=cv2.warpPerspective(a,M,(1080,1920),flags=cv2.INTER_AREA);m=cv2.warpPerspective(np.full((h,w),255,np.uint8),M,(1080,1920));m=(m/255.)[...,None];F[:,:,:3]=(F[:,:,:3]*(1-m)+o*sh*m).astype(np.uint8)
CD='C. 1935 年，台灣的結婚照｜Joe Lewis｜CC BY-SA 2.0'.replace('C. ','約 ')
def trap(F,t,T,A_):
    rv.bgi(F,img('tw2'),'tw2');F[:,:,:3]=(F[:,:,:3]*.5).astype(np.uint8);k=150*(ea((t-.3)/.5)-ea((t-2.)/.45));put(F,'tw2',[(290+k,230),(790-k,230),(790+k*.5,930),(290-k*.5,930)]);g=CK(F)
    title(g,t,'擺正，才是方的' if t>1.95 else '手機一歪\n變梯形',64,1120 if t>1.95 else 1060,950,120);cred(g,CD,1452)
def glare(F,t,T,A_):
    rv.bgi(F,img('tw1'),'tw1');F[:,:,:3]=(F[:,:,:3]*.5).astype(np.uint8);put(F,'tw1',[(284,230),(796,230),(796,930),(284,930)])
    p=io(cl((t-1.1)/.9));g0=np.zeros((1920//8,1080//8),np.float32);cv2.ellipse(g0,(int((520+640*p)/8),int((560-420*p)/8)),(22,34),25,0,360,1,-1);g0=cv2.resize(cv2.GaussianBlur(g0,(0,0),9),(1080,1920))[...,None]*(1-p)
    m=np.zeros((1920,1080,1),np.float32);m[230:930,284:796]=1;F[:,:,:3]=np.clip(F[:,:,:3]+330*g0*m,0,255).astype(np.uint8);g=CK(F)
    title(g,t,'換個方向\n不開閃燈' if p>.3 else '有反光？',64,1060,950,120);cred(g,TW1,1452)
TW1='花蓮，日治時期的新年合照｜花蓮縣文化局｜CC BY 3.0 TW'
AL='匈牙利家庭相簿，1930 年代｜公有領域'
def page(F,t,T,A_):
    """整頁相簿一起拍"""
    x=fframe('mx4656',3);F[:,:,:3]=(cv2.GaussianBlur(x,(0,0),18)*.5).astype(np.uint8);F[:,:,3]=255;g=CK(F);g.rect(90,220,900,790,(.20,.16,.13),1,8)
    for k,(x0,y0,w),an in(('al3',(125,270,470),-.03),('al4',(560,420,390),.05),('al2',(150,640,420),.03)):
        h=w*img(k).shape[0]/img(k).shape[1];c_=(x0+w/2,y0+h/2);R=lambda X,Y:(c_[0]+X*math.cos(an)-Y*math.sin(an),c_[1]+X*math.sin(an)+Y*math.cos(an));put(F,k,[R(-w/2,-h/2),R(w/2,-h/2),R(w/2,h/2),R(-w/2,h/2)])
    g=CK(F);p=ea((t-2.1)/.35)
    if p>0:
        d=40*(1-p)
        for X,Y,a,b in((70-d,200-d,1,1),(1010+d,200-d,-1,1),(70-d,1030+d,1,-1),(1010+d,1030+d,-1,-1)):g.line([(X,Y),(X+110*a,Y)],A_,12);g.line([(X,Y),(X,Y+110*b)],A_,12)
    title(g,t,'整頁一起拍' if t>2.1 else '不要硬撕',64,1180,950,130);cred(g,AL,1452)
def back(F,t,T,A_):
    """照片翻面"""
    rv.bgi(F,img('al0'),'al0');F[:,:,:3]=(F[:,:,:3]*.5).astype(np.uint8);p=io(cl((t-.3)/.8));c=math.cos(math.pi*p);w=400*abs(c)+2;y0,y1=330,960
    if c>0:put(F,'al0',[(540-w,y0),(540+w,y0),(540+w,y1),(540-w,y1)])
    g=CK(F)
    if c<=0:
        g.rect(540-w,y0,2*w,y1-y0,(.91,.87,.78),1,4)
        if p>.97:
            for i,s in enumerate(('民國五十二年','阿公、阿嬤','在老家門口')):g.ns=1;g.tx(s,230,500+i*130,84,(.22,.27,.45),TM,a=ea((t-1.15-i*.12)/.3));g.ns=0
    title(g,t,'背面也拍',64,1150,950,150);foot(g,'背面文字是示意｜照片：'+AL)
_E=os.path.exists
V=vid;G4='CC BY-SA 4.0'
S['n01']=[(0,T_('cor0','中午過後\n會天黑','2027 年 8 月 2 日','2024 年日全食｜Brucewaters｜CC BY 4.0',(.12,0,.88,1),1050,True)),(1,T_('lx1','在埃及\n路克索一帶','','路克索神殿｜Marc Ryckaert｜CC BY 3.0',(.05,0,.95,1))),((1,1.7),V('mx4149',ss=1,gain=.7,draw=cover)),(2,T_('dia1','下一次\n2114 年','陸地上，要看到這麼長的',"Carsonmccall｜"+G4,(.2,0,.9,1))),(3,T_('tp0','台灣\n看不到','','台北松山，2024｜Ounfs Robmmy 238｜CC0',(.0,0,.85,1))),(4,T_('dag','第一張\n是哪一年？','這也是那個年代拍的，1846 年','John Plumbe Jr.｜Getty Museum｜CC BY 4.0',(.03,.03,.97,.97))),(5,T_('brk','1851 年','第一張拍成功的日全食','Berkowski，1851｜公有領域',(0,0,1,1))),(6,T_('kgs','天文台找了\n照相師傅','普魯士，柯尼斯堡','August Behrendsen，1846｜公有領域',(0,0,1,.95))),(7,V('mx2374',ss=0,gain=.9,draw=exp84)),(8,V('mx4048',ss=1,gain=.55,draw=bars)),(9,V('mx28901','沒時間\n重來','',ss=2,credit=Q)),(10,T_('brk','他拍到了','太陽外面那一圈光','Berkowski，1851｜公有領域',(.25,.0,1,.75))),(11,T_('cor0','日冕','平常太亮，看不到','Brucewaters｜CC BY 4.0',(.25,.05,.75,.8))),(12,T_('dia2','還沒\n全部遮住前','','奧勒岡州交通局，2017｜CC BY 2.0',(.05,0,.95,1))),(13,T_('eg3','眼睛\n戴日食眼鏡','一般太陽眼鏡不行','Margaret2332，2017｜CC BY 4.0',(0,0,.62,1))),((13,2.05),T_('fil0','鏡頭\n裝太陽濾鏡','','NASA／Bill Ingalls｜公有領域',(.1,0,.95,1))),(14,T_('eg0','要拍\n還是用看的？','留言告訴我','紐約，2017｜Daniel Case｜'+G4,(0,0,.8,1)))]
HRC='Harry Ransom Center，2020｜公有領域'
S['n02']=[(0,T_('gr2','最早的照片\n要回家了','約 1827 年，金屬板',HRC,(.0,.0,1,1),1050,True)),(1,T_('np0','尼埃普斯','Nicéphore Niépce，法國人','Léonard François Berger，1854｜公有領域',(.05,.05,.95,.85))),(2,V('mx924','二樓\n窗外的風景','',ss=6,gain=1.1,credit=Q)),((2,1.9),T_('ncam','用這種\n木箱相機','尼埃普斯的相機','Bertrand Labévue｜'+G4,(0,0,1,1))),(3,T_('gr2','看得出來嗎？','這是原本的樣子',HRC,(.12,.12,.88,.8))),(4,anno),(5,V('mx1911','帶去\n英國','',ss=0,credit=Q)),(6,V('mx924','沒有人知道\n它在哪','',ss=0,gain=.8)),(7,T_('trk','1952 年\n在大箱子裡','找到它的人是 Helmut Gernsheim','示意：老式旅行箱｜Jwhouk｜公有領域',(0,0,1,1))),(8,T_('hrc1','美國德州','Harry Ransom Center','Larry D. Moore，2012｜CC BY 4.0',(.0,0,.9,1))),((8,1.45),T_('gr4','一直\n放在這裡','','Daderot，2015｜公有領域',(.05,0,.95,1))),(9,T_('nst','今年 4 月底\n到 6 月底','法國，索恩河畔沙隆','Arnaud 25｜CC BY-SA 3.0',(.05,.02,.95,.8))),(10,T_('nh3','離那扇窗\n只有幾公里','他以前住的房子','Arnaud 25，2014｜CC BY-SA 3.0',(.05,0,.95,1))),(11,V('mx4048','一張照片\n曬好幾天','',ss=3,spd=2,credit=Q)),(12,V('mx4853','一天\n幾百張','',ss=1,credit=Q)),(13,V('mx43089','哪一張\n會留下來？','留言告訴我',ss=1))]
LA='2015 年台灣燈會｜曾成訓｜CC BY 2.0'
S['n03']=[(0,T_('ln3','看完花燈\n記得抬頭','2027 年 2 月 20 日，元宵節',LA,(.1,0,.9,1),1050,True)),(1,V('mx4433','月亮旁邊\n兩顆亮星','2 月 20 日晚上',ss=2,credit=Q)),(2,T_('ju1','偏白的\n是木星','','NASA／STScI，2024｜公有領域',(.0,0,1,1))),(3,T_('ma1','橘紅色的\n是火星','','NASA／ESA／STScI，1990｜公有領域',(.12,0,.88,1))),(4,V('mx4148','今年\n最亮的時候','木星 2／11，火星 2／19 前後',ss=1,credit=Q)),(5,V('mx28901','兩年兩個月\n輪到一次','火星',ss=1,credit=Q)),(6,sky),(7,V('mx556','找東西\n靠著拍','手不要晃',ss=3,credit=Q)),(8,expo),(9,T_('tp2','把屋簷\n拍進去','','大士爺廟｜Mk2010｜CC BY-SA 3.0',(.1,0,.9,1))),((9,1.6),T_('tp4','或是\n燈籠','','大龍峒保安宮，2021｜總統府｜CC BY 2.0',(.15,0,.9,1))),(10,T_('ln4','才知道\n你在哪裡','',LA,(.1,0,.9,1))),(11,V('mx4331','下雨\n也沒關係','',ss=1,credit=Q)),(12,dusk),(13,T_('ln2','你會去\n哪裡看燈？','留言告訴我','2008 年台灣燈會｜Elsie Lin｜CC BY-SA 2.0',(.15,0,.9,1)))]
S['n04']=[(0,V('mx4644','過年回家\n先找這個','',ss=0,first=True,credit=Q)),(1,V('mx4656','那本\n舊相簿','',ss=1,credit=Q)),(2,T_('tw1','全世界\n只有這一張','慢慢會褪色',TW1,(0,.08,1,.85))),(3,V('mx556','手機\n就可以','',ss=3,credit=Q)),(4,V('mx924','1 拿到窗邊','關頂燈，不要直射太陽',ss=8,gain=1.2,credit=Q)),(5,flat),(6,trap),(7,glare),(8,page),(9,back),(10,V('mx4764','這個人\n是誰？','一邊拍，一邊問',ss=0,credit=Q)),(11,T_('tw2','照片\n不會說故事','',CD,(.05,.03,.95,.62),860)),(12,T_('tw1','你們家\n最老的一張？','留言告訴我',TW1,(.1,.25,.95,.9)))]
EP={}
for k in C:
    m=f'/tmp/w/n{k}.mp3';j=f'/tmp/w/{k}.json'
    if not _E(j):json.dump(al(m,C[k]),open(j,'w'),ensure_ascii=False)
    R,D=json.load(open(j));q=lambda i:max(0,R[i[0]][0]+i[1]) if isinstance(i,tuple) else (max(0,R[i][0]-.07) if i else 0);EP[k]=([(q(i),f) for i,f in S[k]],[tuple(r) for r in R],D)
if __name__=='__main__':
    k=sys.argv[1];s,c,du=EP[k]
    if len(sys.argv)>2:render('jf',A,s,c,sys.argv[2],sys.argv[3],'JIMFRAME',du)
    else:render('jf',A,s,c,None,None,'JIMFRAME',du,stills=f'/tmp/st/{k}n.jpg');print(du,[r[0] for r in c])
