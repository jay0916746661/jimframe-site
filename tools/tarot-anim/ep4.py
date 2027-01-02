from kit2 import *
def s1(f,t,d):
    u=min(1,max(0,(t-.55)/.95));v=S(u);b=6*sin((t-1.5)*13)*np.exp(-(t-1.5)*4) if t>1.5 else 0
    put(f,frame_card(man(t*(u>=1))),W/2,CY,.95,180*(1-v)+b)
def s2(f,t,d):
    a=5*sin(t*2.6)*np.exp(-t*.25);r=math.radians(a);put(f,R12,W/2+sin(r)*600,200+cos(r)*610,.82,a)
    x,y=(305-428)*.82,(40-725)*.82
    ring(f,W/2+20+sin(r)*80,330,95,80,(t-1.2)/.5)
def s3(f,t,d):
    put(f,R12,W/2,CY-20,.80+.02*t/d,1.5);f[120:1440]*=.94
    stamp(f,'叛徒',W/2,760,230,-9,(t-d*.62)/.16);text(f,'Il Traditore',W/2,1010+60,T1(84),RED,E((t-d*.62-.25)/.35))
BR=np.ones((1300,W,3),'f4')*np.array((196,152,118),'f4')
_r=np.random.default_rng(5)
for j in range(0,20):
    for i in range(-1,9):
        x=i*140+(j%2)*70;c=np.array((196,152,118))+_r.normal(0,7)+_r.normal(0,3,3);cv2.rectangle(BR,(x+4,j*68+4),(x+135,j*68+63),tuple(map(float,c)),-1)
        
for j in range(21): cv2.line(BR,(0,j*68),(W,j*68),(168.,128.,98.),5)
BR=np.clip(BR+cv2.GaussianBlur(_r.normal(0,1,BR.shape[:2]).astype('f4'),(0,0),2)[...,None]*16,0,255)
MU=cv2.rotate(MAN,cv2.ROTATE_180);MF=cv2.rotate(MM,cv2.ROTATE_180).astype('f4')
def s4(f,t,d):
    z=1+.05*t/d;f[130:1430]=BR[:1300]
    for i,(x,c) in enumerate([(230,(206,70,54)),(560,(66,98,140)),(880,(220,172,74))]):
        u=(t-.25-i*.85)/.8
        if u<=0: continue
        sc=.80;h,w=MU.shape;M=np.float32([[sc,0,x-w*sc*.43-30],[0,sc,300+(i%2)*60-130+(0)]]);m=cv2.warpAffine(MU,M,(W,1300));g=cv2.warpAffine(MF,M,(W,1300))
        rv=np.clip((u*1250-np.arange(1300))/60,0,1)[:,None].astype('f4');m,g=(m*rv)[...,None],(g*rv)[...,None]*.80;R=f[130:1430];R*=1-g;R+=np.array(c,'f4')*g;R*=1-m;R+=np.array(INK,'f4')*m
        cv2.line(f,(x+5,130),(x+5,470),(70.,48.,34.),9,cv2.LINE_AA) if 0 else None
    text(f,'示意圖',W-120,1395,SB(30),(250,240,225),1)
def s5(f,t,d):
    put(f,frame_card(man(0)),W/2,CY+110,.82,180+2*sin(t*2));text(f,'1781',W/2,205,T1(140),RED,E(t/.35))
    u=(t-d*.72)/.16;stamp(f,'弄錯了？',W/2,870,150,-8,u)
def s6(f,t,d):
    im=frame_card(man(t));u=S((t-1.3)/1.1);z=.92+1.0*u;crop_zoom(f,im,im.shape[1]/2*(1-u)+(500)*u,im.shape[0]/2*(1-u)+(970)*u,z,0)
    if u>=1: ring(f,W/2+118,CY+20,150,135,(t-d*.55)/.5)
def s7(f,t,d):
    u=S((t-.35)/max(.9,d*.55));sc=.55+(1.12-.55)*u;x=1000*(1-u)+485*u;y=1404*(1-u)+2080*u
    h,w=PAGE.shape[:2];M=np.float32([[sc,0,W/2-x*sc],[0,sc,790-y*sc]]);o=cv2.warpAffine(PAGE,M,(W,1330),flags=cv2.INTER_AREA,borderValue=(58.,50.,46.));f[110:1440]=o
def s8(f,t,d):
    put(f,frame_card(man(t)),285,CY,.53,-2);v=E((t-.5)/.6);b=7*sin((t-1.0)*12)*np.exp(-(t-1)*3.5) if t>1 else 0
    put(f,R12,790,CY,.56,180*(1-v)+b);text(f,'1781',285,300,T1(84),SUB,1);text(f,'1909',790,300,T1(84),RED,E(t/.3))
yy,xx=np.mgrid[0:R12.shape[0],0:R12.shape[1]];rr=np.hypot(xx-407,yy-1068)
def s9(f,t,d):
    u=S((t-d*.38)/1.0);p=.55+.45*sin(t*5);g=(np.exp(-((rr-112)/46)**2)*u*(.55+.35*p))[...,None];im=R12*(1-g)+np.array((255,196,72),'f4')*g;im=im*(1-W12[...,None])+np.array(INK,'f4')*W12[...,None]
    crop_zoom(f,im,428*(1-u)+407*u,724*(1-u)+1040*u,.84+1.15*u,0)
def s10(f,t,d):
    a=-180*S((t-d*.42)/1.0);put(f,R12,W/2,CY+70,.80,a+2*sin(t*2.4))
    text(f,'受罰？',250,215,T1(92),RED,E((t-.45)/.3));text(f,'想事情？',790,215,T1(92),INK,E((t-d*.5)/.3))
SC=[(s1,3.4,'這張塔羅牌，被人整個轉了過來。','Someone turned this tarot card right around.',M81+'｜旋轉為動畫效果'),
(s2,3.4,'它叫倒吊人，一隻腳綁著，頭朝下。','The Hanged Man: one foot tied, head down.',M09),
(s3,3.6,'十五世紀的義大利，有人直接叫它：叛徒。','In 1400s Italy, some simply called it the Traitor.',M09),
(s4,4.6,'因為那時候，叛徒會被畫成倒吊的樣子，畫在牆上給大家看。','Traitors were painted upside down on public walls.','人物取自 Monde primitif，1781（公有領域），牆面與上色為示意'),
(s5,4.2,'可是一七八一年，一位法國牧師說，畫牌的人弄錯了。','In 1781 a French pastor said the card makers got it wrong.',M81+'｜倒置為動畫效果'),
(s6,5.0,'他說這個人本來是站著的，一隻腳踩穩，另一隻腳，還在想要放哪裡。','He was standing, he said, deciding where to step next.',M81),
(s7,3.2,'於是在他的書裡，倒吊人站了起來。','So in his book, the Hanged Man stood up.',M81),
(s8,2.8,'後來多數的牌，沒有聽他的。','Most later decks ignored him.',MB),
(s9,4.2,'一九零九年，他還是倒著，頭上多了一圈光。','In 1909 he was upside down again, now with a halo.',M09+'｜金色為後製'),
(s10,4.0,'你覺得，他是在受罰，還是在想事情？','Is he being punished, or just thinking?',M09)]
_b=[SC];
def draw(k,t): _b[0]=SC;return _d(k,t)
_d=mk(_b)
