import sys,ep3 as e,numpy as np,cv2,subprocess
from PIL import Image
from ep3 import W,H,FPS,put,text,BG,DARK,INK,RED,CARD,SUB,PAPER,E,S,T1,B,SB
import math
sin,cos,pi=(lambda x:math.sin(x) if np.isscalar(x) else np.sin(x)),(lambda x:math.cos(x) if np.isscalar(x) else np.cos(x)),math.pi
_rm=cv2.remap
cv2.remap=lambda s,a,b,*k,**q:_rm(s,a.astype('f4'),b.astype('f4'),*k,**q)
def load(f): return np.array(Image.open(f).convert('RGB'),'f4')
def inkof(f):
    g=cv2.cvtColor(load(f).astype('u1'),cv2.COLOR_RGB2GRAY);sm=cv2.resize(g,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA)
    b=cv2.GaussianBlur(cv2.morphologyEx(cv2.medianBlur(sm,5),cv2.MORPH_CLOSE,np.ones((15,15),'u1')),(0,0),8);b=cv2.resize(b,(g.shape[1],g.shape[0])).astype('f4')
    return np.clip((b-g)/b*2.3-.20,0,1)
P5,P7,P13=inkof('src/mp_705.jpg'),inkof('src/mp_707.jpg'),inkof('src/mp_713.jpg')
k7=1/.7
class Fig:
    def __init__(s,src,x0,y0,x1,y1): s.a=src[y0:y1,x0:x1].copy();s.o=(x0,y0);s.h,s.w=s.a.shape;s.p=[]
    def part(s,pts,piv,disp=True):
        q=np.array(pts,'f4')*(k7 if disp else 1)-np.array(s.o);m=np.zeros((s.h,s.w),'u1');cv2.fillPoly(m,[q.astype('i4')],1)
        s.p.append((cv2.GaussianBlur(m.astype('f4'),(0,0),1.),np.array(piv,'f4')*(k7 if disp else 1)-np.array(s.o)))
        return len(s.p)-1
    def base(s):
        if not hasattr(s,'b'):
            u=np.zeros((s.h,s.w),'f4')
            for m,_ in s.p: u=np.maximum(u,m)
            s.b=s.a*(1-u)
        return s.b.copy()
    def draw(s,out,i,ang=0,dx=0,dy=0):
        m,pv=s.p[i];M=cv2.getRotationMatrix2D((float(pv[0]),float(pv[1])),ang,1);M[0,2]+=dx;M[1,2]+=dy
        L=cv2.warpAffine(s.a*m,M,(s.w,s.h));o=cv2.warpAffine(m,M,(s.w,s.h));return out*(1-o)+L
def clean_edge(f,l=0,t=0,r=0,b=0):
    a=f.a
    if l:a[:,:l]=0
    if t:a[:t]=0
    if r:a[:,-r:]=0
    if b:a[-b:]=0
def sway(a,t,y0,amp,f=1.):
    h,w=a.shape;yy,xx=np.mgrid[0:h,0:w].astype('f4');g=np.clip((h-yy)/(h-y0),0,1)*(yy>y0)
    return np.where(yy>y0,cv2.remap(a,xx+amp*g*sin(t*3*f+xx/70),yy,cv2.INTER_LINEAR),a)
# death
D=Fig(P13,960,150,1850,1380)
D.part([(965,112),(1108,112),(1112,290),(1030,282),(988,246),(955,210)],(990,262))
SCY=[(1040,372),(1052,300+80),(1050,372),(1100,428),(1165,445),(1215,490),(1215,510),(1180,518),(1115,625),(1108,632),(1078,628),(938,880),(1030,868),(1100,835),(1160,780),(1213,745),(1226,760),(1205,805),(1130,865),(1020,900),(905,903),(900,885),(1045,625),(1012,600),(1000,560),(998,440),(998,330),(1030,315)]
SCY=[(1000,318),(1040,318),(1046,372),(1105,428),(1165,445),(1215,490),(1213,512),(1180,518),(1115,608),(1112,632),(1078,630),(940,880),(1030,868),(1100,835),(1165,780),(1213,745),(1226,760),(1205,808),(1130,868),(1020,902),(905,905),(898,885),(1045,625),(1012,600),(998,440)]
D.part(SCY,(1020,330))
def death(t,amp=1):
    a=sway(D.base(),t,800,9);s=sin(t*3.1)*amp
    a=D.draw(a,1,-7*s-1,0,0);return D.draw(a,0,3.2*sin(t*3.1-.6)*amp)
