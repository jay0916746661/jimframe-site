"""六弦 ep77、ep78 剪貼動畫版。python3 g7778p.py g77|g78 [s]"""
import sys
_e=sys.argv[1];_s=sys.argv[2:];sys.argv=['x','none'];sys.path.insert(0,'/tmp/vv')
_src=open('/tmp/vv/g7476p.py').read().split("NJ='Jazzmaster")[0].replace("EPX=sys.argv[1];ST=len(sys.argv)>2;","")
exec(_src)
EPX=_e;ST=bool(_s)
def poly(q,P):
    q.new_path()
    for i,p in enumerate(P):(q.move_to if i==0 else q.line_to)(*p)
    q.close_path()
def factory(F,t):
    g=C(F);q=g.c;y=1190
    for i,x in enumerate((230,360)):
        g.rect(x,680,74,y-680,INK,1)
        for j in range(7):
            v=(t*.45+j/7+i*.2)%1;g.dot(x+37+90*v*math.sin(j*2+t),670-230*v,24+40*v,INK,.35*(1-v))
    for i in range(3):x=480+i*170;poly(q,[(x,y),(x,860),(x+170,960),(x+170,y)]);g.col(RED,1);q.fill()
    g.rect(170,940,830,y-940,RED,1)
    for i in range(6):g.rect(215+i*130,1010,80,80,A if math.sin(t*3+i*2)>-.3 else INK,1,4)
    a=t*1.6
    for cx,cy,r,s in((850,760,92,1),(985,850,62,-1.5)):
        q.save();q.translate(cx,cy);q.rotate(a*s)
        for j in range(10):q.save();q.rotate(j*.6283);g.rect(-14,-r-20,28,40,INK,1);q.restore()
        g.dot(0,0,r,INK,1);g.dot(0,0,r*.4,PAP,1);q.restore()
    if t>5.4:stamp(F,t-5.4,'最後一天',560,1080,104,-.1)
def neck(q,g,y0=720,H=330,frets=5,off=0):
    g.rect(0,y0,1080,H,hx('#3A2015'),1)
    for i in range(frets+2):g.rect((i*230-off)%1380-60,y0,12,H,hx('#D8D2C4'),1)
def fret(two=False):
    def f(F,t):
        g=C(F);q=g.c;neck(q,g,730,330)
        for i in range(6):
            y=760+i*54;am=(7*math.sin(t*46+i)*(math.sin(t*4+i)>.3)) if two else 0;q.new_path()
            for x in range(0,1081,30):(q.move_to if x==0 else q.line_to)(x,y+am*math.sin(math.pi*x/1080))
            g.col(hx('#E9E3D3'),1);q.set_line_width(3+i*1.1);q.stroke()
        P=[(230,814),(420,922),(650,868),(850,976)];N=['食指','中指','無名指','小指']
        if two:
            for i in(0,1):
                k=int(t*3.2)+i*3;x=[200,430,660,890][(k*3+i)%4];yy=760+54*((k*5+i*2)%6);b=1+.18*max(0,math.cos(t*20.1));g.dot(x,yy,58*b,RED,1);g.dot(x,yy,46*b,CRM,1);g.tx(str(i+1),x,yy+20,58,RED,AN,al=.5)
        else:
            for i,(x,y) in enumerate(P):
                k=bk((t-.3-i*.18)/.35) if t>.3+i*.18 else 0
                if not k:continue
                off=i in(1,2) and t>1.9;al=1 if not off else max(.18,1-(t-1.9)*2)
                g.dot(x,y,60*k,A if not off else CRM,al);g.tx(N[i],x,y+13,34,INK,BK,al=.5,a=al)
                if off:g.dot(x,y,0,INK,0);q.new_path();q.arc(x,y,60,0,7);g.col(CRM,.9);q.set_line_width(6);q.set_dash([14,12],-t*30);q.stroke();q.set_dash([])
    return f
