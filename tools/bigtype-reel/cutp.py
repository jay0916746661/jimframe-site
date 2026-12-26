from eps7 import *
import cairocffi as cf
C=smp2.C;_c={}
def surf(k,gray=0,sil=None):
    if (k,gray,sil) not in _c:
        a=cv2.imread(f'/tmp/rp/c/{k}.png',-1).astype('f4')
        if gray:l=a[...,:3].mean(2,keepdims=True);a[...,:3]=a[...,:3]*(1-gray)+l*gray
        if sil:a[...,:3]=[v*255 for v in sil[:3]][::-1]
        a[...,:3]*=a[...,3:]/255;a=np.ascontiguousarray(a.clip(0,255).astype(np.uint8));_c[(k,gray,sil)]=(cf.ImageSurface.create_for_data(memoryview(a).cast('B'),cf.FORMAT_ARGB32,a.shape[1],a.shape[0],a.shape[1]*4),a.shape[1],a.shape[0],a)
    return _c[(k,gray,sil)]
SHC=(0,0,0)
def ph(g,k,x,y,h,rot=0,t=0,gray=0,a=1,clip=None,over=None,j=1.0,sh=.35):
    """真實照片去背貼上：陰影＋12fps 微抖；clip=(y0,y1) 照片比例；over(q,w,h) 只畫在照片範圍內"""
    s_,w_,h_,_=surf(k,gray);r=np.random.default_rng(int(t*12)%7);q=g.c;z=h/h_
    def lay(sf,ox,oy,al):
        q.save();q.translate(x+ox+j*r0[0],y+oy+j*r0[1]);q.rotate(rot+j*r0[2]);q.scale(z,z);q.translate(-w_/2,-h_/2)
        if clip:q.rectangle(-50,h_*clip[0],w_+100,h_*(clip[1]-clip[0]));q.clip()
        q.set_source_surface(sf,0,0);q.get_source().set_filter(cf.FILTER_BILINEAR);q.paint_with_alpha(al);q.restore()
    r0=(r.normal(0,2),r.normal(0,2),r.normal(0,.005));b=surf(k,0,SHC)[0]
    if sh:lay(b,18,20,sh*a)
    if over is None:lay(s_,0,0,a)
    else:
        S2=cf.ImageSurface(cf.FORMAT_ARGB32,w_,h_);q2=cf.Context(S2);q2.set_source_surface(s_,0,0);q2.paint();q2.set_operator(cf.OPERATOR_ATOP);over(q2,w_,h_);lay(S2,0,0,a)
CRD={'tele':'示意：1952 復刻款 Telecaster｜irish10567｜CC BY 2.0','st1':'示意：天藍色 Strat｜YuWan Ker｜CC BY 2.0','rocky':'Rocky 展覽複製品｜Patrick Grace｜CC BY 2.0','rm4':'Rocky 彩繪琴｜Lorenzo Tagliaferro｜CC BY-SA 4.0','dragon':'Jimmy Page 的龍琴｜Eden, Janine and Jim｜CC BY 2.0','wolf':'Wolf｜Eden, Janine and Jim｜CC BY 2.0','jg':'Jerry Garcia｜Carl Lender｜CC BY 2.0','es175n':'示意：Gibson ES-175｜Lightburst｜CC BY-SA 4.0','bassm':'示意：低音提琴｜大都會博物館｜CC0'}
CRD['dneck']=CRD['dragon']
_ph=ph
def ph(g,k,*a,**q):
    _ph(g,k,*a,**q);c=CRD.get(k)
    if c:c+='｜去背、改色' if q.get('over') or q.get('gray') else '｜去背';g.rect(48,1846,g.tw(c,TM,30)+32,50,INK,.62,14);g.tx(c,64,1882,30,CRM,TM)
def rays(g,x,y,r0,r1,t,c,n=22,al=.5,w=14):
    for i in range(n):
        a=i*2*M.pi/n+.06*(int(t*6)%2);g.line([(x+r0*M.cos(a),y+r0*M.sin(a)),(x+r1*M.cos(a),y+r1*M.sin(a))],c,w,al)
