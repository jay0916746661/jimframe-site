"""第 3 集 3D／示意場景。每個都是 f(s,t,T)->BGR float32"""
import sys,os
from sc2 import *; from sc2 import _balls,_noise
CA=os.environ.get('ENC','/home/claude/enc')+'/e3/cache/'; os.makedirs(CA,exist_ok=True)
def ctr(s,x=.58,y=.43,vy=.40): return (.5,vy) if s.V else (x,y)
def dark(s): im=np.zeros((s.H,s.W,3),np.float32); im[:]=(12,10,9); return im
def pts(s,P,col,yaw,pit,dist,cx,cy,fov=44,gain=1.,b1=1.6,b2=9,k=2):
    w,h=s.W//k,s.H//k; im=np.zeros((h,w,3),np.float32); x,y,z=cam3(P,s,yaw,pit,dist,fov,cx,cy); xi,yi=(x/k).astype(int),(y/k).astype(int); m=(xi>0)&(xi<w-1)&(yi>0)&(yi<h-1)&(z>.2); np.add.at(im,(yi[m],xi[m]),(col[m]*gain).astype(np.float32)); return up(im+cv2.GaussianBlur(im,(0,0),b1)*1.5+cv2.GaussianBlur(im,(0,0),b2)*1.2,s)
# ---- 地球成形、大碰撞
def _ball(im,s,x,y,R,heat,yaw,base,seed=0,ice=0):
    """打光的星球，表面有紋理；heat 0→1 變成熔岩"""
    a=int(R*1.02+3); xa,ya,xb,yb=max(0,int(x)-a),max(0,int(y)-a),min(s.W,int(x)+a),min(s.H,int(y)+a)
    if xb<=xa or yb<=ya or R<1: return
    yy,xx=np.mgrid[ya:yb,xa:xb].astype(np.float32); nx,ny=(xx-x)/R,(yy-y)/R; r2=nx*nx+ny*ny; m=np.clip((1-np.sqrt(r2))*R+.5,0,1)[...,None]; nz=np.sqrt(np.clip(1-r2,0,1)); lo=np.arctan2(nx,nz+1e-3)+yaw; la=np.arcsin(np.clip(ny,-1,1)); n=_noise(lo*2.6+seed,la*3.2,seed)+.5*_noise(lo*9+seed*2,la*9,seed+1)+.25*_noise(lo*25,la*25,seed+2); L=np.clip(-.62*nx-.42*ny+.62*nz,0,1)**.85; rock=np.array(base,np.float32)*(.80+.42*n)[...,None]*(.05+1.05*L)[...,None]; cr=np.clip(1-np.abs(n)*3.2,0,1)[...,None]; lava=np.array([26,70,215],np.float32)*(.35+.5*np.clip(n+.4,0,1))[...,None]+cr*np.array([60,175,255],np.float32)*1.0; c=rock*(1-heat)+(lava*(.55+.45*L)[...,None]+(1-nz)[...,None]**2*np.array([20,60,190],np.float32)*.5)*heat; im[ya:yb,xa:xb]=im[ya:yb,xa:xb]*(1-m)+c*m
def _debris(N=26000,steps=520):
    """碎片繞著地球的軌道（中心重力，逐步算）"""
    r=np.random.default_rng(11); a=r.normal(.62,.34,N); P=np.stack([np.cos(a),np.sin(a),r.normal(0,.30,N)],1); P/=np.linalg.norm(P,axis=1,keepdims=True); P*=1.02; tg=np.stack([-np.sin(a),np.cos(a),0*a],1); sp=r.uniform(.62,1.36,N); up_=r.uniform(.12,.75,N); V=tg*sp[:,None]+P*up_[:,None]+r.normal(0,.10,(N,3)); o=[]; dt=.024; al=np.ones(N,bool)
    for i in range(steps):
        d=np.linalg.norm(P,axis=1,keepdims=True); V=np.where(al[:,None],V-P/d**3*dt,0); P=np.where(al[:,None],P+V*dt,P); al&=(d[:,0]>.93)|(i<3)
        if i%4==0: o.append(np.concatenate([P,al[:,None]],1).astype(np.float32))
    return np.array(o),r.uniform(.3,1,N)