def vinyl(F,t):
    g=C(F);q=g.c;x,y=500,930;r=400*bk(t/.45);g.dot(x,y,r,INK,1)
    for i in range(7):q.new_path();q.arc(x,y,r*(.45+i*.075),0,7);g.col(CRM,.16);q.set_line_width(3);q.stroke()
    for o in(0,3.14):q.new_path();q.move_to(x,y);q.arc(x,y,r*.96,t*3+o,t*3+o+.35);q.close_path();g.col(CRM,.13);q.fill()
    g.dot(x,y,r*.38,RED,1);q.save();q.translate(x,y);q.rotate(t*3);g.tx('DJANGO',0,-40,54,CRM,AN,al=.5);g.tx('REINHARDT',0,78,42,CRM,AN,al=.5);q.restore();g.dot(x,y,13,CRM,1)
    a=.62-.32*ea(t/1.1)+.01*math.sin(t*6);q.save();q.translate(960,640);q.rotate(a);g.rect(-14,0,28,430,CRM,1,10);g.rect(-34,400,68,90,A,1,8);q.restore();g.dot(960,640,46,CRM,1);g.dot(960,640,20,INK,1)
def melt(F,t):
    g=C(F);q=g.c;k=bk(t/.4);p=ea((t-1.1)/1.5);x,y=300,960
    q.save();q.translate(x,y+200);q.scale(k*(1+.35*p),k*(1-.62*p));q.translate(0,-200)
    q.new_path();q.move_to(-105,200);q.line_to(-105,-60);q.curve_to(-105,-140,-50,-150,-45,-190);q.line_to(45,-190);q.curve_to(50,-150,105,-140,105,-60);q.line_to(105,200);q.close_path();g.col(TEAL,1);q.fill();g.rect(-32,-255,64,70,CRM,1,8);g.rect(-105,-30,210,130,CRM,1)
    g.tx('洗碗精',0,52,56,TEAL,BK,al=.5);q.restore()
    if t<3:
        for i in range(5):
            v=(t*1.4+i*.2)%1;q.new_path();q.move_to(210+i*45,1190);q.curve_to(190+i*45,1190-60*v-30,230+i*45,1190-90*v-30,210+i*45,1190-120*v-40);g.col(A,.9*(1-v));q.set_line_width(14);q.stroke()
    if t>1.8:
        u=ea((t-1.8)/.6);q.new_path();q.move_to(440,980);q.line_to(440+110*u,980);g.col(CRM,1);q.set_line_width(16);q.stroke()
        if u>=1:poly(q,[(545,945),(600,980),(545,1015)]);q.fill()
    for i in(0,1):
        d=2.4+i*.3
        if t<d:continue
        s=bk((t-d)/.4);x=700+i*190;q.save();q.translate(x,980);q.scale(s,s);q.rotate(.06*math.sin(t*3+i));L=t>4.3+i*.25
        q.new_path();q.move_to(-72,150);q.line_to(-72,-40);q.arc(0,-40,72,3.1416,0);q.line_to(72,150);q.close_path();g.col(hx('#8A5A2B') if L else TEAL,1);q.fill_preserve();g.col(CRM,1);q.set_line_width(9);q.stroke()
        if L:q.new_path();q.move_to(-50,120);q.line_to(-50,-40);q.arc(0,-40,50,3.1416,0);q.line_to(50,120);g.col(CRM,.8);q.set_line_width(5);q.set_dash([14,10]);q.stroke();q.set_dash([])
        q.restore()
    if t>4.5:g.tx('包上皮革',795,770,58,CRM,BK,al=.5,a=cl((t-4.5)*4))
def lowwave(F,t):
    g=C(F);q=g.c
    for j in range(3):
        q.new_path()
        for x in range(0,1081,12):(q.move_to if x==0 else q.line_to)(x,1080+j*40+(110-j*30)*math.sin(x/120-t*4+j)*(.5+.5*abs(math.sin(t*2.2))))
        g.col((RED,A,TEAL)[j],.9);q.set_line_width(20-j*4);q.stroke()
