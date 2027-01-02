"""番外篇場景。f(s,t,T)->BGR float32"""
import sys,os,json
from sc4 import *; from sc4 import _xy; from sc3 import _ball,_noise
GOLD=np.array([90,190,255.]); ICE=np.array([255,205,150.]); GREY=np.array([150,145,140.])
def _sph(n,seed=1): r=np.random.default_rng(seed); q=r.normal(0,1,(n,3)); return q/np.linalg.norm(q,axis=1,keepdims=True)
def _rot(a,ax=1):
    c,q=math.cos(a),math.sin(a); return np.array([[c,0,q],[0,1,0],[-q,0,c]]) if ax==1 else np.array([[1,0,0],[0,c,-q],[0,q,c]]) if ax==0 else np.array([[c,-q,0],[q,c,0],[0,0,1]])
def tele(s,t,T,at=.46):
    """左邊的狀態（條紋方向）毀掉，普通訊息飛過去，右邊變成同一個狀態"""
    if not hasattr(s,'_te'): s._te=(_sph(15000,3),np.random.default_rng(6).normal(0,1,(15000,3)),np.random.default_rng(9).uniform(0,1,15000))
    Q,J,R=s._te; u=t/T; ax=np.array([.45,.80,.40]); ax/=np.linalg.norm(ax); D=2.15 if not s.V else 1.75; off=np.array([D,0,0]) if not s.V else np.array([0,D*.92,0]); cx,cy=ctr(s,.5,.43,.40); ro=_rot(t*.5); br=ease((u-at)/.22); go=np.clip((u-at-.08)/.24,0,1); on=ease((u-at-.32)/.12)
    band=np.clip(np.cos((Q@ax)*13)*2.2,-.9,1)*.5+.5; lit=np.clip(Q@np.array([-.5,.6,-.62]),0,1)*.9+.18
    A=Q@ro.T*(1+br*(.25+1.9*R[:,None]))+J*br*.35; A=A*(1)-off; c1=(GOLD*(.10+1.5*band)[:,None])*lit[:,None]*(1-br)[...,None]**1.2 if np.ndim(br) else GOLD*((.10+1.5*band)*lit*(1-br)**1.3)[:,None]
    jit=.5+.5*np.sin(R*50+t*9*(1+R)); bb=band*on+(1-on)*(.25+.35*jit); col=GREY*(1-on)+GOLD*on; B=Q@ro.T+off; c2=col*((.10+1.5*bb)*lit)[:,None]*(.55+.45*on+1.1*math.exp(-((u-at-.36)/.035)**2))
    n=2600; w=np.linspace(-1,1,n); e=(1-ease((u-at-.30)/.15))*.9; am=.26*(1-w*w)**.5; S=[];C=[]
    for k in(0,1): ph=w*16-t*4+k*math.pi; p=np.stack([w,0*w,0*w],1)*(D-1.05) if not s.V else np.stack([0*w,w,0*w],1)*(D*.92-1.02); p=p+(np.stack([0*w,am*np.sin(ph),am*np.cos(ph)],1) if not s.V else np.stack([am*np.sin(ph),0*w,am*np.cos(ph)],1)); S.append(p); C.append(np.tile(ICE*.8*e,(n,1))*(.5+.5*np.cos(ph))[:,None])
    im=dark(s)+pts(s,np.vstack([A,B]+S),np.vstack([c1,c2]+C),.0,.12,6.1 if not s.V else 7.3,cx,cy,gain=.62,b1=1.1,b2=7)
    if 0<go<1:
        q=-1+2*go; p=(off*q)[None]; x,y,z=cam3(p,s,0,.12,6.1 if not s.V else 7.3,44,cx,cy); xx,yy=_xy(s); r=np.hypot(xx-x[0],yy-y[0])/min(s.W,s.H); im+=(np.exp(-(r/.006)**2)*420+60*np.exp(-(r/.03)**1.2))[...,None]*np.array([1,.97,.92],np.float32)
    return np.clip(im,0,300)