def glass(q,x,y,r,t):
    p=cf.RadialGradient(x-r*.35,y-r*.35,r*.1,x,y,r);p.add_color_stop_rgb(0,.98,.99,1);p.add_color_stop_rgb(.45,.72,.78,.82);p.add_color_stop_rgb(.8,.42,.47,.52);p.add_color_stop_rgb(1,.85,.88,.9)
    q.new_path();q.arc(x+4,y+6,r+3,0,7);q.set_source_rgba(0,0,0,.35);q.fill();q.arc(x,y,r,0,7);q.set_source(p);q.fill();q.save();q.arc(x,y,r,0,7);q.clip();u=((t*.7+x*.01)%1.6)-.3;q.set_source_rgba(1,1,1,.75);q.move_to(x-r+2*r*u,y-r);q.line_to(x-r+2*r*u+r*.5,y-r);q.line_to(x-r+2*r*u-r*.3,y+r);q.line_to(x-r+2*r*u-r*.8,y+r);q.fill();q.restore()
# 琴身鏡子位置：以 tele 去背圖的寬高比例
MR=[(.13,.66),(.12,.79),(.17,.92),(.42,.955),(.66,.94),(.60,.86),(.86,.70),(.30,.85)]
def big(k,x,y,h,rot):
    _,w_,h_,_=surf(k);z=h/h_
    def f(u,v):dx,dy=(u-.5)*w_*z,(v-.5)*h_*z;return x+dx*M.cos(rot)-dy*M.sin(rot),y+dx*M.sin(rot)+dy*M.cos(rot)
    return f
def mirrors(g,t,T,A):
    tt=st(t);G=(560,960,1120,.62);rays(g,540,1000,430,900,t,CRM);ph(g,'tele',*G,tt);f=big('tele',*G)
    for i,(u,v) in enumerate(MR):
        z=ea((t-.5-i*.28)/.16)
        if z>0:x,y=f(u,v);glass(g.c,x,y,38*(1.5-.5*z),t)
    title(g,t,'八片圓鏡子',64,400,950,190,INK)
def paint(g,t,T,A):
    tt=st(t);G=(560,960,1120,.62);f=big('tele',*G);u=io((t-1.9)/1.8)
    if u<1:ph(g,'tele',*G,tt,a=1)
    if t<1.5:
        for i,(a,b) in enumerate(MR):
            d=max(0,t-.2-i*.12);x,y=f(a,b);y+=1500*d*d;x+=(i-3.5)*60*d
            if y<1700:glass(g.c,x,y,38,t)
    if u>0:
        q=g.c;q.save();ys=1450-1250*u;r=np.random.default_rng(int(t*12));q.move_to(-300,1900);q.line_to(-300,ys+120);[q.line_to(-300+i*90,ys+120-i*9+r.uniform(-34,34)) for i in range(1,20)];q.line_to(1500,1900);q.close_path();q.clip();q.rectangle(-300,-300,2000,2400);g.col(INK);q.fill();ph(g,'dragon',*G,tt);q.restore()
    title(g,t+1,'拆掉鏡子' if t<1.9 else '畫上一條龍',64,400,950,200)
def splash(c,u,seed=1):
    def o(q,w,h):
        r=np.random.default_rng(seed);n=int(26*cl(u))
        for i in range(n):
            y=h*(.60+.40*i/26);q.set_line_width(h*.034);q.set_line_cap(1);q.set_source_rgba(*c[:3],.97);q.move_to(-20,y+r.uniform(-9,9));q.curve_to(w*.3,y+r.uniform(-26,26),w*.7,y+r.uniform(-26,26),w+20,y+r.uniform(-9,9));q.stroke()
    return o
def cover(g,t,T,A):
    tt=st(t);title(g,t,'朋友想給驚喜' if t<2.8 else '整把重漆',64,400,950,180,INK);rays(g,540,1000,430,900,t,CRM);ph(g,'dragon',*(560,960,1120,.62),tt,over=splash((.86,.83,.76),(t-2.8)/1.6))
def ruined(g,t,T,A):
    tt=st(t);k=int(t*12);title(g,t,'音色毀了',64,400,950,230);ph(g,'dragon',560,960,1120,.62+.02*M.sin(t*30),tt,over=splash((.86,.83,.76),1),gray=.3)
    for i,(a,b,c) in enumerate(((200,800,A),(880,860,RED),(170,1120,TEAL),(920,1180,A))):
        if t>.15+i*.1:note1(g,a+10*M.sin(t*20+i),b+40*cl(t-.2),1.0,c,CRM);g.line([(a-44,b-90),(a+74,b+30)],RED,12)
    [bolt(g,x,y,.8+.25*((k+i)%2),YEL,k+i) for i,(x,y) in enumerate(((470,1100),(300,1230)))] if t>.7 else 0