NI='Tony Iommi，1978 年｜Carl Lender｜CC BY 2.0'
def bub(F,t):
    if t<0:return
    g=C(F);q=g.c;k=bk(t/.35);q.save();q.translate(540,880);q.scale(k,k);q.rotate(-.03);g.rect(-400,-190,800,340,INK,1,44);poly(q,[(-220,140),(-110,140),(-250,260)]);g.col(INK,1);q.fill();g.tx('你再也不能',0,-55,104,CRM,BK,al=.5);g.tx('彈吉他了',0,80,104,A,BK,al=.5);q.restore()
G77=[(0,shot(RED,[('a_iom2',600,1100,960,0,0,'R')],H('自己做\n指套','',y=430,mx=150,**W),NI,rays=.12,post=lambda F,t:stamp(F,t-4.1,'塑膠瓶做的',470,1100,96,-.12))),
(6.68,shot(PAP,(),H('工廠上班','那年他 17 歲',y=430,mx=175),'示意動畫',pre=factory)),
(13.5,shot(INK,(),H('正好是\n按弦的手','',y=430,mx=150,**W),'示意動畫',pre=fret(),dots=0)),
(20.38,shot(TEAL,(),H('有人跟他說','',y=430,mx=170,**W),'對話為大意',pre=lambda F,t:bub(F,t-.5),dots=.14)),
(23.46,shot(A,(),H('主管放了唱片','爵士吉他手 Django Reinhardt',y=430,mx=145),'唱片為示意',pre=vinyl,rays=.12)),
(30.2,shot(TEAL,(),H('只靠兩根手指','',y=430,mx=145,**W),'示意動畫',pre=fret(True),dots=0)),
(33.68,shot(RED,(),H('熔掉塑膠瓶','捏成指尖的形狀',y=430,mx=155,**W),'示意動畫',pre=melt,dots=.1)),
(38.98,shot(INK,[('a_iom2',610,1050,980,0,0,'U')],H('又低又重','',y=430,mx=175,**W),NI,pre=lowwave,dots=0))]
def car(g,q,x,y,r=0,s=1):
    q.save();q.translate(x,y);q.rotate(r);q.scale(s,s);q.new_path();q.move_to(-210,40);q.line_to(-215,-30);q.curve_to(-190,-60,-130,-62,-110,-66);q.curve_to(-80,-150,-40,-158,20,-158);q.curve_to(80,-158,100,-120,125,-66);q.curve_to(180,-62,225,-50,225,0);q.line_to(222,40);q.close_path();g.col(RED,1);q.fill()
    poly(q,[(-82,-70),(-52,-135),(8,-137),(8,-70)]);g.col(CRM,1);q.fill();poly(q,[(24,-70),(24,-137),(70,-130),(100,-70)]);q.fill()
    for wx in(-128,138):g.dot(wx,42,46,INK,1);g.dot(wx,42,20,CRM,1)
    g.dot(216,-18,13,A,1);q.restore()
def snow(g,t):
    for i in range(60):g.dot((i*173+30*math.sin(t+i)-t*90)%1080,(i*97+t*(150+i%4*50))%1250,3+i%4,CRM,.85)
def r66(F,t):
    g=C(F);q=g.c;g.rect(0,1130,1080,90,INK,1)
    for i in range(6):g.rect((i*220-t*420)%1320-150,1170,120,10,A,1)
    x=1250-(t*210)%1650;g.rect(x-8,860,16,275,INK,1);q.save();q.translate(x,800);q.new_path();q.move_to(-95,-70);q.curve_to(-60,-100,-30,-70,0,-95);q.curve_to(30,-70,60,-100,95,-70);q.curve_to(70,0,110,60,0,120);q.curve_to(-110,60,-70,0,-95,-70);q.close_path();g.col(CRM,1);q.fill_preserve();g.col(INK,1);q.set_line_width(10);q.stroke();g.tx('66',0,48,100,INK,AN,al=.5);q.restore()
    car(g,q,430+40*math.sin(t*1.2),1078+4*math.sin(t*18),0,1.05);snow(g,t)