# fool
Fo=Fig(P5,1060,165,1795,1285)
Fo.part([(1040,655),(1082,588),(1100,540),(1168,545),(1252,705),(1250,905),(1160,872),(1152,800),(1112,690)],(1180,865))
Fo.part([(1085,245),(1140,245),(1195,270),(1195,312),(1165,318),(1160,375),(1080,375)],(1120,285))
def fool(t):
    a=Fo.base();a=Fo.draw(a,1,13*sin(t*6),0,0);a=Fo.draw(a,0,3.5*sin(t*6+1),0,-5*abs(sin(t*6)))
    h,w=a.shape;gy=840*k7-165;yy,xx=np.mgrid[0:h,0:w].astype('f4');q=np.clip((gy-yy)/gy,0,1)
    return cv2.remap(a,xx-26*q*sin(t*6),yy+13*np.clip(q*2.2,0,1)*abs(sin(t*6)),cv2.INTER_LINEAR)
# chariot
Ch=Fig(P7,110,1508,975,2690)
Ch.part([(100,1572),(140,1535),(192,1525),(265,1532),(262,1660),(235,1682),(205,1668),(160,1660)],(150,1650))
Ch.part([(480,1572),(510,1535),(560,1522),(598,1532),(590,1690),(560,1685),(520,1640)],(480,1600))
Ch.part([(478,1700),(528,1655),(500,1700),(494,1190),(478,1190)],(0,0)) if 0 else None
WHC=np.array([603,1687])*k7-np.array(Ch.o)
def chariot(t):
    a=Ch.base();h,w=a.shape;yy,xx=np.mgrid[0:h,0:w];r=np.hypot(xx-WHC[0],yy-WHC[1]);z=(r<78)&(r>27)&(xx>WHC[0]-8);a[z]=0
    L=np.zeros_like(a)
    for k in range(6):
        g=-t*5+k*pi/3
        for d in(-5,5):
            p=WHC+np.array([cos(g),sin(g)])*27+np.array([-sin(g),cos(g)])*d;q=WHC+np.array([cos(g),sin(g)])*78+np.array([-sin(g),cos(g)])*d
            cv2.line(L,tuple((p*16).astype(int).tolist()),tuple((q*16).astype(int).tolist()),.85,3,cv2.LINE_AA,4)
    a=np.where(z,L,a);a=Ch.draw(a,0,5*sin(t*7));a=Ch.draw(a,1,5*sin(t*7+1.5))
    return cv2.warpAffine(a,np.float32([[1,0,3*sin(t*9)],[0,1,5*abs(sin(t*8))]]),(w,h))
# tower
To=Fig(P13,1055,1525,1840,2680)
To.part([(1000,1196),(1072,1062),(1205,1172),(1106,1246),(1060,1222)],(1100,1238))
To.part([(765,1068),(880,1068),(985,1062),(985,1120),(1012,1172),(1060,1232),(985,1232),(900,1252),(840,1210),(780,1170)],(1000,1210))
nb,lab,st,_=cv2.connectedComponentsWithStats((To.a>.35).astype('u1'),connectivity=8);ST=[]
for i in range(1,nb):
    x,y,w,h,ar=st[i]
    if 13<w<42 and 13<h<42 and ar<700 and y<730 and (x<300 or x>475):
        ST.append((x,y,w,h,(To.a*(lab==i))[y-1:y+h+1,x-1:x+w+1].copy()));To.a[cv2.dilate((lab==i).astype('u1'),np.ones((3,3)))>0]=0
print('stones',len(ST))
def tower(t):
    a=To.base();op=E(t/.5)
    a=To.draw(a,0,-16*op+2.5*sin(t*22)*np.exp(-t*1.5),12*op,-6*op)
    if int(t*9)%4!=1: a=To.draw(a,1,1.5*sin(t*17))
    for k,(x,y,w,h,c) in enumerate(ST):
        Y=int((y+t*(330+37*(k%7)))%790);a[Y:Y+h+2,x-1:x+w+1]=np.maximum(a[Y:Y+h+2,x-1:x+w+1][:c.shape[0],:c.shape[1]],c)
    return cv2.warpAffine(a,np.float32([[1,0,5*sin(t*41)*np.exp(-t*1.1)],[0,1,0]]),(To.w,To.h))