def both(s,t,T,at=.60):
    """七千顆點的小團，同時在兩個位置；空氣撞上來之後只剩一個"""
    if not hasattr(s,'_bo'): r=np.random.default_rng(7); q=_sph(7000,8)*r.uniform(0,1,(7000,1))**(1/3)*(1+.10*np.sin(_sph(7000,8)[:,:1]*9)); s._bo=(q,r.uniform(0,1,7000),r.uniform(-1,1,(420,3)),r.uniform(0,1,420))
    P,b,A,Ab=s._bo; u=t/T; cx,cy=ctr(s,.5,.43,.40); sep=ease(u/.30)*1.55; co=ease((u-at-.14)/.10); ro=_rot(t*.45)@_rot(.3,0); Q=P@ro.T; L=np.clip(Q@np.array([-.5,.6,-.62])*.6+.5,.08,1); fl=.5+.5*np.sin(t*3.1+b*6.28); d=np.array([1.,0,0]) if not s.V else np.array([0,1.,0]); k1=(.55+.18*fl)*(1-co)+1.25*co; k2=(.55+.18*(1-fl))*(1-co)
    g=np.array([225,200,165.]); pos=np.vstack([Q-d*sep,Q+d*sep]); col=np.vstack([g*(k1*L)[:,None],g*(k2*L)[:,None]]); n=5200; w=np.random.default_rng(2).uniform(-1,1,(n,3)); ww=w*np.array([1.5,1.0,1.]) if not s.V else w*np.array([1.0,1.5,1.]); fr=(.5+.5*np.cos((ww@d)*17-t*2.0))**3*np.exp(-(ww@d)**2*1.1)*(1-co)*ease(u/.35); pos=np.vstack([pos,ww]); col=np.vstack([col,ICE*(fr*.5)[:,None]])
    ta=np.clip((u-at)/.14,-1,2.6)
    if ta>-1+1e-6: a=A*np.array([3.2,2.2,1.5]); a=a+np.array([0,0,0]); x0=np.stack([-5+ (ta+1)*3.4*(.7+.6*Ab)+a[:,0]*.5,a[:,1],a[:,2]],1); 
    if ta>-1+1e-6:
        for j in range(8): pos=np.vstack([pos,x0-np.array([j*.035,0,0])]); col=np.vstack([col,np.tile(np.array([200,200,205.])*(1-j/8)*1.1,(len(x0),1))])
    return np.clip(dark(s)+pts(s,pos,col,.0,.10,6.3 if not s.V else 7.2,cx,cy,gain=1.0,b1=1.0,b2=7),0,300)
def bec(s,t,T,at=.55):
    """原子速度的分布：溫度降下來，中間突然長出一根尖峰"""
    cx,cy=ctr(s,.52,.58,.49); u=np.clip(t/(T*.86),0,1); n=300; g=np.linspace(-3.2,3.2,n); X,Z=np.meshgrid(g,g); r2=X*X+Z*Z; w=1.55-.75*ease(u/.8); th=np.exp(-r2/(2*w*w))*(.95/w**.6); pk=ease((u-at)/.34); sp=np.exp(-(X**2/(2*.17**2)+Z**2/(2*.23**2)))*2.9*pk; ns=.018*_noise(X*6+t*.6,Z*6,2)*th; Y=th*(1-.45*pk)+sp+ns
    P=np.stack([X,Y-.9,Z],-1).reshape(-1,3); h=np.clip(Y/2.6,0,1).ravel(); c=np.stack([150+105*h**.5-20*h,60+190*h**.62,28+225*np.clip(h*1.5-.22,0,1)],1); gx=(np.arange(n)%6==0); ln=(gx[None,:]|gx[:,None]).ravel(); c=c*np.where(ln,1.0,.30)[:,None]*(.16+1.5*h**.55)[:,None]; ed=np.clip((3.2-np.sqrt(r2))/.7,0,1).ravel(); c=c*ed[:,None]
    return np.clip(dark(s)+pts(s,P,c,.5+t*.10,.42,6.7 if not s.V else 8.6,cx,cy,gain=.62,b1=1.1,b2=8),0,300)