def impact(s,t,T,at=.33):
    """火星大小的星球撞上來 → 碎片繞圈 → 聚成月亮"""
    if not hasattr(s,'_db'): s._db=_debris(); st=np.random.default_rng(2).normal(0,1,(900,3)); s._st=st/np.linalg.norm(st,axis=1,keepdims=True)*60
    O,br=s._db; cx,cy=ctr(s,.56,.44); S=min(s.W,s.H); th=T*at; q=t-th; R0=S*(.150 if s.V else .21); im=dark(s)+pts(s,s._st,np.full((900,3),90.),.2+t*.01,.1,8,.5,.5,b1=.7,b2=2)*.6
    X0,Y0=s.W*cx,s.H*cy; pit=.42; c_,s_=math.cos(pit),math.sin(pit); pr=lambda P:(X0+P[...,0]*R0,Y0-(P[...,1]*c_-P[...,2]*s_)*R0,P[...,1]*s_+P[...,2]*c_)
    if q<0:
        u=t/th; d=(1-u)**1.0; bx=.80+4.2*d; by=.58+1.6*d*(.35+.65*d); _ball(im,s,X0,Y0,R0,.10*max(0,u-.8)*5,t*.25,(150,140,128),1); x,y,z=pr(np.array([bx,by,0.])); _ball(im,s,x,y,R0*.53,.15*max(0,u-.8)*5,-t*.5+2,(96,122,168),5)
    else:
        g=min(1,q/(T-th)); f=min(len(O)-1.01,q*15.); i=int(f); P=O[i][:,:3]*(1-f+i)+O[i+1][:,:3]*(f-i); al=O[i][:,3]>.5; w=ease((g-.42)/.5); ma=1.75+q*.42; M=np.array([math.cos(ma)*2.65,math.sin(ma)*2.65*1.,0.]); A=np.arctan2(P[:,1],P[:,0]); rr=np.hypot(P[:,0],P[:,1]); far=np.linalg.norm(P,axis=1)<9; da=(ma-A+np.pi)%(2*np.pi)-np.pi; A2=A+da*w; r2=rr*(1-w)+2.65*w; P=np.stack([r2*np.cos(A2),r2*np.sin(A2),P[:,2]*(1-w)],1); jit=(1-w)*0+.10*(w>0)*w; P=P+s._rj*jit if hasattr(s,'_rj') else P
        if not hasattr(s,'_rj'): s._rj=np.random.default_rng(1).normal(0,1,P.shape).astype(np.float32)
        ho=math.exp(-q*.55); col=(np.array([70,140,255.])*(ho+.12)*1.3+np.array([120,122,128.])*(1-ho)*.8)*br[:,None]; x,y,z=pr(P); k=2; W2,H2=s.W//k,s.H//k
        def lay(m):
            b=np.zeros((H2,W2,3),np.float32); xi,yi=(x/k).astype(int),(y/k).astype(int); m=m&(xi>0)&(xi<W2-1)&(yi>0)&(yi<H2-1); np.add.at(b,(yi[m],xi[m]),(col[m]*.95).astype(np.float32)); return up(b+cv2.GaussianBlur(b,(0,0),1.5)*1.5+cv2.GaussianBlur(b,(0,0),10)*1.1,s)
        ok=al&far; im+=lay(ok&(z>0)); he=max(.0,math.exp(-q*.16)); _ball(im,s,X0,Y0,R0*(1+.03*math.exp(-q*3)*math.sin(q*20)),he,q*.35+.1,(150,140,128),1); im+=lay(ok&(z<=0))
        if w>.05: mx,my,_=pr(M); _ball(im,s,mx,my,R0*.272*w**.5,1-ease((g-.72)/.28)*.85,q*.3,(168,172,176),9)
        hx,hy,_=pr(np.array([.80,.58,0.])); yy,xx=np.mgrid[0:s.H,0:s.W].astype(np.float32); r=np.hypot(xx-hx,yy-hy)/S; fl=np.exp(-(r/(.06+q*.45))**1.6)*520*math.exp(-q*2.1); im+=fl[...,None]*np.array([.72,.88,1],np.float32)+230*math.exp(-q*9)
    return np.clip(bloom(im,.7,18),0,330)*ease(t/.4)
