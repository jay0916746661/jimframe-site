"""剪貼風畫面：去背物件＋貼紙白邊＋彈跳、搖晃、網點底。給大字版型當插入鏡頭用。"""
from rv import *
_s={};CR8=tuple(int(x*255) for x in CRM[::-1]);PAP=(.93,.88,.79)
def bk(x,s=1.7):x=cl(x)-1;return 1+(s+1)*x**3+s*x**2
def spr(k,h,edge=9,flat=None):
    key=(k,h,edge,flat)
    if key in _s:return _s[key]
    z=cv2.imread(f'/tmp/w/seg/{k}.png',-1);ys,xs=np.where(z[:,:,3]>90);z=z[ys.min():ys.max()+1,xs.min():xs.max()+1]
    f=h/z.shape[0];z=cv2.resize(z,None,fx=f,fy=f,interpolation=3 if f<1 else 2);p=edge*3+30;z=cv2.copyMakeBorder(z,p,p,p,p,cv2.BORDER_CONSTANT)
    a=z[:,:,3].astype(np.float32)/255;c=z[:,:,:3].astype(np.float32)
    if flat:c[:]=np.array(flat[::-1])*255
    o=cv2.GaussianBlur(cv2.dilate((a>.35).astype(np.uint8)*255,cv2.getStructuringElement(2,(2*edge+1,)*2)),(0,0),1.6).astype(np.float32)/255 if edge else a
    sh=np.roll(cv2.GaussianBlur(o,(0,0),13),(20,12),(0,1))*.42
    rgb=c*a[...,None]+np.array(CR8,np.float32)*(o*(1-a))[...,None];A=o+a*(1-o) if edge else a;A=np.maximum(o,a);T=A+sh*(1-A)
    r=np.dstack([rgb,T]).astype(np.float32);_s[key]=r;return r
def put(F,k,cx,cy,h,rot=0,sc=1,al=1,edge=9,flat=None,flip=False):
    if sc<=.02 or al<=0:return
    m=spr(k,h,edge,flat);m=m[:,::-1] if flip else m;hh,ww=m.shape[:2];M=cv2.getRotationMatrix2D((ww/2,hh/2),rot,sc);R=math.hypot(ww,hh)*sc/2+4
    x0,y0,x1,y1=max(0,int(cx-R)),max(0,int(cy-R)),min(W,int(cx+R)),min(H,int(cy+R))
    if x1<=x0 or y1<=y0:return
    M[0,2]+=cx-ww/2-x0;M[1,2]+=cy-hh/2-y0;q=cv2.warpAffine(m,M,(x1-x0,y1-y0),flags=1)*al
    d=F[y0:y1,x0:x1,:3];d[:]=np.clip(q[:,:,:3]+d*(1-q[:,:,3:]),0,255).astype(np.uint8)
def paper(F,c,t=0,dots=.10,rays=0,dc=INK):
    bg(F,c);g=C(F);q=g.c
    if rays:
        for i in range(12):
            a=i*math.pi/6+t*.10;q.move_to(540,1000);q.line_to(540+2400*math.cos(a),1000+2400*math.sin(a));q.line_to(540+2400*math.cos(a+.26),1000+2400*math.sin(a+.26));q.close_path();g.col(CRM,rays);q.fill()
    if dots:
        for j in range(26):
            for i in range(16):
                y=1920-j*44;r=15*(1-j/26);x=i*72+(j%2)*36+(t*14)%72-36;g.dot(x,y,r,dc,dots)
    return g
def capbar(F):C(F).rect(96,1212,888,148,INK,.9,26)
def head(F,t,big,sub='',year='',c=INK,sc=INK,y=560,al=0,mx=190):
    g=C(F);L=big.split('\n');sz=min(mx,min(mx*930/max(1,g.tw(l,fam(l),mx)) for l in L))
    if year:g.rise(year,64,y-sz*1.02,84,(t-.02)/.4,c=c,fam=fam(year))
    by,sz=title(g,t,big,64,y,930,mx,c=c)
    if sub:g.tx(sub,66,by+76,44,sc,TM,a=ea((t-.35)/.35),mw=940)
    return g
def fin(fn,dk=False,name='THE GUITAR STORY 101'):
    def d(F,t,T,A):
        fn(F,t,T,A);g=C(F);w=g.tw(name,AN,30);g.rect(60,196,w+40,52,INK,.75,26);g.tx(name,80,233,30,CRM,AN)
    d.n=1;d.dk=dk;return d

RED=hx('#C4452D');TEAL=hx('#2F7F79')
def note(F,s):
    g=C(F);w=g.tw(s,TC,20);g.rect(40,1386,w+24,36,INK,.62,6);g.tx(s,52,1412,20,CRM,a=.9)
def objs(F,t,L,edge=9):
    for i,(k,x,y,h,r,d,m) in enumerate(L):
        p=cl((t-d)/.45)
        if p<=0:continue
        b=bk(p);dx={'L':-1,'R':1}.get(m,0)*900*(1-ea(p));dy={'U':1,'D':-1}.get(m,0)*1100*(1-ea(p))
        put(F,k,x+dx,y+dy+7*math.sin(t*2.1+i),h,r+2.6*math.sin(t*1.8+i*2),b if m=='pop' else 1,cl((t-d)*7),edge)
def shot(c,L=(),hd=None,nt='',pre=None,post=None,**kw):
    def d(F,t,T,A):
        paper(F,c,t,**kw)
        if pre:pre(F,t)
        objs(F,t,L)
        if hd:head(F,t,*hd[0],**hd[1])
        if post:post(F,t)
        capbar(F)
        if nt:note(F,nt)
    return fin(d)
def stamp(F,t,s,x,y,sz=104,rot=-.2,c=None):
    if t<0:return
    g=C(F);q=g.c;k=bk(t/.3);w=g.tw(s,BK,sz)/2+44;q.save();q.translate(x,y);q.rotate(rot);q.scale(2.4-1.4*k,2.4-1.4*k);g.rect(-w,-sz*.75,2*w,sz*1.4,CRM,.94,14);g.col(c or RED,1);q.set_line_width(9);q.rectangle(-w+10,-sz*.75+10,2*w-20,sz*1.4-20);q.stroke();g.tx(s,0,sz*.33,sz,c or RED,BK,al=.5);q.restore()