def ghost(s,t,T):
    """細線直直穿過一顆行星，沒有一條轉彎"""
    W,H=s.W,s.H; cx,cy=ctr(s,.56,.44,.40); R=min(W,H)*(.30 if s.V else .31); im=dark(s); r=np.random.default_rng(5)
    st=r.uniform(0,1,(900,2)); st2=cv2.resize(np.zeros((1,1),np.float32),(W,H)); st2[(st[:,0]*(H-1)).astype(int),(st[:,1]*(W-1)).astype(int)]=r.uniform(30,170,900); im+=cv2.GaussianBlur(st2,(0,0),.8)[...,None]*1.3
    _ball(im,s,W*cx,H*cy,R,0,t*.10,(150,112,74),seed=3); xx,yy=_xy(s); rr=np.hypot(xx-W*cx,yy-H*cy)/R; im+=(np.exp(-np.abs(rr-1)/.03)*(rr>1)*60)[...,None]*np.array([1,.75,.45],np.float32)
    L=np.zeros((H,W,3),np.uint8); n=300; y=r.uniform(-.1,1.1,n)*H*1.2; v=r.uniform(.8,1.5,n); ln=r.uniform(.07,.20,n)*W*(1.6 if s.V else 1); ph=r.uniform(0,1,n); b=r.uniform(.25,1,n)**1.5; sl=.20
    for i in range(n):
        x=((ph[i]+t*v[i]*.55)%1.0)*(W+2*ln[i])-ln[i]; y0=y[i]-H*.1; p0=(int((x-ln[i])*8),int((y0+(x-ln[i])*sl-W*sl*.5)*8)); p1=(int(x*8),int((y0+x*sl-W*sl*.5)*8)); c=tuple(float(q*b[i]) for q in(255,214,160)); cv2.line(L,p0,p1,tuple(q*.45 for q in c),2,cv2.LINE_AA,3); cv2.line(L,((p0[0]+p1[0]*3)//4,(p0[1]+p1[1]*3)//4),p1,c,3,cv2.LINE_AA,3)
    G=L.astype(np.float32); return np.clip(im+G*.85+cv2.GaussianBlur(G,(0,0),7)*.9,0,300)
def sym(s,t,T):
    """擺：動能和位能互換，總和一直不變（白底）"""
    W,H=s.W,s.H; im=Image.new('RGB',(W,H),(242,242,244)); d=ImageDraw.Draw(im); ink=(30,31,34); th0=.95; w=2.5
    a=th0*math.cos(w*t); pe=(1-math.cos(a))/(1-math.cos(th0)); ke=1-pe; px,py,l=(W*.5,H*.13,H*.26) if s.V else (W*.31,H*.12,H*.46); R=46 if s.V else 44
    for k in range(9,0,-1): b=th0*math.cos(w*(t-k*.035)); x,y=px+l*math.sin(b),py+l*math.cos(b); g=int(242-10*(10-k)*.55); d.ellipse([x-R,y-R,x+R,y+R],fill=(g,g,g+2))
    x,y=px+l*math.sin(a),py+l*math.cos(a); d.line([px,py,x,y],fill=(120,122,128),width=5); d.ellipse([px-9,py-9,px+9,py+9],fill=ink)
    for k in range(R,0,-2): q=1-k/R; c=int(34+150*q**2.2); d.ellipse([x-k-q*14,y-k-q*16,x+k-q*14,y+k-q*16],fill=(c,c,c+4))
    hh=H*.20 if s.V else H*.40; yb=H*.70 if s.V else H*.66; bw=150; X=[W*.25,W*.5,W*.75] if s.V else [W*.58,W*.71,W*.84]; f=font(MED,40)
    for xx,v,nm,c in zip(X,(ke,pe,1),('動的能量','高度的能量','加起來'),((40,110,200),(214,60,48),(30,31,34))):
        d.rounded_rectangle([xx-bw/2,yb-hh,xx+bw/2,yb],26,fill=(226,227,231)); hv=max(26,hh*v)
        if nm!='加起來': d.rounded_rectangle([xx-bw/2,yb-hv,xx+bw/2,yb],26,fill=c)
        else: d.rounded_rectangle([xx-bw/2,yb-hh,xx+bw/2,yb],26,fill=(40,110,200)); m=max(30,hh*pe); d.rounded_rectangle([xx-bw/2,yb-hh,xx+bw/2,yb-hh+m],26,fill=(214,60,48))
        d.text((xx,yb+24),nm,font=f,fill=(72,74,80),anchor='mt')
    return np.asarray(im).astype(np.float32)[...,::-1].copy()
_land=None
def land():
    """世界海岸線（Natural Earth，公有領域）"""
    global _land
    if _land is None:
        J=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'land-110m.json'))); k=J['transform']; o=[]
        for a in J['arcs']: q=np.cumsum(np.array(a),0)*k['scale']+k['translate']; n=max(2,int(np.abs(np.diff(q,axis=0)).max()*2+2)); o.append(np.concatenate([np.linspace(q[i],q[i+1],max(2,int(np.hypot(*(q[i+1]-q[i]))*3)+2)) for i in range(len(q)-1) if abs(q[i+1][0]-q[i][0])<100] or [q[:1]]))
        _land=np.concatenate(o)
    return _land