def accrete(s,t,T):
    """灰的圓盤繞著太陽，慢慢集中成幾顆星球"""
    if not hasattr(s,'_ac'):
        r=np.random.default_rng(7); n=46000; R=r.uniform(.7,4.6,n); s._ac=(R,r.uniform(0,6.283,n),r.normal(0,.07,n),r.uniform(.2,1,n)**2,np.array([1.1,1.7,2.35,3.1,4.05])[np.argmin(np.abs(R[:,None]-np.array([1.1,1.7,2.35,3.1,4.05])),1)])
    R,A,Y,B,C=s._ac; u=ease(t/T); w=1.5/C**1.5; a0=C*2.7; dA=(A-a0+np.pi)%(2*np.pi)-np.pi; q=np.clip(u*1.55-np.abs(dA)/np.pi*.35,0,1)**1.3; an=a0+dA*(1-q)+w*t; rr=R*(1-q)+C*q+.035*np.sin(A*9)*(q); P=np.stack([rr*np.cos(an),Y*(1-q*.4),rr*np.sin(an)],1); cx,cy=ctr(s,.56,.42); col=np.stack([np.interp(C,[1,4],[90,200]),np.interp(C,[1,4],[150,180]),np.interp(C,[1,4],[235,150])],1)*B[:,None]; im=dark(s)+pts(s,P,col,.3,.5,11.5 if s.V else 9.4,cx,cy,gain=.34)
    yy,xx=np.mgrid[0:s.H,0:s.W].astype(np.float32); r=np.hypot(xx-s.W*cx,yy-s.H*cy); S=min(s.W,s.H); im+=(np.exp(-(r/(S*.022))**2)*500+60/(1+(r/(S*.05))**2))[...,None]*np.array([.75,.9,1],np.float32); return np.clip(im,0,300)
# ---- 米勒的瓶子
def flask(s,t,T,at=.5):
    """燒瓶：上面打雷、下面的水慢慢變粉紅"""
    W,H=s.W,s.H; cx,cy=ctr(s,.60,.46,.42); S=min(W,H); R=S*(.30 if s.V else .30); X0,Y0=W*cx,H*cy; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); X,Y=(xx-X0)/R,(yy-Y0)/R; r=np.hypot(X,Y); nk=.20; top=-1.62; body=r; neck=np.maximum(np.abs(X)/nk,1); sd=np.minimum(r-1,np.where((Y<-.9)&(Y>top),np.abs(X)-nk,9)); ins=np.clip(-sd*R+.5,0,1)
    im=dark(s); g=np.exp(-((X+.3)**2+(Y+.2)**2)/3.2)*26; im+=g[...,None]*np.array([1.15,1,.9],np.float32)
    lv=.18+.012*np.sin(X*7+t*3)+.008*np.sin(X*15-t*4.1); wat=np.clip((Y-lv)*R/1.5+.5,0,1)*np.clip((.965-r)*R+.5,0,1); u=ease((t/T-at)/.45); c0=np.array([120,96,72.]); c1=np.array([150,96,226.]); sw=.5+.5*_noise(X*1.6,Y*1.6+t*.25,t*.8); mx=np.clip(u*1.7-(1-sw)*.7,0,1)[...,None]; dp=np.clip((Y-lv)/1.0,0,1); c=(c0*(1-mx)+c1*mx)*(1.15-.75*dp)[...,None]; im=im*(1-wat[...,None]*.93)+c*wat[...,None]; im+=(np.exp(-((Y-lv)*R/3)**2)*(np.abs(X)<np.sqrt(np.clip(.93-lv*lv,0,1)))*110)[...,None]*np.array([1,.95,.95],np.float32)
    # 泡泡與蒸氣
    rg=np.random.default_rng(5); L=np.zeros((H,W,3),np.uint8)
    for k in range(34):
        p=(t*rg.uniform(.25,.6)+rg.uniform())%1; bx=rg.uniform(-.55,.55)+.03*math.sin(t*4+k); by=.86-p*(.86-.2); 
        if bx*bx+by*by<.85: cv2.circle(L,(int(X0+bx*R),int(Y0+by*R)),int(2+rg.uniform(1,5)*S/1080*1.6),(170,165,175),1,cv2.LINE_AA)
    # 電極與閃電
    e1,e2=(-.34,-.42),(.34,-.42)
    for (ex,ey),d in((e1,-1),(e2,1)): cv2.line(L,(int(X0+(ex+d*.50)*R),int(Y0+(ey-.16)*R)),(int(X0+ex*R),int(Y0+ey*R)),(150,154,160),max(5,int(S*.008)),cv2.LINE_AA)
    im+=L.astype(np.float32); f=int(t*15); q=np.random.default_rng(f); on=q.uniform()<.72
    if on:
        Z=np.zeros((H,W,3),np.uint8)
        for j in range(2):
            n=15; px=np.linspace(e1[0],e2[0],n); py=np.linspace(e1[1],e2[1],n)+np.r_[0,np.cumsum(q.normal(0,.045,n-2)),0]*np.r_[0,np.sin(np.linspace(0,np.pi,n-2)),0]*1.6; cv2.polylines(Z,[np.stack([(X0+px*R)*16,(Y0+py*R)*16],1).astype(np.int32)],False,(255,235,215),4 if j==0 else 2,cv2.LINE_AA,4)
        z=Z.astype(np.float32); im+=z+cv2.GaussianBlur(z,(0,0),10)*3+cv2.GaussianBlur(z,(0,0),46)*6*np.clip(ins,.15,1)[...,None]
    # 玻璃
    ed=np.exp(-(np.abs(sd+.012)*R/3.2)**1.5); rim=np.clip((r-.80)/.2,0,1)**2*(r<1); sp=np.exp(-(((X+.52)*.75+(Y+.52)*.66)/.055)**2-(((X+.52)*-.66+(Y+.52)*.75)/.26)**2); im+=(ed*150+rim*36*ins+sp*165)[...,None]*np.array([1.05,1,.95],np.float32); return np.clip(im,0,310)
