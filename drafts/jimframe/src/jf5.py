"""@jimframe 試驗片 D01–D04（從長片《抓住一瞬間》拆出來的短片）"""
import sys;sys.path.insert(0,'/tmp/vv')
import jf3
from jf3 import *
from jf3 import _d
CL='/home/claude/L/film/clip/';_v={}
def vf_(n,t):
    k=int(t*30);c=_v.get(n)
    if c is None or k<c[1] or k>c[1]+40:cap=cv2.VideoCapture(CL+n+'.mp4');cap.set(1,k);c=[cap,k-1,None];_v.clear();_v[n]=c
    while c[1]<k:
        ok,x=c[0].read();c[1]+=1
        if ok:c[2]=x
    return c[2]
def clip(n,big_,sub='',credit='',fx=.5,ss=0,first=False):
    def d(F,t,T,A):
        x=cv2.resize(vf_(n,t+ss),(1707,DH),interpolation=cv2.INTER_AREA);o=int(cl(fx*1707-540,0,627));F[:DH,:,:3]=x[:,o:o+W];panel(F);g=C(F);edge(g);t2=t+(1 if first else 0);by,_=title(g,t2,big_,64,945 if '\n' in big_ else 1110,950,150)
        if sub:g.tx(sub,66,by+72,46,CRM,TM,a=ea((t2-.4)/.3),mw=940)
        cred(g,credit,1412)
    return d
RC='Robert Cornelius，1839｜公有領域'
def still(g,t,T,A):
    title(g,t+.1,'不能動',64,390,950,230);m=15*cl((t-.2)/max(1,T-.6));x,y=300,880;g.ring(x,y,210,CRM,14);a=-M.pi/2+m/15*2*M.pi*.25*4;g.line([(x,y),(x+150*M.cos(a),y+150*M.sin(a))],A,16);g.dot(x,y,18,A);g.tx(f'{int(m)}',800,960,330,A,AN,al=.5);g.tx('分鐘',800,1090,90,CRM,BK,al=.5)
def shaky():
    a=base('sc',.5,.42,1.0).astype(np.float32);o=np.zeros_like(a);r=np.random.default_rng(3)
    for i in range(26):
        u=i/25;dx=70*M.sin(u*5)+r.normal(0,6);dy=26*M.sin(u*9);o+=cv2.warpAffine(a,np.float32([[1,0,dx],[0,1,dy]]),(W,DH),borderMode=cv2.BORDER_REPLICATE)
    return o/26/255
D1=[(0,top('sc','站了\n10～15 分鐘','就為了拍這張自拍',RC,(0,.02,1,.72),first=True)),(3.4,note('1839\n費城','他三十歲，家裡是賣燈的',mx=290,y=720)),(8.2,top('dg','架好相機','示意：早期的銀版相機','Roi Boshi｜CC BY-SA 3.0',(0,.1,1,.92))),(11.5,N(still)),(13.55,demo(bs('sc',.5,.42),lambda:st('shk',shaky),'一動，就糊','左邊是模擬效果',2.1,.7,lb='動了',la='沒動',credit=RC+'（模糊為後製示範）')),(17.05,top('sc2','頭髮\n還是亂的','',RC,(.22,.12,.85,.52))),(19.35,top('sc3','最早的\n自拍之一','Robert Cornelius，1839',RC,(0,0,1,.8))),(22.4,note('你撐得\n住嗎？','十分鐘都不動，留言告訴我',mx=290,y=720))]
K1=[(0,'拍這張自拍，他站了十到十五分鐘','For this selfie, he stood 10 to 15 minutes.'),(3.55,'一八三九年，美國費城','Philadelphia, 1839.'),(6.3,'他三十歲，家裡是賣燈的','He was thirty. His family sold lamps.'),(8.35,'他在院子裡架好相機，走到鏡頭前面','He set up a camera and stepped in front.'),(11.6,'然後，就不能動了','Then he couldn’t move.'),(13.7,'因為那時候的感光板很慢','Plates were slow back then.'),(15.75,'一動，就糊了','Move, and it blurs.'),(17.2,'你看他的頭髮，還是亂的','Look, his hair’s still a mess.'),(19.4,'這是現在還看得到的，最早的自拍之一','One of the earliest surviving selfies.'),(22.5,'換成是你，十分鐘不動，撐得住嗎？','Could you hold still for ten?')]
def wire(g,t,T,A):
    n=12;st_=3.9;u=(t-st_)/max(.5,T-st_-.5);hx_=-60+1200*cl(u);title(g,t+.1,'12 台相機' if t<st_ else '馬自己按快門',64,390,950,170);g.line([(40,1130),(1040,1130)],CRM,8)
    for i in range(n):
        x=85+i*83;p=ea((t-.2-i*.09)/.2);hit=u>0 and hx_>x;w=ea((t-2.2-i*.09)/.2);g.rect(x-33,560,66,58,A if hit else CRM,p,8);g.dot(x,589,16*p,INK)
        g.line([(x,618),(x,618+512*w)] if not hit else [(x,618),(x+18,680)],A if hit else CRM,4,.85*w)
        if hit and hx_-x<70:g.dot(x,589,110*(1-(hx_-x)/70),(1,1,1),.6)
    if u>0:
        s=vf_('muy',(t*1.0)%19);m=(s[150:1010,60:1860].mean(2)<115).astype(np.uint8)*255;m=cv2.resize(m,(380,182),interpolation=cv2.INTER_AREA).astype(np.float32)/255;q=g.c;q.save()
        im_=np.zeros((182,380,4),np.uint8);im_[...,3]=(m*255).astype(np.uint8)
        for c_ in range(3):im_[...,c_]=(m*CRM[2-c_]*255).astype(np.uint8)
        im_=np.ascontiguousarray(im_);sf=cairo.ImageSurface.create_for_data(memoryview(im_.reshape(-1)),cairo.FORMAT_ARGB32,380,182,380*4);q.set_source_surface(sf,hx_-190,952);q.paint();q.restore()
    g.tx('示意圖，馬的剪影取自 Muybridge 原作',1016,1440,34,CRM,TM,al=1,a=.75)
