"""六弦 ep69、ep70 剪貼動畫版。python3 g6970p.py g69|g70 [s]"""
import sys
EPX=sys.argv[1];ST=len(sys.argv)>2;sys.argv=['c1','cf'];sys.path.insert(0,'/tmp/vv')
from pop import *
from caps_g3 import CAP
A=hx('#D99A2B');GRN=hx('#5E7F3A')
P,MI,BO,LE,TE,BU='g69_p90_1','g69_mim_0','g69_body_1','g69_les_0','g69_bt_0','g69_burst_2'
R7,OLD,SY,VY='g70_rus_1','g70_1854_0','g70_syc_0','g70_vys_0'
H=lambda b,s='',yr='',**k:((b,s,yr),k)
N1='1973 年改裝 Goldtop｜TT Zop｜CC BY-SA 2.0'
def star(F,t,L):
    g=C(F);q=g.c
    for i,(x,y,r) in enumerate(L):
        a=abs(math.sin(t*2.6+i*1.3));z=r*(.35+.65*a);q.new_path();q.move_to(x,y-z)
        for dx,dy in((z,0),(0,z),(-z,0),(0,-z)):q.curve_to(*q.get_current_point(),x,y,x+dx,y+dy)
        g.col(CRM,.95);q.fill()
def paint(F,t):
    put(F,P,660,1010,1080,4,edge=9,flat=(.62,.58,.52));p=cl((t-.9)/2.2);h=int(470+1150*p);B=F.copy();put(B,P,660,1010,1080,4);F[:h]=B[:h]
    if 0<p<1:g=C(F);g.rect(330,h-34,660,68,A,1,34);g.rect(330,h-34,660,18,CRM,.45,9)
def green(F,t):
    p=cl((t-3.2)/1.8);B=F.copy();put(F,P,690,1010,1080,3);put(B,'p90_green',690,1010,1080,3);F[:]=cv2.addWeighted(F,1-p,B,p,0)