# ---- DNA
def _helix(s,t,T,open_=0,copy=0,n=30):
    P=[];R=[];C=[]; Bc=[(196,170,96),(96,150,232),(150,196,120),(120,120,226)]; sq='ACGTTGCAGGATCCATTGCAACGTAGCTTACG'
    for i in range(n):
        y=(i-n/2)*.36; a=i*.60+t*.55; o=np.clip((i/n-1+open_*1.15)/.28,0,1); o=o*o*(3-2*o); sp=1.0+1.5*o; a=a*(1-o)+(round(a/np.pi)*np.pi)*o if 0 else a
        k='ACGT'.index(sq[i%len(sq)]); m=3-k
        for sg,cc in((1,k),(-1,m)):
            c,q=math.cos(a),math.sin(a); cen=sg*1.55*o; P.append((cen+sg*1.05*c,y,sg*1.05*q)); R.append(.23); C.append((226,222,218) if sg>0 else (150,140,132))
            for g in(.72,.40,.12) if o<.02 else (.72,.40): P.append((cen+sg*g*c,y,sg*g*q)); R.append(.135); C.append(Bc[cc])
            if copy>0 and o>.5:
                v=np.clip((copy*1.5-(1-i/n)*1.0)/.25,0,1)
                if v>0: 
                    d=(1-v)*1.4
                    P.append((cen-sg*(1.05+d)*c,y,-sg*(1.05+d)*q)); R.append(.23*v); C.append((235,190,130))
                    for g in(.72,.40): P.append((cen-sg*(g+d)*c,y,-sg*(g+d)*q)); R.append(.135*v); C.append(Bc[3-cc])
    return P,R,C
def dna(s,t,T,mode=0):
    u=ease((t-.4)/(T-.9)) if mode else 0; P,R,C=_helix(s,t,T,open_=min(1.1,u*1.5) if mode else 0,copy=max(0,u*1.6-.45) if mode else 0); cx,cy=ctr(s,.60,.45,.40); P=np.array(P); a=.0 if s.V else -.42; x,y=P[:,0].copy(),P[:,1].copy(); P[:,0]=x*math.cos(a)-y*math.sin(a); P[:,1]=x*math.sin(a)+y*math.cos(a); return np.clip(bloom(_balls(s,P,R,C,.1,.05,(13.5 if s.V else 11.5)+(2.0 if mode else 0),cx,cy,42),.25),0,300)
def typo(s,t,T):
    """一整面的字母，一行一行抄；其中一個抄錯"""
    W,H=s.W,s.H; im=Image.new('RGB',(W,H),(244,242,242)); d=ImageDraw.Draw(im); c=9 if s.V else 16; g=W*.86/c; x0=W*.07+g/2; y0=H*.10; r=np.random.default_rng(9); sq=[r.integers(0,4) for _ in range(c)]; rows=int((H*(.60 if s.V else .62))/g); bad=(int(c*.62),max(2,int(rows*.45))); f=font(MED,int(g*.62)); col=[(196,106,52),(46,120,190),(60,140,86),(150,70,150)]
    for j in range(rows):
        for i in range(c):
            q=(t/T*1.35)*rows*c-(j*c+i)
            if q<0: continue
            k=sq[i]; b=(i==bad[0] and j>=bad[1]); ch='ACGT'[(k+2)%4 if b else k]; fl=1-out(q/14); base=(168,170,176)
            if b: gg=g*.44; X,Y=x0+i*g,y0+j*g+g/2; d.rounded_rectangle([X-gg,Y-gg,X+gg,Y+gg],int(gg*.4),fill=(214,60,48))
            d.text((x0+i*g,y0+j*g+g/2),ch,font=f,fill=(255,255,255) if b else tuple(int(base[z]*(1-fl)+40*fl) for z in range(3)),anchor='mm')
    return np.asarray(im).astype(np.float32)[...,::-1].copy()
