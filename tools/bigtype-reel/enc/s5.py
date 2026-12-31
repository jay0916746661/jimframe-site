"""第 5 段：你的體重，大部分是能量"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from film import *; import part,subs,json
from s3 import hero,A,C,D
CH=[('你站上體重計','Step on a scale.'),('量到的其實大部分是能量','Most of what it reads is energy.'),('一顆質子裡面，有三個夸克','Inside a proton: three quarks.'),('把三個夸克的質量加起來','Add up the mass of all three,'),('大約只有質子的百分之一','and you get about 1% of the proton.'),
('那另外的百分之九十九','So the other 99%:'),('跑去哪了？','where did it go?'),('夸克在裡面跑得非常快','The quarks race around inside,'),('還被一股很強的力拉住','held by an extremely strong force.'),('那些動作和拉扯，都是能量','All that motion and pull is energy.'),
('愛因斯坦告訴我們','Einstein told us'),('質量和能量','mass and energy'),('是同一件事的兩種樣子','are two forms of the same thing.'),('想像一個很輕的盒子','Picture a very light box'),('裡面關著一團停不下來的風暴','with a storm inside that never stops.'),('你量到的重量','The weight you read'),('幾乎都是那個風暴','is almost all storm.'),
('所以你摸得到的桌子','So the table you touch,'),('你自己的手','your own hand:'),('追到最裡面','go deep enough,'),('大多是被關住的能量','and it is mostly trapped energy.'),('能量變成了東西','Energy became stuff.'),('但是光有質子，還蓋不出世界','But protons alone cannot build a world.')]
DUR=47.8
def pct(s,t,T):
    """100 格：1 格亮橘＝三個夸克的質量，其餘 99 格後來整片亮起"""
    W,H=s.W,s.H; V=s.V; im=np.zeros((H,W,3),np.float32); im[:]=(20,15,12); L=np.zeros((H,W,3),np.uint8); n=10; g=78 if V else 62; x0=(W-n*g)//2 if V else 1130; y0=270 if V else 150; b=s.b99
    for k in range(100):
        i,j=k%10,k//10; x,y=x0+i*g,y0+j*g; u=out((t-.02*k*.35)/.3); on=k==99; q=out((t-b-.004*(99-k))/.35)
        c=(224,238,244) if on else tuple(int(v) for v in np.array([52,46,42])*(1-q)+np.array([235,168,92])*q); p=int(6+(1-u)*g*.4); cv2.rectangle(L,(x+p,y+p),(x+g-p,y+g-p),tuple(int(v*u) for v in c),-1 if (on or q>0) else 2,cv2.LINE_AA)
    x=L.astype(np.float32); G=cv2.GaussianBlur(cv2.resize(x,None,fx=.25,fy=.25),(0,0),9); im+=x+cv2.resize(G,(W,H))*.8
    a=1-out((t-b)/.25); s.text(im,64 if V else 96,(1090 if V else 440),'1%',(ANTON,0),290 if V else 330,CRM,out(t/.35)*a); s.text(im,64 if V else 96,(1090 if V else 440),'99%',(ANTON,0),290 if V else 330,ACC,1-a); return im
def build(mode):
    s=Film(mode); V=s.V; W,H=s.W,s.H; w=json.load(open(A+'/tts/w5.json')); s.subs=subs.align(w,CH,DUR); T0=[x[0] for x in s.subs]; at=lambda k:T0[k]; s.b99=at(5)-at(4)+.05
    tri=lambda t0,a,b,**k:s.fn(lambda s,t,T:part.trio(W,H,t+t0,1,a+(b-a)*t/T,cx=.5 if V else .63,cy=.40 if V else .43,**k))
    s.shot(0,s.still(C+'/scale/1c.jpg',(1.0,1.16),(.62,.5) if V else (.5,.2),(.66,.5) if V else (.5,.3),mono=1,gain=.85),[('你的體重','zh',190,'w'),('大部分是能量','zh',150,'a')],'Steve Snodgrass，CC BY 2.0，已修去牌名','')
    s.shot(at(2),tri(2,.9,1.25,storm=.55),[('三個夸克','zh',200,'w')],'','示意動畫')
    s.shot(at(4),s.fn(pct),[],'','比例圖：三個夸克的質量約占 1%',scrim=False)
    s.shot(at(7),tri(30,1.5,2.0,spin=5.2,storm=.9,amp=1.7),[('跑得非常快','zh',180,'w')],'','示意動畫',delay=.4)
    s.shot(at(8),tri(60,2.5,1.35,spin=3.8,storm=2.0,amp=1.4),[('都是能量','zh',220,'a')],'','示意動畫',delay=at(9)-at(8)+.5)
    s.shot(at(10),s.still(C+'/einstein/0.jpg',(1.0,1.12),(.5,.05) if V else (.5,.12),(.5,.02) if V else (.5,.10),mono=1,gain=.95),[('E = mc²','en',250,'w')],'Ferdinand Schmutzer，1921 年，公有領域','',delay=1.6)
    s.shot(at(13),s.frames(A+('/bl/e5/*.jpg' if V else '/bl/e5h/*.jpg'),0,min(1.05,7.9/(at(17)-at(13))),gain=1.10),[('關住的風暴','zh',180,'a')],'','3D 示意動畫',pos=None if not V else None,delay=1.9)
    s.shot(at(17),s.still(s3hand(),(1.0,1.20),(.48,.5),(.56,.45),mono=.3),[('你的手','zh',220,'w')],HAND[1],'',delay=.9)
    s.shot(at(19),tri(90,.5,2.6,spin=3.2,storm=1.7),[('被關住的能量','zh',150,'a')],'','示意動畫',delay=.9)
    s.shot(at(21),s.fn(hero),[('還蓋不出世界','zh',150,'w')],'','示意動畫',scrim=False,delay=at(22)-at(21)+.6)
    return s
HAND=[A+'/dl/c2/commons-candidates/hand/2.jpg','Liane Metzler，CC0']
def s3hand(): return HAND[0]
if __name__=='__main__':
    m,what,dst=sys.argv[1:4]; s=build(m); st=[x['t'] for x in s.shots]+[DUR]
    if what=='sheet': s.sheet([st[i]+(st[i+1]-st[i])*.82 for i in range(len(st)-1)],DUR,dst,560 if m=='V' else 420)
    else: s.render(dst,DUR)
