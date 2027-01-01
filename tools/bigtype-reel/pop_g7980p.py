"""六弦 ep79、ep80 剪貼動畫版。python3 g7980p.py g79|g80 [s]"""
import sys,json
_E=sys.argv[1];_S=sys.argv[2:];sys.argv=['x','none']
exec(open('/tmp/vv/g7476p.py').read().split("NJ='Jazzmaster")[0].replace("EPX=sys.argv[1];ST=len(sys.argv)>2;","").replace("from caps_g4 import CAP","from caps_g5 import CAP"))
EPX=_E;ST=bool(_S);MM=json.load(open('/tmp/w/meta.json'));S_='/tmp/w/seg/';WD=hx('#8A5A33');SKN=hx('#E8BE93');STL=hx('#C9CDD0')
def card(k,i,n,c=(0,0,1,1),w=800):
    im=cv2.imread(MM[k][i]['file']);h,a=im.shape[:2];im=im[int(c[1]*h):int(c[3]*h),int(c[0]*a):int(c[2]*a)];im=cv2.resize(im,(w,int(w*im.shape[0]/im.shape[1])),interpolation=3);im=cv2.copyMakeBorder(im,24,24,24,24,cv2.BORDER_CONSTANT,value=(228,238,244));cv2.imwrite(S_+n+'.png',np.dstack([im,np.full(im.shape[:2],255,np.uint8)]))
card('g80_tm',1,'n_tm1',(0,.0,1,1));card('a_joni',0,'n_joni')
def G(F):g=C(F);return g,g.c
def poly(q,P):
    q.new_path()
    for i,p in enumerate(P):(q.move_to if i==0 else q.line_to)(*p)
    q.close_path()
NT=[['E','A','D','G','B','E'],['D','A','D','F#','A','D'],['D','G','D','G','B','D'],['C','G','D','F','C','E'],['D','A','D','G','A','D'],['C','G','C','G','C','E']]
def peg(F,t,rate=1.15,big=True):
    """琴頭：弦鈕轉、音名換"""
    g,q=G(F);n=int(t/rate);a=NT[n%6];u=(t%rate)/rate;k=ea(min(1,u*3))
    for i in range(6):
        x=165+i*150;v=.0 if u>.6 else 1;q.new_path()
        for j in range(61):y=795+j*5.1;X=x+10*math.sin(j*.35+t*40)*math.sin(j/60*math.pi)*math.exp(-u*3);(q.move_to if j==0 else q.line_to)(X,y)
        g.col(CRM,1);q.set_line_width(13-i*1.5);q.stroke();q.save();q.translate(x,725);q.rotate(k*3.14+n*3.14);g.dot(0,0,62,INK,1);g.rect(-50,-12,100,24,A,1,10);q.restore();g.tx(a[i],x,1195-4,76,CRM,AN,al=.5)
def hook(F,t):
    put(F,'n_joni',330,960,600,-5+1.5*math.sin(t*1.4),bk(t/.4));g,q=G(F)
    if t>2.4:k=bk((t-2.5)/.4) if t>2.5 else 0;g.tx(f'{int(50*ea(cl((t-2.6)/1.2)))}+',810,960,230*max(.01,k),A,AN,al=.5);g.tx('種調弦',810,1060,76,CRM,BK,al=.5,a=cl((t-3)*3))