# ---- 細胞
def _blob(s,X,Y,cx,cy,R,t,seed,am=.05):
    a=np.arctan2(Y-cy,X-cx); r=np.hypot(X-cx,Y-cy); return r-R*(1+am*np.sin(3*a+t*1.1+seed)+am*.6*np.sin(5*a-t*.9+seed*2))
def engulf(s,t,T,at=.62):
    """大細胞把小的包進去，小的在裡面亮著"""
    k=2; W,H=s.W//k,s.H//k; cx,cy=ctr(s,.60,.44); S=min(W,H)*.30; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); X,Y=(xx-W*cx)/S,(yy-H*cy)/S; u=ease(t/(T*at)); bx,by=(1.75 if s.V else 2.55)*(1-u)+.34*u,(-1.9 if s.V else -.9)*(1-u)+.16*u; big=_blob(s,X,Y,0,0,1.0,t,1.,.035); sm=np.hypot((X-bx)*math.cos(.5)+(Y-by)*math.sin(.5),((Y-by)*math.cos(.5)-(X-bx)*math.sin(.5))*1.55)-.30; pk=np.clip(1-np.abs(u-.55)/.45,0,1); d1=np.hypot(X-bx,Y-by)-.50; km=.35*pk+1e-3; hh=np.clip(.5+.5*(d1-big)/km,0,1); arm=(d1*(1-hh)+big*hh-km*hh*(1-hh)) if pk>0 else big; mouth=np.hypot(X-bx-.0,Y-by)-.42; bd=np.where(u<.86,np.maximum(arm,-mouth*1.) if pk>0 else big,big)
    n=_noise(X*2.2,Y*2.2,t*.5); im=np.zeros((H,W,3),np.float32); im[:]=(34,24,14); im+=(np.exp(-(X*X+Y*Y)/5)*34)[...,None]*np.array([1.2,1,.6],np.float32); f=np.random.default_rng(4)
    for i in range(70): px,py=f.uniform(-4,4)+.1*math.sin(t*.7+i),f.uniform(-4,4)+.1*math.cos(t*.6+i); im+=(np.exp(-((X-px)**2+(Y-py)**2)/f.uniform(.0004,.006))*f.uniform(10,46))[...,None]
    def cell(im,d,c,rimc,a=.72,dep=.5):
        m=np.clip(-d*S/1.4+.5,0,1)[...,None]; q=np.clip(-d/dep,0,1); sh=(.40+.60*q+.22*n)[...,None]; im=im*(1-m*a)+np.array(c,np.float32)*sh*m*a; return im+(np.exp(-(d*S/4.2)**2)*150)[...,None]*np.array(rimc,np.float32)+(np.exp(-np.clip(-d,0,9)/.10)*(d<0)*70)[...,None]*np.array(rimc,np.float32)
    im=cell(im,bd,(172,150,86),(1,.92,.62),.74); nu=np.hypot(X+.38,Y+.18)-.30; im=cell(im,nu,(150,86,120),(.9,.62,.82),.8,.3); pul=1+.25*math.sin(t*5)*(u>.95); im=cell(im,sm,(40,120,250),(.35,.72,1),.92,.2); im+=(np.exp(-np.clip(sm,0,9)/.16)*90*(.35+u*.75)*pul)[...,None]*np.array([.2,.55,1],np.float32)
    if u>.9:
        q=(t-T*at*.9); 
        for i in range(26): a=i*2.4; rr=(q*.35+i*.137)%1; px,py=bx+rr*1.0*math.cos(a+rr),by+rr*.9*math.sin(a+rr); im+=(np.exp(-((X-px)**2+(Y-py)**2)/.0009)*210*(1-rr)*(np.hypot(px,py)<.93))[...,None]*np.array([.4,.8,1],np.float32)
    return np.clip(bloom(up(im,s),.55),0,310)