def _ll(lon,lat,R=1.): lo,la=np.radians(lon),np.radians(lat); return np.stack([R*np.cos(la)*np.sin(lo),R*np.sin(la),-R*np.cos(la)*np.cos(lo)],-1)
def fly(s,t,T,way=1):
    """地球轉著，飛機繞一圈；旁邊是跟地面差多少奈秒。way 1 往東、-1 往西"""
    cx,cy=ctr(s,.36,.44,.33); u=ease(t/(T*.88)); R=1.9; yaw=-(-77+way*360*u)*math.pi/180+way*.35; E=land(); P=[_ll(E[:,0],E[:,1],R)]; C=[np.tile([215,190,160.],(len(E),1))*.95]
    for la in (-60,-30,30,60): q=np.linspace(-180,180,900); P.append(_ll(q,0*q+la,R)); C.append(np.tile([95,72,50.],(900,1))*.20)
    for lo in range(-180,180,30): q=np.linspace(-85,85,500); P.append(_ll(0*q+lo,q,R)); C.append(np.tile([95,72,50.],(500,1))*.34)
    n=4200; q=np.linspace(0,1,n); m=q<=u; lo=-77+way*360*q; la=38*np.cos(q*6.283)*.5+20+6*np.sin(q*19); tr=_ll(lo,la,R*1.06); c=np.array([90,175,255.]) if way>0 else np.array([255,200,120.]); P.append(tr[m]); C.append(np.tile(c*1.5,(m.sum(),1))*(.25+.75*np.clip(1-(u-q[m])/.35,0,1))[:,None])
    hd=_ll(np.array([-77+way*360*u]),np.array([38*math.cos(u*6.283)*.5+20+6*math.sin(u*19)]),R*1.06); P=np.vstack(P); C=np.vstack(C); ro=_rot(0); D=8.2 if not s.V else 9.4; x,y,z=cam3(P,s,yaw,.30,D,44,cx,cy); zc=D; fr=np.clip((zc+.35-z)/.5,.10,1); im=dark(s); xx,yy=_xy(s); x0,y0,_=cam3(np.zeros((1,3)),s,yaw,.30,D,44,cx,cy); x1,y1,_=cam3(np.array([[0,R,0.]]),s,yaw,0,D,44,cx,cy); rp=abs(y1[0]-y0[0])*1.02; rr=np.hypot(xx-x0[0],yy-y0[0])/rp; nx,ny=(xx-x0[0])/rp,(yy-y0[0])/rp; L=np.clip(-.6*nx-.5*ny+.6*np.sqrt(np.clip(1-rr**2,0,1)),0,1); im+=((rr<1)*(8+46*L))[...,None]*np.array([1.25,.80,.50],np.float32)+(np.exp(-np.abs(rr-1)/.05)*(rr>=1)*42)[...,None]*np.array([1.2,.8,.45],np.float32); im+=pts(s,P,C*fr[:,None],yaw,.30,D,cx,cy,gain=.62,b1=.9,b2=6)
    hx,hy,hz=cam3(hd,s,yaw,.30,D,44,cx,cy); r=np.hypot(xx-hx[0],yy-hy[0])/min(s.W,s.H); im+=(np.exp(-(r/.006)**2)*420+70*np.exp(-(r/.028)**1.2))[...,None]*np.array([1,.97,.94],np.float32)*(1 if hz[0]<D+.3 else .25)
    v=int(round((59 if way>0 else 273)*u)); X,Y=(s.W*.5,s.H*.625) if s.V else (s.W*.765,s.H*.40); s.grad(im,('慢 ' if way>0 else '快 ')+f'{v}',(F+'noto/NotoSansCJK-Bold.ttc',3),150 if s.V else 168,((255,255,255),(150,158,168)),X,Y); s.grad(im,'奈秒',(F+'noto/NotoSansCJK-Medium.ttc',3),48,((170,178,188),(170,178,188)),X,Y+(118 if s.V else 132)); s.grad(im,'往東' if way>0 else '往西',(F+'noto/NotoSansCJK-Medium.ttc',3),44,((170,178,188),(170,178,188)),X,Y-(118 if s.V else 138)); return np.clip(im,0,300)
