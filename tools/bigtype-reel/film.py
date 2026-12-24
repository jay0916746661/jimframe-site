from eng import *
R=math
def wave(g,x,y,w,h,c,t,f=1,n=90,a=1,seed=0):
    bw=w/n
    for i in range(n):
        v=abs(R.sin(i*.61*f+seed)+.6*R.sin(i*1.37*f+seed*2)+.4*R.sin(i*.23+t*3))/2;hh=max(5,h*v*(.75+.25*R.sin(t*7+i)))
        g.rect(x+i*bw,y-hh/2,bw*.55,hh,c,a,bw*.27)
def g_ten(g,t,T,A):
    head(g,t,'十個暗號')
    for i in range(10):
        p=ea((t-.25-i*.16)/.45);x=110+(i%5)*344;y=390+(i//5)*250
        g.rect(x,y,324,220*p,AC[i+1]);
        if p>.4:g.tx(f'{i+1:02d}',x+22,y+92,78,INK,AN,a=p);g.tx(NM[i+1],x+22,y+182,42,INK,BK,a=p)
def lanes(g,t,T,A,names,seq,step,lab=''):
    """seq: 每四小節誰吹；step 秒"""
    n=len(names);ys=[380+i*(420/n) for i in range(n)];h=420/n-26
    for i,nm in enumerate(names):g.tx(nm,110,ys[i]+h/2+16,44,CRM,BK,mw=330);g.rect(470,ys[i],1340,h,CRM,.07,10)
    w=1340/len(seq)
    for j,k in enumerate(seq):
        for b in range(4):
            p=ea((t-j*step-b*step/4)/(.22));c=[A,CRM,hx('#4F8F7A')][k]
            g.rect(470+j*w+b*w/4+5,ys[k]+h*(1-p)/2,w/4-10,h*p,c,1,8)
            if p>.5 and h>110:g.tx(str(b+1),470+j*w+b*w/4+w/8,ys[k]+h/2+16,46,INK,AN,al=.5)
def g_trade(g,t,T,A):head(g,t,'TRADING FOURS','四小節，換你',c=CRM);lanes(g,t-.5,T,A,['薩克斯 A','薩克斯 B'],[0,1,0,1],max(.9,(T-1.6)/4))
def g_trade3(g,t,T,A):lanes(g,t-.2,T,A,['薩克斯 A','薩克斯 B','鼓'],[0,2,1,2],max(.5,(T-.6)/4))
def g_dens(g,t,T,A):
    head(g,t,'同一個問題','兩種回答')
    for r,(nm,c,n) in enumerate((('ROLLINS',A,7),('COLTRANE',CRM,46))):
        y=470+r*230;s=t-(0 if r==0 else 2.55);g.tx(nm,110,y+24,64,c,AN,a=ea(s/.4))
        for i in range(n):
            p=cl((s-.2-i*(2.0/n))/.12);x=470+i*1340/n;yy=y+R.sin(i*(1.9 if r==0 else .55))*60
            g.rect(x,yy-14,(1340/n)*(.55 if r==0 else .72)*p,28,c,1,14)
def g_long(g,t,T,A):
    head(g,t,'越講越短');x=110
    for i,w in enumerate((560,470,150,150,150,150)):
        p=ea((t-.3-i*.38)/.35);g.rect(x,460+(i%2)*170,(w-14)*p,140,A if i%2==0 else CRM,1,10);x+=w
def g_recog(g,t,T,A):
    head(g,t,'咦？')
    for i in range(26):
        q=11<=i<=17;p=ea((t-.2-i*.09)/.2);g.dot(150+i*65,590+R.sin(i*.75)*120,(30 if q else 17)*p,A if q else CRM,1 if q else .6)
    g.tx('這段我認得',150+14*65,420,50,A,BK,al=.5,a=ea((t-1.9)/.3))
def g_12(g,t,T,A):
    head(g,t,'HARD BOP','十二小節藍調',c=INK)
    for i in range(12):
        p=ea((t-.3-i*.17)/.3);x=110+(i%4)*430;y=380+(i//4)*165;on=int(t/ .5)%12==i and t>2.6
        g.rect(x,y,410*p,145,INK if not on else CRM,.16 if not on else 1,8);g.tx(str(i+1),x+24,y+98,80,INK,AN,a=p)
def g_count(g,t,T,A):
    k=int(t/.42);n=min(k%16,15);b=n//4;q=n%4
    g.tx('數四個小節',110,250,84,CRM,BK)
    for i in range(4):
        for j in range(4):
            on=(i*4+j)<=n;g.dot(200+i*425+j*92,560,36 if on else 14,A if j==0 and on else CRM,1 if on else .35)
        g.tx(f'第 {i+1} 小節',164+i*425,680,36,CRM,a=.9 if i==b else .4)
def g_cad(g,t,T,A):
    # 6.48 起：5 分鐘樂團 → 3 分鐘獨奏
    X,Wd=110,1700;x5=X+Wd*5/8;p=ea(t/2.2);q=ea((t-2.6)/2.4)
    g.tx('樂團',X,330,60,CRM,BK,a=1 if t<2.4 else .35);g.tx('約 5 分鐘',X,400,38,CRM,a=.8)
    for i,(nm) in enumerate(('鋼琴','貝斯','鼓')):g.rect(X,450+i*74,(x5-X)*p,56,CRM,.85 if t<2.4 else .28,6);g.tx(nm,X+20,490+i*74,32,INK,BK)
    g.rect(X,690,(x5-X)*p,72,A,1,6);g.tx('薩克斯風',X+20,740,36,INK,BK)
    if q>0:
        g.rect(x5,690,Wd*3/8*q,72,A,1,6);g.line([(x5,300),(x5,800)],CRM,3,q);g.tx('一個人',x5+34,330,60,A,BK,a=q);g.tx('約 3 分鐘，無伴奏',x5+34,400,38,CRM,a=q)
def g_cadw(g,t,T,A):
    g.rise('CADENZA',960,420,230,t/.6,c=INK,fam=AN,al=.5);g.tx('裝飾奏',960,520,64,INK,BK,al=.5,a=ea((t-.3)/.4))
    P=[(160+i*8,690+R.sin(i*.05+R.sin(i*.021+t*.6)*3)*70*R.sin(i/200*R.pi)) for i in range(200)];g.line(P[:max(2,int(200*cl((t-.4)/(T-1))))],INK,9)
def g_eck(g,t,T,A):
    g.tx('原曲',110,300,46,A,BK,a=ea(t/.4));g.rise('BILLY',110,500,200,(t-.1)/.6,fam=AN);g.rise('ECKSTINE',110,720,200,(t-.25)/.6,fam=AN);g.tx('歌手・抒情歌作者',118,800,42,a=ea((t-.6)/.4))
    for i in range(4):g.ring(1450,480,60+((t*60+i*90)%360),A,5,a=cl(1-((t*60+i*90)%360)/360))
    g.rect(1405,390,90,170,CRM,1,45);g.line([(1450,600),(1450,760)],CRM,10);g.line([(1380,760),(1520,760)],CRM,10)
SY=[(0,1),(1,.6),(2,.8),(3,.5),(4,1.2),(5,.7),(6,.9),(7,.5),(8,1.3)]
def g_scat(g,t,T,A):
    head(g,t,'SCAT','擬聲吟唱：把嗓子當樂器',c=INK)
    x=110
    for i,(k,s) in enumerate(SY):
        p=ea((t-.4-i*.28)/.3);r=62*s*p;yy=600+R.sin(i*1.7)*90+R.sin(t*4+i)*8;g.dot(170+i*195,yy,r,INK if i%3 else CRM)
        if i:g.line([(170+(i-1)*195,600+R.sin((i-1)*1.7)*90),(170+i*195,600+R.sin(i*1.7)*90)],INK,4,a=.5*p)
def g_fifty(g,t,T,A):
    n=int(50*ea((t-.2)/2.4));g.tx('約',480,520,90,CRM,BK,al=1);g.tx(str(n),520,620,420,A,AN);g.tx('首引用',1010,520,90,CRM,BK)
    g.tx('樂評 WILL FRIEDWALD 的辨認結果',520,720,40,a=.8)
    for i in range(50):g.rect(110+i*34.2,800,24,50 if i<n else 6,A if i<n else CRM,1 if i<n else .3)
def g_quote(g,t,T,A):
    head(g,t,'QUOTING','引用：在自己的句子裡，插一句別人的',c=CRM);y=600
    P=lambda a,b:[(i,y+R.sin(i*.017)*80+R.sin(i*.043)*36) for i in range(int(a),int(b),6)]
    p=cl((t-.3)/max(2,T-1.5));e=110+1700*p
    for a,b,c,w in((110,700,CRM,10),(700,1240,A,22),(1240,1810,CRM,10)):
        if e>a+12:g.line(P(a,min(b,e)),c,w)
    if e>760:g.tx('「這句我聽過！」',970,470,46,A,BK,al=.5,a=ea((e-760)/160))
def g_hum(g,t,T,A):
    for i,(nm,c,f,h) in enumerate((('鋼琴',CRM,1,150),('哼聲',A,.35,90),('踏板',CRM,.12,60))):
        y=290+i*230;g.tx(nm,110,y+18,56,c,BK);p=ea((t-i*1.0)/.8);g.c.save();g.c.rectangle(330,0,1500*p,H);g.c.clip();wave(g,330,y,1480,h,c,t,f,100,1 if i<2 else .6,i*2);g.c.restore()
def g_two(g,t,T,A):
    head(g,t,'擺錯的鋼琴',c=CRM)
    for i,(s,nm,c,st) in enumerate(((1.15,'說好的那台',CRM,.2),(.78,'台上的那台',A,1.1))):
        p=ea((t-st)/.6);x=300+i*880;y=640;q=g.c;q.save();q.translate(x+200,y);q.scale(s*p+.001,s*p+.001);g.col(c,.45 if i==0 else 1);q.move_to(-260,60);q.line_to(-260,-60);q.curve_to(-200,-180,-60,-190,20,-110);q.curve_to(100,-40,200,-70,270,0);q.line_to(270,60);q.close_path();q.fill()
        for z in(-220,0,230):g.rect(z,60,16,120,c,.45 if i==0 else 1)
        g.rect(-290,20,60,24,INK);q.restore();g.tx(nm,x+200,880,42,c,BK,al=.5,a=p)
def lid(g,t,ang,A,mic=True,ink=INK,cx=880,cy=640):
    q=g.c;g.rect(cx-420,cy,840,110,ink,1,10);[g.rect(cx+z,cy+110,22,130,ink) for z in(-370,-20,350)]
    a=R.radians(ang);x2=cx-420+840*R.cos(a);y2=cy-840*R.sin(a);g.line([(cx-420,cy),(x2,y2)],ink,18);g.line([(cx+200,cy),(cx-420+620*R.cos(a),cy-620*R.sin(a))],ink,6)
    for i in range(3):
        r=(t*160+i*150)%450;g.col(ink,.5*cl(1-r/450));q.set_line_width(6);q.arc(cx-150,cy-10,r+40,-R.pi*.5+.1,-.08);q.stroke()
    if mic:
        mx,my=cx+560,cy-230;g.rect(mx-26,my-70,52,120,ink,1,24);g.line([(mx,my+50),(mx+60,cy+240)],ink,8)
def g_lid(g,t,T,A):
    lid(g,t,18+20*io(t/2),A);g.tx('琴蓋',300,330,64,INK,BK,a=ea(t/.4));g.tx('麥克風',1540,330,64,INK,BK,a=ea((t-1)/.4))
def g_lid2(g,t,T,A):
    lid(g,t,8+30*(.5-.5*R.cos(t*1.3)),A,cx=1080);g.rise('下次去現場',110,250,84,t/.6,c=INK,fam=BK);g.tx('看一眼琴蓋，找一下麥克風',114,325,42,INK,a=ea((t-.4)/.4))
def g_three(g,t,T,A):
    for i,nm in enumerate(('樂器','房間','收音')):
        p=ea((t-(.2+[1.9,3.4,4.0][i]*T/6.7))/.5);a=-R.pi/2+i*2*R.pi/3;g.dot(960+R.cos(a)*170,520+R.sin(a)*150,250*p,[A,CRM,hx('#4F8F7A')][i],.72);
        g.tx(nm,960+R.cos(a)*265,540+R.sin(a)*225,64,INK,BK,al=.5,a=p)
def g_house(g,t,T,A):
    q=g.c;p=ea(t/.8);g.tx('爸媽家的客廳',110,240,84,INK,BK,a=p);g.tx('紐澤西 HACKENSACK，概念平面示意',114,310,36,INK,a=.8*p)
    g.box(520,380,900*p,470,INK,12);g.line([(1420,560),(1420,680)],mix(A,INK,.12),16)
    for i,(nm,x,y,r) in enumerate((('鋼琴',700,560,80),('鼓',1000,480,60),('貝斯',1230,520,45),('薩克斯',880,730,45),('小號',1120,730,45))):
        z=ea((t-.6-i*.2)/.35);g.dot(x,y,r*z,INK);g.tx(nm,x,y+12,32,CRM,BK,al=.5,a=z)
def g_ctrl(g,t,T,A):
    g.rise('技術細節',110,430,150,t/.6,fam=BK)
    for i in range(3):
        p=ea((t-.7-i*.35)/.3);g.rect(110,520+i*96,[760,980,640][i],64,CRM,.16);g.rect(110,520+i*96,[760,980,640][i]*p,64,A)
    g.tx('保密',1500,660,190,A,BK,al=.5,a=ea((t-1.6)/.3))
def g_unk(g,t,T,A):
    q=g.c;k=.5+.5*R.sin(t*1.4);g.rise('？',960,700,520,t/.8,c=mix(A,CRM,k*.4),fam=BK,al=.5)
    for i in range(16):g.dot(200+i*101,850,8+10*abs(R.sin(t*2.4+i*.6)),CRM,.6)
def bass(g,t,A,x0=1100,col=CRM,hit=None):
    for i in range(4):
        x=x0+i*110;am=26*R.exp(-3*((t+i*.37)%1.5)) if hit is None else hit[i]
        g.line([(x+am*R.sin(j/40*R.pi)*R.sin(t*58+j*.1),130+j*18) for j in range(41)],col,5+i*2.4)
def g_bass(g,t,T,A):bass(g,t,A);g.rise('PAUL\u2009CHAMBERS',110,470,130,t/.6,fam=AN);g.tx('貝斯先開口',114,560,60,A,BK,a=ea((t-.4)/.4))
def g_call(g,t,T,A):
    head(g,t,'一問一答',c=INK);P=3.0
    for r in range(3):
        for i in range(8):
            p=ea((t-.2-r*1.35-i*.09)/.14);g.rect(110+i*70+r*580,770-[0,60,110,150,180,150,110,60][i],54*p,44,INK,1,10)
        for j in range(2):
            p=ea((t-1.05-r*1.35-j*.2)/.15)
            for k in range(3):g.rect(120+r*580+j*150+240,370+k*52,120*p,40,CRM,1,8)
    g.tx('貝斯',110,880,44,INK,BK);g.tx('其他樂器',380,350,44,CRM,BK)
def g_modal(g,t,T,A):
    p=io((t-(T*.42))/1.0);q=g.c;g.rect(0,0,W,H,A);g.rect(W*(1-p),0,W*p,H,hx('#E2A33B'))
    g.tx('調式 A',110,300,90,CRM,BK,a=1-.6*p);g.tx('待久一點',114,380,44,CRM,a=1-.6*p)
    if p>.1:g.tx('調式 B',1330,300,90,INK,BK,a=p);g.tx('再換過去',1334,380,44,INK,a=p)
    n=int(60*cl(t/T));
    for i in range(n):g.dot(120+i*29,620+R.sin(i*.5)*70+R.sin(i*1.1)*30,11,CRM if i<36 else INK)
def g_modalw(g,t,T,A):g.rise('MODAL JAZZ',960,520,250,t/.6,fam=AN,al=.5);g.tx('調式爵士',960,630,72,A,BK,al=.5,a=ea((t-.3)/.4))
def g_light(g,t,T,A):
    S=[hx('#1D3557'),hx('#7A2E2E'),hx('#B9772A'),hx('#2B5D50')];k=t/1.1;i=int(k)%4;c=mix(S[i],S[(i+1)%4],io((k%1-.3)/.6));g.rect(0,0,W,H,mix(INK,c,.55))
    gr=cairo.RadialGradient(960,-80,20,960,420,900);gr.add_color_stop_rgba(0,*mix(c,CRM,.5),.95);gr.add_color_stop_rgba(1,*c,0);g.c.set_source(gr);g.c.paint();g.rise('先聽燈光',960,560,170,t/.7,fam=BK,al=.5)
def g_nodrum(g,t,T,A):
    for i,nm in enumerate(('鼓','貝斯')):
        p=ea((t-i*.75)/.35);x=600+i*720;g.tx(nm,x,600,230,INK,BK,al=.5,a=p);z=ea((t-.35-i*.75)/.25);g.line([(x-230,700),(x-230+460*z,700-300*z)],CRM,20,a=1 if z>0 else 0)
def g_swap(g,t,T,A):
    k=.5+.5*R.cos(max(0,t-1)*1.7);
    for i,(nm,c) in enumerate((('鋼琴',CRM),('吉他',A))):
        v=k if i==0 else 1-k;x=520+i*880;r=110+150*v;g.dot(x,500,r,c,.35+.65*v);g.tx(nm,x,520,50+40*v,INK,BK,al=.5);g.tx('主奏' if v>.5 else '伴奏',x,830,46,c,BK,al=.5)
    g.line([(820,500),(1080,500)],CRM,4,.5)
def g_space(g,t,T,A):
    p=ea((t-.2)/.9);g.rect(110,430,500+200*p,180,INK);g.rect(1810-(500+200*p),430,500+200*p,180,INK);g.tx('留空間',960,545,64,INK,BK,al=.5,a=ea((t-1.4)/.5))
def g_quiet(g,t,T,A):
    for i in range(24):
        l=i%5==2;g.dot(150+i*70,560+R.sin(i*.8)*110,(30 if not l else 9)*ea((t-i*.05)/.2),CRM if not l else A,1 if not l else .35+.65*abs(R.sin(t*3)))
    g.rise('有些音，幾乎聽不見',110,270,96,t/.6,fam=BK)
def g_reed(g,t,T,A):
    q=g.c;head(g,t,'半吐音','舌頭輕觸簧片（剖面示意）',c=INK);k=.5+.5*R.sin(t*4)
    g.col(INK);q.move_to(500,560);q.line_to(1500,430);q.line_to(1500,560);q.line_to(560,600);q.close_path();q.fill()
    g.line([(520,640),(1000,668),(1500,660)],hx('#E2A33B'),20)
    q.save();q.translate(0,26*(1-k));g.col(CRM);q.move_to(250,900);q.curve_to(330,740,470,690,560,672);q.curve_to(640,690,640,800,600,900);q.close_path();q.fill();q.restore()
    g.tx('吹嘴',1330,520,42,CRM,BK);g.tx('簧片',1330,730,42,INK,BK);g.tx('舌頭',330,860,42,INK,BK)
def ghost(g,t,ev,A,x0=110,w=1700,y=600,k=5.2,ink=CRM):
    T1=max(e[0]+e[1] for e in ev);lo=min(e[3] for e in ev);hi=max(e[3] for e in ev)
    for a,d,c,n,v in ev:
        on=t>=a;b=R.exp(-5*max(0,t-a)) if on else 0;r=(v/112)**1.6*30+4;yy=y+130-(n-lo)/max(1,hi-lo)*260;g.dot(x0+a/T1*w,yy,r*(1+.5*b),A if v>70 else ink,1 if on else .22)
    g.line([(x0+cl(t/T1)*w,y-190),(x0+cl(t/T1)*w,y+190)],ink,3,.7)
def g_ghost(g,t,T,A):
    head(g,t,'GHOST NOTE','幽靈音符：輕到像影子')
    for i in range(16):
        s=i in(0,3,6,8,11,14);on=(t*4)%16;b=R.exp(-3*((on-i)%16));r=(58 if s else 17)*(1+.25*b);g.dot(170+i*105,600,r,A if s else CRM,1 if s else .5)
def g_skel(g,t,T,A):
    q=io((t-1.6)/1.2)
    for i in range(8):g.rect(110+i*214,560,196,150,INK,.9,8);g.rect(130+i*214,585,60+(i*37)%90,14,CRM,.6);g.rect(130+i*214,615,100,14,CRM,.4)
    g.tx('同一副和弦骨架',960,790,48,INK,BK,al=.5);g.rise('CHEROKEE',110,460,190,t/.6,fam=AN,c=INK)
    if q>0:g.rise('KO-KO',1810,460,190,q,fam=AN,c=CRM,al=1);g.line([(870,390),(870+420*q,390)],INK,8)
def g_curt(g,t,T,A):
    p=io((t-.3)/1.6);r=hx('#8E2A22');g.rise('THE SOUND OF MUSIC',960,480,150,(t-.9)/.7,fam=AN,al=.5);g.tx('百老匯音樂劇｜電影《真善美》',960,590,50,A,BK,al=.5,a=ea((t-1.5)/.4))
    for i in range(12):
        w=80
        for s in(0,1):x=(i*w-p*860) if s==0 else (W-w-i*w+p*860);g.rect(x,0,w+1,H,mix(r,INK,.12+.35*(i%2)))
def g_mm(g,t,T,A):
    k=.5+.5*R.sin(t*2.0-1);g.rect(0,0,W/2,H,mix(INK,hx('#E2A33B'),.25+.7*k));g.rect(W/2,0,W/2,H,mix(INK,hx('#2E5E9E'),.25+.7*(1-k)));g.tx('大調',480,590,170,INK if k>.4 else CRM,BK,al=.5);g.tx('小調',1440,590,170,CRM,BK,al=.5)
def g_explore(g,t,T,A):
    p=cl((t-.2)/T)
    if t<2.25:g.line([(110+i*17,600-R.sin(i*.03)*120-i*1.6) for i in range(int(100*cl(t/2))+2)],CRM,12);g.tx('講一個故事',110,280,96,CRM,BK)
    else:
        s=t-2.25;P=[(960+R.cos(a*.12)*(330-a*.9)*1.5,540+R.sin(a*.12)*(330-a*.9)*.9) for a in range(int(260*cl(s/3))+2)];g.line(P,A,9);g.tx('繞著同一個地方',110,240,84,CRM,BK)
def tune(g,ox,oy,t,c,sc=1,n=14):
    q=[0,0,4,4,5,5,4,3,3,2,2,1,1,0];x=ox
    for i,k in enumerate(q[:n]):w=(200 if i in(6,13) else 95)*sc;g.rect(x,oy-k*30*sc,w-10,24*sc,c,ea((t-i*.05)/.2),10);x+=w
def g_reh(g,t,T,A):
    S=[CRM,hx('#E2A33B'),hx('#3E8E86'),hx('#C8553D'),hx('#3A6DB5')];x=0;k=cl((t-1.2)/2)
    g.rect(0,0,W,H,CRM)
    for i in range(5):g.rect(i*W/5,H*.42+(1-ea((t-1.0-i*.25)/.5))*700,W/5+1,H,S[i] if i else hx('#D9C9A8'))
    tune(g,190,380,t,INK,1);g.tx('旋律不變',110,170,64,INK,BK);g.tx('底下換掉',110,850,64,INK,BK,a=ea((t-1.6)/.4))
def g_rehw(g,t,T,A):g.rise('REHARMONIZATION',960,530,200,t/.6,fam=AN,al=.5,mw=1700);g.tx('重配和聲',960,640,72,A,BK,al=.5,a=ea((t-.3)/.4))
def g_sleeve(g,t,T,A):
    p=ea(t/.7);q=g.c;q.save();q.translate(560,540);q.rotate(-.03+.0*t);g.rect(-400*p,-400,800*p,800,CRM);
    if p>.95:
        for i in range(7):
            l=i==5;z=ea((t-2.0)/.5) if l else 0
            if l:g.rect(-352,-232+i*84,704*z,66,A)
            g.rect(-330,-210+i*84,[300,420,260,380,340,0,310][i],20,INK,.75);g.tx(f'{i+1}',-372,-188+i*84,30,INK,AN,a=.7)
        g.tx('ALTERNATE TAKE',-330,-184+5*84,44,INK,AN,a=ea((t-2)/.4))
    q.restore();g.rise('別跳過',1100,520,190,(t-2.4)/.6,fam=BK);g.tx('曲名後面那行小字',1106,610,46,A,BK,a=ea((t-2.8)/.4))
def g_takes(g,t,T,A):
    q=io((t-3.4)/.9)
    for i in range(9):
        p=ea((t-.1-i*.1)/.25);x=110+i*190;s=i==8;e=i==7;g.rect(x,300,172*p,150,CRM if not s else A,1 if s or(e and q>0) else .16,8);g.tx(str(i+1),x+86,408,90,INK if s or(e and q>0) else CRM,AN,al=.5,a=p)
    g.tx('第幾次錄音',110,250,40,a=.8);g.rect(110,620,1700*ea((t-1.2)/1.2),130,A)
    if t>2.2:g.tx('正式版本＝第 9 次',150,705,52,INK,BK)
    if q>0:g.rect(1040,620-(1-q)*170,360,130,CRM);g.tx('第 8 次的鋼琴獨奏',1220,700-(1-q)*170,36,INK,BK,al=.5,a=q)
def g_21(g,t,T,A):
    s=cl((t-3.2)/2)*21;g.tx('BLUE TRAIN：THE COMPLETE MASTERS，2022',960,250,46,INK,BK,al=.5)
    g.tx(f'0:{int(s):02d}',960,720,420,INK,AN,al=.5);g.tx('這段失敗的開頭，也留著',960,830,50,INK,BK,al=.5,a=ea((t-4.4)/.4))
def g_same(g,t,T,A):
    q=(t>2.55)*ea((t-2.55)/1.2);g.dot(230,520,30,CRM);n=8
    g.tx('同一首歌・同一群人・同一天',110,260,72,CRM,BK)
    for r in range(3):
        a=[-.35,0,.35][r];m=int(1+n*3*cl((t-.8)/3.4));g.line([(230+i*60,520+(a*i*24+R.sin(i*.9+r*2)*40)*(i>3)*cl((i-3)/4)) for i in range(m)],[A,CRM,hx('#E2A33B')][r],10)
def g_last(g,t,T,A):
    q=['誰在接誰的四小節？','誰在偷偷引用？','哪個很輕的音，讓整段活了起來？']
    for i,s in enumerate(q):
        p=ea((t-[0,1.98,3.6][i])/.5);g.rect(110,250+i*190,16,130*p,[AC[1],AC[3],AC[8]][i]);g.tx(s,170,340+i*190,76,CRM if p>0 else INK,BK,a=p)
def g_end(g,t,T,A):
    g.rise('爵士101',960,520,260,t/.6,c=INK,fam=BK,al=.5);g.tx('你最想先聽哪一首？',960,640,60,INK,BK,al=.5,a=ea((t-.4)/.4))
    for i in range(10):g.rect(660+i*61,720,48,12*ea((t-.5-i*.05)/.2),INK)
# ── 示範段 ──
DV={i:json.load(open(f'm/d{i}.json')) for i in(1,2,3,6,7,8,9,10)}
def tag(g,s='原創示範樂句・電腦合成音色'):g.tx(s,W-60,1040,24,CRM,al=1,a=.75)
def roll(g,t,ev,col,x0=110,w=1700,y0=330,h=480,T1=None,fill=None):
    T1=T1 or max(e[0]+e[1] for e in ev);lo=min(e[3] for e in ev)-1;hi=max(e[3] for e in ev)+1
    for a,d,c,n,v in ev:
        x=x0+a/T1*w;y=y0+h-(n-lo)/(hi-lo)*h;on=a<=t<a+d;C0=col(a,c,n);g.rect(x,y-13,max(12,d/T1*w-4),26,C0 if t>=a else CRM,(1 if on else .8) if t>=a else .16,13)
        if on:g.rect(x-4,y-19,max(12,d/T1*w-4)+8,38,CRM,.35,19)
    X=x0+cl(t/T1)*w;g.line([(X,y0-30),(X,y0+h+30)],CRM,3,.6)
def d1(g,t,T,A):
    ev=[e for e in DV[1] if e[2] in(0,3)];b=4*60/152;n=min(7,int(t/b));w=n//4
    g.tx('換 A 說' if w==0 else '換 B 說',110,230,96,A if w==0 else CRM,BK)
    for i in range(4):on=i<=n%4;g.dot(1500+i*90,200,30,(A if w==0 else CRM) if on else CRM,1 if on else .2);g.tx(str(i+1),1500+i*90,215,40,INK,AN,al=.5,a=1 if on else 0)
    roll(g,t,ev,lambda a,c,n:A if c==0 else CRM,T1=32*60/152+.8);tag(g)
def d2(g,t,T,A):
    b=8*60/66;solo=t>b-.1;g.tx('只剩一個人' if solo else '樂團還在',110,230,96,A if solo else CRM,BK)
    if not solo:roll(g,t,[e for e in DV[2] if e[2] in(1,2)],lambda *a:mix(CRM,INK,.5),T1=17.4)
    else:roll(g,99,[e for e in DV[2] if e[2] in(1,2)],lambda *a:mix(CRM,INK,.7),T1=17.4)
    roll(g,t,[e for e in DV[2] if e[2]==0],lambda *a:A,T1=17.4);tag(g)
def d3(g,t,T,A):
    b=60/144;q=8*b<=t<16*b;g.tx('認出來了嗎？歡樂頌' if t>8*b+.6 else '先聽他自己的句子',110,230,84,A if q else CRM,BK);roll(g,t,[e for e in DV[3] if e[2]==0],lambda a,c,n:A if 8*b-.1<=a<16*b-.1 else CRM);tag(g)
def d6(g,t,T,A):
    b=60/76;s=t>8*b-.1;g.rect(0,0,W,H,mix(INK,mix(A,hx('#E2A33B'),io(t/T)),.35));g.tx('貝斯開口了' if s else '這是哪首歌？還不告訴你',110,230,84,CRM,BK)
    roll(g,t,[e for e in DV[6] if e[2]==0],lambda *a:mix(CRM,A,.4),y0=300,h=250);roll(g,t,[e for e in DV[6] if e[2]==1],lambda *a:hx('#E2A33B'),y0=640,h=180,T1=max(e[0]+e[1] for e in DV[6] if e[2]==0));tag(g)
def d7(g,t,T,A):
    b=60/138;s=t>=16*b;g.tx('現在：吉他主奏' if s else '現在：鋼琴主奏',110,230,84,A if s else CRM,BK);T1=33*b+1
    roll(g,t,[e for e in DV[7] if e[2]==0],lambda *a:CRM,y0=290,h=250,T1=T1);roll(g,t,[e for e in DV[7] if e[2]==1],lambda *a:A,y0=620,h=210,T1=T1);tag(g)
def d8(g,t,T,A):
    b=60/112;s=t>=19.5*b;g.tx('加上幽靈音符' if s else '每個音都一樣大聲',110,230,84,A if s else CRM,BK);ev=[e for e in DV[8] if e[2]==0]
    q=[(e[0]-20*b*s,*e[1:]) for e in ev if (e[0]>=19*b)==s];ghost(g,t-20*b*s,q,A,y=560);tag(g)
def d9(g,t,T,A):
    b=60/88;s=t>=17.5*b;o=18*b*s;S=[hx(x) for x in('#3E8E86','#E2A33B','#C8553D','#3A6DB5','#8C9A3B','#D9482B','#2E5E9E','#D98E5F')];i=int(cl((t-o)/(2*b),0,7))
    if s:
        for k in range(8):g.rect(k*240,470,241,H-470,S[k],ea((t-o-2*b*k)/.35))
    else:g.rect(0,470,W*cl(t/(16*b)),H-470,mix(CRM,INK,.35))
    g.tx('小星星：換了和弦' if s else '小星星：原本的和弦',110,200,84,A if s else CRM,BK);c=0
    for k,(n,w) in enumerate(zip([0,0,4,4,5,5,4,3,3,2,2,1,1,0],[1]*6+[2]+[1]*6+[2])):on=t-o>=c*b;g.rect(110+c*106,420-n*26,w*106-12,24,CRM,1 if on else .25,12);c+=w
    tag(g,'旋律：公版童謠｜和弦：原創示範・電腦合成音色')
def d10(g,t,T,A):
    b=60/140;s=t>=15.6*b;g.tx('第二次：換個走法' if s else '第一次',110,230,84,A if s else CRM,BK)
    for r in(0,1):
        o=r*16*b;ev=[(e[0]-o,*e[1:]) for e in DV[10] if e[2]==0 and (e[0]>=15.5*b)==bool(r)];roll(g,t-o,ev,lambda a,c,n,r=r:mix(CRM,INK,.25) if a<3.7*b else(A if r else hx('#E2A33B')),y0=300+r*290,h=210,T1=12*b)
    tag(g)
DEMO={1:(d1,14.2),2:(d2,17.9),3:(d3,10.6),6:(d6,13.8),7:(d7,15.4),8:(d8,16.6),9:(d9,25.6),10:(d10,12.4)}
NR='歷史肖像，非錄音現場'
S={0:[(0,P2('rollins','trane','SONNY ROLLINS','JOHN COLTRANE',4.1,NR,(.5,.35,1),(.55,.32,1))),(4,P('trane','誰\n先說？','爵士樂手在台上\n怎麼溝通',side='R',fx=.5,fy=.3,z=1.1,duo=True)),(6,G(g_ten))],
1:[(0,Fu('tape','TENOR\nMADNESS','約 12 分鐘｜已知唯一一次合作錄音','1956',.55,.5,1.1,ex='同年代錄音機，非當天設備')),(3,G(g_long)),(4,Fu('kit','PHILLY JOE\nJONES','鼓手也加入交換',ex='爵士鼓示意',fx=.5)),(5,G(g_trade)),(6,P('rollins09','TRADING\nFOURS','四小節交換','',side='R',fx=.5,fy=.4,duo=True,ex='2009 年演出')),(7,G(g_dens)),(9,P2('rollins09','trane','短一點','快一點',.3,'非 1956 現場',(.5,.4,1),(.5,.28,1.5))),(10,G(g_12,'acc')),(12,G(g_count))],
2:[(0,P('trane','JOHN\nCOLTRANE','I Want to Talk About You\n紐約 Birdland','1963',side='L',fx=.52,fy=.3,ex='同年肖像，非演出現場')),(3,G(g_cad)),(6,G(g_cadw,'acc')),(8,G(g_eck)),(9,Fu('trane','「我想\n聊聊你」','一段很長的獨白',fx=.4,fy=.36,z=1.3,duo=True)),(11,P('trane','不用\n數拍','聽他把話說完',side='R',fx=.55,fy=.3,z=1.25))],
3:[(0,G(g_recog)),(1,P('ella40','ELLA\nFITZGERALD','How High the Moon\n柏林現場','1960',fx=.5,fy=.33,ex='約 1940 年肖像')),(3,G(g_scat,'acc')),(6,G(g_fifty)),(8,G(g_quote)),(10,P('ella46','MACK\nTHE KNIFE','唱到一半忘詞，現場編',side='R',fx=.5,fy=.35,duo=True,ex='約 1946 年肖像')),(13,Fu('ella46','葛萊美','忘詞的那張專輯，後來得獎',fx=.45,fy=.36,z=1.05))],
4:[(0,G(g_hum)),(2,P('jarrett7','KEITH\nJARRETT','錄音裡有他自己的聲音',fx=.5,fy=.33)),(4,Fu('opera','KÖLN','德國科隆歌劇院','1975.1',fx=.55,fy=.5,ex='2010 年外觀')),(5,G(g_two)),(7,P('jarrett','他還是\n上台了','主要段落：即興',side='R',fx=.42,fy=.4,z=1.05,ex='2003 年演出')),(9,P('jarrett7','MEMORIES\nOF\nTOMORROW','安可：改編自己的作品',side='R',fx=.5,fy=.33,duo=True)),(10,G(g_hum)),(12,Fu('vinyl','THE KÖLN\nCONCERT','史上最暢銷的鋼琴獨奏錄音',fx=.6,fy=.45,ex='唱盤示意')),(14,P('jarrett','有人\n在那裡','',fx=.36,fy=.3,z=1.5,duo=True,ex='2003 年演出'))],
5:[(0,Fu('vinyl','不在\n樂手身上','',fx=.6,fy=.45,z=1.2,mv=-1,ex='唱盤示意',duo=True)),(1,P('rvg','RUDY\nVAN GELDER','白天配眼鏡\n晚上錄爵士',fx=.336,fy=.235,z=3.2,ex='裁自合照')),(4,G(g_house,'acc')),(5,G(g_lid,'acc')),(7,G(g_three)),(9,Fu('tape','在這裡錄的','Tenor Madness\n很多 Blue Note 唱片',fx=.5,fy=.4,z=1.3,ex='同年代錄音機示意')),(11,G(g_ctrl)),(13,G(g_lid2,'acc'))],
6:[(0,G(g_unk)),(3,P('miles','MILES\nDAVIS','So What','1959',fx=.5,fy=.3,ex='肖像，非錄音現場')),(4,P('evans','BILL\nEVANS','鋼琴前奏',side='R',fx=.55,fy=.4,ex='1961 年宣傳照')),(5,G(g_bass)),(7,G(g_bass)),(9,G(g_call,'acc')),(11,P('miles','KIND OF\nBLUE','',side='R',fx=.5,fy=.25,z=1.35,duo=True)),(12,G(g_modal)),(14,G(g_modalw)),(15,G(g_light))],
7:[(0,P2('evans','hall','BILL EVANS','JIM HALL',2.8,'非錄音現場',(.55,.4,1),(.6,.4,1))),(2,Fu('evans','UNDER-\nCURRENT','只有兩個人的專輯',fx=.5,fy=.42,z=1,duo=True)),(3,P('evans','MY FUNNY\nVALENTINE','平常：慢慢唱\n他們：輕快',fx=.55,fy=.42,z=1.2)),(5,G(g_nodrum,'acc')),(6,Fu('hall','JIM HALL','用刷奏撐住整首歌',fx=.6,fy=.45,ex='晚年演出')),(9,G(g_swap)),(11,G(g_space,'acc'))],
8:[(0,G(g_quiet)),(1,P('parker','CHARLIE\nPARKER','Ko-Ko','1945',fx=.52,fy=.3,ex='1947 年肖像')),(2,Fu('parker3','像在\n追著跑','',fx=.55,fy=.35,z=1.05,duo=True,mv=-1)),(3,G(g_reed,'acc')),(5,G(g_ghost)),(8,Fu('parkerb','BEBOP','咆勃：請你坐下來，仔細聽',fx=.5,fy=.45,ex='1947 年，非 Ko-Ko 錄音')),(10,P('parker','不是為了\n跳舞','',side='R',fx=.52,fy=.32,z=1.25,duo=True)),(11,G(g_skel,'acc'))],
9:[(0,G(g_reh)),(2,G(g_curt)),(5,P('trane','JOHN\nCOLTRANE','高音薩克斯風\n接近 14 分鐘','1960',fx=.5,fy=.32,ex='1963 年肖像')),(8,G(g_mm)),(11,G(g_explore)),(13,G(g_reh)),(14,G(g_rehw)),(15,Fu('trane','換了\n一盞燈','人還是那個人',fx=.4,fy=.36,z=1.3,duo=True))],
10:[(0,G(g_sleeve)),(3,Fu('vinyl','同一天\n另一次','沒被選上的版本',fx=.6,fy=.45,z=1.1,duo=True,ex='唱盤示意')),(5,Fu('tape','1957.9.15','Van Gelder 家的客廳',fx=.5,fy=.45,z=1.15,mv=-1,ex='同年代錄音機示意')),(7,P('morgan','LEE\nMORGAN','小號手，19 歲','BLUE TRAIN',fx=.45,fy=.4,ex='1959 年演出')),(9,G(g_takes)),(11,G(g_21,'acc')),(13,G(g_same)),(15,Fu('morgan3','這就是\n即興','沒有標準答案',fx=.5,fy=.4,z=1,ex='非 Blue Train 錄音'))],
11:[(0,Fu('vill','藏在\n曲子裡','',fx=.5,fy=.45,ex='Village Vanguard，紐約')),(2,Fu('parkerb','下次坐進\n爵士酒吧','挑一個就好',fx=.5,fy=.45,duo=True,mv=-1)),(3,G(g_last)),(6,G(g_ten)),(7,G(g_end,'acc'))]}
# ── 時間軸 ──
TL=[];AU=[];CAP=[];t=0.;CD=2.6
for u in range(12):
    if 1<=u<=10:TL.append((t,t+CD,'card',u,None));t+=CD
    a=AL[u];pre=.5 if u in(0,) else .25;st=t+pre;AU.append(('v',u,st));ph=a['ph'];ss=S[u]
    for i,(k,f) in enumerate(ss):
        x0=t if i==0 else st+ph[k][1]-.08;x1=st+ph[ss[i+1][0]][1]-.08 if i+1<len(ss) else st+a['dur']+(.45 if u<11 else 3.2);TL.append((x0,x1,'s',u,f))
    for q in ph:CAP.append((st+q[1]-.05,st+q[2]-.05 if q is not ph[-1] else st+a['dur']+.1,q[0]))
    t=st+a['dur']+(.45 if u<11 else 3.2)
    if u in DEMO:f,d=DEMO[u];AU.append(('d',u,t+.25));TL.append((t,t+d,'d',u,f));t+=d
END=t
def card(F,t,T,u):
    A=AC[u];bg(F,A);g=C(F);p=ea(t/.45);g.rect(0,0,760*p,H,INK);g.rise(f'{u:02d}',380,760,560,(t-.1)/.6,c=A,fam=AN,al=.5)
    g.rise(NM[u],860,560,190,(t-.25)/.6,c=INK,fam=BK,mw=960);g.rise(EN[u],866,690,84,(t-.4)/.6,c=INK,fam=AN,mw=940)
    q=ea((t-T+.3)/.3)
    if q>0:g.rect(0,H*(1-q),W,H*q,INK)
GR=[np.random.default_rng(i).normal(0,3.6,(H+32,W+32)).clip(-8,8).astype(np.int8) for i in range(2)]
GRp=[cv2.merge([np.maximum(x,0).astype(np.uint8)]*4) for x in GR];GRn=[cv2.merge([np.maximum(-x.astype(np.int16),0).astype(np.uint8)]*4) for x in GR]
def frame(n):
    t=n/FPS;F=np.zeros((H,W,4),np.uint8)
    for a,b,k,u,f in TL:
        if a<=t<b:break
    if k=='card':card(F,t-a,b-a,u)
    else:
        f(F,t-a,b-a,u) if k=='s' else G(f)(F,t-a,b-a,u);g=C(F)
        if 1<=u<=10:
            g.rect(60,44,330 if u!=9 else 380,54,INK,.66,27);g.tx(f'{u:02d}',86,83,32,AC[u],AN);g.tx(NM[u]+('・示範' if k=='d' else ''),140,82,28,CRM,BK)
            g.rect(W-60-10*42-22,46,460,48,INK,.5,24)
            for i in range(10):g.rect(W-60-(10-i)*42,66,32,8,AC[u] if i<u else CRM,1 if i<u else .4)
        if k=='s':
            for x0,x1,s in CAP:
                if x0<=t<x1:
                    sz=50;w=g.tw(s,'Noto Sans CJK TC Medium',sz);g.rect(960-w/2-30,942,w+60,78,INK,.74,12);g.tx(s,960,999,sz,(1,1,1),'Noto Sans CJK TC Medium',al=.5);break
        if u==11 and b>=END-.01 and END-t<.8:g.rect(0,0,W,H,(0,0,0),1-(END-t)/.8)
        if t<.5:g.rect(0,0,W,H,(0,0,0),1-t/.5)
    i=0;x=y=0
    F=cv2.subtract(cv2.add(F,GRp[i][y:y+H,x:x+W]),GRn[i][y:y+H,x:x+W])
    return F
if __name__=='__main__':
    m=sys.argv[1]
    if m=='info':print('END',END,'shots',len(TL));json.dump(dict(end=END,au=AU,tl=[[a,b,k,u] for a,b,k,u,_ in TL]),open('tl.json','w'))
    if m=='sheet':
        lo,hi=int(sys.argv[2]),int(sys.argv[3]);im=[];w=[(a,b,u) for a,b,k,u,_ in TL if lo<=u<=hi]
        for a,b,u in w:
            f=frame(int((a+(b-a)*.72)*FPS));im.append(cv2.resize(f,(640,360),interpolation=3)[:,:,:3])
        while len(im)%4:im.append(np.zeros_like(im[0]))
        cv2.imwrite(sys.argv[4],np.vstack([np.hstack(im[i:i+4]) for i in range(0,len(im),4)]))
    if m=='r':
        a,b=int(sys.argv[2]),int(sys.argv[3]);p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','22','-pix_fmt','yuv420p','-threads','1',sys.argv[4]],stdin=subprocess.PIPE)
        cv2.setNumThreads(1)
        for n in range(a,b):p.stdin.write(cv2.cvtColor(frame(n),cv2.COLOR_BGRA2RGB).data)
        p.stdin.close();p.wait()