def rust(s,t,T):
    """海底：鐵鏽顆粒往下沉，疊成一層一層"""
    W,H=s.W,s.H; k=2; w,h=W//k,H//k; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); u=t/T; Yb=.86-.40*u; Y=yy/h; X=xx/w*(w/h); im=np.zeros((h,w,3),np.float32); lt=np.clip(1-Y*1.05,0,1); im+=(lt**1.6)[...,None]*np.array([120,104,40],np.float32)+np.array([30,20,8],np.float32); ray=np.clip(np.sin(X*7+Y*1.6+t*.3)*np.sin(X*3.1-Y+t*.2),0,1)*lt**2; im+=ray[...,None]*np.array([46,46,26],np.float32); n=_noise(X*2.4,Y*1.2,0); top=Yb+.012*np.sin(X*5)+.010*n; dep=Y-(top); q=(Y+.020*n+.006*np.sin(X*5))/.048; b=np.floor(q); fr=q-b; hs=np.sin(b*12.9898)*43758.5453; hs=hs-np.floor(hs); red=(b.astype(int)%2==0); c=np.where(red[...,None],np.array([38,50,150],np.float32)*(.7+.6*hs[...,None]),np.array([76,72,78],np.float32)*(.6+.5*hs[...,None])); c=c*(.72+.35*np.sin(np.pi*fr)+.16*_noise(X*14,Y*30,0))[...,None]; m=np.clip(dep*h/1.5+.5,0,1)[...,None]; im=im*(1-m)+c*m; r=np.random.default_rng(3); N=1500; px=(r.uniform(0,1,N)+.01*np.sin(t+np.arange(N)))%1*w; v=r.uniform(.10,.24,N); py=((r.uniform(0,1,N)+v*t)%1)*(Yb)*h; z=np.zeros((h,w),np.float32); np.add.at(z,(py.astype(int).clip(0,h-1),px.astype(int).clip(0,w-1)),r.uniform(80,420,N).astype(np.float32)); z=cv2.GaussianBlur(z,(0,0),1.0)*2.2+cv2.GaussianBlur(z,(0,0),2.6)*2.6; im+=z[...,None]*np.array([.22,.36,1],np.float32)*(1-m); return np.clip(up(im,s),0,300)
# ---- 熵、海浪
def entropy(s,t,T,hold=.22):
    """排得好好的小球，慢慢散掉"""
    if not hasattr(s,'_en'):
        g=np.linspace(-1.35,1.35,7); P=np.stack(np.meshgrid(g,g,g),-1).reshape(-1,3); r=np.random.default_rng(6); s._en=(P,r.normal(0,1,P.shape),r.normal(0,1,P.shape))
    P0,V,V2=s._en; q=max(0,t-T*hold); d=V*q**1.25*.40+V2*.22*np.sin(q*1.1)[...,None]*min(1,q); lag=np.clip((q*1.4-(P0[:,1]-P0[:,1].min())*.25*-1-0),0,1); P=P0+d; cx,cy=ctr(s); f=(P0[:,0]-P0[:,0].min())/2.7; C=[(236-60*a,226-70*a,222-90*a*0-60*(1-a)) for a in f]; C=[((70,150,250) if a>.5 else (226,190,120)) for a in f]; return np.clip(bloom(_balls(s,P,[.15]*len(P),C,.5+t*.10,.32,9.4 if not s.V else 11,cx,cy,42),.2),0,300)
