"""六弦 ep72、ep73 剪貼動畫版。python3 g7273p.py g72|g73 [s]"""
import sys
EPX=sys.argv[1];ST=len(sys.argv)>2;sys.argv=['c1','cf'];sys.path.insert(0,'/tmp/vv')
from pop import *
from caps_g3 import CAP
A=hx('#D99A2B');H=lambda b,s='',yr='',**k:((b,s,yr),k);W={'c':CRM,'sc':CRM}
def star(F,t,L):
    g=C(F);q=g.c
    for i,(x,y,r) in enumerate(L):
        a=abs(math.sin(t*2.6+i*1.3));z=r*(.35+.65*a);q.new_path();q.move_to(x,y-z)
        for dx,dy in((z,0),(0,z),(-z,0),(0,-z)):q.curve_to(*q.get_current_point(),x,y,x+dx,y+dy)
        g.col(CRM,.95);q.fill()
def tagp(F,t,big,sm,x,y,c=RED,sc=1.):
    if t<0:return
    g=C(F);q=g.c;k=bk(t/.4)*sc;q.save();q.translate(x,y);q.rotate(.32*math.exp(-t*1.1)*math.sin(t*5)+.03*math.sin(t*2));q.scale(k,k)
    g.col(INK,1);q.set_line_width(6);q.new_path();q.move_to(0,-260);q.line_to(0,-120);q.stroke()
    q.new_path();q.move_to(-70,-150);q.line_to(70,-150);q.line_to(190,-50);q.line_to(190,190);q.line_to(-190,190);q.line_to(-190,-50);q.close_path();g.col(CRM,1);q.fill_preserve();g.col(c,1);q.set_line_width(12);q.stroke();g.dot(0,-105,20,c,1)
    g.tx(big,0,95,150,c,AN,al=.5);g.tx(sm,0,155,42,INK,TM,al=.5);q.restore()
def outline(F,key,cx,cy,h,rot,t):
    put(F,key,cx,cy,h,rot,edge=0,flat=(.16,.16,.17))
def g72_0(F,t):
    if t>2.0:
        k=ea((t-2.0)/.5);outline(F,'bass1',650,900,1010,8,t);put(F,'bass1',650+0,900+1500*(1-k),1010,8+20*(1-k),1,1,9)
    else:
        outline(F,'bass1',650,900,1010,8,t);g=C(F);g.tx('？',650,1010,260,A,BK,al=.5,a=.6+.4*math.sin(t*5))
def g72_2(F,t):put(F,'bass0',330,1000,940,-7+2*math.sin(t*2),bk(t/.45));tagp(F,t-1.7,'£30','大約 30 英鎊',790,860)
def rec(F,t):
    g=C(F);q=g.c;x,y,r=560,960,390*bk(t/.45);g.dot(x,y,r,INK,1)
    for i in range(7):q.new_path();q.arc(x,y,r*(.45+i*.075),0,7);g.col(CRM,.16);q.set_line_width(3);q.stroke()
    q.new_path();q.move_to(x,y);q.arc(x,y,r*.96,t*3,t*3+.35);q.close_path();g.col(CRM,.13);q.fill();q.new_path();q.move_to(x,y);q.arc(x,y,r*.96,t*3+3.14,t*3+3.5);q.close_path();q.fill();g.dot(x,y,r*.36,RED,1);g.dot(x,y,14,CRM,1)
def van(F,t):
    g=C(F);q=g.c;g.rect(0,1150,1080,8,CRM,.6)
    for i in range(8):g.rect((i*220-t*0)%1500-200,1180,110,8,CRM,.3)
    e=cl((t-2.6)/1.6)**2*1500;x=470+e+(3*math.sin(t*40) if t>1.9 else 0);y=1150
    p=ea((t-.7)/1.1);bx=175+(x+190-175)*p
    if t<2.0:put(F,'bass1',bx,960-40*math.sin(p*3.14),420,-90*p-6,1-.35*p,1,6)
    g=C(F);q=g.c
    q.new_path();q.move_to(x-60,y-60);q.line_to(x-60,y-370);q.curve_to(x-60,y-400,x-40,y-410,x-10,y-410);q.line_to(x+330,y-410);q.curve_to(x+400,y-410,x+420,y-330,x+450,y-240);q.line_to(x+540,y-205);q.line_to(x+545,y-60);q.close_path();g.col(TEAL,1);q.fill()
    q.new_path();q.move_to(x+320,y-360);q.line_to(x+365,y-360);q.line_to(x+415,y-235);q.line_to(x+320,y-235);q.close_path();g.col(CRM,.9);q.fill()
    if t<1.95:
        g.rect(x-60,y-375,34,290,INK,1);q.new_path();q.move_to(x-60,y-380);q.line_to(x-150,y-350);q.line_to(x-150,y-70);q.line_to(x-60,y-80);q.close_path();g.col(hx('#25625D'),1);q.fill()
    g.rect(x+505,y-170,40,36,A,1,8)
    for wx in(x+70,x+430):
        g.dot(wx,y-50,62,hx('#0B0B0B'),1);g.dot(wx,y-50,30,CRM,1)
        for j in range(3):q.new_path();a=j*2.1+(e/40);q.move_to(wx,y-50);q.line_to(wx+28*math.cos(a),y-50+28*math.sin(a));g.col(INK,1);q.set_line_width(6);q.stroke()