def grid(k,h,d0=0):
    def f(F,t):
        for n in range(12):
            x,y=170+(n%4)*250,800+(n//4)*330;p=(t-d0-((n*7)%12)*.09)/.3
            if p>0:put(F,k,x,y,h,-8+((n*5)%7)*2.6+3*math.sin(t*3+n),bk(p),edge=6)
    return f
def rush(F,t):
    g=C(F)
    for i in range(16):x=1200-((t*1500+i*331)%1700);g.rect(x,620+i*47,260+i%4*70,7,CRM,.55)
    put(F,BO,300+260*ea(t/.8)+14*math.sin(t*16),1000+9*math.sin(t*22),820,58)
def maple(F,t):
    r=205*bk((t-2.2)/.45) if t>2.2 else 0
    if r<=2:return
    g=C(F);q=g.c;x,y=640+18*math.sin(t*1.6),1010;q.save();q.new_path();q.arc(x,y,r,0,7);g.col(hx('#E7B568'),1);q.fill_preserve();q.clip()
    for i in range(-14,15):
        q.new_path();q.move_to(x+i*30,y-230)
        for j in range(24):q.line_to(x+i*30+13*math.sin(j*.9+i*1.7),y-230+j*20)
        g.col(hx('#A9692B'),.38);q.set_line_width(7+(i%3)*4);q.stroke()
    g.tx('楓木',x,y+28,88,INK,BK,al=.5);q.restore();q.new_path();q.arc(x,y,r,0,7);g.col(CRM,1);q.set_line_width(20);q.stroke();q.new_path();q.move_to(x+r*.72,y+r*.72);q.line_to(x+r*1.4,y+r*1.35);q.set_line_width(40);q.stroke()
def lab58(F,t):stamp(F,t-3.45,'後來才叫 GOLDTOP',540,1130,62,-.05)
G69=[(0,shot(RED,[(P,600,1010,1100,6,0,'pop')],H('整片\n金色','',y=480,mx=200),N1,post=lambda F,t:star(F,t+1,[(860,720,70),(430,930,50),(800,1120,60),(520,700,38)]),rays=.12)),
(5.0,shot(A,[(P,250,980,820,-8,0,'L'),(MI,560,1000,900,2,.12,'U'),(BO,850,980,800,9,.24,'R')],H('就是要貴','',y=470,mx=200),N1+'　MIM｜Andrew Russeth｜CC BY-SA 2.0',rays=.13)),
(6.58,shot(TEAL,[(LE,600,1290,1330,0,0,'R')],H('LES PAUL','用吉他手的名字命名','1952',c=CRM,sc=CRM,y=550,mx=200),'萊斯．保羅，1947 年｜William P. Gottlieb｜公有領域',dots=.14)),
(12.6,shot(PAP,(),H('對手正熱賣','Fender 的 Telecaster',y=430,mx=170),'1950 年代初的 Fender｜John Seb Barber｜CC BY 2.0',pre=grid(TE,330))),
(15.42,shot(RED,(),H('趕快\n追上','',c=CRM,y=440,mx=170),'1952 年 Goldtop｜John Seb Barber｜CC BY 2.0',pre=rush,dots=.12)),
(18.36,shot(TEAL,(),H('他指定\n要金色','',c=CRM,y=470,mx=170),N1,pre=paint,dots=.14)),
(23.1,shot(PAP,(),H('會變綠？','旁人勸他別選',y=440,mx=190),'顏色變化為示意｜'+N1,pre=green)),
(28.7,shot(A,[(MI,640,1080,1080,-5,0,'U')],H('老闆拍板','莫里斯．柏林',y=440,mx=190),'Goldtop，MIM｜Andrew Russeth｜CC BY-SA 2.0',post=lambda F,t:stamp(F,t-1.9,'金色照用',500,960,120,-.16),rays=.12)),
(33.1,shot(INK,[(P,640,1080,1060,4,0,'pop')],H('另一個說法','金漆是為了藏東西',c=CRM,sc=CRM,y=430,mx=165),'木紋為示意｜'+N1,post=maple,dots=0)),
(39.08,shot(RED,[(BU,560,960,760,0,0,'L')],H('紅色漸層','金漆被換掉','1958',c=CRM,sc=CRM,y=545,mx=190),'約 1959–60 年，Jimmy Page 的琴｜Eden, Janine and Jim｜CC BY 2.0',post=lab58,rays=.1)),
(45.14,shot(A,[(BO,240,1080,760,-9,.1,'pop'),(MI,560,1090,840,2,.4,'pop'),(P,860,1080,780,9,.7,'pop')],H('它在\n炫耀什麼','',y=420,mx=150),'John Seb Barber｜CC BY 2.0　Andrew Russeth、TT Zop｜CC BY-SA 2.0',rays=.13,post=lambda F,t:star(F,t,[(300,820,46),(640,900,54),(930,820,46)])))]
NR='俄羅斯七弦吉他｜Kiefer.Wolfowitz｜CC BY-SA 3.0'
def seven(F,t):
    g=C(F);q=g.c;hit=1.9
    for i in range(7):
        y=700+i*78;d=.15+i*.16 if i<6 else 3.75;p=ea((t-d)/.25)
        if p<=0:continue
        c=RED if i==6 else INK;ph=max(0,t-d);am=18*math.exp(-ph*2)*math.sin(ph*50);g.col(c,1);q.new_path();q.set_line_width(5+i*1.3)
        for x in range(0,531,18):(q.move_to if x==0 else q.line_to)(520+x*p,y+am*math.sin(math.pi*x/530))
        q.stroke();g.dot(500,y,32,c,1);g.tx(str(i+1),500,y+15,42,CRM,AN,al=.5)
def book(F,t):
    g=C(F);q=g.c;k=bk(t/.45);q.save();q.translate(560,1000);q.rotate(-.07+.02*math.sin(t*2));q.scale(k,k)
    g.rect(-235,-330,490,670,INK,.35,10);g.rect(-250,-345,490,670,hx('#7A2E22'),1,10);g.rect(-250,-345,46,670,hx('#5B2018'),1,10);g.col(A,1);q.set_line_width(5);q.rectangle(-180,-320,395,620);q.stroke()
    g.tx('七弦吉他',18,-130,82,A,BK,al=.5);g.tx('教本',18,-20,82,A,BK,al=.5);g.tx('1798',18,190,130,CRM,AN,al=.5);q.restore()
def openg(F,t):
    g=C(F);q=g.c;s=2.5
    for i,n in enumerate('DGBDGBD'):
        x=165+i*125;ph=t-s-i*.07;am=26*math.exp(-ph*1.1)*math.sin(ph*44) if ph>0 else 0;c=RED if 0<ph<1.8 else INK;g.col(c,1);q.new_path();q.set_line_width(12-i*1.2)
        for y in range(0,481,16):(q.move_to if y==0 else q.line_to)(x+am*math.sin(math.pi*y/480),690+y)
        q.stroke();g.dot(x,650,40,c,1);g.tx(n,x,667,50,CRM,AN,al=.5)
    p=cl((t-s+.1)/.65)
    if 0<p<1:q.new_path();X=120+860*p;q.move_to(X-46,880);q.line_to(X+46,880);q.line_to(X,985);q.close_path();g.col(A,1);q.fill()
def thousand(F,t):
    g=C(F);q=g.c
    for i in range(16):
        p=cl((t-i*.13)/.5)
        if p<=0:continue
        x=190+(i*283)%720;y=-300+(960+(i*97)%420)*ea(p)+300*0;r=(-.3+(i*37%60)/100)*1.0;q.save();q.translate(x,y+150);q.rotate(r);g.rect(-110,-145,230,300,INK,.25,4);g.rect(-118,-153,230,300,CRM,1,4)
        for l in range(5):
            for z in range(5):g.rect(-98,-128+l*56+z*7,190,1.6,INK,.55)
            for m in range(5):g.dot(-84+m*40,-120+l*56+(m*i*5)%26,6,INK,.9)
        q.restore()
    n=int(1000*ea(t/1.7));w=640;g.rect(540-w/2,850,w,270,INK,.94,30);g.tx(f'{n}',540,1040,210,A,AN,al=.5);g.tx('多首七弦曲',540,1097,42,CRM,TM,al=.5)
def rare(F,t):
    for n in range(10):
        x,y=130+(n%5)*205,840+(n//5)*300;p=(t-n*.08)/.3
        if p<=0:continue
        if n==7:continue
        put(F,R7,x,y,340,-6+(n*5)%13+2*math.sin(t*3+n),bk(p),edge=6)
    if t>3.2:
        g=C(F);k=bk((t-3.2)/.35);x,y=540,1090;g.dot(x,y,105*k,RED,1);g.tx('六弦',x,y+4,66*k,CRM,BK,al=.5);g.tx('反而少見',x,y+50,34*k,CRM,TM,al=.5)
def spot(F,t):
    g=C(F);q=g.c;q.new_path();x=560+40*math.sin(t*.9);q.move_to(x-60,300);q.line_to(x+60,300);q.line_to(930,1920);q.line_to(150,1920);q.close_path();g.col(A,.34);q.fill()
G70=[(0,shot(A,[(R7,250,1090,820,-7,0,'L')],H('不是六根\n是七根','',y=430,mx=150),NR,post=seven)),
(5.04,shot(TEAL,(),H('第一本教本','聖彼得堡出版',c=CRM,sc=CRM,y=440,mx=170),'書封為示意',pre=book,dots=.14)),
(9.84,shot(PAP,(),H('開放 G','七根空弦一刷，就是一個和弦',y=430,mx=180),'示意動畫',pre=openg)),
(14.94,shot(RED,[(SY,560,1050,960,3,0,'pop')],H('西赫拉','原本是彈豎琴的',c=CRM,sc=CRM,y=430,mx=180),'1817 年肖像｜公有領域',rays=.1)),
(20.28,shot(TEAL,(),H('寫了上千首','很多在模仿豎琴的琶音',c=CRM,sc=CRM,y=430,mx=165),'譜面為示意',pre=thousand,dots=0)),
(24.96,shot(PAP,(),H('革命以前','六弦吉他反而很少見','1917',y=545,mx=165),NR,pre=rare)),
(30.08,shot(INK,[(VY,600,1090,1000,-5,.1,'U')],H('維索茨基','一直彈七弦，到 1980 年過世',c=CRM,sc=CRM,y=430,mx=175),'他的吉他，維索茨基博物館｜Vyacheslav Bukharov｜CC BY-SA 4.0',pre=spot,dots=0)),
(36.55,shot(A,[(OLD,400,1010,560,-5,.1,'L'),(R7,830,960,960,8,.5,'R')],H('來自俄羅斯','數一數，是不是七根',y=430,mx=170),'1854 年莫斯科製｜Б.Л.Горшин｜CC BY-SA 4.0　Kiefer.Wolfowitz｜CC BY-SA 3.0',rays=.13))]
import glob
S={'g69':G69,'g70':G70}[EPX];DU={'g69':51.867,'g70':43.65}[EPX]
if __name__=='__main__':
    src=f'/tmp/w/{EPX}.mp4' if EPX=='g69' else '/tmp/w/g70_a.m4a'
    render('x',A,S,CAP[EPX],src,f'/tmp/w/out_{EPX}p.mp4','THE GUITAR STORY 101',DU,stills=f'/tmp/w/st_{EPX}p.jpg' if ST else None)
