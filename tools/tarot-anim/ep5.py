from kit2 import *
SY=lambda s:F('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf','',s)
def tag(f,s,x,y,size,col,a=1): text(f,s,x,y,T1(size),col,a)
def s1(f,t,d):
    u=S((t-.7)/.9);b=sin(u*pi)
    def A(): put(f,R8,285+510*u,CY-b*210,.55*(1+.12*b),-3+6*u)
    def C(): put(f,R11,795-510*u,CY+b*210,.55*(1-.10*b),3-6*u)
    C();A()
def s2(f,t,d):
    for x,fn,r,n,t0 in((285,just,'VIII','正義',.1),(795,stre,'XI','力量',d*.55)):
        u=E((t-t0)/.35)
        if u>0: put(f,frame_card(fn(t)),x,CY+40+(1-u)*600,.52,(-1)**(x>500)*(1+(1-u)*12));tag(f,r,x,300,110,RED,u);text(f,n,x,1325,B(64),INK,u)
    text(f,'1781',W/2,170,T1(86),SUB,1)
def s3(f,t,d):
    for x,im,r,n,t0 in((285,R8,'VIII','力量',d*.34),(795,R11,'XI','正義',d*.64)):
        g=S((t-t0)/.45);flip(f,im,BK2,x,CY+40,.56,g);tag(f,r,x,300,110,RED,1);text(f,n,x,1325,B(64),INK,E((t-t0-.3)/.3))
    text(f,'1909',W/2,170,T1(86),RED,1)
BK2=cv2.resize(BK,(R8.shape[1],R8.shape[0]),interpolation=cv2.INTER_AREA)
def tile(f,s,x,y,sc,rot):
    im=np.ones((420,420,3),'f4')*np.array(CARD,'f4');cv2.rectangle(im,(16,16),(403,403),tuple(map(float,INK)),6);text2(im,s);put(f,im,x,y,sc,rot)
def text2(im,s):
    from PIL import ImageDraw
    I=Image.new('L',(420,420));ImageDraw.Draw(I).text((210,205),s,font=T1(150),fill=255,anchor='mm');m=np.array(I,'f4')[...,None]/255;im*=1-m;im+=np.array(RED,'f4')*m
def s4(f,t,d):
    u=S((t-.45)/.9);b=sin(u*pi);tile(f,'XI',790-500*u,560+b*150,.95*(1-.1*b),8*b);tile(f,'VIII',290+500*u,560-b*150,.95*(1+.12*b),-8*b)
    a=E((t-d*.38)/.4);text(f,'Arthur Edward',W/2,960,T1(112),INK,a);text(f,'Waite',W/2,1105,T1(150),RED,E((t-d*.55)/.4))
def s5(f,t,d):
    x0,y0,x1,y1=120,250,960,1380;cv2.rectangle(f,(x0+14,y0+18),(x1+14,y1+18),(205.,192.,172.),-1);cv2.rectangle(f,(x0,y0),(x1,y1),tuple(map(float,CARD)),-1)
    text(f,'The Pictorial Key to the Tarot',W/2,345,F(SER,'Medium',44),SUB);cv2.line(f,(200,395),(880,395),(150.,136.,120.),2,cv2.LINE_AA)
    for i in range(3): 
        for y in(470+i*52,1030+i*52): cv2.line(f,(200,y),(880-(i==2)*260,y),(222.,210.,190.),16)
    a=E((t-.2)/.4);text(f,'“for reasons which',W/2,735,F(SER,'Bold',74),INK,a);text(f,'satisfy myself”',W/2,840,F(SER,'Bold',74),RED,a)
    w=S((t-d*.5)/.8)
    if w>0:
        q=np.array([(265+550*w*i/40,903+4*sin(i*.9)) for i in range(41)]);cv2.polylines(f,[(q*16).astype('i4')],False,tuple(map(float,RED)),7,cv2.LINE_AA,4)
    text(f,'A. E. Waite 談「力量」牌',W/2,1290,SB(36),SUB)