_lz=None
def _lor():
    """羅倫茲 1963 年的三條方程式，兩個起點只差 0.000127"""
    global _lz
    if _lz is None:
        f=lambda p:np.stack([10*(p[:,1]-p[:,0]),p[:,0]*(28-p[:,2])-p[:,1],p[:,0]*p[:,1]-8/3*p[:,2]],1); p=np.array([[1.,1.,20.]]*2); h=.004
        for _ in range(1500): k1=f(p);k2=f(p+h/2*k1);k3=f(p+h/2*k2);k4=f(p+h*k3);p=p+h/6*(k1+2*k2+2*k3+k4)
        p[1]=p[0]; p[0,0]+=.000127; o=[]
        for _ in range(16000): k1=f(p);k2=f(p+h/2*k1);k3=f(p+h/2*k2);k4=f(p+h*k3);p=p+h/6*(k1+2*k2+2*k3+k4); o.append(p.copy())
        _lz=np.array(o)
    return _lz
def lorenz(s,t,T):
    """兩條線：一開始疊在一起，後來各走各的，形狀像翅膀"""
    Z=_lor(); cx,cy=ctr(s,.5,.44,.41); k=int(1700+t*1000); k=min(k,len(Z)-1); i0=max(0,k-7000); q=np.arange(i0,k); im=dark(s); P=[];C=[]
    for j,c in((0,np.array([90,180,255.])),(1,np.array([255,190,110.]))):
        p=Z[q,j]; a=np.linspace(0,1,len(q)+3)[1:-2]; P0=np.stack([p[:,0]*.125,(p[:,2]-25)*.115,p[:,1]*.11],1); m=np.stack([P0[:-1]*(1-w)+P0[1:]*w for w in(0,.33,.66)],1).reshape(-1,3); P.append(m); C.append(np.repeat(c*(.10+.9*a[:-1,None]**3),3,0))
    D=7.7 if not s.V else 8.8; yw=.35+t*.16; im+=pts(s,np.vstack(P),np.vstack(C),yw,.10,D,cx,cy,gain=.42,b1=1.2,b2=8); xx,yy=_xy(s)
    for j,c in((0,(.45,.8,1.)),(1,(1.,.82,.55))): p=Z[k-1,j]; x,y,z=cam3(np.array([[p[0]*.125,(p[2]-25)*.115,p[1]*.11]]),s,yw,.10,D,44,cx,cy); r=np.hypot(xx-x[0],yy-y[0])/min(s.W,s.H); im+=(np.exp(-(r/.006)**2)*380+60*np.exp(-(r/.025)**1.2))[...,None]*np.array(c,np.float32)
    return np.clip(im,0,300)
def two(s,t,T):
    """白底圖：兩條預報，後來完全分開"""
    W,H=s.W,s.H; im=Image.new('RGB',(W,H),(242,242,244)); d=ImageDraw.Draw(im); Z=_lor()[0:6000:6,:,0]; n=len(Z); u=np.clip(t/(T*.84),0,1); m=max(3,int(n*u)); x0,x1=(W*.08,W*.92) if s.V else (W*.10,W*.90); yc=H*.40 if s.V else H*.47; am=H*.0062 if s.V else H*.0125; xs=np.linspace(x0,x1,n); d.line([x0,yc,x1,yc],fill=(206,208,213),width=2); f=font((F+'inter/InterDisplay-SemiBold.otf',0),58 if s.V else 54)
    for j,c,nm,yy in((1,(214,60,48),'0.506',0),(0,(40,110,200),'0.506127',1)):
        d.line([(xs[i],yc-am*Z[i,j]) for i in range(m)],fill=c,width=8,joint='curve'); x,y=xs[m-1],yc-am*Z[m-1,j]; d.ellipse([x-13,y-13,x+13,y+13],fill=c); X=W*.10 if s.V else W*.10+yy*420; Y=(H*.155+yy*84) if s.V else H*.10; d.ellipse([X,Y+18,X+28,Y+46],fill=c); d.text((X+46,Y),nm,font=f,fill=c)
    return np.asarray(im).astype(np.float32)[...,::-1].copy()