def skid(F,t):
    g=C(F);q=g.c;g.rect(0,900,560,44,CRM,1);g.rect(0,944,560,22,hx('#8FB9C9'),1)
    for x in(90,300,510):g.rect(x,966,26,290,hx('#3a3a3a'),1)
    if t<3.6:
        p=ea(max(0,t-.3)/3.3);x=-150+560*p;car(g,q,x,850,.14*math.sin(t*7)*(t>1.4),.82)
    else:
        u=t-3.6;x=410+230*min(1,u/.7);y=850+min(300,620*u*u);
        if y<1140:car(g,q,x,y,.9*min(1,u/.7),.82)
        k=cl((u-.5)/.3);g.rect(880,905,8,290*k,A,1);g.rect(850,905,68,8,A,k);g.rect(850,905+290*k,68,8,A,k);g.tx('約 6 公尺',880,870,56,A,BK,al=.5,a=k)
    snow(g,t)
def clip_(F,t):
    g=C(F);q=g.c;k=bk(t/.4);q.save();q.translate(540,920);q.rotate(-.04);q.scale(k,k);g.rect(-290,-330,600,680,INK,.3,14);g.rect(-300,-340,600,680,hx('#8A5A2B'),1,14);g.rect(-262,-280,524,590,CRM,1,6);g.rect(-90,-372,180,70,INK,1,12);g.tx('右手臂、手肘',0,-190,64,INK,BK,al=.5)
    P=[(-150,130),(0,-60),(150,90)];br=min(1,max(0,t-1.2)*3)*14
    for a,b in((0,1),(1,2)):
        (x1,y1),(x2,y2)=P[a],P[b];n=5
        for i in range(n):
            u=i/n;v=(i+.82)/n;o=br*math.sin(i*5+a*3);q.new_path();q.move_to(x1+(x2-x1)*u+o,y1+(y2-y1)*u+o*.6);q.line_to(x1+(x2-x1)*v+o,y1+(y2-y1)*v-o*.6);g.col(TEAL,1);q.set_line_width(38);q.set_line_cap(1);q.stroke()
    q.restore();stamp(F,t-4.6,'無法重建',560,1090,100,-.12)
def blue(F,t):
    g=C(F);q=g.c
    for i in range(0,1081,60):g.rect(i,560,2,660,CRM,.16);g.rect(0,560+i*.62,1080,2,CRM,.16)
    L=2600*ea(max(0,t-1.4)/2.8);q.set_dash([L,9000]);g.col(CRM,1);q.set_line_width(9);q.save();q.translate(330,1010);q.rotate(-.35)
    q.new_path();q.arc(0,0,150,.45,5.83);q.line_to(560,-38);q.line_to(560,38);q.line_to(135,66);q.stroke();q.new_path();q.arc(0,0,44,0,7);q.stroke();q.restore()
    q.new_path();q.arc(330,1010,235,-1.9,1.4);q.stroke();q.set_dash([])
    if t>3.3:
        for i in range(4):
            a=-1.4+i*.55;b=bk((t-3.3-i*.12)/.3) if t>3.3+i*.12 else 0;g.dot(330+235*math.cos(a),1010+235*math.sin(a),30*b,A,1)
        g.tx('單手用吉他',760,720,66,A,BK,al=.5,a=cl((t-3.6)*3));g.tx('設計圖（示意）',760,770,34,CRM,TM,al=.5,a=cl((t-3.6)*3))
def angle(F,t):
    g=C(F);q=g.c;x,y=470,1060;q.new_path();q.arc(x,y,370,3.1416,0);q.close_path();g.col(CRM,.22);q.fill_preserve();g.col(CRM,1);q.set_line_width(7);q.stroke()
    for i in range(19):a=3.1416+i*math.pi/18;q.new_path();q.move_to(x+370*math.cos(a),y+370*math.sin(a));q.line_to(x+(325 if i%3 else 295)*math.cos(a),y+(325 if i%3 else 295)*math.sin(a));q.stroke()
    d=178-83*ea(max(0,t-.8)/1.7);a=math.radians(d)
    if t>3.2:put(F,'g69_p90_1',650,890,760*bk((t-3.2)/.4),62,1,1,8);g=C(F);q=g.c
    q.set_line_cap(1);q.set_line_join(1);q.new_path();q.move_to(x+330,y);q.line_to(x,y);q.line_to(x+330*math.cos(a),y-330*math.sin(a));g.col(INK,1);q.set_line_width(100);q.stroke();q.new_path();q.move_to(x+330,y);q.line_to(x,y);q.line_to(x+330*math.cos(a),y-330*math.sin(a));g.col(A,1);q.set_line_width(78);q.stroke();g.dot(x,y,22,INK,1)
    g.tx(f'{int(d)}°',190,760,130,CRM,AN,al=.5) if t<3.2 else (g.tx('略大於',190,700,58,CRM,BK,al=.5),g.tx('90°',190,800,110,CRM,AN,al=.5))
