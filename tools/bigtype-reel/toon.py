"""卡通鏡頭：平塗色塊＋粗墨線，一秒 12 格、線條會微微抖"""
from eps5 import *
import smp2
RED,TEAL,YEL=hx('#E2562B'),hx('#1E8A8F'),hx('#F2B632')
def st(t):return int(t*12)/12
def wob(p,k,a=3.2):
    r=np.random.default_rng(100+k%3);return [(x+r.normal(0,a),y+r.normal(0,a)) for x,y in p]
def path(q,p,close=True):
    n=len(p);q.new_path()
    if close:
        q.move_to(*[(p[-1][i]+p[0][i])/2 for i in(0,1)])
        for i in range(n):
            a,b=p[i],p[(i+1)%n];m=((a[0]+b[0])/2,(a[1]+b[1])/2);c=q.get_current_point();q.curve_to(c[0]+(a[0]-c[0])*2/3,c[1]+(a[1]-c[1])*2/3,m[0]+(a[0]-m[0])*2/3,m[1]+(a[1]-m[1])*2/3,*m)
        q.close_path()
    else:
        q.move_to(*p[0]);[q.line_to(*z) for z in p[1:]]
def shp(g,p,fill,k=0,lw=11,ln=INK,off=(9,-8),close=True,w=3.2):
    q=g.c;p=wob(p,k,w)
    if fill is not None:q.save();q.translate(*off);path(q,p,close);g.col(fill);q.fill();q.restore()
    if lw:path(q,p,close);g.col(ln);q.set_line_width(lw);q.set_line_join(1);q.set_line_cap(1);q.stroke()
def limb(g,p,c,w,k,ln=INK):
    p=wob(p,k,2.2);g.line(p,ln,w+16);g.line(p,c,w)