def neckonly(g,t,T,A):
    tt=st(t);u=io((t-.5)/.8);title(g,t,'只剩琴頸',64,400,950,230);ph(g,'dragon',560-140*u,960+160*u,1120,.62-.2*u,tt,over=splash((.86,.83,.76),1),gray=.5,a=1-.8*u);ph(g,'dneck',668+20*u,810+110*u,760*(1+.22*u),.62+.1*u,tt,j=1.6,a=cl(t/.3))
    if u>.8:rays(g,680,920,520,700,t,A,14,.6,10)
def two_g(g,t,T,A):
    tt=st(t);title(g,t+1,'1961 年的兩把' if t<3.9 else '一把給藍儂',64,400,950,190,INK);a=ea(t/.35);b=ea((t-.5)/.35);v=io((t-3.9)/.5)
    ph(g,'st1',300-900*(1-a),1000,1000,-.08,tt,a=1-.0*v);ph(g,'st1',800+900*(1-b)+30*v,1000-40*v,1000*(1+.05*v),.10,tt+.3)
def sat(g,t,T,A):
    tt=st(t);title(g,t,'全球直播',64,400,950,240);q=g.c
    for i in range(5):
        a=((t*.7+i/5)%1);q.new_path();q.arc(540,960,180+a*620,0,7);g.col([A,TEAL,YEL,RED,CRM][i],(1-a)*.9);q.set_line_width(20);q.stroke()
    ph(g,'rm4',560,960,640,-.10+.04*M.sin(t*5),tt)
def psy(g,t,T,A):
    tt=st(t);u=io((t-1.5)/1.6);0
    if u<1:ph(g,'st1',540,960,960,0,tt)
    if u<=0:title(g,t,'大家都在彩繪',64,400,950,190)
    if u>0:
        q=g.c;q.save();q.rectangle(-300,1560-1100*u,1700,1300);q.clip();q.rectangle(-300,-300,2000,2400);g.col(INK);q.fill();ph(g,'rocky',560,960,1130,.55,tt);q.restore();title(g,t+1,'大家都在彩繪' if t<2.4 else '他把琴塗滿',64,400,950,190);g.line([(-140,1560-1100*u),(1220,1540-1100*u)],YEL,14) if u<1 else 0
def headz(txt,sub,ic):
    def fn(g,t,T,A):
        tt=st(t);title(g,t,txt,64,400,950,190,ic);ph(g,'rocky',1700,1500,3400,-1.2,tt,j=.6);g.tx(sub,64,500,60,CRM if ic==INK else A,BK,a=ea((t-.4)/.3))
    return fn
def wolfst(g,t,T,A):
    tt=st(t);title(g,t,'拿到新琴',64,400,950,220,INK);g.tx('1973',1016,1390,200,CRM,AN,al=1,a=.95);rays(g,470,900,430,900,t,CRM);ph(g,'jg',520,970,900,0,tt)
def fancy(g,t,T,A):
    tt=st(t);title(g,t,'要最華麗的',64,400,950,200);rays(g,540,960,380,900,t,A,26,.55);ph(g,'wolf',560,960,1120,.60+.02*M.sin(t*3),tt)
def hours(g,t,T,A):
    tt=st(t);n=int(2000*cl(t/1.6));ph(g,'wolf',820,420,1980,.06,tt);g.tx('約',66,405,80,INK,BK);g.tx(str(n),64,680,290,INK,AN);g.tx('小時',64,800,110,CRM,BK);g.tx('6 年',64,1000,150,INK,BK,a=ea((t-1.0)/.3))
def auction(g,t,T,A):
    tt=st(t);n=int(1100*cl((t-1.4)/1.6));ph(g,'jg',620,960,860,0,tt,gray=1);g.tx(f'{n}萬+',64,440,190,INK,BK);g.tx('美元',64+g.tw('1100萬+',BK,190)+26,440,96,CRM,BK);g.tx('TIGER',64,1400,170,CRM,AN);g.tx('佳士得拍賣 2026',66,540,56,INK,BK)

# ── 毛公鼎（真照片）
def hands(g,t,T,A):
    tt=st(t);rays(g,540,950,430,900,t,CRM);ph(g,'dingk',540,950,560,0,tt);title(g,t,'大家都想買',64,400,950,200,INK)
    for i,(s,d,x,y) in enumerate((('美國',2.0,200,600),('俄國',2.75,880,600),('英國',3.45,200,1330),('日本',4.1,880,1330))):
        z=ea((t-d)/.2)
        if z>0:box(g,x-130*z,y-70*z,260*z,140*z,[TEAL,YEL,CRM,RED][i],int(t*12)+i,10);g.tx(s,x,y+30,84*z+.1,INK,BK,al=.5)
