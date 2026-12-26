from toon import *
def box(g,x,y,w,h,c,k,lw=11,r=0):shp(g,[(x,y),(x+w/2,y-5),(x+w,y),(x+w+4,y+h/2),(x+w,y+h),(x+w/2,y+h+5),(x,y+h),(x-4,y+h/2)],c,k,lw,off=(6,-5) if lw else (0,0),w=2)
def fake(g,t,T,A):
    t=st(t);k=int(t*12);title(g,t,'假的維梅爾',64,400,950,200);u=io((t-1.6)/.9);x=540-250*u;q=g.c;q.save();q.translate(x-540,0)
    box(g,330,520,420,540,hx('#B98A3C'),k,13);q.rectangle(372,560,336,460);g.col(hx('#3B4A55'));q.fill()
    shp(g,oval(540,740,70,84),SK,k,9);shp(g,[(458,760),(462,650),(540,616),(622,650),(626,760),(590,700),(490,700)],hx('#4F79B8'),k,9,off=(0,0));shp(g,[(430,1016),(470,870),(540,836),(612,870),(650,1016)],YEL,k,9,off=(0,0));g.dot(516,736,7,INK);g.dot(562,736,7,INK);g.line([(526,784),(554,784)],RED,7);q.restore()
    for i in range(12):
        z=ea((t-2.6-i*.08)/.12)
        if z>0:cx=700+(i%2)*170;cy=1040-(i//2)*66-60*(1-z);shp(g,oval(cx,cy,78,27),YEL,k+i,8,off=(0,0));
    g.tx('賣給納粹高官戈林',540,1250,68,A,BK,al=.5,a=ea((t-2.6)/.3),mw=940)
def verdict(g,t,T,A):
    t=st(t);k=int(t*12);title(g,t,'判決',64,400,950,250,INK);box(g,64,520,952,240,CRM,k);g.tx('通敵',540,700,170,INK,BK,al=.5);z=io((t-1.9)/.35)
    if z>0:g.line(wob([(110,720),(110+860*z,720-170*z)],k,3),hx('#B3261E'),30)
    for i,(s,d) in enumerate((('偽造',3.2),('詐欺',3.75))):
        p=ea((t-d)/.16)
        if p>0:box(g,64+i*492,850,460*p,240,INK,k+i,0);g.tx(s,294+i*492,1030,160,CRM,BK,al=.5,a=p)
    g.tx('關 1 年',540,1250,96,INK,BK,al=.5,a=ea((t-4.6)/.2))
BR=hx('#5F7F6E')
def ding(g,x,y,s,k):
    q=g.c;q.save();q.translate(x,y);q.scale(s,s)
    for i in(-1,1):shp(g,[(i*120-34,90),(i*120+34,90),(i*132+20,250),(i*132+40,290),(i*132-40,290),(i*132-20,250)],BR,k,12,off=(0,0));shp(g,[(i*150-30,-150),(i*150-34,-270),(i*150+34,-270),(i*150+30,-150)],BR,k,12,off=(0,0));g.rect(i*150-12,-240,24,70,INK,1,10)
    shp(g,[(-220,-140),(0,-160),(220,-140),(206,40),(110,130),(-110,130),(-206,40)],BR,k,13);shp(g,oval(0,-140,214,40),hx('#33463C'),k,11,off=(0,0));g.line([(-196,-40),(196,-40)],INK,8);[g.ring(-150+i*60,5,20,INK,7) for i in range(6)];q.restore()
def hands(g,t,T,A):
    t=st(t);k=int(t*12);title(g,t,'大家都想買',64,400,950,200,INK);ding(g,540,900,1.0,k)
    for i,(s,d,x,y,f) in enumerate((('美國',2.0,64,560,1),('俄國',2.75,1016,560,-1),('英國',3.45,64,1210,1),('日本',4.1,1016,1210,-1))):
        z=ea((t-d)/.2)
        if z<=0:continue
        r=16*M.sin(t*9+i);x0=x-f*260*(1-z);limb(g,[(x0-f*200,y+30),(x0+f*(110+r),y+30)],[TEAL,YEL,CRM,hx('#C9B48C')][i],54,k+i);hx0=x0+f*(130+r);shp(g,oval(hx0,y+30,42,40),SK,k+i,10,off=(0,0));[g.line([(hx0+f*18,y+12+j*18),(hx0+f*70,y+4+j*24)],INK,24) for j in range(3)];[g.line([(hx0+f*18,y+12+j*18),(hx0+f*66,y+4+j*24)],SK,12) for j in range(3)]
        g.tx(s,x,y-46,74,INK,BK,al=0 if f>0 else 1,a=z)
def pawn(g,t,T,A):
    t=st(t);k=int(t*12);title(g,t,'只好抵押',64,400,950,220);u=io((t-2.2)/1.1);ding(g,250+430*u,1130-10*abs(M.sin(t*12))*(0<u<1),.72*(1-.35*u),k)
    shp(g,[(560,700),(790,560),(1020,700)],YEL,k,13);box(g,590,700,400,90,YEL,k);[box(g,610+i*130,800,70,380,CRM,k+i) for i in range(3)];box(g,570,1190,440,56,YEL,k);g.tx('銀行',790,772,64,INK,BK,al=.5)
def sign(g,t,T,A):
    t=st(t);k=int(t*12);title(g,t,'作曲欄寫著',64,400,950,190,INK);box(g,150,500,780,720,CRM,k,13);[g.line([(220,580+i*44),(860,580+i*44)],INK,4,.35) for i in range(5)];[g.dot(260+i*82,756-(i*37%5)*44,17,INK) for i in range(8)];[g.line([(276+i*82,756-(i*37%5)*44),(276+i*82,756-(i*37%5)*44-92)],INK,7) for i in range(8)]
    g.tx('作曲',230,960,70,INK,BK);p=cl((t-.7)/.6);g.line([(430+j*8,940+26*M.sin(j*.9)) for j in range(int(50*p)+1)],INK,12) if p>0 else 0;z=ea((t-1.4)/.12);q=g.c
    if z>0:q.save();q.translate(560,1100);q.rotate(-.12);q.scale(1.5-.5*z,1.5-.5*z);g.box(-250,-86,500,150,RED,14);g.tx('虛構的名字',0,22,84,RED,BK,al=.5);q.restore()
def gavel(g,t,T,A):
    t=st(t);k=int(t*12);g.rise('1991',64,440,300,t/.3,fam=AN,c=CRM);u=t%1.0;a=-.75*(1-ea(u/.28)) if u<.3 else -.75*io((u-.45)/.5);q=g.c;q.save();q.translate(860,1010);q.rotate(-a+.0);limb(g,[(0,0),(-430,0)],hx('#8A5A34'),40,k);shp(g,[(-560,-130),(-400,-130),(-400,130),(-560,130)],hx('#C98B4E'),k,14);g.line([(-560,-80),(-400,-80)],INK,9);g.line([(-560,80),(-400,80)],INK,9);q.restore()
    box(g,220,1150,340,70,hx('#8A5A34'),k)
    if .26<u<.5:[g.line([(390+190*M.cos(z),1140+90*M.sin(z)),(390+270*M.cos(z),1140+140*M.sin(z))],A,13) for z in(-2.9,-2.4,-.7,-.2)]
    g.tx('以後都要掛上原作者',540,1370,72,A,BK,al=.5,a=ea((t-1.9)/.3),mw=940)
def tape(g,t,T,A):
    t=st(t);k=int(t*12);title(g,t,'剪開、重組',64,400,950,200,INK);C_=[YEL,CRM,TEAL,RED,CRM];w=176;cut=[1.9+.22*i for i in range(4)];o=[2,0,4,1,3];m=io((t-3.0)/.7)
    for i in range(5):
        gap=sum(ea((t-c)/.12) for c in cut[:i])*8;x=80+i*w+gap;x2=96+o.index(i)*w;y=880-190*M.sin(M.pi*m)*(1 if i%2 else -1);x=x*(1-m)+x2*m;box(g,x,y,w-6,180,C_[i],k+i,11);[g.dot(x+34+j*50,y+90+26*M.sin(i*2+j),13,INK) for j in range(3)]
    if t<3.0:
        j=min(3,max(0,int((t-1.7)/.22)));x=80+(j+1)*w+j*8;o_=.32*abs(M.sin(t*16));q=g.c
        for f in(-1,1):q.save();q.translate(x,820);q.rotate(f*(.18+o_));g.line([(0,60),(0,-150)],INK,26);g.ring(f*24,-200,46,INK,20);q.restore()
    g.tx('接成一首長曲',540,1280,80,INK,BK,al=.5,a=ea((t-3.6)/.25))
def gear(g,t,T,A):
    t=st(t);k=int(t*12);title(g,t,'現場有',64,400,950,230)
    for i,(s,d,c) in enumerate((('兩組鼓',.5,CRM),('電鋼琴',1.35,YEL),('電吉他',2.1,RED),('低音單簧管',3.0,TEAL))):
        z=ea((t-d)/.16);y=520+i*210
        if z>0:box(g,64,y,952*z,170,c,k+i);g.tx(s,110,y+125,116,INK,BK,a=z);[g.line(wob([(850,y+30),(815,y+88),(860,y+84),(822,y+146)],k+i,3),INK,13) if i in(1,2) else g.dot(840,y+85,30+5*(k%2),INK)]
def two_g(g,t,T,A):
    t=st(t);k=int(t*12);title(g,t,'天藍色兩把',64,400,950,200,INK);B_=hx('#8CC7E8');u=io((t-2.3)/.7);q=g.c;body(g,k,B_,310,1080,.8);q.save();q.translate(60*u,0);body(g,k+1,B_,740,1080,.8);q.restore();g.tx('一把給 John Lennon',1016,1430,62,INK,BK,al=1,a=ea((t-2.6)/.25))
def psy(g,t,T,A):
    t=st(t);k=int(t*12);title(g,t,'漆滿螢光',64,400,950,220);x0,y0,s=540,1110,.9;body(g,k,hx('#8CC7E8'),x0,y0,s);C_=['#FF5D8F','#F7E733','#45E07A','#FF8A3C','#7B6BFF','#3CE0E0'];P_=[(-150,-120),(150,-70),(-130,60),(150,120),(-140,200),(40,260),(-20,60),(120,220)]
    for i,p in enumerate(P_):
        z=ea((t-2.3-i*.16)/.14);x,y=gx(p,x0,y0,s)
        if z>0:
            for j in range(3):shp(g,oval(x,y,(58-j*18)*z,(50-j*16)*z,7),hx(C_[(i+j*2)%6]),k+i+j,0,off=(0,0),w=2.5)
    i=int(cl((t-2.3)/1.3)*7.9);x,y=gx(P_[i],x0,y0,s)
    if 2.1<t<3.7:g.line([(x+16,y-20),(x+190,y-250)],INK,34);g.line([(x+30,y-40),(x+186,y-244)],YEL,20)
def polish(g,t,T,A):
    t=st(t);k=int(t*12);title(g,t,'還有指甲油',64,400,950,200,INK);q=g.c;q.save();q.rectangle(-200,430,1500,850);q.clip();q.translate(330,1700);q.scale(1.55,1.55);q.rotate(.0);body(g,k,CRM,0,0,1.0,bd=False);q.restore()
    for i,(x,y,c) in enumerate(((290,690,RED),(360,760,hx('#FF5D8F')),(300,830,TEAL),(352,640,hx('#7B6BFF')))):
        z=ea((t-1.2-i*.35)/.15);shp(g,oval(x,y,24*z+1,24*z+1,7),c,k+i,0,off=(0,0)) if z>0 else 0
    b=20*M.sin(t*8);g.line([(395+b,735),(640+b,640)],INK,20);shp(g,[(630+b,600),(790+b,540),(820+b,610),(660+b,674)],INK,k,8,off=(0,0));shp(g,[(640,960),(900,960),(920,1230),(620,1230)],hx('#FF5D8F'),k,13);box(g,705,850,130,104,INK,k,0);g.tx('PATTIE BOYD 的',770,1330,64,INK,BK,al=.5,a=ea((t-1.4)/.3))
def beast(g,k,t,x,y,s,tiger=False):
    c,c2=(hx('#EE8A2E'),CRM) if tiger else (hx('#8E98A3'),CRM);q=g.c;q.save();q.translate(x,y);q.scale(s,s);o=22+14*abs(M.sin(t*6))
    for f in(-1,1):
        if tiger:shp(g,oval(f*170,-190,66,66),c,k,13)
        else:shp(g,[(f*90,-170),(f*220,-370),(f*240,-90)],c,k,13)
    shp(g,[(-240,-90),(-120,-220),(120,-220),(240,-90),(250,60),(120,250),(-120,250),(-250,60)] if tiger else [(-230,-110),(-110,-210),(110,-210),(230,-110),(270,60),(90,270),(-90,270),(-270,60)],c,k,14)
    shp(g,[(-120,70),(0,30),(120,70),(100,220),(0,256),(-100,220)],c2,k,9,off=(0,0));shp(g,[(-44,40),(44,40),(0,92)],INK,k,4,off=(0,0));shp(g,[(-86,140),(86,140),(60,170+o),(-60,170+o)],hx('#7A1F1F'),k,9,off=(0,0));[(q.new_path(),q.move_to(z-20,140),q.line_to(z+20,140),q.line_to(z,184),q.close_path(),g.col(CRM),q.fill()) for z in(-56,56)]
    for f in(-1,1):shp(g,[(f*50,-20),(f*150,-74),(f*140,6)],YEL,k,9,off=(0,0));g.dot(f*112,-24,12,INK);g.line([(f*36,-50),(f*165,-116)],INK,18)
    if tiger:[g.line([(f*236,-20+j*56),(f*160,-6+j*46)],INK,18) for f in(-1,1) for j in range(3)];[g.line([(j*48,-212),(j*34,-136)],INK,18) for j in(-1,0,1)]
    q.restore()
def wolfst(g,t,T,A):
    t=st(t);k=int(t*12);title(g,t,'貼上一張狼',64,400,950,200,INK);body(g,k,hx('#C98B4E'),540,1110,.9);z=ea((t-2.5)/.18)
    if z>0:q=g.c;q.save();q.translate(540,1000-200*(1-z));q.rotate(-.08);q.translate(-540,-1000);box(g,350,810,380,400,CRM,k,10);beast(g,k,t,540,1020,.62);q.restore()
def tiger(g,t,T,A):
    t=st(t);k=int(t*12);g.rise('TIGER',64,440,290,t/.3,fam=AN,c=A);z=ea((t-.2)/.2);beast(g,k,t,540,900,1.35*z+.01,True);g.tx('1979 年交出',540,1380,80,CRM,BK,al=.5,a=ea((t-.6)/.25))
