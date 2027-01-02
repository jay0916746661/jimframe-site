import numpy as np,cv2,math
from PIL import Image
import ep1 as e1,ep3 as e
from ep3 import W,H,put,text,BG,DARK,INK,RED,CARD,SUB,PAPER,E,S,T1,B,SB,rgba,ink,F,SER
from ep1 import Fig,inkof,frame_card,load,sway,BK
sin,cos,pi=math.sin,math.cos,math.pi;CY=800;GOLD=(214,158,52)
im=Image.open('src/mp_709.jpg').convert('RGB');im.resize((2000,int(2000*im.height/im.width)),Image.LANCZOS).save('work/p709_2k.png')
P9=inkof('work/p709_2k.png');PAGE=load('work/p709_2k.png')
k2=lambda q:[(x*2,y*2) for x,y in q]
Ha=Fig(P9,62,1486,908,2690);Ju=Fig(P9,965,1540,1806,2690);St=Fig(P9,968,200,1838,1352)
Ha.part(k2([(276,1176),(334,1176),(334,1260),(276,1232)]),(552,2410),False)
Ha.part(k2([(172,782),(272,782),(272,878),(228,884),(176,872)]),(456,1764),False)
Ju.part(k2([(550,1047),(612,1047),(614,1130),(548,1130)]),(1160,2104),False)
Ju.part(k2([(704,1045),(764,1045),(768,1130),(704,1130)]),(1470,2104),False)
Ju.part(k2([(832,852),(866,852),(864,1138),(822,1110),(806,1080),(832,1062)]),(1616,2150),False)
def man(t):
    a=Ha.base();a=Ha.draw(a,0,9*sin(t*4.5));return Ha.draw(a,1,3*sin(t*2.2))
def just(t):
    a=Ju.base();g=sin(t*3);a=Ju.draw(a,0,6*g);a=Ju.draw(a,1,-6*g);return Ju.draw(a,2,1.5*sin(t*2))
def stre(t): return sway(St.a.copy(),t,760,10)
def solo():
    a=Ha.a.copy();h,w=a.shape;m=np.zeros((h,w),'u1');q=np.array([(118,780),(290,780),(362,930),(362,1010),(315,1080),(300,1180),(336,1180),(336,1260),(276,1262),(312,1325),(225,1325),(222,1225),(150,1200),(150,1075),(125,1010),(125,930),(170,880)],'f4')*2-np.array(Ha.o);cv2.fillPoly(m,[q.astype('i4')],1);return a*cv2.GaussianBlur(m.astype('f4'),(0,0),1.5),m
MAN,MM=solo()
def _fill():
    w=(cv2.morphologyEx((cv2.GaussianBlur(MAN,(0,0),1.2)>.16).astype('u1'),cv2.MORPH_CLOSE,np.ones((13,13),'u1'))>0)
    fr=((~w)).astype('u1');fr=cv2.copyMakeBorder(fr,1,1,1,1,cv2.BORDER_CONSTANT,value=1);cv2.floodFill(fr,None,(0,0),2)
    return cv2.morphologyEx((fr[1:-1,1:-1]!=2).astype('u1'),cv2.MORPH_OPEN,np.ones((7,7),'u1'))
MM=_fill();_n,_l,_s,_=cv2.connectedComponentsWithStats(MM);MM=(_l==1+int(np.argmax(_s[1:,4]))).astype('u1');MAN=MAN*cv2.GaussianBlur(cv2.dilate(MM,np.ones((9,9),'u1')).astype('f4'),(0,0),1.5)
W8,W11,W12=ink('T08-Strength'),ink('T11-Justice'),ink('T12-Hanged-Man')
R8,R11,R12=map(rgba,(W8,W11,W12))
def crop_zoom(f,im,x,y,sc,rot=0): # keep image point x,y at screen centre
    h,w=im.shape[:2];c=math.cos(math.radians(rot));s=math.sin(math.radians(rot));dx,dy=(x-w/2)*sc,(y-h/2)*sc
    put(f,im,W/2-(c*dx+s*dy),CY-(-s*dx+c*dy),sc,rot)
def ring(f,x,y,rx,ry,a,col=RED,w=10):
    if a>0: cv2.ellipse(f,(int(x),int(y)),(int(rx),int(ry)),-8,-90,-90+360*min(1,a),tuple(map(float,col)),w,cv2.LINE_AA)
def flip(f,im,back,x,y,sc,g):
    c=abs(cos(g*pi));i=back if g<.5 else im;h,w=i.shape[:2];put(f,cv2.resize(i,(max(6,int(w*c)),h),interpolation=cv2.INTER_AREA),x,y,sc,0)
def stamp(f,s,x,y,size,rot,u,col=RED):
    if u<=0: return
    l=np.zeros((int(size*2),int(size*len(s)*1.15+120)),'f4');h,w=l.shape;tmp=np.zeros((h,w,3),'f4')
    from PIL import ImageDraw
    I=Image.new('L',(w,h));d=ImageDraw.Draw(I);d.text((w/2,h/2),s,font=T1(size),fill=255,anchor='mm');d.rounded_rectangle((8,12,w-9,h-13),18,outline=255,width=9)
    m=np.array(I,'f4')/255;z=1+(1-E(u))*1.2;M=cv2.getRotationMatrix2D((w/2,h/2),rot,z);M[0,2]+=x-w/2;M[1,2]+=y-h/2
    m=cv2.warpAffine(m,M,(W,H))[...,None]*min(1,u*3)*.93;f*=1-m;f+=np.array(col,'f4')*m
M81='版畫：Monde primitif 第 8 卷，1781｜Wellcome Collection，公有領域';M09='線稿：Pamela Colman Smith，1909 設計／1922 年印本｜公有領域（waitesmith.org）'
MB='左 1781 Monde primitif（Wellcome Collection）｜右 1909 設計，Pamela Colman Smith 線稿｜公有領域'
def mk(SC,darks=()):
    def draw(k,t):
        import sys
        fn,d,zh,en,cr=SC[0][k];dk=fn in darks;f=(DARK if dk else BG).copy();fn(f,t,d);L=e.wrap(zh,B(54),930)
        if any(B(54).getlength(x)>960 for x in L):
            c=[i for i,ch in enumerate(zh) if ch in '，：'];c=[j for j in c if B(54).getlength(zh[:j+1])<960];i=max(c);L=[zh[:i+1],zh[i+1:]]
        fs=54
        while max(B(fs).getlength(x) for x in L)>940: fs-=2
        al=E(t/.2);y0=1560 if len(L)==1 else 1526;bh=96*len(L)+78;yt=y0-64;p=f[yt:yt+bh,50:W-50];p[:]=p*.02+np.array((30,27,28) if dk else (250,244,232),'f4')*.98
        for i,s in enumerate(L): text(f,s,W/2,y0+i*74,B(fs),(247,240,226) if dk else INK,al)
        text(f,en,W/2,y0+len(L)*74-6,SB(33),(196,186,172) if dk else SUB,al)
        f[38:84]=f[38:84]*.25+np.array((34,30,32) if dk else PAPER,'f4')*.75;text(f,cr,W/2,60,SB(22),(176,166,154) if dk else (118,104,92));return f
    return draw