def bubble(s,t,T,at=.20):
    """從一顆小小的電波泡泡往外拉，直到看見整個銀河"""
    if not hasattr(s,'_gx'):
        r=np.random.default_rng(14); n=90000; R=r.gamma(2.0,1.15,n); R=np.where(R>7.5,r.uniform(0,7.5,n),R); arm=r.integers(0,4,n)*math.pi/2; th=arm+np.log(np.maximum(R,.25))*3.1+r.normal(0,.30+.10*r.uniform(0,1,n),n)*(1+.7/np.maximum(R,.4)); bar=r.uniform(0,1,n)<.16; Rb=np.abs(r.normal(0,.55,n)); R=np.where(bar,Rb,R); th=np.where(bar,r.uniform(0,6.283,n),th); y=r.normal(0,.05,n)+np.where(bar,r.normal(0,.28,n),0); P=np.stack([R*np.cos(th),y,R*np.sin(th)],1); w=np.clip(1-R/3.2,0,1)[:,None]; c=(np.array([255,205,165.])*(1-w)+np.array([150,200,255.])*w)*r.uniform(.15,1,n)[:,None]**2; pk=r.uniform(0,1,n)<.02; c[pk]=np.array([170,120,255.])*.9; c=c*(.16+.84*np.clip(R/2.6,0,1))[:,None]; s._gx=(P,c)
    P,c=s._gx; u=ease(np.clip((t/T-at)/(.80-at),0,1)); sun=np.array([3.9*math.cos(.9),0,3.9*math.sin(.9)]); lz=math.log(.032)*(1-u)+math.log(15.5 if not s.V else 21.)*u; D=math.exp(lz); ce=ease((u-.55)/.45); Q=P-sun*(1-ce); cx,cy=ctr(s,.5,.45,.41); yaw=.4+t*.03; pit=.62; im=dark(s); g=float(np.clip(1.0*(.25+.75*u),0,1)); im+=pts(s,Q,c,yaw,pit,D,cx,cy,gain=.34*g,b1=1.2,b2=7)
    if u<.9:
        r=np.random.default_rng(3); q=_sph(900,5)*r.uniform(.25,1,(900,1))*D*2.6; im+=pts(s,q,np.tile([235,225,215.],(900,1))*r.uniform(.1,1,(900,1))**3,yaw*1.0,pit,D*1.0+D*.0,cx,cy,gain=1.6*(1-u/.9),b1=1.0,b2=4)
    x,y,z=cam3((sun*ce)[None],s,yaw,pit,D,44,cx,cy); f=.5*max(s.W,s.H)/math.tan(math.radians(44)/2); rp=max(3.2,f*.0073/D*min(1,.25+.75*ease(t/(T*at+.01)))); xx,yy=_xy(s); rr=np.hypot(xx-x[0],yy-y[0]); q=rr/rp; col=np.array([1.,.78,.38],np.float32); im+=((q<1)*(20+70*np.clip(q,0,1)**3)*(1 if rp>6 else 3)+np.exp(-np.abs(q-1)*rp/3.)*150*(rp>6)+np.exp(-(rr/5)**2)*330)[...,None]*col
    for k in range(5):
        w=((t*.45+k/5)%1); im+=(np.exp(-((rr-rp*w)/2.2)**2)*90*(1-w)*(rp>30))[...,None]*col
    if u>.93: a=ease((u-.93)/.07); im+=(np.exp(-((rr-34)/1.6)**2)*190*a)[...,None]; tx=min(x[0]-170,s.W-420); ty=s.H*(.60 if s.V else .74); cv2.line(im,(int(x[0]),int(y[0]+36)),(int(x[0]),int(y[0]+36+(ty-22-y[0]-36)*a)),(235*a,)*3,2,cv2.LINE_AA); s.text(im,tx,ty,'我們的聲音，只到這裡',MED,40,(255,255,255),a)
    return np.clip(im,0,300)
SC=dict(tele=tele,both=both,bec=bec,ghost=ghost,sym=sym,flye=lambda s,t,T:fly(s,t,T,1),flyw=lambda s,t,T:fly(s,t,T,-1),lorenz=lorenz,two=two,bubble=bubble)
if __name__=='__main__':
    import time; from film2 import Film2
    o=[]
    for m in 'LV':
        s=Film2(m); s.subs=[]; r=[]
        for k in sys.argv[2:] or SC:
            for u in map(float,os.environ.get('US','.3,.6,.95').split(',')):
                a=time.time(); im=SC[k](s,7*u,7.); print(m,k,u,round(time.time()-a,2),flush=True); r.append(cv2.resize(np.clip(im,0,255).astype(np.uint8),(480,270) if m=='L' else (225,400)))
        c=6 if m=='L' else 12
        while len(r)%c: r.append(np.zeros_like(r[0]))
        o.append(np.vstack([np.hstack(r[i:i+c]) for i in range(0,len(r),c)]))
    w=max(x.shape[1] for x in o); cv2.imwrite(sys.argv[1],np.vstack([np.pad(x,((0,0),(0,w-x.shape[1]),(0,0))) for x in o]))