def s6(f,t,d):
    for i in range(22):
        im=e.TH[56+i] if 0 else TR[i];x=(i%6)*176+100;y=330+(i//6)*262;u=E((t-.03*i)/.3);put(f,im,x+0,y+(1-u)*200,1.06*u+.01,0,1)
    k=S((t-.9)/1.0);k2_=S((t-d*.62)/.8);x=200+560*k-470*k2_+ (0);y=430+330*k+40*k2_
    rr=150;Y,X=np.mgrid[max(0,int(y)-rr):int(y)+rr,max(0,int(x)-rr):min(W,int(x)+rr)];src=f.copy();mx=(x+(X-x)/1.75).astype('f4');my=(y+(Y-y)/1.75).astype('f4');z=cv2.remap(src,mx,my,cv2.INTER_LINEAR);m=(np.hypot(X-x,Y-y)<rr-6)[...,None]
    f[Y[0,0]:Y[-1,0]+1,X[0,0]:X[0,-1]+1]=np.where(m,z,f[Y[0,0]:Y[-1,0]+1,X[0,0]:X[0,-1]+1]);cv2.circle(f,(int(x),int(y)),rr-4,tuple(map(float,INK)),14,cv2.LINE_AA);cv2.line(f,(int(x+104),int(y+104)),(int(x+215),int(y+215)),tuple(map(float,INK)),32,cv2.LINE_AA)
    text(f,'Hermetic Order of the Golden Dawn',W/2,165,T1(52),RED,E((t-.5)/.4))
TR=[cv2.resize(rgba(ink(x)),(150,252),interpolation=cv2.INTER_AREA) for x in e.names if x[0]=='T']
LEO=[(0,0),(-35,-70),(0,-130),(60,-150),(90,-110),None,(0,0),(35,60),(-180,90),(-230,160),(-170,20),(0,0)];LIB=[(-110,60),(-40,-80),(90,-60),(120,80),None,(-110,60),(90,-60),None,(-110,60),(-130,160)]
SR=np.random.default_rng(9).random((130,4))
def s7(f,t,d):
    for a,b,c,g in SR: cv2.circle(f,(int(a*W),int(120+b*1300)),int(1+c*3),tuple(float(v*(.45+.35*sin(t*3+g*6))) for v in(250,236,205)),-1,cv2.LINE_AA)
    for cx,pts,gl,num,nm,t0 in((285,LEO,'♌','VIII','獅子座',d*.30),(790,LIB,'♎','XI','天秤座',d*.64)):
        u=E((t-t0)/.35);tag(f,num,cx,250,120,(238,196,104),u);n=S((t-t0)/.9)*len(pts)
        for i in range(len(pts)):
            if pts[i] is None: continue
            p=(int(cx+pts[i][0]*1.15+30),int(620+pts[i][1]*1.15))
            if i and pts[i-1] is not None and n>i: q=pts[i-1];cv2.line(f,(int(cx+q[0]*1.15+30),int(620+q[1]*1.15)),p,(150.,136.,104.),3,cv2.LINE_AA)
            if n>i: cv2.circle(f,p,9,(255.,240.,205.),-1,cv2.LINE_AA)
        text(f,gl,cx,1010,SY(230),(238,196,104),u);text(f,nm,cx,1210,B(70),(247,240,226),u)
def s8(f,t,d):
    h=d*.48
    if t<h: u=S(t/.9);crop_zoom(f,R8,425*(1-u)+375*u,726*(1-u)+790*u,.85+.95*u,0);ring(f,W/2-10,CY,330,300,(t-.75)/.45)
    else:
        q=t-h;u=S(q/.9);crop_zoom(f,R11,434*(1-u)+700*u,718*(1-u)+815*u,.85+1.15*u,0);ring(f,W/2+20,CY+10,290,260,(q-.75)/.45)
def s9(f,t,d):
    for x,im,g,n,s in((285,R8,'♌','VIII',-1),(795,R11,'♎','XI',1)):
        v=min(1,t/.38)**2;sh=sin((t-.38)*60)*9*np.exp(-(t-.38)*9) if t>.38 else 0;put(f,im,x+(1-v)*(510*-s)+sh,CY+60-(1-v)*120,.58,s*(1-v)*14)
        tag(f,n,x,275,100,RED,1);text(f,g,x,1330,SY(130),(150,104,30),E((t-.4)/.25))
def s10(f,t,d):
    k=int(max(0,t-.5)/.75);g=(max(0,t-.5)%.75)/.75;ims=[BK2,R8,rs(frame_card(just(t))),R8,rs(frame_card(just(t))),R8,R8];a,b=ims[min(k,5)],ims[min(k+1,6)]
    if t<.5: a=b=BK2;g=0
    g=S(g/.55);c=abs(cos(g*pi));i=a if g<.5 else b;h,w=i.shape[:2];put(f,cv2.resize(i,(max(6,int(w*c)),h),interpolation=cv2.INTER_AREA),W/2,CY+80,.80,0)
    tag(f,'VIII',W/2-60,185,140,RED,1);text(f,'？',W/2+160,185,T1(130),RED,1)
def rs(i): return cv2.resize(i,(R8.shape[1],R8.shape[0]),interpolation=cv2.INTER_AREA)
SC=[(s1,3.0,'這兩張塔羅牌，換過位置。','These two tarot cards swapped places.',M09),
(s2,4.6,'一七八一年的書裡，正義是第八張，力量是第十一張。','In a 1781 book, Justice is 8 and Strength is 11.',M81),
(s3,4.6,'到了一九零九年，力量變成第八張，正義變成第十一張。','By 1909, Strength is 8 and Justice is 11.',M09+'｜牌背為後製'),
(s4,3.4,'換的人，是 Arthur Edward Waite。','The man who swapped them: Arthur Edward Waite.','編號牌為後製圖示'),
(s5,4.4,'他在書裡承認自己換了，卻說，原因他自己滿意就好。','He admitted it, for reasons that satisfied himself.','文字引自 A. E. Waite，The Pictorial Key to the Tarot｜版面為示意'),
(s6,5.0,'後來的人，去翻他待過的神祕學社團，找到一個很可能的答案。','Later readers found a likely answer in his old society.',M09),
(s7,4.8,'那裡把牌配上星座，第八張是獅子座，第十一張是天秤座。','It paired cards with the zodiac: 8 is Leo, 11 is Libra.','星座連線為示意'),
(s8,4.4,'力量牌上有一隻獅子，正義手上拿著天秤。','Strength has a lion. Justice holds the scales.',M09),
(s9,2.6,'換過來，就對上了。','Swap them, and it all lines up.',M09),
(s10,3.6,'你手上那副牌，第八張是誰？','In your deck, who is number eight?','1909 線稿（waitesmith.org）與 1781 Monde primitif（Wellcome Collection）｜公有領域')]
_b=[SC]
def draw(k,t): _b[0]=SC;return _d(k,t)
_d=mk(_b,(s7,))