def bars(g,u,n=8,x0=80,x1=1000,y0=500,h=880):[g.line([(x0+(x1-x0)*i/(n-1),y0),(x0+(x1-x0)*i/(n-1),y0+h*u)],hx('#1b1f24'),34) or g.line([(x0+(x1-x0)*i/(n-1)-6,y0),(x0+(x1-x0)*i/(n-1)-6,y0+h*u)],hx('#8f98a1'),9) for i in range(n)] if u>0 else 0
def nosale(g,t,T,A):
    tt=st(t);ph(g,'dingk',540,930,620,0,tt);title(g,t,'不准賣',64,400,950,260);z=ea((t-1.0)/.2);w=ea((t-3.2)/.25)
    if z>0:
        q=g.c;q.save();q.translate(540,960);q.rotate(-.12);q.scale(1.5-.5*z,1.5-.5*z);g.rect(-330,-110,660,210,INK,.55,16);g.box(-330,-110,660,210,RED,16);g.tx('不得出售',0,40,140,RED,BK,al=.5);q.restore()
    if w>0:g.tx('將來要獻給國家',540,1390,76,A,BK,al=.5,a=w)
def jail(g,t,T,A):
    tt=st(t);ph(g,'dingk',540,960,600,0,tt,gray=.7);bars(g,ea((t-.4)/.35));title(g,t,'被日軍抓走',64,400,950,190,INK)
def pawn(g,t,T,A):
    tt=st(t);u=io((t-2.2)/.6);title(g,t,'只好抵押',64,400,950,220);ph(g,'dingk',540,940,600,0,tt)
    if u>0:q=g.c;q.save();q.translate(760+500*(1-u),1230);q.rotate(.10);box(g,-250,-110,500,220,CRM,0,10);g.tx('銀行抵押',0,34,100,RED,BK,al=.5);q.restore()
CRD.update({'dingk':'毛公鼎，台北故宮｜Jason22｜CC BY-SA 4.0','miles':'Miles Davis｜Tom Palumbo｜CC BY-SA 2.0','evans':'Bill Evans｜公有領域','blakey':'Art Blakey｜De Boer｜CC0','rollins':'Sonny Rollins｜RI-jim｜CC BY-SA 3.0','ella3':'Ella Fitzgerald｜公有領域','louisa':'Louis Armstrong｜Gottlieb／LOC｜公有領域','slnsw':'示意：1940 年代舞者｜SLNSW｜公有領域','aj2':'示意：搖擺舞者｜CC BY-SA','hvm45':'Van Meegeren｜Koos Raucamp／Anefo｜CC BY 4.0','hvmc':'Van Meegeren｜Bram Wisman／Anefo｜CC0','hvmp':'他畫的「維梅爾」｜Koos Raucamp／Anefo｜CC BY 4.0'})
# ── 爵士五張
def drum(g,t,T,A):
    tt=st(t);h=abs(M.sin(t*11));[g.ring(560,960,340+i*110+70*((t*3)%1),CRM,14,a=.75-.22*i) for i in range(3)];ph(g,'blakey',560,980,560*(1+.03*h),0,tt);title(g,t,'鼓聲很大',64,400,950,230,INK)
def improv(g,t,T,A):
    tt=st(t);k=int(t*12);ph(g,'rollins',500,970,860,.03*M.sin(t*5),tt);title(g,t,'一路即興',64,400,950,230)
    for i in range(7):
        u=cl((t-i*.13)/.9)
        if 0<u<1:note1(g,800+240*u+30*M.sin(i*2),900-420*u+60*M.sin(i*3+t*4),.9,[YEL,CRM,TEAL][i%3],CRM)
def line5(big):
    def fn(g,t,T,A):
        tt=st(t);R_=[('evans','鋼琴',1.5,260,760,430),('miles','小號',.75,560,800,470),('ella3','人聲',3.45,850,760,450),('blakey','鼓',2.2,300,1170,330),('rollins','薩克斯風',2.6,800,1160,480)]
        for i,(kk,w,d,x,y,h) in enumerate(R_):
            z=ea((t-(d if big else .1+i*.12))/.2)
            if z>0:_ph(g,kk,x,y+90*(1-z),h,(-1)**i*.04,tt+i*.1,a=z,gray=1)
        for i,(kk,w,d,x,y,h) in enumerate(R_):
            z=ea((t-d)/.16)
            if big and z>0:ww=g.tw(w,BK,58)+44;yy=y+h*.36;box(g,x-ww/2,yy,ww,82,[CRM,YEL,CRM,RED,TEAL][i],i,8);g.tx(w,x,yy+62,58,INK,BK,al=.5)
        g.rect(48,1846,700,50,INK,.62,14);g.tx('Miles：Tom Palumbo CC BY-SA 2.0｜Rollins：RI-jim CC BY-SA 3.0',64,1880,22,CRM,TM)
        title(g,t+(0 if big else 1),'五張剛好有' if big else '先聽這五張',64,400,950,190,INK if big else CRM)
    return fn