def wave(s,t,T):
    """海浪：每顆水珠原地打轉，浪的形狀一直往前"""
    if not hasattr(s,'_wv'): gx,gz=np.meshgrid(np.linspace(-6,6,210),np.linspace(-3.4,3.4,90)); s._wv=(gx.ravel(),gz.ravel())
    x0,z0=s._wv; k=1.35; ph=k*(x0+.22*z0)-t*2.1; A=.42*(1-.25*np.cos(z0*.7)); P=np.stack([x0-A*np.sin(ph),A*np.cos(ph)*1.15,z0],1); cx,cy=ctr(s,.5,.48,.42); hgt=(P[:,1]/.5+1)/2; col=np.stack([150+90*hgt,95+130*hgt,40+150*hgt],1)*(.35+.65*hgt[:,None]); im=dark(s)+pts(s,P,col,.35,.42,9.5 if not s.V else 10.5,cx,cy,gain=.8,b1=1.1,b2=6)
    j=[int(90*.52)*210+i for i in(60,95,130)]; B=np.zeros((s.H//2,s.W//2,3),np.float32)
    for i in j:
        for m in range(22):
            pp=k*(x0[i]+.22*z0[i])-(t-m*.12)*2.1; a=.42*(1-.25*math.cos(z0[i]*.7)); X,Y,Z=cam3(np.array([[x0[i]-a*math.sin(pp),a*math.cos(pp)*1.15,z0[i]]]),s,.35,.42,9.5 if not s.V else 10.5,44,cx,cy); part.splat(B,[X[0]/2],[Y[0]/2],[np.array([90,170,255.])*(1.6 if m==0 else .4*(1-m/22))],[8 if m==0 else 3])
    return np.clip(im+part.glow(B,s.W,s.H,2),0,300)
# ---- 神經
def _tree(seed,n0=6,depth=6):
    r=np.random.default_rng(seed); seg=[]
    def go(p,d,L,w,dist,k):
        n=5; q=p.copy()
        for i in range(n):
            d=d+r.normal(0,.17,3); d/=np.linalg.norm(d); q2=q+d*L/n; seg.append((q,q2,w*(1-.10*i/n),dist,dist+L/n)); q=q2; dist+=L/n
        if k<=0: return
        for _ in range(2 if r.uniform()<.86 else 3): go(q,d+r.normal(0,.52,3),L*r.uniform(.66,.92),w*.66,dist,k-1)
    for i in range(n0): a=i*6.283/n0+r.uniform(-.2,.2); d=np.array([math.cos(a),math.sin(a),r.uniform(-.5,.5)]); go(d*.18,d,.95,.095,0,depth-1)
    return seg
def neuron(s,t,T,many=0):
    """神經細胞，電在樹枝上跑"""
    if not hasattr(s,'_nr'): s._nr={}
    if many not in s._nr:
        A=[]
        for i,(o,sc,sd) in enumerate([((0,0,0),1,3)] if not many else [((-2.6,.8,0),.8,3),((1.9,-.7,.8),.85,8),((.3,2.6,2.6),.7,12),((4.4,1.9,2.4),.7,17),((-1.2,-2.9,1.8),.7,21),((-5,-1.6,3),.7,25)]): 
            for a,b,w,d0,d1 in _tree(sd,6,5 if not many else 4): A.append((*(a*sc+o),*(b*sc+o),w*sc,d0*sc,i))
        s._nr[many]=np.array(A)
    A=s._nr[many]; cx,cy=ctr(s,.58,.44); yaw=.25+t*.10; ds=(9.4 if not s.V else 11.5) if not many else 11-t*.35; x1,y1,z1=cam3(A[:,:3],s,yaw,.12,ds,46,cx,cy); x2,y2,z2=cam3(A[:,3:6],s,yaw,.12,ds,46,cx,cy); f=.5*min(s.W,s.H)/math.tan(math.radians(23)); L=np.zeros((s.H,s.W,3),np.uint8); G=np.zeros_like(L); im=dark(s); im+=(np.random.default_rng(1).uniform(0,1,(1,1,1))*4).astype(np.float32)
    for i in np.argsort(-z1):
        a=A[i]; w=max(1,int(2*f*a[6]/z1[i])); fg=np.clip(1.25-(z1[i]-ds+2)/7,.18,1); c=tuple(float(v*fg) for v in(168,138,112)); p,q=(int(x1[i]*16),int(y1[i]*16)),(int(x2[i]*16),int(y2[i]*16)); cv2.line(L,p,q,tuple(v*.45 for v in c),w+2,cv2.LINE_AA,4); cv2.line(L,p,q,c,max(1,int(w*.62)),cv2.LINE_AA,4); e=(t*2.3+a[8]*.9)%3.0-.25; g=math.exp(-((a[7]-e)/.22)**2)
        if g>.05: cv2.line(G,p,q,(255*g*fg,215*g*fg,150*g*fg),max(2,w),cv2.LINE_AA,4)
    for i in range(int(A[:,8].max())+1):
        a=A[A[:,8]==i]; P=a[:6,:3].mean(0)[None]; P=np.array([[(a[:,0].min()+a[:,0].max())/2*0+a[a[:,7]==0][:,0].mean(),a[a[:,7]==0][:,1].mean(),a[a[:,7]==0][:,2].mean()]]); X,Y,Z=cam3(P,s,yaw,.12,ds,46,cx,cy); R=f*.30*(1 if not many else .85)/Z[0]; yy,xx=np.mgrid[0:s.H,0:s.W].astype(np.float32); nx,ny=(xx-X[0])/R,(yy-Y[0])/R; r2=nx*nx+ny*ny; m=np.clip((1-np.sqrt(r2))*R/2+.5,0,1)[...,None]; nz=np.sqrt(np.clip(1-r2,0,1)); sh=(.2+.9*np.clip(-.45*nx-.6*ny+.66*nz,0,1))[...,None]; e=(t*2.3+i*.9)%3.0; fl=math.exp(-((e-.1)/.25)**2); L=(L*(1-m)+np.array([178,150,126])*sh*m*np.clip(1.25-(Z[0]-ds+2)/7,.2,1)).astype(np.uint8); G=np.clip(G+(np.exp(-r2*1.2)*200*fl)[...,None]*np.array([1,.85,.6]),0,255).astype(np.uint8)
    g=G.astype(np.float32); return np.clip(im+L.astype(np.float32)+g+cv2.GaussianBlur(g,(0,0),7)*1.6+cv2.GaussianBlur(g,(0,0),26)*2.2,0,310)
# ---- 盲點測試：兩個版型都把十字放左、圓點放右
def blind(s,t,T,ap=0):
    W,H=s.W,s.H; im=Image.new('RGB',(W,H),(246,245,245)); d=ImageDraw.Draw(im); y=H*(.36 if s.V else .40); xl,xr=(W*.13,W*.87) if s.V else (W*.24,W*.76); R=W*.036 if s.V else W*.019; u=out((t-.1)/.5) if ap else 1; a=R*1.05; c=(30,31,34); k=max(6,int(R*.26))
    d.line([xl-a*u,y,xl+a*u,y],fill=c,width=k); d.line([xl,y-a*u,xl,y+a*u],fill=c,width=k); r=R*u; d.ellipse([xr-r,y-r,xr+r,y+r],fill=(214,60,48)); return np.asarray(im).astype(np.float32)[...,::-1].copy()
def guess(path,t0=0):
    """先是很糊的色塊，一步一步猜得更清楚"""
    def f(s,t,T):
        if not hasattr(s,'_gs'): s._gs={}
        if path not in s._gs: cap=cv2.VideoCapture(path); cap.set(1,int(t0*30)); s._gs[path]=[cap.read()[1] for _ in range(int(T*30)+8)]
        F=[x for x in s._gs[path] if x is not None]; im=F[int(t*30)%len(F)]; h,w=im.shape[:2]; r=max(s.W/w,s.H/h); im=cv2.resize(im,None,fx=r,fy=r,interpolation=cv2.INTER_AREA); y0,x0=(im.shape[0]-s.H)//2,(im.shape[1]-s.W)//2; im=im[y0:y0+s.H,x0:x0+s.W].astype(np.float32); st=min(6,int(t/T*7.5)); 
        if st>=6: return im
        n=[5,9,16,30,60,130][st]; q=cv2.resize(im,(max(3,n*s.W//max(s.W,s.H)),max(3,n*s.H//max(s.W,s.H))),interpolation=cv2.INTER_AREA); return cv2.resize(q,(s.W,s.H),interpolation=cv2.INTER_NEAREST if st<5 else cv2.INTER_CUBIC)
    return f
SC=dict(accrete=accrete,impact=impact,flask=flask,dna=dna,dna2=lambda s,t,T:dna(s,t,T,1),typo=typo,engulf=engulf,rust=rust,entropy=entropy,wave=wave,neuron=neuron,net=lambda s,t,T:neuron(s,t,T,1),blind=blind)
if __name__=='__main__':
    import time; from film2 import Film2
    o=[]
    for m in 'LV':
        s=Film2(m); s.subs=[]; r=[]
        for k in sys.argv[2:] or SC:
            for u in map(float,os.environ.get('US','.3,.85').split(',')):
                a=time.time(); im=SC[k](s,6*u,6.); print(m,k,u,round(time.time()-a,2),flush=True); r.append(cv2.resize(np.clip(im,0,255).astype(np.uint8),(400,225) if m=='L' else (225,400)))
        c=4 if m=='L' else 9
        while len(r)%c: r.append(np.zeros_like(r[0]))
        o.append(np.vstack([np.hstack(r[i:i+c]) for i in range(0,len(r),c)]))
    w=max(x.shape[1] for x in o); cv2.imwrite(sys.argv[1],np.vstack([np.pad(x,((0,0),(0,w-x.shape[1]),(0,0))) for x in o]))
