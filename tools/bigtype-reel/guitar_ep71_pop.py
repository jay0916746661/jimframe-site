"""六弦 ep71 剪貼風樣片：豎琴吉他"""
import sys,os,json
ST=len(sys.argv)>1 and sys.argv[1]=='s';sys.argv=['c1','cf'];sys.path.insert(0,'/tmp/vv')
from pop import *
from caps_g3 import CAP
A=hx('#D99A2B');RED=hx('#C4452D');TEAL=hx('#2F7F79')
D2,D0,H2,H0,P1,D1='g71_dyer_2','g71_dyer_0','g71_hg_2','g71_hg_0','g71_player_1','g71_dyer_1'
def tag(F,s,t0=1):C(F).tx(s,64,1416,20,CRM,TC,a=.9) if s else 0
def note(F,s,dark=True):
    g=C(F);w=g.tw(s,TC,20);g.rect(40,1386,w+24,36,INK,.62,6);g.tx(s,52,1412,20,CRM,a=.9)
def s0(F,t,T,_):
    t+=.9;paper(F,A,t,rays=.13);k=bk((t-.05)/.5);put(F,D2,560,1010+8*math.sin(t*2.2),760,-4+3*math.sin(t*1.7),.5+.62*k)
    g=head(F,t,'多長\n一根手臂','豎琴吉他',y=470,mx=200)
    p=ea((t-1.7)/.6)
    if p>0:
        q=g.c;q.new_path();q.save();q.translate(770,790);q.scale(1.25,.95);q.arc(0,0,150,-2.2,-2.2+6.6*p);q.restore();g.col(RED,1);q.set_line_width(13);q.stroke()
    capbar(F);note(F,'豎琴吉他，南達科他樂器博物館｜David Becker｜CC BY 2.0')
def s1(F,t,T,_):
    paper(F,TEAL,t,dots=.16);p=ea(t/.5);put(F,D0,690+500*(1-p),1330,1500,3+2*math.sin(t*2),1.0+.03*t)
    head(F,t,'像豎琴\n的弦','',c=CRM,y=440,mx=150);capbar(F);note(F,'豎琴吉他，2010 年 NAMM 展｜Stephen Drake｜CC BY 2.0')
def s2(F,t,T,_):
    """有琴格 vs 沒琴格，示意動畫"""
    g=paper(F,PAP,t,dots=.07);q=g.c;head(F,t,'只能\n空彈','專門負責低音',y=430)
    n=ea(t/.6)
    g.rect(80,760,430*n,380,hx('#5A3A24'),1,10)
    for i in range(1,6):g.rect(80+i*72,760,7,380*n,CRM,.85)
    for i in range(6):
        y=790+i*64;g.col(INK,1);q.set_line_width(3+i*.6);q.move_to(80,y);q.line_to(80+430*n,y);q.stroke()
    f=int(t*1.6)%5;g.dot(116+f*72,790+((f*2)%6)*64,24,RED,cl(t-.5));g.tx('一般：按琴格換音',295,1190,34,INK,TM,al=.5,a=cl(t*2))
    m=cl((t-.8)/.4)
    for i in range(5):
        y=790+i*78;ph=max(0,t-1.2-i*.35)%2.0;am=26*math.exp(-ph*1.6)*(t>1.2+i*.35);g.col(A if am>4 else INK,m);q.set_line_width(7+i*1.6)
        for x in range(0,421,14):
            yy=y+am*math.sin(math.pi*x/420)*math.sin(ph*46);(q.move_to if x==0 else q.line_to)(575+x,yy)
        q.stroke();g.dot(575,y,11,INK,m);g.dot(995,y,11,INK,m)
    g.tx('低音弦：一根一個音',785,1190,34,INK,TM,al=.5,a=m);capbar(F);note(F,'示意動畫')