def oval(x,y,a,b,n=10):return [(x+a*M.cos(2*M.pi*i/n),y+b*M.sin(2*M.pi*i/n)) for i in range(n)]
def dots(g,x0,y0,x1,y1,c,s=34,r=6,a=.35):
    for j,y in enumerate(range(int(y0),int(y1),s)):
        for x in range(int(x0)+(j%2)*s//2,int(x1),s):g.dot(x,y,r,c,a)
SK=hx('#E9B98C')
def dancer(g,x,y,s,f,t,k,top,bot,skirt,amp=1):
    """x,y=腳底中心；f=朝向；大動作：膝蓋交替抬、手臂甩"""
    q=g.c;q.save();ph=t*9;b=abs(M.sin(ph))*26*amp;q.translate(x,y-b);q.scale(s*f,s)
    u=M.sin(ph);h=-300
    A_,B_=((-26,h),(-60-30*u,h+130),(-50-90*max(0,u),h+290-110*max(0,u))),((26,h),(70-30*u,h+130),(56+100*max(0,-u),h+290-120*max(0,-u)))
    for L in(A_,B_):
        limb(g,L,SK if skirt else bot,34,k);fx,fy=L[-1];shp(g,oval(fx+16,fy+8,38,19),INK,k,8,off=(0,0),w=1.5)
    arm=((-40,h-190),(-110,h-150+40*u),(-150,h-230-60*u));limb(g,arm,top,28,k);g.dot(*arm[-1],22,INK);g.dot(*arm[-1],15,SK)
    if skirt:shp(g,[(-52,h-90),(52,h-90),(130+18*u,h+70),(40,h+104),(-40,h+96),(-130+18*u,h+66)],bot,k,10)
    shp(g,[(-58,h-216),(58,h-216),(66,h-60),(54,h+16),(-54,h+16),(-66,h-60)],top,k,10)
    arm=((44,h-190),(118,h-150),(182,h-196));limb(g,arm,top,28,k);g.dot(*arm[-1],22,INK);g.dot(*arm[-1],15,SK)
    hd=(6+8*u,h-300);shp(g,oval(hd[0],hd[1],66,74),SK,k,10)
    if skirt:shp(g,[(hd[0]-76,hd[1]+40),(hd[0]-88,hd[1]-40),(hd[0]-30,hd[1]-104),(hd[0]+56,hd[1]-84),(hd[0]+66,hd[1]-34),(hd[0]-10,hd[1]-40),(hd[0]-46,hd[1]+20),(hd[0]-110-20*u,hd[1]+70)],INK,k,6,off=(0,0))
    else:shp(g,[(hd[0]-70,hd[1]-10),(hd[0]-60,hd[1]-86),(hd[0]+30,hd[1]-104),(hd[0]+78,hd[1]-60),(hd[0]+20,hd[1]-48),(hd[0]-44,hd[1]-20)],INK,k,6,off=(0,0))
    g.dot(hd[0]+22,hd[1]-6,8,INK);g.dot(hd[0]+50,hd[1]-6,8,INK);q.new_path();q.arc(hd[0]+34,hd[1]+18,22,.15,M.pi-.15);g.col(INK);q.set_line_width(8);q.stroke();q.restore()
def pair(g,x,y,s,t,k,amp=1):
    dancer(g,x-180*s,y,s,1,t,k,TEAL,hx('#2B3A55'),False,amp);dancer(g,x+180*s,y,s,-1,t+.17,k,RED,YEL,True,amp)
    g.line([(x-14*s,y-500*s),(x+14*s,y-500*s)],INK,20*s)
def zig(g,x,y,k,c,s=1):
    j=(-1)**k;g.line([(x,y),(x+26*s*j,y-34*s),(x-6*s*j,y-62*s),(x+24*s*j,y-100*s)],c,11)
def dance1(word,sub,shake=1):
    def fn(g,t,T,A):
        t=st(t);k=int(t*12);r=np.random.default_rng(k)
        dots(g,-140,620,1220,1500,INK,40,7,.16);sz=min(250,250*950/max(1,g.tw(word,fam(word),250)));x=64
        for i,ch in enumerate(word):
            p=ea((t-.04*i)/.16);w=g.tw(ch,fam(word),sz);g.tx(ch,x+r.normal(0,5*shake),410+r.normal(0,7*shake)+60*(1-p),sz,INK,fam(word),a=p);x+=w
        g.tx(sub,66,505,58,CRM,BK,a=ea((t-.25)/.25));g.rect(-140,1392,1360,14,INK)
        pair(g,540,1384,1.12,t,k,1);[zig(g,x,y,k+i,CRM) for i,(x,y) in enumerate(((110,900),(960,860),(90,1180),(985,1160)))]
    return fn
def bub(g,x,y,w,h,c,k,tail,a):
    if a<=0:return
    q=g.c;q.save();q.translate(x+w/2,y+h/2);q.scale(a,a);q.translate(-x-w/2,-y-h/2);tx,ty=tail
    shp(g,[(x,y),(x+w/2,y-14),(x+w,y),(x+w+12,y+h/2),(x+w,y+h),(x+w/2,y+h+12),(x,y+h),(x-12,y+h/2)],c,k,11);g.line(wob([(x+w*.42,y+h),(tx,ty),(x+w*.6,y+h)],k,1),INK,11);q.new_path();q.move_to(x+w*.43,y+h-10);q.line_to(tx+4,ty-16);q.line_to(x+w*.6,y+h-10);q.close_path();g.col(c);q.fill();q.restore()
def talk(g,t,T,A):
    t=st(t);k=int(t*12);title(g,t,'兩種唸法',64,400,950,210);z=ea((t-.1)/.2);z2=ea((t-1.9)/.2)
    bub(g,64,500,600,270,YEL,k,(230,880),z);bub(g,400,860,616,270,TEAL,k,(850,1240),z2)
    if z>.9:g.tx('日文',100,570,48,INK,BK);g.tx('jiruba',380,725,140,INK,AN,al=.5)
    if z2>.9:g.tx('台語',436,930,48,CRM,BK);g.tx('ji-lú-bah',716,1088,136,CRM,AN,al=.5)
    for x,y,c,h,a in((190,985,RED,INK,z),(850,1350,CRM,hx('#8A8178'),z2)):
        if a>.05:shp(g,oval(x,y,74,82),SK,k,10);shp(g,[(x-80,y),(x-70,y-90),(x+20,y-112),(x+80,y-60),(x+20,y-50),(x-50,y-20)],h,k,8,off=(0,0));g.dot(x+14,y-4,8,INK);g.dot(x+44,y-4,8,INK);o=6+16*abs(M.sin(t*14));shp(g,oval(x+30,y+36,18,o,8),INK,k,3,off=(0,0),w=.6)
def body(g,k,c,x=540,y=1080,s=1.15,neck=True,bd=True,ny=0):
    q=g.c;q.save();q.translate(x,y);q.scale(s,s)
    if bd:
        shp(g,[(-60,-210),(-190,-230),(-236,-120),(-176,-10),(-236,110),(-210,270),(0,316),(210,270),(236,110),(180,0),(214,-96),(196,-150),(120,-150),(66,-40)],c,k,13)
        shp(g,[(-60,150),(60,150),(60,196),(-60,196)],CRM,k,7,off=(0,0),w=1.2)
    if neck:
        q.translate(0,ny);shp(g,[(-34,-60),(-32,-560),(32,-560),(34,-60)],hx('#8A5A34'),k,11,off=(4,-3),w=1.4);[g.rect(-30,-110-i*62,60,6,CRM,.9) for i in range(8)]
        shp(g,[(-40,-560),(-56,-640),(-20,-720),(44,-700),(46,-560)],hx('#C98B4E'),k,11,w=1.6);[g.dot(-62,-590-i*36,11,INK) for i in range(3)];[g.dot(62,-590-i*36,11,INK) for i in range(3)]
    if bd and neck and not ny:[g.line([(-20+i*8,-600),(-20+i*8,160)],INK,2.4,.75) for i in range(6)]
    q.restore()
MP=[(-150,-150),(-170,60),(-150,190),(-60,250),(70,250),(160,180),(165,60),(140,-95)]
def gx(p,x=540,y=1080,s=1.15):return x+p[0]*s,y+p[1]*s
def mir(g,x,y,r,k,t):shp(g,oval(x,y,r,r),hx('#CFE6EA'),k,9,off=(0,0),w=1.5);a=(t*2)%1;g.line([(x-r*.5,y+r*.1),(x+r*.1,y-r*.5)],hx('#FFFFFF'),9)
def mirrors(g,t,T,A):
    t=st(t);k=int(t*12);title(g,t,'黏上八面圓鏡',64,400,950,190,INK);body(g,k,YEL,600,1110,.9)
    for i,p in enumerate(MP):
        z=ea((t-1.7-i*.22)/.14)
        if z>0:x,y=gx(p,600,1110,.9);mir(g,x,y,38*(1.35-.35*z),k+i,t)
        if 0<z<1:[g.line([(x+70*M.cos(a),y+70*M.sin(a)),(x+100*M.cos(a),y+100*M.sin(a))],INK,8) for a in np.linspace(0,6,7)]
    g.tx('1967.2',64,560,110,INK,AN,a=ea((t-.2)/.2))
def dragonp(p,x,y,s):
    return [(x+s*(-150+j*300/40),y+s*(70*M.sin(j/40*M.pi*2.6+.4)+j*1.4-20)) for j in range(int(40*p)+1)]
def paint(g,t,T,A):
    t=st(t);k=int(t*12);title(g,t,'拆掉' if t<1.95 else('磨掉舊漆' if t<3.2 else '自己畫'),64,400,950,220);sand=cl((t-2)/1.1);c=tuple(np.array(YEL)*(1-sand)+np.array(hx('#D8B27C'))*sand);x0,y0,s=540,1110,.9;body(g,k,c,x0,y0,s)
    for i,p in enumerate(MP):
        u=cl((t-.45-i*.13)/.5);x,y=gx(p,x0,y0,s);v=(-1 if p[0]<0 else 1)*520*u
        if u<1 and y-260*u+900*u*u<1440:mir(g,x+v,y-260*u+900*u*u,38,k+i,t)
    if 1.95<t<3.2:
        a=x0+170*M.sin(t*13);b=y0+60+60*M.sin(t*3);shp(g,[(a-80,b-40),(a+80,b-40),(a+80,b+40),(a-80,b+40)],RED,k,10);r=np.random.default_rng(k);[g.dot(a+r.normal(0,150),b+70+abs(r.normal(0,70)),7,CRM) for _ in range(16)]
    p=cl((t-3.2)/1.0)
    if p>0:
        d=dragonp(p,x0,y0+30,1.0);g.line(d,INK,58);g.line(d,TEAL,40);[g.line([(a,b-22),(a+12,b-48),(a+24,b-20)],RED,11) for a,b in d[3::5]];hx_,hy=d[-1]
        if p>=1:shp(g,[(hx_-30,hy-44),(hx_+50,hy-40),(hx_+78,hy+4),(hx_+20,hy+40),(hx_-34,hy+30)],TEAL,k,9,off=(0,0));g.dot(hx_+16,hy-14,12,CRM);g.dot(hx_+19,hy-14,6,INK);[g.line([(hx_-10,hy-40),(hx_-34,hy-86)],INK,10)]
        else:g.line([(hx_+20,hy-20),(hx_+190,hy-260)],INK,34);g.line([(hx_+34,hy-40),(hx_+186,hy-254)],YEL,20);shp(g,oval(hx_+10,hy-6,28,34),TEAL,k,8,off=(0,0))
def cover(g,t,T,A):
    t=st(t);k=int(t*12);title(g,t,'好心的驚喜' if t<2.9 else '重新漆一遍',64,400,950,180,INK);x0,y0,s=540,1110,.9;body(g,k,hx('#D8B27C'),x0,y0,s);d=dragonp(1,x0,y0+30,1.0);g.line(d,INK,58);g.line(d,TEAL,40);u=cl((t-2.6)/1.6);q=g.c
    yy=y0-270+580*u
    if u>0:q.save();q.rectangle(0,0,1200,yy);q.clip();body(g,k,hx('#B9B2A6'),x0,y0,s);q.restore()
    xx=x0+130*M.sin(t*11)*(u>0)*(u<1);yy=max(yy,y0-270)
    if u<1:g.line([(xx+150,yy),(xx+230,yy-20),(xx+230,yy-250)],INK,20);shp(g,[(xx-150,yy-46),(xx+150,yy-46),(xx+150,yy+46),(xx-150,yy+46)],hx('#B9B2A6'),k,12)
def neckonly(g,t,T,A):
    t=st(t);k=int(t*12);title(g,t,'只剩琴頸',64,400,950,210);u=io((t-.9)/.6);q=g.c
    q.save();q.translate(190*u,50*u);q.translate(540,1110);q.rotate(.22*u);q.translate(-540,-1110);body(g,k,hx('#B9B2A6'),540,1110,.9,neck=False);q.restore();body(g,k,YEL,540-250*u,1110+150*u,.9,bd=False,ny=-1)
def drum(g,t,T,A):
    t=st(t);k=int(t*12);title(g,t,'鼓聲很大',64,400,950,230,INK);h=abs(M.sin(t*11));o=1+.05*h
    for i in range(3):r=330+i*95+70*((t*3)%1);g.ring(540,1130,r,CRM,12,a=.75-.22*i)
    dots(g,-140,600,1220,1500,INK,40,7,.14);shp(g,[(260,1010),(540,1050),(820,1010),(800,1290),(540,1350),(280,1290)],RED,k,14);shp(g,oval(540,1010,290*o,86),CRM,k,13,off=(0,0));[g.line([(300+i*96,1062+22*M.sin(i*.65)),(312+i*92,1290+20*M.sin(i*.65))],INK,9) for i in range(6)]
    for f,u in((-1,M.sin(t*11)),(1,-M.sin(t*11))):
        a=(540+f*430,720-110*u);b=(540+f*95,985-150*max(0,u));limb(g,[a,b],YEL,22,k);g.dot(*b,28,INK);g.dot(*b,19,YEL)
        if u<.1:[g.line([(b[0]+50*M.cos(z),b[1]-60+50*M.sin(z)),(b[0]+105*M.cos(z),b[1]-60+105*M.sin(z))],INK,10) for z in(-2.4,-1.57,-.7)]
def improv(g,t,T,A):
    t=st(t);k=int(t*12);title(g,t,'一路即興',64,400,950,230);n=int(90*cl(t/1.3));p=[(90+j*9.2,1080+150*M.sin(j/7.5)+90*M.sin(j/2.9)*M.sin(j/13)) for j in range(n+1)]
    if n>1:p=wob(p,k,2);g.line(p,INK,44);g.line(p,RED,26)
    for i,j in enumerate(range(8,90,14)):
        if j<n:x,y=90+j*9.2,1080+150*M.sin(j/7.5)-120-20*(k%2);shp(g,oval(x,y,42,32),[YEL,CRM,TEAL][i%3],k,8);g.line([(x+40,y),(x+40,y-120),(x+84,y-92)],CRM,11)
def five(g,t,T,A):
    t=st(t);k=int(t*12);title(g,t,'五張剛好有',64,400,950,190,INK)
    for i,(w,d,c) in enumerate((('小號',.75,YEL),('鋼琴',1.5,CRM),('鼓',2.2,RED),('薩克斯風',2.6,TEAL),('人聲',3.45,CRM))):
        z=ea((t-d)/.16);y=560+i*176;j=(-1)**i*2
        if z>0:
            x1=64+952*z;shp(g,[(64,y+j),(300,y-6),(x1,y-j),(x1+6,y+74),(x1,y+148+j),(300,y+154),(64,y+148-j),(58,y+74)],c,k+i,11);g.tx(w,300,y+112,104,INK,BK,a=z)
            q=g.c;q.save();q.translate(180,y+74);q.scale(.9,.9);b=1+.08*M.sin(t*10+i);q.scale(b,b)
            if i==0:g.line([(-70,0),(40,0)],INK,18);shp(g,[(30,-10),(70,-44),(70,44),(30,10)],INK,k,6,off=(0,0));[g.rect(-40+a*24,-34,12,34,INK) for a in range(3)]
            if i==1:keys(g,-74,-46,37,92,4,A=INK);g.box(-76,-48,150,96,INK,8)
            if i==2:shp(g,[(-60,-20),(60,-20),(54,44),(-54,44)],INK,k,6,off=(0,0));shp(g,oval(0,-20,62,20),CRM,k,8,off=(0,0))
            if i==3:g.line([(-50,-48),(-26,-52),(0,24),(26,44),(50,20),(54,-10)],INK,26)
            if i==4:shp(g,oval(0,-22,30,36),INK,k,6,off=(0,0));g.line([(0,14),(0,52)],INK,12);g.line([(-28,54),(28,54)],INK,12)
            q.restore()
def printed(big,sub):
    S=smp2.G(smp2.poster,0);kk={}
    def d(F,t,T,A):
        k=int(t*12)
        if kk.get('k')!=k:p=(k/12)/T;p=p*p*(3-2*p);kk['k']=k;kk['f']=cv2.cvtColor(np.clip(smp2.poster(smp2.crop(k/12,p),k),0,255).astype(np.uint8),cv2.COLOR_BGR2BGRA)
        F[:]=kk['f'];q=smp2.C(F);q.grad(0,H,0,H*.3,.85,0);by,s=title(q,t+1,big,64,1000,950,200);q.rect(66,by+36,150,12,A);q.tx(sub,66,by+112,44,CRM,TM,mw=940);cred(q,'AI 動畫示意（Gemini）',1412)
    return d