def poster(F,t):
    for i,(x,y,r,s,d) in enumerate(((270,840,-7,.86,0),(830,850,6,.86,.35),(550,900,-1,1.12,.7))):
        p=(t-d)/.35
        if p<=0:continue
        g=C(F);q=g.c;k=(1.5-.5*ea(p))*s;q.save();q.translate(x,y);q.rotate(math.radians(r));q.scale(k,k);g.rect(-190,-265,400,570,INK,.35,4);g.rect(-200,-275,400,570,CRM,1,4);g.rect(-178,-255,356,92,RED,1);g.tx('尋琴',0,-183,76,CRM,BK,al=.5);g.tx('LOST BASS PROJECT',0,265,38,INK,AN,al=.5);q.restore()
        put(F,'bass1',x+8*s,y+45*s,370*s*(1.5-.5*ea(p)),r+4,1,1,0)
    if t>1.4:
        g=C(F);q=g.c;u=t-1.4;x,y=540+250*math.sin(u*1.5),900+130*math.sin(u*2.3);q.new_path();q.arc(x,y,120,0,7);g.col(CRM,.22);q.fill_preserve();g.col(INK,1);q.set_line_width(24);q.stroke();q.new_path();q.move_to(x+88,y+88);q.line_to(x+190,y+190);q.set_line_width(42);q.stroke()
def route(F,t):
    g=C(F);q=g.c;P0=(250,700);P1=(770,1030);p=ea(cl((t-.3)/2));g.dot(*P0,20,INK,1);g.tx('倫敦',P0[0]-110,P0[1]-40,56,INK,BK)
    for i in range(26):
        u=i/25
        if u>p:break
        x=(1-u)**2*P0[0]+2*u*(1-u)*760+u*u*P1[0];y=(1-u)**2*P0[1]+2*u*(1-u)*690+u*u*P1[1];g.dot(x,y,9,RED,1)
    put(F,'hast',340,1000,390,-5,bk((t-1.7)/.4) if t>1.7 else .001,1 if t>1.7 else 0,0)
    if t>2.1:
        k=ea((t-2.1)/.3);x,y=P1[0],P1[1]-400*(1-k);g=C(F);q=g.c;q.new_path();q.move_to(x,y);q.curve_to(x-20,y-60,x-80,y-90,x-80,y-150);q.arc(x,y-150,80,3.1416,0);q.curve_to(x+80,y-90,x+20,y-60,x,y);g.col(RED,1);q.fill();g.dot(x,y-150,32,CRM,1);g.tx('Hastings',x,y+75,60,INK,AN,al=.5)
def attic(F,t):
    g=C(F);q=g.c;p=ea(t/.7);q.new_path();q.move_to(60,1190);q.line_to(60,900);q.line_to(540,560);q.line_to(1020,900);q.line_to(1020,1190);g.col(CRM,1);q.set_line_width(16);q.set_dash([2200*p,4000]);q.stroke();q.set_dash([])
    q.new_path();a=.12*math.sin(t*1.2);q.move_to(540,640);q.line_to(540+500*math.sin(a-.42),1200);q.line_to(540+500*math.sin(a+.42),1200);q.close_path();g.col(A,.28);q.fill()
    put(F,'case65',540,950,560,-4+math.sin(t*1.5),bk((t-.5)/.45) if t>.5 else .001,1 if t>.5 else 0,0)
    if t>1.6:
        n=int(1+19*cl((t-1.6)/1.3));g=C(F);g.dot(865,820,118,RED,1);g.tx(str(n),865,850,110,CRM,AN,al=.5);g.tx('年',865,898,36,CRM,TM,al=.5)