def feet2(F,t,T,A):
    if 'him' not in _d:_d['him']=cv2.imread('s/him.jpg')
    a=_d['him'];h,w=a.shape[:2];k=io(t/1.0);z0=DH/(h*.86);z=z0+(2.35-z0)*k;cx=w*(.5+(.375-.5)*k);cy=h*(.43+(.135-.43)*k);F[:DH,:,:3]=cv2.warpAffine(a,np.float32([[z,0,540-z*cx],[0,z,DH/2-z*cy]]),(W,DH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);panel(F);g=C(F);edge(g)
    p=ea((t-1.75)/.4);g.ring(560,600,190+50*(1-p),A,12,p)
    title(g,t if t<1.6 else t-1.6,'答案：會' if t<1.6 else '腳收在肚子下',64,1110,950,140);cred(g,'《The Horse in Motion》，Eadweard Muybridge，1878｜公有領域',1412)
MU='Eadweard Muybridge｜公有領域'
D2=[(0,clip('muy','四腳會離地嗎？','馬在跑的時候',MU+'（原作動畫）',first=True)),(3.85,note('眼睛\n看不出來','實在太快了',mx=230,y=740)),(6.05,top('mb','1878\n加州','攝影師 Eadweard Muybridge','作者不詳｜CC BY-SA 4.0',(.12,.14,.88,.6))),(8.3,N(wire)),(14.75,feet2),(19.85,top('eps','以前\n常這樣畫','四隻腳前後伸直','Théodore Géricault，1821｜公有領域',(.0,.3,.62,1))),(22.8,top('eps2','其實\n畫錯了','跑的時候，腳不會這樣','Théodore Géricault，1821｜公有領域',(.5,.42,.98,.92))),(24.3,note('你猜\n對了嗎？','留言告訴我',mx=290,y=720))]
K2=[(0,'馬在跑的時候','When a horse gallops,'),(1.35,'四隻腳會不會同時離開地面？','do all four feet leave the ground?'),(4.0,'用眼睛看，看不出來','The eye can’t tell.'),(6.2,'一八七八年，有人在跑道旁邊','In 1878, beside a track,'),(8.9,'排了十二台相機','twelve cameras were lined up'),(10.3,'再拉起十二條線','with twelve wires.'),(12.0,'馬碰到線，快門就自己按下去','The horse hit a wire, the shutter fired.'),(14.9,'答案是，會','The answer: yes.'),(16.5,'不過，是四隻腳都收在肚子下面的時候','But with the legs tucked under.'),(19.95,'以前的畫家，常常畫成前後伸直','Painters often drew them outstretched.'),(22.95,'其實畫錯了','They had it wrong.'),(24.45,'這一題，你猜對了嗎？','Did you guess right?')]
DA='Louis Daguerre，1838｜公有領域'
def road(g,t,T,A):
    sw=2.45;f=1-io((t-sw)/.8);title(g,t+.1 if t<sw else t-sw,'有馬車、有行人' if t<sw else '都不見了',64,390,950,190);g.rect(64,480,952,820,CRM,.12,20)
    for x in(64,790):g.rect(x,480,226,820,CRM,.35,16)
    for i in range(6):
        for x in(64+40,64+130,790+40,790+130):g.rect(x,520+i*130,54,76,INK,.6,6)
    r=np.random.default_rng(5)
    for i in range(26):
        v=r.uniform(60,170)*(1 if i%2 else -1);y=490+(r.uniform(0,800)+v*t)%790;x=r.choice((330,370,720,755))+r.uniform(-12,12);g.dot(x,y,13,A,f);g.rect(x-10,y+12,20,26,A,f,8)
    for i in range(4):
        v=(120,-150,170,-110)[i];y=500+(i*210+v*t)%700;x=450+(i%2)*150;g.rect(x-40,y,80,90,CRM,f,12);g.dot(x-44,y+80,18,CRM,f);g.dot(x+44,y+80,18,CRM,f)
    p=ea((t-sw-.5)/.4);g.dot(345,1190,15,A,p);g.rect(333,1206,24,34,A,p,8)
    g.tx('示意圖',1016,1440,34,CRM,TM,al=1,a=.75)
def expo(g,t,T,A):
    title(g,t+.1,'曝光好幾分鐘',64,390,950,160,INK);g.rect(64,520,952,360,INK,1,24);k=cl((t-.2)/(T-.6))
    for i in range(3):
        u=(t*.9+i/3)%1;x=90+900*u;g.dot(x,640,30,CRM,.85*(1-k)+.06);g.rect(x-24,668,48,80,CRM,.85*(1-k)+.06,14)
    g.rect(820,560,150,280,CRM,1,8);g.tx('會動的',330,840,50,CRM,TM,al=.5);g.rect(64,980,952,90,INK,.2,16);g.rect(64,980,952*k,90,INK,1,16);g.tx('動得越快，越留不下來',540,1210,76,INK,BK,al=.5,a=ea((t-1.7)/.3),mw=950)
def man(F,t,T,A):
    if 'bt' not in _d:_d['bt']=cv2.imread('s/bt.jpg')
    a=_d['bt'];h,w=a.shape[:2];k=io(t/1.9);z0=DH/h;z=z0+(3.6-z0)*k;cx=w*(.42+(.205-.42)*k);cy=h*(.5+(.79-.5)*k);cx=max(cx,540/z);cy=min(cy,h-DH/2/z);F[:DH,:,:3]=cv2.warpAffine(a,np.float32([[z,0,540-z*cx],[0,z,DH/2-z*cy]]),(W,DH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);panel(F);g=C(F);edge(g);p=ea((t-1.8)/.3);g.ring((.205*w-cx)*z+540,(.79*h-cy)*z+DH/2,150+60*(1-p),A,12,p);title(g,t if t<2.4 else t-2.4,'只剩一個人' if t<2.4 else '停下來擦鞋',64,1110,950,140);cred(g,DA,1412)
D3=[(0,top('bt','這條街上\n有很多人','但是你看不到',DA,(.0,.0,.78,1),first=True)),(2.55,note('1838\n巴黎','聖殿大道',mx=290,y=720)),(4.85,N(road)),(9.75,N(expo,'acc')),(13.5,man),(19.6,top('bt2','最早被\n拍到的人','一般認為是他',DA,(.05,.55,.45,1))),(23.05,top('sl','你想讓\n誰消失？','哪個景點？留言告訴我','示意：士林夜市｜NevinThompson，2019｜CC BY-SA 4.0',(0,0,1,1)))]
K3=[(0,'這條街上，其實有很多人','This street was full of people.'),(2.7,'這是一八三八年的巴黎','This is Paris in 1838.'),(4.95,'街上有馬車，也有行人','Carriages, people walking.'),(7.35,'但是照片裡，幾乎都不見了','In the photo, nearly all gone.'),(9.9,'因為曝光要好幾分鐘','The exposure took minutes.'),(11.5,'會動的，都留不下來','Anything moving left no trace.'),(13.6,'只有左下角，留下一個人影','Except one figure, bottom left.'),(16.05,'一般認為，他剛好停下來擦鞋','He likely stopped for a shoeshine,'),(18.5,'站得夠久','and stood long enough.'),(19.75,'他很可能是，最早被拍進照片裡的人','Probably the first person ever photographed.'),(23.2,'如果可以','If you could,'),(24.15,'你想讓哪個景點的人，全部消失？','which spot would you empty?')]
def roll2(g,t,T,A):
    title(g,t+.1,'壓平藥水',64,390,950,210);k=cl((t-.3)/(T-.9));y0=520+560*k
    g.rect(390,y0-420 if 0 else 500,140,800,CRM,1,8);g.rect(550,500,140,800,A,1,8);g.rect(530,500,20,max(0,y0-500+60),hx('#6FA9A0'))
    for x,s in((330,1),(750,-1)):g.dot(x,y0+60,92,CRM);a=t*4*s;g.line([(x-60*M.cos(a),y0+60-60*M.sin(a)),(x+60*M.cos(a),y0+60+60*M.sin(a))],INK,12)
    g.tx('底片',300,1290,52,CRM,TM,al=1);g.tx('相紙',780,1290,52,A,TM);g.tx('示意圖',1016,1440,34,CRM,TM,al=1,a=.75)
def nosh(g,t,T,A):
    title(g,t+.1,'不要甩',64,390,950,260,INK);k=max(0,1-max(0,t-1.7)/.3);a=.28*M.sin(t*22)*k;q=g.c;q.save();q.translate(540,1220);q.rotate(a);g.rect(-210,-700,420,500,CRM,1,14);g.rect(-178,-668,356,356,hx('#22344A'),1,4);g.dot(60,-560,44,A);g.rect(-178,-420,356,108,hx('#4F6B4A'),1,4);q.restore();p=ea((t-1.7)/.25);RD=hx('#D8432F');g.dot(800,1060,120*p,RD);g.line([(750,1010),(850,1110)],CRM,24,p);g.line([(850,1010),(750,1110)],CRM,24,p);g.tx('Polaroid 官方：可能傷到照片',540,1400,62,INK,BK,al=.5,a=ea((t-2)/.3),mw=950)
D4=[(0,clip('p3945','拍立得\n拍得慢嗎？','其實很快','cottonbro studio｜Pexels',first=True)),(3.15,top('m95','1948\n第一台','Polaroid Land Camera Model 95','Joe Haupt｜CC BY-SA 2.0',(0,.02,1,.92))),(6.0,N(jf3.big('1/60','秒，最快的快門','拍，只要這麼久'),'acc')),(9.35,note('那你在\n等什麼？','',mx=270,y=760)),(10.6,N(jf3.big('藥水','等它自己反應',''),'acc')),(11.85,N(roll2)),(16.1,clip('p7206a','自己的\n小暗房','每一張都有','示意：Tima Miroshnichenko｜Pexels',fx=.55)),(19.6,N(nosh,'acc')),(24.65,top('pl4','你以前\n會甩嗎？','留言告訴我','Andrik Langfield Petrides｜CC0',(.25,0,.85,1)))]
K4=[(0,'拍立得要等一下','Polaroids make you wait,'),(1.4,'不是因為它拍得慢','but not because they’re slow.'),(3.25,'一九四八年，第一台拍立得開始賣','The first one went on sale in 1948.'),(6.1,'它的快門，最快可以到六十分之一秒','Its shutter reached 1/60 of a second.'),(9.45,'那你在等什麼？','So what are you waiting for?'),(10.7,'等藥水','The chemicals.'),(11.95,'相機裡有滾輪，會把藥水壓平','Rollers spread them flat'),(14.5,'夾在兩張紙的中間','between two sheets.'),(16.35,'所以每一張照片，都有自己的小暗房','Every photo has its own tiny darkroom.'),(19.7,'對了，拍完不要甩','Oh, and don’t shake it.'),(21.7,'官方說，甩了反而可能傷到照片','Polaroid says it can harm the photo.'),(24.85,'你以前，是不是也會甩？','You used to shake it too, right?')]
EP={'d01':(D1,K1,25.9),'d02':(D2,K2,26.6),'d03':(D3,K3,27.4),'d04':(D4,K4,27.2)}
if __name__=='__main__':
    k=sys.argv[1];S,Cp,du=EP[k]
    if len(sys.argv)>2:render('jf',A,S,Cp,sys.argv[2],sys.argv[3],'JIMFRAME',du)
    else:
        render('jf',A,S,Cp,None,None,'JIMFRAME',du,stills=f'st{k}.jpg');a=cv2.imread(f'st{k}.jpg');cv2.imwrite(f'st{k}.jpg',np.hstack([cv2.resize(cv2.imread(f'st{k}.jpg0.png'),(300,533)),a])[:460])
