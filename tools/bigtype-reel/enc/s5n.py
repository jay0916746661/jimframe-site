"""第 5 段新版型：你的體重，大部分是能量。s5n.py V|L sheet|render out"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from film2 import *; import s5,subs,json
A,C=s5.A,s5.C; C2=A+'/dl/c2/commons-candidates'; DUR=48.0
CUT=[0,4.06,8.72,14.48,18.80,22.04,23.76,27.38,35.24,37.96,41.24]
def rev(f,n): return lambda t,T:f(max(0,n-t),T)
def build(mode):
    s=Film2(mode); V=s.V; W,H=s.W,s.H; w=json.load(open(A+'/tts/w5.json')); s.subs=subs.align(w,s5.CH,DUR); c=CUT; L=lambda k:A+f'/bl/{k}{"" if V else "h"}/*.jpg'; fr=lambda k,**q:s.frames(L(k),glow=q.pop('glow',.18),**q)
    s.shot(c[0],fr('a1',glow=0),True,lambda s,im,q,T:s.title(im,q+.5,'你的體重','大部分是能量',True) if V else s.title(im,q+.5,'你的體重','大部分是能量',True,430,132,W-130,'rm'))
    def o2(s,im,q,T):
        u=out((q-.3)/.8); x=64 if V else 96; y=250 if V else 190
        s.grad(im,'質子',BD,74,SIL,x,y,u,'lm'); s.grad(im,'裡面有三個夸克',MD,36,(PALE,PALE),x,y+76,out((q-.5)/.8),'lm'); n=int(300*out((q-.4)/1.0)); im[y+122:y+124,x:x+n]=im[y+122:y+124,x:x+n]*.4+110
    s.shot(c[1],fr('a2'),False,o2)
    def o3(s,im,q,T):
        x=70 if V else 110; y=330 if V else 380; b=2.55; a=1-out((q-b)/.3); u=out((q-.4)/.6); sz=300 if V else 280
        s.grad(im,'1%',IS,sz,INK,x,y+(1-u)*40,u*a,'lm'); s.grad(im,'三個夸克的質量，只占一格',MD,42,(GR,GR),x+10,y+sz*.72,out((q-.6)/.6)*a,'lm')
        v=out((q-b-.05)/.6); s.grad(im,'99%',IS,sz,INK,x,y+(1-v)*40,v,'lm'); s.grad(im,'那另外的，跑去哪了？',MD,42,(GR,GR),x+10,y+sz*.72,out((q-b-.25)/.6),'lm')
    s.shot(c[2],fr('a3',glow=.10),True,o3)
    s.shot(c[3],fr('a4'),low=True)
    s.shot(c[4],fr('a8'),False,lambda s,im,q,T:s.title(im,q-1.35,'都是能量','',False,300 if V else 200,140))
    s.shot(c[5],s.still(C+'/einstein/0.jpg',(1.0,1.10),(.5,.05) if V else (.5,.12),(.5,.02) if V else (.5,.10),mono=1,gain=.96) if V else s.portrait(C+'/einstein/0.jpg'),credit='Ferdinand Schmutzer，1921 年，公有領域',low=True)
    s.shot(c[6],fr('a5'))
    s.shot(c[7],fr('a6',glow=.30),False,lambda s,im,q,T:s.title(im,q-5.6,'幾乎都是風暴','',False,300 if V else 200,120))
    tab=cv2.imread(C2+'/wood/0.jpg'); han=cv2.imread(C2+'/hand/2.jpg'); g=cv2.cvtColor(tab,cv2.COLOR_BGR2GRAY); 
    def grid(s,t,T):
        im=np.zeros((H,W,3),np.float32); im[:]=(244,242,242); u=lambda d:out((t-d)/.55); P=[(56,200,968,560),(56,784,472,680),(552,784,472,328),(552,1136,472,328)] if V else [(96,110,900,720),(1020,110,400,720),(1444,110,380,348),(1444,482,380,348)]
        tile(s,im,tab,*P[0],u(0),1.12+.06*t/T,.5,.42,dy=(1-u(0))*60); tile(s,im,han,*P[1],u(1.55),1.05+.06*t/T,.52,.5,dy=(1-u(1.55))*60); tile(s,im,((255,255,255),(223,226,230)),*P[2],u(.35),dy=(1-u(.35))*60); tile(s,im,s.gridf(3.0+t,T).astype(np.uint8),*P[3],u(.6),1.35 if V else 1.6,.5,.42,dy=(1-u(.6))*60)
        x,y,w,h=P[2]; s.grad(im,'99%',IS,136,INK,x+w/2,y+h*.44,u(.45)); s.grad(im,'是能量',MD,34,(GR,GR),x+w/2,y+h*.75,u(.6)); return im
    s.gridf=lambda t,T:np.clip(s.gf(t,T),0,255); s.gf=fr('a6',glow=.2)
    s.shot(c[8],s.fn(grid),True,lambda s,im,q,T:(s.text(im,64 if V else 96,(150 if V else 56),'桌子 P1898，CC BY 4.0　手 Liane Metzler，CC0',MD,26 if V else 21,(29,29,31),.6*out(q/.4),sh=False)))
    s.shot(c[9],rev(fr('a8'),3.36))
    s.shot(c[10],fr('a7'),False,lambda s,im,q,T:s.title(im,q-2.5,'還蓋不出世界','',False,330 if V else 240,116))
    return s
if __name__=='__main__':
    m,what,dst=sys.argv[1:4]; s=build(m)
    if what=='sheet': s.sheet([1.5,5.5,10.5,13.6,16.5,21,23,25.5,30,34,36.2,37.8,39.5,45.5],DUR,dst,560 if m=='V' else 420)
    else: s.render(dst,DUR,*map(float,sys.argv[4:6]))