N1='同型 Höfner 500/1｜CasinoKat｜CC BY-SA 3.0'
G72=[(0,shot(RED,(),H('消失\n50 年','',y=430,mx=165,**W),N1,pre=g72_0,rays=.11)),
(5.2,shot(TEAL,[('hamb',330,930,500,-6,0,'L'),('g72_bw_0',760,1130,940,3,.7,'R')],H('在漢堡買的','保羅．麥卡尼','1961',y=535,mx=175,**W),'ThomasFHH｜CC BY-SA 4.0　2010 年的麥卡尼與另一把 Höfner｜Oli Gill｜CC BY-SA 2.0',dots=.14)),
(12.18,shot(PAP,(),H('很便宜','',y=430,mx=175),N1,pre=g72_2)),
(16.12,shot(A,[('g72_btl_3',560,1080,540,0,.35,'U')],H('用它錄的','Love Me Do、She Loves You',y=430,mx=175),'披頭四，1964 年 6 月｜Eric Koch, Anefo｜CC BY-SA 3.0 NL',pre=rec,rays=.12)),
(20.82,shot(INK,(),H('被偷','從一台廂型車後面','1972',y=535,mx=180,**W),'示意動畫　'+N1,pre=van,dots=0)),
(25.74,shot(TEAL,(),H('全球尋找','','2018',y=535,mx=180,**W),'海報為示意　'+N1,pre=poster,dots=.14)),
(31.14,shot(PAP,(),H('線索指向海邊','',y=430,mx=150),'Hastings，1981 年｜Nigel Thompson｜CC BY-SA 2.0　路線為示意',pre=route)),
(36.66,shot(INK,(),H('躺在閣樓裡','',y=430,mx=165,**W),'示意，圖為 1965 年同型琴｜Peter Shanks｜CC BY 2.0',pre=attic,dots=0)),
(41.86,shot(A,[('g72_bw_0',760,1100,980,3,0,'R'),('bass1',270,1020,740,-10,.6,'pop')],H('差點\n找不回來','',y=430,mx=145),'2010 年，另一把 Höfner｜Oli Gill｜CC BY-SA 2.0　CasinoKat｜CC BY-SA 3.0',rays=.13))]
FA,FB,FH='g73_rev_0','wfr','wfh'
def podium(F,t):
    g=C(F);q=g.c
    for i,x in enumerate((180,900)):
        a=.18*math.sin(t*1.4+i*2);q.new_path();q.move_to(x,250);q.line_to(560+300*math.sin(a)-190,1180);q.line_to(560+300*math.sin(a)+190,1180);q.close_path();g.col(CRM,.13);q.fill()
    g.rect(240,1130,640,240,INK,1,10);g.rect(240,1130,640,22,A,1,6)
    put(F,FA,560,900+(-900)*(1-ea(t/.7)),620,4*math.sin(t*1.6))