# ── 吉魯巴
def jd(word,sub,k='slnsw',shake=1):
    def fn(g,t,T,A):
        tt=st(t);r=np.random.default_rng(int(t*12));rays(g,540,960,400,900,t,CRM);ph(g,k,540+14*shake*M.sin(t*19),960-abs(M.sin(t*9))*22*shake,860,.05*shake*M.sin(t*9),tt,j=1+shake);sz=min(250,250*950/max(1,g.tw(word,fam(word),250)));x=64
        for i,ch in enumerate(word):p=ea((t-.04*i)/.16);w=g.tw(ch,fam(word),sz);g.tx(ch,x+r.normal(0,4*shake),410+r.normal(0,5*shake)+60*(1-p),sz,INK,fam(word),a=p);x+=w
        g.tx(sub,66,505,58,CRM,BK,a=ea((t-.25)/.25))
    return fn
def talk2(g,t,T,A):
    tt=st(t);k=int(t*12);ph(g,'slnsw',540,1130,620,0,tt,gray=1);title(g,t,'兩種唸法',64,400,950,210);z=ea((t-.1)/.2);z2=ea((t-1.9)/.2)
    for zz,x,y,c,a,b,ic in((z,64,500,YEL,'日文','jiruba',INK),(z2,560,640,TEAL,'台語','ji-lú-bah',CRM)):
        if zz>.02:box(g,x,y,456,210,c,k,11);g.tx(a,x+30,y+60,46,ic,BK);g.tx(b,x+228,y+160,96,ic,AN,al=.5)
def relay2(g,t,T,A):
    tt=st(t);P_=[(230,650),(540,650),(850,650)];N_=[('jitterbug','美國',RED),('jiruba','日本',YEL),('吉魯巴','台灣',TEAL)];ts=(0,1.0,2.2);ph(g,'slnsw',540,1100,640,.04*M.sin(t*8),tt);title(g,t,'一路轉過來',64,400,950,190)
    for i,((x,y),(w,c_,c)) in enumerate(zip(P_,N_)):
        z=ea((t-ts[i])/.2)
        if z>0:box(g,x-140,y-90,280,130,c,int(t*12)+i,10);g.tx(w,x,y-4,56 if i<2 else 72,INK,BK,al=.5);g.tx(c_,x,y+100,50,CRM,BK,al=.5)
        if i and z>0:g.line([(x-165,y-26),(x-145,y-26)],CRM,12)
# ── 范米格倫
def fake(g,t,T,A):
    tt=st(t);box(g,190,480,700,860,hx('#8A5A34'),1,12);box(g,235,525,610,770,hx('#2A2622'),1,0);_ph(g,'hvmp',540,960,700,0,tt,j=.4,sh=0);u=ea((t-2.3)/.2);title(g,t,'一幅「維梅爾」' if t<2.3 else '賣給戈林',64,400,950,170)
    if u>0:q=g.c;q.save();q.translate(560,1150);q.rotate(-.12);q.scale(1.4-.4*u,1.4-.4*u);g.rect(-300,-90,600,170,INK,.6,14);g.box(-300,-90,600,170,RED,14);g.tx('納粹高官收藏',0,24,84,RED,BK,al=.5);q.restore()
def verdict(g,t,T,A):
    tt=st(t);ph(g,'hvmc',285,950,480,-.04,tt);title(g,t,'1947 開庭',64,400,950,200,INK);a=ea((t-.9)/.2);b=ea((t-2.9)/.2)
    if a>0:g.tx('通敵罪',600,760,110,INK,BK);g.line([(590,725),(590+360*a,725)],RED,20)
    if b>0:g.tx('偽造、詐欺',600,980,84,INK,BK);g.tx('1 年',600,1180,190,CRM,BK)
def cell(g,t,T,A):
    tt=st(t);title(g,t,'一天牢都沒坐',64,400,950,170);ph(g,'hvm45',540,960,820,0,tt,gray=1,a=1-.75*cl((t-.6)/1.5));bars(g,1)