def iso(F,t):
    """病房與日曆"""
    g,q=G(F);g.rect(0,1150,1080,50,INK,1);g.rect(150,980,560,60,CRM,1,10);g.rect(150,1040,560,44,TEAL,1,6);g.rect(150,900,26,260,STL,1);g.rect(690,940,26,220,STL,1);g.dot(250,945,50,SKN,1);g.rect(300,930,360,64,hx('#7FB2D6'),1,26);g.rect(190,960,130,30,(1,1,1),1,14)
    for i in range(7):g.rect(470+i*40,660,8,300-40*0,STL,.0)
    n=int(t*3.2);q.save();q.translate(850,800);g.rect(-130,-150,260,290,CRM,1,10);g.rect(-130,-150,260,64,RED,1,10);[g.rect(-104+(i%5)*44,-64+(i//5)*48,32,34,INK if i<=n%20 else INK,.75 if i<=(n%20) else .15,4) for i in range(20)];q.restore()
def hand(F,t):
    g,q=G(F);d=ea(cl((t-.4)/1.0));q.save();q.translate(540,1000);q.rotate(-.05);g.rect(-100,0,200,230,SKN,1,40);g.rect(-130,-120,260,210,SKN,1,60)
    for i in range(4):q.save();q.translate(-96+i*64,-90);q.rotate((-.18+.12*i)*(1-d)+d*(.5+.1*i)+.03*math.sin(t*6+i));g.rect(-27,-190+60*d,54,210-60*d,SKN,1,27);q.restore()
    q.save();q.translate(-120,20);q.rotate(-.9+.4*d);g.rect(-28,-130,56,150,SKN,1,28);q.restore();q.restore()
def battery(F,t):
    hand(F,t)
def seeger(F,t):
    g,q=G(F);k=bk((t-.2)/.4) if t>.2 else .01;q.save();q.translate(300,930);q.rotate(-.07);q.scale(k,k);g.rect(-190,-250,390,510,INK,.3,8);g.rect(-200,-260,390,510,COF_,1,8);g.tx('自學吉他',-5,-150,78,CRM,BK,al=.5);g.tx('PETE SEEGER',-5,-80,56,A,AN,al=.5);g.dot(-5,90,120,INK,1);g.dot(-5,90,42,CRM,1);g.dot(-5,90,8,INK,1);q.restore()
    if t>2.3:
        for i in range(7):v=(t*.5+i/7)%1;q=g.c;x=600+360*v;y=900+60*math.sin(v*7+i)-200*(i%3-1)*.6;g.dot(x,y,20,INK,1-v);g.rect(x+13,y-84,6,84,INK,1-v)
    if t>3.6:stamp(F,t-3.8,'照著學',790,1080,104,-.12,TEAL)
COF_=hx('#C8553D')
def fret(F,t):
    """標準和弦圖：手指滑掉"""
    g,q=G(F);x0,y0=250,680
    for i in range(6):g.rect(x0+i*112,y0,6,450,CRM,1)
    for j in range(5):g.rect(x0,y0+j*112,566,8 if j else 20,CRM,1)
    for i,(s,f) in enumerate(((0,1),(5,1),(3,2),(1,3),(2,3))):
        d=.2+i*.1;sl=max(0,t-1.1-i*.08);x=x0+s*112+3;y=y0+(f-.5)*112+260*sl*sl
        if t>d and y<1210:g.dot(x,y,42*bk((t-d)/.25),RED if sl>0 else A,1)
def openc(F,t):
    """弦鈕轉動，空弦一起響"""
    peg(F,min(t,1.3)+1.16,1.15);g,q=G(F)
    if t>1.9:
        for i in range(4):v=((t-1.9)*.8+i/4)%1;q.new_path();q.arc(540,990,90+480*v,0,7);g.col(A,.7*(1-v));q.set_line_width(12);q.stroke()
def songs(F,t):
    g,q=G(F)
    for i in range(8):
        d=i*.38;u=ea(cl((t-d)/.35))
        if t<d:continue
        x=540+(i%3-1)*34;y=920-i*5;q.save();q.translate(x-900*(1-u),y);q.rotate(-.14+((i*5)%7)*.045);g.rect(-300,-210,600,420,INK,.25,10);g.rect(-308,-218,600,420,(CRM,hx('#F3D58A'),hx('#CFE3C0'))[i%3],1,10);g.tx(f'新歌 {i+1}',-8,-90,92,INK,BK,al=.5);a=NT[i%6];[g.dot(-233+j*90,60,40,RED if a[j]!='EADGBE'[j] else INK,1) for j in range(6)];[g.tx(a[j],-233+j*90,78,48,CRM,AN,al=.5) for j in range(6)];q.restore()
def unit(F,t):
    g,q=G(F);g.rect(110,740,860,400,INK,1,26);g.rect(150,780,500,170,hx('#A9D27A'),1,10);n=0 if t<3.5 else 1+int((t-3.5)/.6);a=NT[n%6];g.tx('  '.join(a),400,895,84,INK,AN,al=.5)
    for i in range(6):on=i==n%6;g.dot(215+i*130,1050,44,A if on else STL,1);g.dot(215+i*130,1050,34,INK if not on else hx('#FFE9A8'),.6)
    g.tx('ROLAND',810,860,70,CRM,AN,al=.5);q.save();q.translate(215+(n%6)*130,1085-14*abs(math.sin(t*5)));g.rect(-30,0,60,200,SKN,1,30);q.restore()
def stage(F,t):
    g,q=G(F);o=ea(cl((t-1.4)/1.4));g.rect(0,1130,1080,80,WD,1);q.new_path();poly(q,[(470,560),(610,560),(830,1130),(250,1130)]);g.col(hx('#FFE9A8'),.25*o);q.fill();g.rect(532,830,16,300,STL,1);g.rect(506,760,68,110,STL,1,34);g.rect(470,1124,140,14,STL,1,6)
    for s in(-1,1):
        w=540*(1-.72*o)
        for i in range(9):x=(0 if s<0 else 1080)-s*i*w/9*1.0;g.rect(min(x,x-s*w/9),600,w/9+2,560,RED if i%2 else hx('#A33422'),1)
    if t>2.0:stamp(F,t-2.3,'彩排',540,1000,120,-.06,COF_)
# ── ep80
def sw(g,q,x,y,s,pos,on=True):
    q.save();q.translate(x,y);q.scale(s,s);g.dot(0,0,190,CRM,1);g.dot(0,0,190,CRM,1);q.new_path();q.arc(0,0,176,0,7);g.col(INK,1);q.set_line_width(5);q.stroke();g.tx('ON',0,-116,50,TEAL,AN,al=.5);g.tx('OFF',0,156,50,RED,AN,al=.5);g.dot(0,0,62,STL,1);g.dot(0,0,40,INK,1);q.save();q.rotate(pos*.0);yy=-58*pos;q.new_path();q.move_to(0,0);q.line_to(0,yy);g.col(STL,1);q.set_line_width(30);q.set_line_cap(1);q.stroke();g.dot(0,yy,32,A,1);q.restore();q.restore()
def deck(g,q,x,y,r,a):
    g.dot(x,y,r,INK,1)
    for k in(.9,.78,.66,.54):q.new_path();q.arc(x,y,r*k,0,7);g.col(CRM,.16);q.set_line_width(3);q.stroke()
    g.dot(x,y,r*.34,RED,1);q.save();q.translate(x,y);q.rotate(a);g.rect(-5,-r*.96,10,r*.5,CRM,.9);g.tx('101',0,-r*.1,r*.18,CRM,AN,al=.5);q.restore();g.dot(x,y,8,CRM,1)
def hook80(F,t):
    g,q=G(F);p=math.copysign(1,math.sin(t*15)) if t>.8 else 1;sw(g,q,290,930,1.05*bk(t/.35),p)
    if t>2.6:deck(g,q,790,930,215*bk((t-2.6)/.4),1.1*math.sin(t*9));g.tx('＝',540,965,110,CRM,BK,al=.5)
def explorer(g,q,t):
    poly(q,[(-330,-160),(60,-120),(330,-250),(210,30),(360,190),(20,110),(-250,210),(-170,10)]);g.col(RED,1);q.fill_preserve();g.col(CRM,1);q.set_line_width(12);q.stroke();g.rect(150,-46,520,60,WD,1,4);[g.rect(210+i*50,-46,5,60,STL,1) for i in range(9)];g.rect(-30,-70,46,110,INK,1,6);g.rect(70,-70,46,110,INK,1,6);g.rect(-150,-50,26,80,STL,1,4)
def manyknob(F,t):
    g,q=G(F);put(F,'n_tm1',840,930,1,0,.01,0) if 0 else None;q.save();q.translate(420,960);q.rotate(-.12+.03*math.sin(t*2));q.scale(1.02*bk((t-.2)/.45) if t>.2 else .01,1.02*bk((t-.2)/.45) if t>.2 else .01);explorer(g,q,t)
    for i in range(7):
        d=2.6+i*.28;k=bk((t-d)/.25) if t>d else 0
        if k:x,y=[(-250,-110),(-195,-60),(-215,20),(-180,110),(-100,120),(-20,80),(60,80)][i];g.dot(x,y,30*k,A,1);q.save();q.translate(x,y);q.rotate(t*3+i);g.rect(-4,-26*k,8,26*k,INK,1);q.restore()
    q.restore()
def oneknob(F,t):
    g,q=G(F)
    for i in range(3):
        k=bk((t-.1-i*.2)/.35) if t>.1+i*.2 else 0;x=200+i*340
        if k and t<2.3:g.rect(x-130*k,790,260*k,300,CRM,1,18);g.dot(x,920,74*k,INK,1);g.rect(x-5,852,10,60,A,1);g.tx('音量',x,1060,54,INK,BK,al=.5)
    if t>=2.3:sw(g,q,540,930,1.2*bk((t-2.3)/.35),math.sin(t*3));g.tx('？',850,820,190,RED,BK,al=.5);g.tx('？',230,820,190,RED,BK,al=.5)
def zero(F,t):
    g,q=G(F);p=ea(cl((t-.8)/1.2));x,y=270,920;g.dot(x,y,180,CRM,1);[g.tx(str(i*2),x+140*math.cos(2.4+i*.94),y+140*math.sin(2.4+i*.94)+14,40,INK,AN,al=.5) for i in range(6)];a=2.4+4.7*(1-p);g.dot(x,y,100,INK,1);q.new_path();q.move_to(x+30*math.cos(a),y+30*math.sin(a));q.line_to(x+92*math.cos(a),y+92*math.sin(a));g.col(A,1);q.set_line_width(16);q.set_line_cap(1);q.stroke();g.tx('音量 0' if p>.97 else '音量',x,1185,58,CRM,BK,al=.5)
    sw(g,q,780,920,.98,math.copysign(1,math.sin(t*18)) if t>2.7 else 1);g,q=G(F);g.tx('切換開關',780,1185,58,CRM,BK,al=.5)
def chop(F,t):
    g,q=G(F);g.rect(60,760,960,360,INK,1,18);q.save();q.rectangle(60,760,960,360);q.clip()
    for i in range(96):x=60+i*10;on=int((x+t*260)/80)%2==0;h=(40+90*abs(math.sin(i*.9+t*3)))if on else 3;g.rect(x+1,940-h,7,2*h,A if on else STL,1,3)
    q.restore()
def wah(F,t):
    g,q=G(F)
    if t<2.3:
        a=.16+.16*math.sin(t*8);g.rect(230,1100,620,60,INK,1,10);q.save();q.translate(540,1085);q.rotate(a-.16);g.rect(-290,-46,580,46,STL,1,10);[g.rect(-250+i*56,-54,26,10,INK,1) for i in range(10)];q.restore();r=70+50*math.sin(t*8);g.tx('WAH',540,900,200+r*.7,A,AN,al=.5)
    else:
        u=t-2.3;deck(g,q,470,930,265*bk(u/.35),1.3*math.sin(t*10));q.save();q.translate(620+40*math.sin(t*10),900);q.rotate(.5+.2*math.sin(t*10));g.rect(-20,-30,320,80,SKN,1,40);[g.rect(-90,-34+i*26,110,22,SKN,1,11) for i in range(4)];q.restore();g.tx('唰',190,760,110,INK,BK,al=.5,a=abs(math.sin(t*10)));g.tx('唰',900,1150,110,INK,BK,al=.5,a=abs(math.cos(t*10)))
def nosyn(F,t):
    g,q=G(F)
    for i,(s,d) in enumerate((('取樣',2.3),('鍵盤',3.2),('合成器',4.1))):
        y=725+i*155;k=bk((t-.3-i*.15)/.35) if t>.3+i*.15 else 0
        if not k:continue
        g.rect(540-400*k,y-62,800*k,128,CRM,1,16);g.tx(s,300,y+30,84,INK,BK,al=.5)
        if i==0:[g.rect(600+(j%4)*64,y-44+(j//4)*50,52,40,TEAL if (j+int(t*4))%3 else A,1,6) for j in range(8)]
        elif i==1:[g.rect(600+j*32,y-44,28,92,(1,1,1),1,3) or g.rect(600+j*32,y-44,28,92,INK,.12,3) for j in range(8)];[g.rect(621+j*32,y-44,18,54,INK,1,3) for j in range(7) if j%7 not in(2,6)]
        else:[g.dot(625+j*58,y,23,INK,1) or g.rect(622+j*58,y-20,6,20,A,1) for j in range(5)]
        if t>d:p=ea((t-d)/.2);g.rect(150,y-4,780*p,18,RED,1,8)
def marker(F,t):
    g,q=G(F);q.save();q.translate(540,930);q.rotate(-.05);g.rect(-440,-220,880,440,hx('#4F86B8'),1,60);g.rect(-440,-220,880,440,CRM,.0,60);T_=['ARM THE','HOMELESS'];n=int(15*cl((t-.5)/2.3));a=T_[0][:n];b=T_[1][:max(0,n-7)];g.tx(a,-380,-20,170,INK,AN);g.tx(b,-380,160,170,INK,AN);w=g.tw(b if b else a,AN,170);q.translate(-370+w,(130 if b else -50));q.rotate(.5+.1*math.sin(t*16));g.rect(0,-210,44,200,RED,1,10);poly(q,[(4,-10),(40,-10),(22,26)]);g.col(INK,1);q.fill();q.restore()
def guthrie(F,t):
    g,q=G(F);i=0
    if 'g80_wg' in MM:
        put(F,'n_wg',540,940,600,-3+math.sin(t*1.3),bk(t/.4))
    else:
        q.save();q.translate(540,960);q.scale(bk(t/.4),bk(t/.4));g.dot(-120,40,170,hx('#D9A45A'),1);g.dot(90,10,130,hx('#D9A45A'),1);g.dot(-10,24,64,INK,1);g.rect(120,-20,440,50,WD,1,4);q.restore()
NTM='Tom Morello，2019 年｜Raph_PH｜CC BY 2.0';NTB='Tom Morello，Big Day Out｜deep_schismic｜CC BY 2.0'
def credit(k,i,t):x=MM[k][i];return t
if 'g80_wg' in MM:card('g80_wg',0,'n_wg')
SI='示意動畫';NJ_='Joni Mitchell，1983 年｜'+'Capannelle｜CC BY 2.0'
def X(c,big,sub='',nt=SI,pre=None,yr='',mx=165,dk=True,L=(),**k):return shot(c,L,H(big,sub,yr,y=535 if yr else 430,mx=mx,**(W if dk else {})),nt,pre=pre,**k)
SS=dict(
g79=[(0,X(TEAL,'左手沒力\n發明五十種','',NJ_,hook,mx=150,rays=.1)),(5.82,X(RED,'JONI MITCHELL','9 歲得了小兒麻痺',NJ_,lambda F,t:put(F,'n_joni',540,960,610,3*math.sin(t),1+.06*cl(t/5)),mx=155,rays=.1)),(11.1,X(BLU,'隔離好幾個月','',pre=iso)),(13.14,X(A,'左手變弱','',pre=hand,dk=False,mx=180)),(14.98,X(PAP,'照著教本學','民謠歌手 Pete Seeger',pre=seeger,dk=False)),(21.18,X(INK,'和弦按不穩','',pre=fret,dots=0)),(23.14,X(TEAL,'空弦變和弦','把弦轉成別的音',pre=openc)),(27.34,X(RED,'一首歌一種','',pre=songs,rays=.1)),(31.06,X(A,'一鍵換調弦','Roland 數位系統',pre=unit,yr='1995',dk=False)),(36.42,X(INK,'人生的彩排','她這樣形容小兒麻痺','大意',stage,yr='2021',dots=0)),(41.32,X(TEAL,'彈不出來？\n先看調弦','',pre=lambda F,t:peg(F,t,1.0),mx=150))],
g80=[(0,X(RED,'吉他開關\n當刷碟用','',pre=hook80,mx=150,rays=.1)),(5.28,X(TEAL,'TOM MORELLO','',NTM,mx=165,L=[('g80_tm_0',560,960,700,0,.1,'R')],rays=.1)),(7.58,X(A,'一堆旋鈕','大學時的 Explorer 型吉他','琴與旋鈕為示意',manyknob,dk=False,mx=180)),(11.92,X(PAP,'這開關有啥用','同學的琴只有音量鈕',pre=oneknob,dk=False,mx=155)),(16.76,X(RED,'音量歸零再撥','',pre=zero,mx=155)),(21.32,X(TEAL,'一斷一續','',pre=chop,mx=180)),(22.92,X(A,'像在刷唱片','加上刷弦和哇哇踏板',pre=wah,dk=False)),(28.08,X(INK,'成了招牌','Rage Against the Machine 首張專輯',NTB,lambda F,t:put(F,'n_tm1',560,960,610,3+1.5*math.sin(t*1.5),bk(t/.4)),yr='1992',mx=180,dots=0)),(33.22,X(TEAL,'全是樂器彈的','唱片內頁特別註明',pre=nosyn,mx=155)),(38.38,X(A,'麥克筆寫的字','他的主力琴',pre=marker,dk=False,mx=155)),(42.14,X(RED,'向他致敬','民謠歌手 Woody Guthrie',('示意動畫' if 'g80_wg' not in MM else 'Woody Guthrie｜'+MM['g80_wg'][0]['artist'][:30]+'｜'+MM['g80_wg'][0]['license']),guthrie,mx=180,rays=.1)),(46.34,X(TEAL,'那只是\n一個開關','',pre=lambda F,t:sw(*G(F),540,960,1.25*bk(t/.4),math.copysign(1,math.sin(t*12))),mx=165,rays=.1))])
DU={'g79':48.166667,'g80':53.266667}[EPX];NN={'g79':'q_gs79','g80':'q_gs80'}[EPX]
if __name__=='__main__':render('x',RED,SS[EPX],CAP[EPX],f'/tmp/w/{NN}.mp4',f'/tmp/w/out_{EPX}p.mp4','THE GUITAR STORY 101',DU,stills=f'/tmp/w/st_{EPX}p.jpg' if ST else None)