_e={}
def s3(F,t,T,_):
    paper(F,PAP,t,dots=0);g=C(F)
    for i in range(0,1920,60):g.rect(0,i,1080,1.5,TEAL,.22)
    for i in range(0,1080,60):g.rect(i,0,1.5,1920,TEAL,.22)
    if 'e' not in _e:
        m=spr(D0,1180,0);b=cv2.GaussianBlur(cv2.cvtColor(m[:,:,:3].clip(0,255).astype(np.uint8),6),(0,0),1.6);e=cv2.Canny(b,28,80);cs=cv2.findContours((m[:,:,3]>120).astype(np.uint8),0,2)[0];cv2.drawContours(e,cs,-1,255,5);_e['e']=cv2.dilate(e,np.ones((2,2)))
    e=_e['e'];p=cl((t-.2)/3.2);h,w=e.shape;x,y=600,650;n=int(h*p);M=e[:n]>0;hh=min(n,1920-y);ww=min(w,1080-x);F[y:y+hh,x-110:x-110+ww][M[:hh,:ww]]=(38,30,24,255)
    if 0<p<1:g.rect(x-130,y+n,w+30,5,RED,.8)
    head(F,t,'克努森','挪威移民，在美國西岸做琴','1898',y=510,mx=170)
    if t>4.4:
        q=g.c;k=bk((t-4.4)/.3);q.save();q.translate(290,930);q.rotate(-.2);q.scale(2.4-1.4*k,2.4-1.4*k);g.col(RED,.92);q.set_line_width(9);q.rectangle(-190,-75,380,150);q.stroke();g.tx('PATENT',0,38,104,RED,AN,al=.5);q.restore()
    capbar(F);note(F,'示意手繪，非專利原圖')
def s4(F,t,T,_):
    paper(F,A,t,dots=.08);P=[(540,1010,0)]+[(150+i*260,640+j*330,(i*7+j*5)%11/11) for j in range(4) for i in range(4)]
    for n,(x,y,r) in enumerate(P[1:]):
        k=bk((t-1.5-r*1.5)/.35);put(F,D2,x,y,250,-10+20*r+4*math.sin(t*3+n),k,edge=5)
    put(F,D2,540,960,640,-6+3*math.sin(t*2.4),(.35+.65*bk(t/.4))*(1-ea((t-1.4)/.45)))
    C(F).rect(0,0,1080,560,A,1);head(F,t,'DYER','看上這個設計，賣到全美國',y=470,mx=210);capbar(F);note(F,'David Becker｜CC BY 2.0')
def s5(F,t,T,_):
    g=paper(F,INK,t,dots=0);q=g.c;s=bk(t/.4)
    g.tx('DYER',540,800,330,A,AN,al=.5,a=cl(t*4));g.tx('廣告上只看得到這個名字',540,872,42,CRM,TM,al=.5,a=ea((t-.5)*(t<1.6)/.4))
    g.tx('LARSON',540,1060,40,CRM,AN,al=.5,a=.35+.2*math.sin(t*5) if t<1.6 else 1)
    p=bk((t-1.6)/.45)
    if t>1.6:
        q.save();q.arc(540,1010,190*p,0,7);g.col(CRM,1);q.fill_preserve();q.clip();g.tx('LARSON',540,1035,118*p,INK,AN,al=.5);g.tx('兄弟，芝加哥',540,1100,42*p,RED,TM,al=.5);q.restore()
        q.arc(540,1010,190*p,0,7);g.col(A,1);q.set_line_width(16);q.stroke();q.move_to(540+136*p,1010+136*p);q.line_to(540+290*p,1010+270*p);q.set_line_width(34);q.stroke()
    g.tx('真正動手做的人',64,460,96,CRM,BK,a=ea(t/.4),mw=940)
def s6(F,t,T,_):
    g=paper(F,TEAL,t,dots=.14);yr=int(1908+22*cl((t-.4)/2.6))
    for i,k in enumerate((D2,D0,H2,D2,D0)):
        f=cl((t-.9-i*.42)/.5);put(F,k,130+i*205,960+900*f*f,620 if k!=D2 else 330,(-1)**i*3*math.sin(t*3+i)-95*f*f*(1 if i%2 else -1),1,edge=7)
    g.tx(str(yr),64,480,260,CRM,AN);g.tx('紅了 20 多年，幾乎消失',66,570,48,CRM,TM,a=ea((t-.3)/.4));capbar(F);note(F,'豎琴吉他｜David Becker、Stephen Drake（CC BY 2.0），MET（CC0）')