# wheel
Wh=Fig(P13,210,1545,960,2680)
WC=np.array([408,1517])*k7-np.array(Wh.o)
Wh.part([(428,1742-20),(438,1660),(470,1612),(530,1580),(536,1560),(536,1722)],(0,0))
Wh.part([(420,1502),(536,1504),(536,1526),(420,1526)],(0,0))
Wh.part([(185,1260),(232,1260),(256,1396),(228,1405),(205,1330)],(242,1398))
Wh.part([(185,1150),(500,1105),(505,1275),(525,1290),(525,1352),(345,1352),(330,1340),(265,1290)],(385,1345))
def wheel(t,sp=1.6):
    a=Wh.base();h,w=a.shape;yy,xx=np.mgrid[0:h,0:w].astype('f4');ax,ay=166.,205.;u=(xx-WC[0])/ax;v=(yy-WC[1])/ay;r=np.hypot(u,v)
    clean=Wh.a*(1-Wh.p[0][0])*(1-Wh.p[1][0]);g=t*sp;uu=u*cos(g)+v*sin(g);vv=-u*sin(g)+v*cos(g)
    R=cv2.remap(clean,uu*ax+WC[0],vv*ay+WC[1],cv2.INTER_LINEAR);a=np.where(r<1,R,a)
    a=Wh.draw(a,0);a=Wh.draw(a,1);a=Wh.draw(a,2,9*sin(t*4));return Wh.draw(a,3,2*sin(t*2.6),0,-4*abs(sin(t*2.6)))
# magician
Ma=Fig(P5,170,160,880,1290)
Ma.part([(305,355),(400,355),(400,445),(372,505),(330,505),(305,420)],(345,505))
def magi(t): return Ma.draw(Ma.base(),0,11*sin(t*4.2))
def frame_card(a,pad=46):
    h,w=a.shape;o=np.zeros((h+2*pad,w+2*pad),'f4');o[pad:pad+h,pad:pad+w]=a;o[14:19,14:-14]=1;o[-19:-14,14:-14]=1;o[14:-14,14:19]=1;o[14:-14,-19:-14]=1;return e.rgba(o*.95)