def heal(F,t):
    put(F,'a_les1',600,1100+1000*(1-ea(max(0,t-2.3)/.5)),1020,2,1,1 if t>2.3 else 0)
    if t<2.5:
        g=C(F);q=g.c;n=min(17,int(1+t*9));
        for i in range(18):
            x,y=165+(i%6)*150,760+(i//6)*140;on=i<=n;g.rect(x-58,y-54,116,108,CRM if on else INK,1 if on else .12,10)
            if on:g.rect(x-58,y-54,116,26,RED if i<17 else A,1,8);g.tx(f'{i+1}',x,y+38,56,INK,AN,al=.5)
    if t>2.9:
        g=C(F);q=g.c
        for i in range(8):
            v=((t-2.9)*.45+i/8)%1;x=140+i*118+24*math.sin(t*2+i);y=1150-560*v;s=(26+i%3*10)*(1-.4*v);q.new_path();q.move_to(x,y+s);q.curve_to(x-2*s,y-.3*s,x-s,y-1.5*s,x,y-.5*s);q.curve_to(x+s,y-1.5*s,x+2*s,y-.3*s,x,y+s);g.col(RED,1-v);q.fill()
NL='Les Paul 與 Mary Ford，1954 年｜TV Guide｜公有領域'
G78=[(0,shot(RED,[('g69_p90_1',680,1130,820,14,0,'pop')],H('固定在\n能彈的角度','',y=430,mx=140,**W),'1973 年改裝 Les Paul｜TT Zop｜CC BY-SA 2.0',rays=.12,post=lambda F,t:stamp(F,t-3.3,'請固定在這裡',450,1100,84,-.12))),
(5.68,shot(TEAL,(),H('66 號公路','Mary Ford 載著 Les Paul','1948',y=535,mx=170,**W),'示意動畫',pre=r66,dots=0)),
(12.98,shot(INK,(),H('路面結冰','奧克拉荷馬州',y=430,mx=175,**W),'示意動畫',pre=skid,dots=0)),
(19.14,shot(PAP,(),H('手肘碎了','',y=430,mx=175),'示意動畫',pre=clip_)),
(25.2,shot(hx('#1F4E79'),(),H('他想好備案','萬一只剩一隻手',y=430,mx=165,**W),'示意動畫',pre=blue,dots=0)),
(32.66,shot(TEAL,(),H('就固定在這','剛好能抱著吉他',y=430,mx=165,**W),'示意動畫　Les Paul｜TT Zop｜CC BY-SA 2.0',pre=angle,dots=0)),
(38.04,shot(PAP,(),H('將近一年半','復原，隔年結婚',y=430,mx=165),NL,pre=heal)),
(42.62,shot(A,[('a_les2',560,1130,980,0,0,'R')],H('用彎著的\n手臂彈琴','',y=430,mx=145),'Les Paul 晚年演出｜Arnoldius｜CC BY-SA 3.0',rays=.14))]
S={'g77':G77,'g78':G78}[EPX];DU={'g77':47.466667,'g78':50.6}[EPX]
if __name__=='__main__':render('x',A,S,CAP[EPX],f'/tmp/w/{EPX}.mp4',f'/tmp/w/out_{EPX}p.mp4','THE GUITAR STORY 101',DU,stills=f'/tmp/w/st_{EPX}p.jpg' if ST else None)