def s7(F,t,T,_):
    paste(F,im('g71_sf_1',W,H,color=True,fx=.45,fy=.6),0,0,W,H,cl(t/T),1);g=C(F);g.grad(0,H,0,H*.3,.75,0);g.grad(0,0,0,760,.5,0)
    p=bk((t-3.6)/.6)
    if t>3.6:
        put(F,D0,700,1130,1050,-5+3*math.sin(t*2),.3+.7*p,cl((t-3.6)*5));g=C(F);z=ea((t-4.6)/.35);g.rect(70,880,410*z,120,A,1,12);g.tx('1920 年代',275,964,72,INK,BK,al=.5,a=z,mw=370)
    head(F,t,'舊金山\n琴行','麥可．赫吉斯走進去','1984',c=CRM,sc=CRM,y=490,mx=165);capbar(F);note(F,'舊金山，1984 年｜Maersk Line｜CC BY-SA 2.0　琴：同類型，Stephen Drake｜CC BY 2.0')
def s8(F,t,T,_):
    paper(F,RED,t,dots=.14,rays=.07);put(F,D0,730,930,1020,4+2*math.sin(t*2),.7+.3*bk(t/.45));g=C(F);q=g.c
    q.save();q.translate(330,430);q.rotate(.20*math.exp(-t*.9)*math.sin(t*6)+.03*math.sin(t*2));g.col(CRM,1);q.set_line_width(6);q.move_to(0,-300);q.line_to(0,60);q.stroke()
    g.rect(-240,60,480,330,CRM,1,30);g.dot(0,100,17,RED,1);n=int(350*ea((t-.2)/.7));g.tx(f'${n}',0,310,210,INK,AN,al=.5);g.tx('美元，買下它',0,365,40,INK,TM,al=.5);q.restore()
    if t>2.2:g.tx('寫出代表作',64,980,60,CRM,TM,a=ea((t-2.2)/.3))
    capbar(F);note(F,'同類型豎琴吉他｜Stephen Drake｜CC BY 2.0')
def s9(F,t,T,_):
    g=paper(F,INK,t,dots=0);q=g.c
    for i in range(7):
        q.set_line_width(4+i);g.col(A if i%2 else CRM,.55);y=560+i*95
        for x in range(0,1081,18):
            yy=y+(26+i*4)*math.sin(x*.012+i*.9+t*(5-i*.4))*math.sin(math.pi*x/1080);(q.move_to if x==0 else q.line_to)(x,yy)
        q.stroke()
    g.tx("BECAUSE",540,700,220,CRM,AN,al=.5,a=ea(t/.25));g.tx("IT'S THERE",540,950,220,A,AN,al=.5,a=ea((t-.25)/.25));capbar(F)
def s10(F,t,T,_):
    paper(F,A,t,rays=.12);L=[(P1,205,960,760,.15),(D0,560,960,800,.5),(H2,890,960,760,.85)]
    for k,x,y,h,d in L:p=bk((t-d)/.4);put(F,k,x,y+260*(1-p),h,(-3 if x<500 else 3)+2.5*math.sin(t*2.6+x),max(0,p)*1.0,cl((t-d)*6))
    head(F,t+.3,'HARP GUITAR','多一排弦，就是它',y=450,mx=185);capbar(F);note(F,'Roy Butin 1909（公有領域）、Stephen Drake（CC BY 2.0）、MET（CC0）')
S=[(0,fin(s0)),(4.1,fin(s1)),(6.04,fin(s2)),(10.76,fin(s3)),(17.98,fin(s4)),(23.0,fin(s5)),(28.12,fin(s6)),(32.8,fin(s7)),(40.72,fin(s8)),(44.24,fin(s9)),(45.42,fin(s10))]
if __name__=='__main__':render('x',A,S,CAP['g71'],sys.argv[2] if len(sys.argv)>2 and not ST else '/tmp/w/g71_a.m4a','/tmp/w/out_g71p.mp4','THE GUITAR STORY 101',52.78,stills='/tmp/w/st_g71p.jpg' if ST else None)