def flash(F,t):put(F,FB,560,1060,1000,-6+4*math.sin(t*3),1,1,9,flat=(.62,.58,.52) if t<.35 else None);star(F,t+.6,[(300,800,70),(860,900,60),(420,1120,46)])
def gold(F,t):
    g=C(F);q=g.c
    for i in range(34):
        d=i*.07;u=t-d
        if u<0:continue
        x=80+(i*317)%940;y=min(1180-(i*53)%90-(i//12)*70,-60+1900*u*u);w=48*abs(math.cos(u*6+i)) if y<1000 else 48;q.save();q.translate(x,y);q.scale(max(.12,w/48),1);g.dot(0,0,52,hx('#8A5A10'),1);g.dot(0,0,44,hx('#F2C230'),1);g.tx('K',0,20,54,hx('#8A5A10'),AN,al=.5);q.restore()
    k=bk(t/.4);g.tx('24K',540,980,360*max(.05,k),INK,AN,al=.5)
def wing(F,t):
    g=C(F);q=g.c;a=ea(t/.5)*(1+.1*math.sin(t*9))
    for s in(-1,1):
        for j in range(6):
            q.save();q.translate(560+s*120,880+j*22);q.rotate(s*(-.75+j*.24)*a);q.scale(s,1);q.new_path();q.move_to(0,-30);q.curve_to(150,-80,300-j*14,-60,390-j*28,10);q.curve_to(280,30,130,40,0,34);q.close_path();g.col(CRM,1);q.fill_preserve();g.col(A,1);q.set_line_width(7);q.stroke();q.restore()
    put(F,FH,560,960,860,0,bk(t/.4))
def cad(F,t):
    g=C(F)
    for i in range(14):x=1200-((t*1700+i*331)%1700);g.rect(x,640+i*44,260+i%4*70,7,CRM,.5)
    put(F,'g73_cad_0',560-1100*(1-ea(t/.5)),930+8*math.sin(t*14),430,6)
def space(F,t):
    g=C(F);q=g.c
    for i in range(70):
        a=i*2.4;r=((i*97)%900+t*260)%950;g.dot(540+r*math.cos(a),930+r*math.sin(a),2+r/220,CRM,.75)
    for i in range(3):q.new_path();q.arc(560,930,330+i*46+10*math.sin(t*3+i),0,7);g.col((A,RED,TEAL)[i],.8);q.set_line_width(9);q.stroke()
    put(F,FA,560,930,760+30*math.sin(t*2),-24+t*13,bk(t/.45))
def crowd(F,t):
    for n in range(15):
        x,y=120+(n%5)*210,760+(n//5)*260;p=(t-((n*7)%15)*.11)/.28
        if p>0:put(F,FA if n%2 else FB,x,y-abs(26*math.sin(t*5+n)),300,-8+((n*5)%7)*2.6,bk(p),1,5)
    stamp(F,t-2.3,'真的要生產',540,1040,92,-.1)
def sale(F,t):put(F,FB,350,1060,980,-6+2*math.sin(t*2),bk(t/.45));tagp(F,t-2.6,'$600','1955 年，美元',800,880)
NA='1995 年 White Falcon｜Eric Kilby｜CC BY-SA 2.0';NB='White Falcon｜sbaimo｜CC BY 2.0'
G73=[(0,shot(RED,[(FA,680,1020,900,4,0,'pop')],H('本來只是\n展示品','',y=430,mx=145,**W),NA,rays=.12,post=lambda F,t:(star(F,t+1,[(330,860,60),(900,760,54),(420,1130,46)]),stamp(F,t-3.45,'經銷商：我要！',500,1080,80,-.1))[0])),
(5.3,shot(TEAL,(),H('帶到樂器展','吉米．韋伯斯特，芝加哥','1954',y=535,mx=165,**W),NA+'　舞台為示意',pre=podium,dots=0)),
(12.5,shot(RED,(),H('全身白色','',y=430,mx=175,**W),NB,pre=flash,rays=.1)),
(14.36,shot(PAP,(),H('五金鍍金','邊條再鑲金色亮片',y=430,mx=175),'示意動畫',pre=gold)),
(18.78,shot(TEAL,(),H('像翅膀','',y=430,mx=175,**W),NB+'　翅膀為示意',pre=wing,dots=.12)),
(20.9,shot(RED,(),H('車頭裝飾','尾座像凱迪拉克',y=430,mx=175,**W),'Cadillac Series 62 車頭飾｜Bene Riobó｜CC BY-SA 4.0',pre=cad,dots=0)),
(24.1,shot(INK,(),H('未來的吉他','他只想拿來當招牌',y=430,mx=165,**W),NA,pre=space,dots=0)),
(28.1,shot(A,(),H('反應太熱烈','',y=430,mx=165),NA+'　sbaimo｜CC BY 2.0',pre=crowd,rays=.13)),
(32.02,shot(PAP,(),H('正式開賣','',y=430,mx=175),NB,pre=sale)),
(36.72,shot(RED,[(FB,320,1090,880,-7,.1,'L'),(FA,800,1060,820,7,.5,'R')],H('白色配金','它原本只是展示品',y=430,mx=175,**W),NB+'　Eric Kilby｜CC BY-SA 2.0',rays=.12,post=lambda F,t:star(F,t,[(560,800,60),(200,760,44),(930,1130,50)])))]
S={'g72':G72,'g73':G73}[EPX];DU={'g72':49.8,'g73':44.5}[EPX]
if __name__=='__main__':render('x',A,S,CAP[EPX],f'/tmp/w/{EPX}.mp4',f'/tmp/w/out_{EPX}p.mp4','THE GUITAR STORY 101',DU,stills=f'/tmp/w/st_{EPX}p.jpg' if ST else None)