# met
MS=load('src/met_sheet.jpg');XS=[(85,705),(740,1375),(1400,2035),(2065,2675)];YS=[(650,1760),(1805,2915)]
MC=[cv2.resize(MS[y0:y1,x0:x1],(400,710),interpolation=cv2.INTER_AREA) for y0,y1 in YS for x0,x1 in XS]
MB=cv2.resize(MS[20:3690,70:2910],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
PL=load('src/met_players.jpg')[90:1830,70:3600];PL=cv2.resize(PL,None,fx=.62,fy=.62,interpolation=cv2.INTER_AREA)
ET=load('src/well_etteilla.jpg')
CY=800;CR=''
def s1(f,t,d): put(f,frame_card(death(t,1.35)),W/2,CY-10,.93+.02*t/d,-1)
def s2(f,t,d):
    h,w=PL.shape[:2];z=1+.10*t/d;yy,xx=np.mgrid[0:h:1,0:w:1].astype('f4')
    dep=np.exp(-(((xx-w*.5)/(w*.33))**2+((yy-h*.62)/(h*.45))**2));px=sin(t*1.3)*20
    im=cv2.remap(PL,xx+dep*px-dep*(xx-w/2)*.06*t/d,yy-dep*(yy-h*.5)*.06*t/d,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    c=im[:,int(w*.5-540/ .98+px*2):][:, :1102];put(f,c,W/2,620,1.0*z,0)
    for k in range(3):
        u=(t-.25-k*.5)/.55
        if 0<u: v=E(u);put(f,MC[[4,7,6][k]],W/2+(k-1)*265*v,620+(620)*v,.20+.36*v,(1-v)*300+(k-1)*-9)
def s3(f,t,d):
    P=[(0,-250,-150,8),(3,250,-140,-9),(4,-225,385,-6),(7,235,390,7)];sh=0
    for k,(i,x,y,r) in enumerate(P):
        t0=.35+k*.92;u=(t-t0)/.22
        if u>1: sh+=np.exp(-(t-t0-.22)*13)*sin(t*110)*12
    for k,(i,x,y,r) in enumerate(P):
        t0=.35+k*.92;u=(t-t0)/.22
        if u<=0: continue
        v=min(1,u)**2;win=(k==3 and t>t0+.5);put(f,MC[i],W/2+x+sh*.5,CY-130+y+sh,(1.25-.55*v)*(1+.07*win*E((t-t0-.5)/.3)),r+(1-v)*40)
def s5(f,t,d):
    gap=S((t-2.1)/1.4);z=.66+.05*t/d
    if gap<=0:
        put(f,MB,W/2,CY-10,z*.98,0);cl=E((t-.9)/1.0)
        h,w=MB.shape[:2];sc=z*.98;ox,oy=W/2-w/2*sc,CY-10-h/2*sc
        for x in (722,1388,2050,2690):
            X=int(ox+(x-70)/2*sc);Y0,Y1=int(oy+(635-20)/2*sc),int(oy+(2925-20)/2*sc)
            for y in range(Y0,int(Y0+(Y1-Y0)*cl),26): cv2.line(f,(X,y),(X,min(Y1,y+15)),tuple(map(float,RED)),5,cv2.LINE_AA)
        for y in (640,1782,2925):
            Y=int(oy+(y-20)/2*sc);X0=int(ox);X1=int(ox+w*sc)
            for x in range(X0,int(X0+(X1-X0)*cl),26): cv2.line(f,(x,Y),(min(X1,x+15),Y),tuple(map(float,RED)),5,cv2.LINE_AA)
    else:
        for i in range(8):
            c,r=i%4,i//4;x=(c-1.5)*(222+28*gap);y=(r-.5)*(385+50*gap);put(f,MC[i],W/2+x,CY-20+y+sin(t*3+i)*6*gap,.53+.03*gap,(-1)**i*4*gap*sin(t*2+i))
def s4(f,t,d):
    for k,(fn,x,y,sc,r,lab) in enumerate([(fool,270,548,.56,-3,'愚者'),(chariot,800,575,.56,3,'戰車'),(death,530,1075,.50,-1,'死神')]):
        u=E((t-.05-k*.55)/.3)
        if u>0:
            put(f,frame_card(fn(t)),x,y+(1-u)*700,sc,r+(1-u)*20);yy=y-(Fo.h if k==0 else 0)*0;lx,ly=[(270,140),(800,140),(165,1030)][k];text(f,lab,lx,ly,T1(54),RED,u)
def s6(f,t,d):
    o=E(t/.6);f[:]=f*(1-.0)
    L=frame_card(magi(t),30);R=frame_card(chariot(t) if 0 else fool(t),30)
    put(f,L,W/2-262,CY+60+(1-o)*500,.64,2);put(f,R,W/2+262,CY+60+(1-o)*500,.64,-2)
    text(f,'1781',W/2,235,T1(150),RED,E((t-.3)/.4));text(f,'《Monde primitif》第八卷',W/2,350,B(44),SUB,E((t-.6)/.4))
    u=E((t-3.3)/.4);text(f,'「古埃及的書」？',W/2,1368,T1(66),INK,u)
def s7(f,t,d):
    put(f,frame_card(tower(t)),W/2,CY+10,1.0+.03*t/d,0)
    if t<.12: f[:]=f*.35+np.array((255,252,240),'f4')*.65
def s8(f,t,d):
    u=S(t/(d*.95));cx,cy=1205,1950+ (3060-1950)*u;wv=2300*(1-u)+430*u;sc=1040/wv;h2=1290/sc/2;cy=min(max(cy,h2),3942-h2) if h2*2<3942 else 1971
    x0=cx-wv/2;y0=cy-h2;M=np.float32([[sc,0,-x0*sc+20],[0,sc,-y0*sc]])
    src,M2=(ET,M) if sc>.8 else (ETh,np.float32([[sc*2,0,M[0,2]],[0,sc*2,M[1,2]]]));o=cv2.warpAffine(src,M2,(1080,1290),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(20,18,20));f[170:1460]=o
    a=E((t-d+1.1)/.4);text(f,'Etteilla',W/2+2,250,T1(92),(250,244,230),0)
ETh=cv2.resize(ET,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
BK=np.ones((1322,982,3),'f4')*np.array((120,34,32),'f4');
for q in range(-1400,1400,58):
    cv2.line(BK,(q,0),(q+1322,1322),(178.,92.,80.),3,cv2.LINE_AA);cv2.line(BK,(q+1322,0),(q,1322),(178.,92.,80.),3,cv2.LINE_AA)
cv2.rectangle(BK,(24,24),(957,1297),(240.,228.,205.),9);BK[:16]=BK[-16:]=(240,228,205);BK[:,:16]=BK[:,-16:]=(240,228,205)
def s9(f,t,d):
    g=S((t-.5)/.55);c=abs(cos(g*pi));im=BK if g<.5 else frame_card(death(t,1.2*(g>=1)));h,w=im.shape[:2];nw=max(6,int(w*c));put(f,cv2.resize(im,(nw,h),interpolation=cv2.INTER_AREA),W/2,CY-10,.94,0)
def s10(f,t,d): put(f,frame_card(wheel(t,2.2-1.0*t/d)),W/2,CY+10,1.03,0)
MP='版畫：Monde primitif 第 8 卷，1781｜Wellcome Collection，公有領域';MT='塔羅牌整版木刻，約 1500｜The Met，公有領域'
SC=[(s1,3.6,'塔羅牌剛出現的時候，不是拿來算命的。',"Tarot wasn't made for fortune-telling.",MP),
(s2,2.6,'大家拿它打牌。','People played cards with it.','版畫：Bartolomeo Crivellari，1740–68（18 世紀作品）｜The Met，公有領域'),
(s3,5.0,'十五世紀的義大利北部，大家一張一張出牌，比誰的大。','Northern Italy, 1400s: highest card wins.',MT),
(s5,5.0,'這一整張，大約一五零零年印的，還沒來得及裁開。','This sheet, c. 1500, was never cut apart.',MT+'｜裁切為動畫效果'),
(s4,4.4,'愚者、戰車、死神，都是牌局裡的角色。','Fool, Chariot, Death: all just game pieces.',MP),
(s6,5.4,'到了一七八一年，一位法國牧師說：這裡面藏著古埃及的書。','In 1781 a French pastor saw an Egyptian book.',MP),
(s7,3.8,'他沒有證據，但這個故事太好聽了。','He had no proof. But what a story.',MP),
(s8,4.2,'從那之後，越來越多人用它問未來。','After that, more and more people asked it the future.','Etteilla 占卜牌陣，1780–89？｜Wellcome Collection，公有領域'),
(s9,4.4,'所以你手上那張死神，最早可能只是一張好牌。','So your Death card may once have been a good hand.',MP+'｜牌背為後製'),
(s10,3.4,'你抽過最難忘的是哪一張？','Which card do you remember most?',MP)]
CUT=np.cumsum([0]+[x[1] for x in SC]);TOT=CUT[-1]
def draw(k,t):
    fn,d,zh,en,cr=SC[k];f=BG.copy();fn(f,t,d);L=e.wrap(zh,B(54),930)
    if any(B(54).getlength(x)>960 for x in L):
        c=[i for i,ch in enumerate(zh) if ch in '，：'];i=max(j for j in c if B(54).getlength(zh[:j+1])<960);L=[zh[:i+1],zh[i+1:]]
    fs=54 if max(B(54).getlength(x) for x in L)<960 else 46;al=E(t/.2);y0=1560 if len(L)==1 else 1526
    bh=96*len(L)+78;yt=y0-64;p=f[yt:yt+bh,50:W-50];p[:]=p*.08+np.array((250,244,232),'f4')*.92
    for i,s in enumerate(L): text(f,s,W/2,y0+i*74,B(fs),INK,al)
    text(f,en,W/2,y0+len(L)*74-6,SB(33),SUB,al)
    f[38:84]=f[38:84]*.25+np.array(PAPER,'f4')*.75;text(f,cr,W/2,60,SB(22),(118,104,92));return f
if __name__=='__main__':
    if sys.argv[1]=='prev':
        n=3;o=Image.new('RGB',(10*250,n*445))
        for k in range(10):
            for j,q in enumerate((.12,.5,.9)): o.paste(Image.fromarray(np.clip(draw(k,SC[k][1]*q),0,255).astype('u1')).resize((250,445)),(k*250,j*445))
        o.save('prev1.jpg',quality=92);print('tot',TOT)
    else:
        a,b=int(sys.argv[1]),int(sys.argv[2]);P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','15','-preset','veryfast','-pix_fmt','yuv420p',sys.argv[3]],stdin=subprocess.PIPE)
        for i in range(a,min(b,int(round(TOT*FPS)))):
            T=i/FPS;k=min(9,int(np.searchsorted(CUT,T+1e-6,'right')-1));P.stdin.write(np.clip(draw(k,T-CUT[k]),0,255).astype('u1').tobytes())
        P.stdin.close();P.wait()
