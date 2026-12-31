"""第 2 集 3D／物理示意場景。每個都是 f(s,t,T)->BGR float32。黑洞、蟲洞用測地線公式算光路。"""
import sys,os
from film import *; import part
D2=os.environ.get('ENC','/home/claude/enc')
def up(im,s): return cv2.resize(im,(s.W,s.H),interpolation=cv2.INTER_CUBIC)
def bloom(im,k=.6,sg=14):
    q=cv2.resize(np.clip(im-90,0,None),None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA); return im+cv2.resize(cv2.GaussianBlur(q,(0,0),sg),(im.shape[1],im.shape[0]))*k
_sky={}
def sky(name):
    if name not in _sky:
        im=cv2.imread(name) if name else None
        if im is None:
            r=np.random.default_rng(5); im=np.zeros((1024,2048,3),np.float32); n=5200; y=np.arccos(r.uniform(-1,1,n))/np.pi*1023; x=r.uniform(0,2047,n); b=r.pareto(2.2,n)*26+12; c=np.stack([r.uniform(.8,1.15,n),r.uniform(.85,1,n),r.uniform(.75,1.1,n)],1); im[y.astype(int),x.astype(int)]=np.minimum(255,b)[:,None]*c; im=im+cv2.GaussianBlur(im,(0,0),1.1)*1.6
        _sky[name]=im.astype(np.float32)
    return _sky[name]
def look(im,d):
    """方向向量 (…,3) → 全天圖取樣"""
    h,w=im.shape[:2]; lon=np.arctan2(d[...,0],d[...,2]); lat=np.arcsin(np.clip(d[...,1],-1,1)); return cv2.remap(im,((lon/(2*np.pi)+.5)*w%w).astype(np.float32),((.5-lat/np.pi)*h).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def rays(w,h,fov,cx=.5,cy=.5):
    f=.5*max(w,h)/math.tan(fov/2); y,x=np.mgrid[0:h,0:w].astype(np.float32); X=(x-w*cx)/f; Y=-(y-h*cy)/f; n=np.sqrt(X*X+Y*Y+1); return X/n,Y/n,1/n
_bh={}
def bhtable(R0,NP=900,NF=720,FM=3.2*np.pi):
    """史瓦西黑洞（rs=1）。觀察者在 R0；ψ＝視線與黑洞方向夾角。回傳 r(ψ,φ) 與最後偏轉角"""
    if R0 in _bh: return _bh[R0]
    ps=np.linspace(1e-4,1,NP)**2.0*math.pi*.5+1e-4; b=R0*np.sin(ps)/math.sqrt(1-1/R0); u=np.full(NP,1/R0); du=np.sqrt(np.maximum(0,1/b**2-u*u*(1-u))); df=FM/NF/4; Rr=np.zeros((NP,NF),np.float32); esc=np.full(NP,np.nan); cap=np.zeros(NP,bool)
    acc=lambda u:-u+1.5*u*u
    for k in range(NF*4):
        if k%4==0: Rr[:,k//4]=np.where(cap|~np.isnan(esc),0,1/np.maximum(u,1e-6))
        a=acc(u); un=u+du*df+.5*a*df*df; dn=du+.5*(a+acc(un))*df
        live=~cap&np.isnan(esc); out=live&(un<=0); esc[out]=k*df+u[out]/np.maximum(-du[out],1e-9); cap|=live&(un>=1); u=np.where(live,np.clip(un,0,1.2),u); du=np.where(live,dn,du)
    _bh[R0]=(ps,Rr,esc,cap,FM); return _bh[R0]
def _tex(r,a,t):
    """吸積盤紋理：捲起來的亮紋，隨軌道速度轉"""
    w=.9*(3/r)**1.5; q=a-w*t*1.5; v=0
    for k,(m,p,g) in enumerate(((3,2.2,.30),(7,4.1,.22),(13,7.3,.16),(29,13.7,.12),(2,19.,.14),(5,31.,.10))): v=v+g*np.sin(m*q+p*r+k*1.7)
    return np.clip(.62+v,0,2)
def blackhole(R0=22,R1=17,inc=9,fov=62,roll=-8,yaw0=0,skyim=None):
    def f(s,t,T):
        k=2; w,h=s.W//k,s.H//k; u=ease(t/T); Rq=round((R0+(R1-R0)*u)*8)/8; z=(R0+(R1-R0)*u)/Rq; ps,Rr,esc,cap,FM=bhtable(Rq)
        fv=math.radians(fov if not s.V else fov*1.05)*z; X,Y,Z=rays(w,h,fv,.5 if s.V else .56,.42 if s.V else .44); ro=math.radians(roll); X,Y=X*math.cos(ro)-Y*math.sin(ro),X*math.sin(ro)+Y*math.cos(ro)
        psi=np.arccos(np.clip(Z,-1,1)); s_=np.maximum(np.sqrt(X*X+Y*Y),1e-6); ex,ey=X/s_,Y/s_
        ix=np.interp(psi,ps,np.arange(len(ps))).astype(np.float32); i=math.radians(inc)
        # 盤面法向量在相機座標：n=(0,cos i,-sin i)；每條光在自己的平面裡走，e1=朝相機（離開黑洞方向 -z），e2=(ex,ey,0)
        ny,nz=math.cos(i),-math.sin(i); A=-nz; B=ey*ny; f0=np.mod(np.arctan2(-A,B),np.pi)     # A cosφ + B sinφ = 0
        im=np.zeros((h,w,3),np.float32); e=np.interp(psi,ps,np.nan_to_num(esc,nan=0)); c=np.interp(psi,ps,cap.astype(float))>.5; al=np.pi-e
        # 背景：逃逸方向
        th=e; dx=-np.cos(th); d=np.stack([np.sin(th)*ex,np.sin(th)*ey,-np.cos(th)],-1); bg=look(sky(skyim),d)*(1.0 if skyim is None else .5); im=np.where(c[...,None],0,bg)
        lay=[]
        for m in range(3):
            ph=f0+m*np.pi; r=cv2.remap(Rr,(ph/FM*Rr.shape[1]).astype(np.float32),ix,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0); ok=(r>2.6)&(r<11.5)
            p=np.stack([r*np.sin(ph)*ex,r*np.sin(ph)*ey,-r*np.cos(ph)],-1); az=np.arctan2(p[...,1]*(-nz)+p[...,2]*ny,p[...,0]); v=np.sqrt(np.clip(.5/np.maximum(r-1,.4),0,.45)); g=np.sqrt(np.clip(1-1.5/np.maximum(r,1.6),.05,1)); los=-np.cos(az)*ex*0+np.cos(np.arctan2(p[...,1]*(-nz)+p[...,2]*ny,p[...,0]))
            dop=g/(1-v*los*.85); I=_tex(np.maximum(r,1),az,t)*np.clip((r-2.6)/.5,0,1)*np.clip((11.5-r)/5,0,1)**1.2*(3.2/np.maximum(r,1))**1.5*dop**3.2*ok; lay.append((I,dop*(3.4/np.maximum(r,2.6))**.45))
        for I,te in lay[::-1]:
            col=np.stack([np.clip(te*1.02-.20,0,1.35),np.clip(te*1.02-.02,0,1.3),np.clip(te*1.10+.16,0,1.3)],-1); im=im*(1-np.clip(I*1.3,0,.92))[...,None]+(I[...,None]*col*300).astype(np.float32)
        im=up(im.astype(np.float32),s); return np.clip(bloom(im,.9,16),0,330)*ease(t/.5)
    return f
def wormhole(sky1,sky2,l0=9.,l1=2.2,fov=70):
    """Ellis 蟲洞 r²=l²+1：在這邊看見那邊的天空"""
    def f(s,t,T):
        k=2; w,h=s.W//k,s.H//k; l=l0+(l1-l0)*ease(t/T); R=math.sqrt(l*l+1); X,Y,Z=rays(w,h,math.radians(fov),.5 if s.V else .60,.42 if s.V else .44); psi=np.arccos(np.clip(Z,-1,1)); s_=np.maximum(np.sqrt(X*X+Y*Y),1e-6); ex,ey=X/s_,Y/s_
        P=np.linspace(1e-3,math.pi*.75,1100); b=R*np.sin(P); dl=-np.cos(P); th=np.zeros_like(P); L=np.full_like(P,l); vl=dl.copy(); dt=.03
        for _ in range(2600):
            r2=L*L+1; dtt=dt*np.sqrt(r2)*.35; a=b*b*L/r2**2; vl=vl+a*dtt; L=L+vl*dtt; th=th+b/(L*L+1)*dtt
            if np.abs(L).min()>90: break
        th+=b/np.abs(L).clip(1); thru=L<0; e=np.interp(psi,P,np.where(thru,0,th)); 
        kc=np.argmax(~thru); Pc=P[kc]; m=np.clip((Pc-psi)*w*.5/math.radians(fov)*2+.5,0,1)[...,None]
        A=np.interp(psi,P[kc:],th[kc:]); Bq=np.interp(psi,P[:kc],th[:kc]); rot=t*.05
        def dirs(a,flip): d=np.stack([np.sin(a)*ex,np.sin(a)*ey,-np.cos(a)*(1 if not flip else -1)],-1); c_,s1=math.cos(rot),math.sin(rot); return np.stack([d[...,0]*c_+d[...,2]*s1,d[...,1],-d[...,0]*s1+d[...,2]*c_],-1)
        o=look(sky(sky1),dirs(A,0)); q=look(sky(sky2),dirs(Bq,1)); edge=np.exp(-((psi-Pc)/(.035))**2)[...,None]*np.array([70,60,46],np.float32); return bloom(up((o*(1-m)+q*m+edge*.6).astype(np.float32),s),.35)
    return f
def cam3(p,s,yaw,pit,dist,fov,cx,cy):
    c,q=math.cos(yaw),math.sin(yaw); x=p[...,0]*c-p[...,2]*q; z=p[...,0]*q+p[...,2]*c; y=p[...,1]; c,q=math.cos(pit),math.sin(pit); y,z=y*c-z*q,y*q+z*c; z=z+dist; f=.5*min(s.W,s.H*1.0)/math.tan(math.radians(fov)/2); return s.W*cx+f*x/z,s.H*cy-f*y/z,z
def spacetime(s,t,T):
    """格子被重物壓彎，一顆小光點順著彎滑進去"""
    im=np.zeros((s.H,s.W,3),np.float32); im[:]=(10,8,7); dep=1.5*ease((t-.5)/2.2); n=46; g=np.linspace(-4.6,4.6,n); hh=lambda x,z:-dep*1.25/np.sqrt((x*x+z*z)*1.1+.42); cx,cy=(.5,.33) if s.V else (.60,.30); yaw=.5+t*.05; A=lambda P:cam3(P,s,yaw,-.52,11.5 if s.V else 10.2,46,cx,cy); L=np.zeros((s.H,s.W),np.uint8); u=np.linspace(-4.6,4.6,150)
    for v in g:
        for P in(np.stack([u,hh(u,v),np.full_like(u,v)],1),np.stack([np.full_like(u,v),hh(v,u),u],1)):
            x,y,z=A(P); cv2.polylines(L,[np.stack([x*16,y*16],1).astype(np.int32)],False,150,1,cv2.LINE_AA,4)
    q=L.astype(np.float32)[...,None]; yy,xx=np.mgrid[0:s.H,0:s.W].astype(np.float32); X,Y,Z=A(np.array([[0,hh(0,0)+.55,0.]])); r=np.hypot(xx-X[0],yy-Y[0]); fade=np.exp(-(r/(min(s.W,s.H)*.62))**2)[...,None]; im+=q*np.array([1.15,.92,.72],np.float32)*fade*1.15
    R=min(s.W,s.H)*.062; m=np.clip((R-r)/1.5+.5,0,1); nx,ny=(xx-X[0])/R,(yy-Y[0])/R; nz=np.sqrt(np.clip(1-nx*nx-ny*ny,0,1)); li=np.clip(-.45*nx-.62*ny+.62*nz,0,1); sp=np.clip(-.40*nx-.55*ny+.73*nz,0,1)**46; ball=(18+165*li**1.2+190*sp)[...,None]*np.array([1.04,1,.97],np.float32); im=im*(1-m[...,None])+ball*m[...,None]
    a=np.linspace(max(0,t-1.0),t,34); w=np.clip((a-1.3)/5.2,0,1); rr=3.9*(1-w**1.5*.80); an=2.3+w*7.5/(rr**.6); P=np.stack([rr*np.cos(an),hh(rr*np.cos(an),rr*np.sin(an))+.12,rr*np.sin(an)],1); x,y,z=A(P); b=np.zeros((s.H//2,s.W//2,3),np.float32)
    for j in range(len(a)): part.splat(b,[x[j]/2],[y[j]/2],[np.array([255,205,150.])*(1.4 if j==len(a)-1 else .5*(j/len(a))**2)],[7 if j==len(a)-1 else 3.5])
    return np.clip(im+part.glow(b,s.W,s.H,2),0,300)
def galaxies(s,t,T,sw=None):
    """同一個星系兩種轉法：照看得見的質量（外圈慢）→ 實際量到的（外圈一樣快）"""
    if not hasattr(s,'_gx'):
        r=np.random.default_rng(8); n=26000; R=r.gamma(2.2,.62,n).clip(.05,4.2); arm=r.integers(0,2,n)*np.pi; A=arm+np.log(R+.25)*2.5+r.normal(0,.34,n)*(1.1-.12*R); s._gx=(R,A,r.normal(0,.05,n)*np.exp(-R/2),r.uniform(.3,1,n)**3,R/4.2,r)
    R,A,Y,B,C,_=s._gx; k=2; w,h=s.W//k,s.H//k; im=np.zeros((h,w,3),np.float32); t0=T*.45 if sw is None else sw; u=ease((t-t0)/.8); cx,cy=(.5,.40) if s.V else (.58,.44)
    v0=1.5*np.sqrt(np.minimum(R,.8)/.8)*np.sqrt(.8/np.maximum(R,.8)); v1=1.5*np.minimum(1,R/.8)**.6; t1=t0; a=A-(v0/R.clip(.2))*min(t,t1)*.35-(v1/R.clip(.2))*max(0,t-t1)*.35; P=np.stack([R*np.cos(a),Y,R*np.sin(a)],1)
    x,y,z=cam3(P,s,.4,.62 if s.V else .52,11.2 if s.V else 9.6,44,cx,cy); xi,yi=(x/k).astype(int),(y/k).astype(int); m=(xi>0)&(xi<w-1)&(yi>0)&(yi<h-1); base=np.stack([np.interp(C,[0,.35,1],[120,190,255]),np.interp(C,[0,.35,1],[190,205,190]),np.interp(C,[0,.35,1],[255,225,140])],1); hot=np.clip((C-.5)*2.4,0,1)[:,None]*u; col=base*(1-hot*.6)+np.array([255,225,150.])*hot*1.5; np.add.at(im,(yi[m],xi[m]),(col[m]*B[m][:,None]*.62).astype(np.float32)); im=im+cv2.GaussianBlur(im,(0,0),1.6)*1.5+cv2.GaussianBlur(im,(0,0),9)*1.6+cv2.GaussianBlur(im,(0,0),30)*.8; return np.clip(up(im,s),0,300)
def ignite(s,t,T,at=.58):
    """氣體團被壓緊 → 點亮。at＝點亮的時間比例"""
    if not hasattr(s,'_ig'):
        r=np.random.default_rng(4); n=42000; d=r.normal(0,1,(n,3)); d/=np.linalg.norm(d,axis=1,keepdims=True); s._ig=(d,r.uniform(0,1,n)**.6*3.6+.1,r.uniform(.2,1,n)**2,r.uniform(0,6.28,n))
    d,R,B,ph=s._ig; k=2; w,h=s.W//k,s.H//k; ta=T*at; u=ease(t/ta); r=R*(1-.80*u)+.18*np.sin(ph+t*2)*(1-u)*.5; blow=max(0,t-ta); r=r+blow*np.clip(1.6-R*.25,.2,2)*.55; an=t*.25+1.7*u/(r+.35); P=d*r[:,None]; c,q=np.cos(an),np.sin(an); P=np.stack([P[:,0]*c-P[:,2]*q,P[:,1]*(1-.35*u),P[:,0]*q+P[:,2]*c],1); cx,cy=(.5,.40) if s.V else (.58,.43); x,y,z=cam3(P,s,0,.25,9,46,cx,cy); im=np.zeros((h,w,3),np.float32); xi,yi=(x/k).astype(int),(y/k).astype(int); m=(xi>0)&(xi<w-1)&(yi>0)&(yi<h-1); he=np.clip(1.15-r/1.4,0,1)*u; col=np.array([170,105,70.])*(1-he)[:,None]+np.array([120,170,255.])*he[:,None]; np.add.at(im,(yi[m],xi[m]),(col[m]*B[m][:,None]*(.22+.5*he[m][:,None])*max(.25,1-blow*.5)).astype(np.float32)); im=im+cv2.GaussianBlur(im,(0,0),2)*1.3+cv2.GaussianBlur(im,(0,0),12)*1.0; im=up(im,s)
    yy,xx=np.mgrid[0:s.H,0:s.W].astype(np.float32); rr=np.hypot(xx-s.W*cx,yy-s.H*cy); g=out(blow/.5); S=min(s.W,s.H); core=np.exp(-(rr/(S*.035))**2)*420+np.exp(-(rr/(S*.10))**1.3)*200+60/(1+(rr/(S*.22))**2); pre=np.exp(-(rr/(S*.05))**2)*120*u**6; sp=np.exp(-(np.abs(yy-s.H*cy)/3.2))*np.exp(-np.abs(xx-s.W*cx)/(S*.30))*170; im=im+(core+sp)[...,None]*np.array([1.0,.93,.86],np.float32)*g+pre[...,None]*np.array([.45,.7,1],np.float32)*(1-g); return np.clip(im+255*math.exp(-blow*4.5)*(blow>0),0,330)
def _packet(N=1400,steps=900):
    """一維薛丁格方程：波包撞上高牆，小部分穿過去（真的解出來的）"""
    x=np.linspace(-60,60,N); dx=x[1]-x[0]; V=np.where(np.abs(x)<1.1,1.35,0); p=np.exp(-((x+24)/6.5)**2+1.42j*x); k=2*np.pi*np.fft.fftfreq(N,dx); dt=.045; ev=np.exp(-1j*V*dt/2); ek=np.exp(-1j*k*k/2*dt); o=[]
    for i in range(steps):
        if i%5==0: o.append(np.abs(p)**2)
        p=ev*np.fft.ifft(ek*np.fft.fft(ev*p))
    return x,np.array(o)
_pk=[None]
def tunnel(s,t,T):
    if _pk[0] is None: _pk[0]=_packet()
    x,O=_pk[0]; W,H=s.W,s.H; im=np.zeros((H,W,3),np.float32); im[:]=(12,10,9); q=O[min(len(O)-1,int(t/T*len(O)*.98))]; cx=W*(.5 if s.V else .56); sc=W/(62 if s.V else 78); by=H*(.56 if s.V else .60); am=H*(.30 if s.V else .40)/O[0].max()*.8; X=cx+x*sc; m=(X>-20)&(X<W+20); Yp=by-q*am*np.where(x>1.1,3.2,1); L=np.zeros((H,W,3),np.uint8); pts=np.stack([X[m],Yp[m]],1); cv2.fillPoly(L,[np.vstack([pts,[[pts[-1,0],by],[pts[0,0],by]]]).astype(np.int32)],(92,58,34),cv2.LINE_AA); cv2.polylines(L,[(pts*16).astype(np.int32)],False,(255,214,160),5,cv2.LINE_AA,4)
    a=L.astype(np.float32); w0,w1=int(cx-1.3*sc),int(cx+1.3*sc); y0=int(by-H*(.34 if s.V else .46)); wall=np.zeros_like(im); wall[y0:int(by),w0:w1]=(120,124,130); wall[y0:int(by),w0:w0+3]=235; wall[y0:int(by),w1-3:w1]=200; wall[y0:y0+3,w0:w1]=240; im=im+wall*.55+a; im[int(by):int(by)+2]+=60; return np.clip(bloom(im,.9,12),0,300)
def _balls(s,P,rad,col,yaw,pit,dist,cx,cy,fov=40):
    """打光的小球（按深度排序）"""
    im=np.zeros((s.H,s.W,3),np.float32); im[:]=(11,9,8); x,y,z=cam3(np.array(P,float),s,yaw,pit,dist,fov,cx,cy); f=.5*min(s.W,s.H)/math.tan(math.radians(fov)/2)
    for i in np.argsort(-z):
        R=f*rad[i]/z[i]; a=int(R+3); X0,Y0=int(x[i])-a,int(y[i])-a; xa,ya,xb,yb=max(0,X0),max(0,Y0),min(s.W,X0+2*a),min(s.H,Y0+2*a)
        if xb<=xa or yb<=ya: continue
        yy,xx=np.mgrid[ya:yb,xa:xb].astype(np.float32); nx,ny=(xx-x[i])/R,(yy-y[i])/R; r2=nx*nx+ny*ny; m=np.clip((1-np.sqrt(r2))*R+.5,0,1)[...,None]; nz=np.sqrt(np.clip(1-r2,0,1)); li=np.clip(-.45*nx-.6*ny+.66*nz,0,1); sp=np.clip(-.36*nx-.52*ny+.77*nz,0,1)**60; rim=(1-nz)**3*.5; c=(np.array(col[i])*(.10+.95*li+rim)[...,None]+230*sp[...,None]).astype(np.float32); im[ya:yb,xa:xb]=im[ya:yb,xa:xb]*(1-m)+c*m
    return im
WHT,BLK_=(236,232,228),(74,66,60)
def _he(c,yaw,r=.42):
    b=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])*.30; a,q=math.cos(yaw),math.sin(yaw); b=np.stack([b[:,0]*a-b[:,2]*q,b[:,1],b[:,0]*q+b[:,2]*a],1); return [tuple(np.array(c)+v) for v in b],[r]*4,[WHT,BLK_,WHT,BLK_]
def carbon(s,t,T,at=.55):
    """三顆氦聚成碳；白＝質子，黑＝中子"""
    u=ease(t/(T*at)); P=[];R=[];C=[]
    for k in range(3):
        a=k*2.094+t*.55; d=3.3*(1-u)+.62*u+.05*math.sin(t*9)*(u>.98)*math.exp(-(t-T*at)*2); p,r,c=_he((d*math.cos(a),d*math.sin(a)*.8,d*.25*math.sin(a*2)),t*1.1+k); P+=p;R+=r;C+=c
    cx,cy=(.5,.40) if s.V else (.60,.43); im=_balls(s,P,R,C,t*.4,.2,10.5,cx,cy); q=t-T*at
    if q>0:
        yy,xx=np.mgrid[0:s.H,0:s.W].astype(np.float32); r=np.hypot(xx-s.W*cx,yy-s.H*cy); S=min(s.W,s.H); im+=(np.exp(-(r/(S*.30))**2)*150*math.exp(-q*2.2)+np.exp(-((r-S*.6*q)/14)**2)*80*math.exp(-q*2))[...,None]*np.array([1,.9,.78],np.float32)
    return np.clip(im,0,300)
def repel(s,t,T):
    """兩顆質子越靠近推得越用力，又彈開"""
    q=(t/T*2)%1; d=2.9-2.0*math.sin(math.pi*q)**.8; cx,cy=(.5,.40) if s.V else (.58,.43); im=_balls(s,[(-d,0,0),(d,0,0)],[.62,.62],[WHT,WHT],.25,.15,10.5,cx,cy); W,H=s.W,s.H; f=max(0,1.9-d)
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); X=xx-W*cx; Y=yy-H*cy; S=min(W,H); im+=(np.exp(-(X/(S*.010*(1+f*4)))**2)*np.exp(-(Y/(S*.26))**2)*230*f)[...,None]*np.array([1,.8,.5],np.float32); return np.clip(bloom(im,.6),0,300)
def _noise(X,Y,t):
    v=0
    for k,(f,g) in enumerate(((2.1,.5),(4.3,.28),(8.9,.16),(17.,.09))):
        a=k*1.3; x=X*math.cos(a)-Y*math.sin(a); y=X*math.sin(a)+Y*math.cos(a); v=v+g*np.sin(f*x+1.7*np.sin(f*.8*y+t*(.5+.2*k))+k)*np.cos(f*y*1.1+1.3*np.sin(f*.7*x-t*.4))
    return v
def onion(s,t,T,at=.55):
    """重星的剖面：外層暗紅、越裡面越白，中心一顆鐵；塌下去再炸開"""
    W,H=s.W,s.H; k=2; w,h=W//k,H//k; cx,cy=(.5,.40) if s.V else (.60,.43); S=min(w,h)*(.40 if s.V else .42); yy,xx=np.mgrid[0:h,0:w].astype(np.float32); X,Y=(xx-w*cx)/S,(yy-h*cy)/S; r=np.hypot(X,Y); ta=T*at; q=t-ta; n=_noise(X*2,Y*2,t); r1=r+.018*n; sq=1-.82*ease(max(0,q+.45)/.45); R=np.where(r1<.17,r1/sq,r1); gap=np.clip(1-(r1<.17)*(R>.17)*1.,0,1)
    ed=[.17,.30,.46,.64,.82,1.0]; bg=[(118,112,108),(255,246,236),(214,232,255),(140,196,252),(78,128,232),(44,58,168)]; im=np.zeros((h,w,3),np.float32); lo=0
    for e,c in zip(ed,bg): m=np.clip((R-lo)*S/1.6+.5,0,1)*np.clip((e-R)*S/1.6+.5,0,1); im+=m[...,None]*np.array(c,np.float32)*(.62+.30*n+.18*((R-lo)/(e-lo)))[...,None]; im+=(np.exp(-((R-e)*S/2.2)**2)*46)[...,None]*np.array([.8,.9,1],np.float32); lo=e
    im*=(ease(t/.5)*gap)[...,None]; im+=(np.exp(-np.clip(r-1,0,9)*7)*(r>1)*70)[...,None]*np.array([.25,.35,1],np.float32)*ease(t/.5)
    if q>0:
        if not hasattr(s,'_ex'): g=np.random.default_rng(6); m=60000; d=g.normal(0,1,(m,3)); d/=np.linalg.norm(d,axis=1,keepdims=True); cl=1+.22*np.sin(d[:,0]*11+3*np.sin(d[:,1]*9+d[:,2]*4))+.16*np.sin(d[:,1]*23+4*np.sin(d[:,0]*17))+.12*np.sin(d[:,2]*37+d[:,0]*29); s._ex=(d,(.35+.65*g.uniform(0,1,m)**.4)*cl,g.uniform(.15,1,m)**2,g.uniform(0,1,m))
        d,v,B,c=s._ex; rr=v*(1-math.exp(-q*.75))*2.5; P=d*rr[:,None]; f=6/(6+P[:,2]); xi=(w*cx+P[:,0]*f*S).astype(int); yi=(h*cy-P[:,1]*f*S).astype(int); m=(xi>0)&(xi<w-1)&(yi>0)&(yi<h-1); o=np.zeros((h,w,3),np.float32); hot=np.clip(1.25-v,0,1)[:,None]; col=np.array([90,120,255.])*(1-hot)+np.array([255,235,215.])*hot; col=np.where(c[:,None]>.72,np.array([235,170,90.]),col); np.add.at(o,(yi[m],xi[m]),(col[m]*(B[m]*1.5)[:,None]*math.exp(-q*.28)).astype(np.float32)); o=o+cv2.GaussianBlur(o,(0,0),2)*1.4+cv2.GaussianBlur(o,(0,0),11)*1.3; fl=(np.exp(-(r/(.10+q*.5))**2)*420+260*np.exp(-(r/(.4+q*2.4))**1.4))*math.exp(-q*1.35); g=out(q/.18); im=im*(1-g)+(o+fl[...,None]*np.array([1,.95,.88],np.float32)+255*math.exp(-q*7))*g
    return np.clip(up(im.astype(np.float32),s),0,330)
def clocks(s,t,T):
    """兩個時鐘：靠近那條線的走得慢"""
    W,H=s.W,s.H; im=np.zeros((H,W,3),np.float32); im[:]=(243,241,241); L=Image.fromarray(im.astype(np.uint8)); d=ImageDraw.Draw(L); R=(200 if s.V else 210); C=[(W*.5,H*.255),(W*.5,H*.555)] if s.V else [(W*.32,H*.40),(W*.70,H*.40)]
    for (x,y),v,nm in zip(C,(6.0,6.0/7),('遠處','靠近那條線')):
        d.ellipse([x-R-14,y-R-14,x+R+14,y+R+14],fill=(214,216,220)); d.ellipse([x-R-10,y-R-10,x+R+10,y+R+10],fill=(38,39,42)); d.ellipse([x-R,y-R,x+R,y+R],fill=(250,250,251))
        for k in range(60):
            a=k*math.pi/30; l=.86 if k%5==0 else .93; d.line([x+R*l*math.sin(a),y-R*l*math.cos(a),x+R*.97*math.sin(a),y-R*.97*math.cos(a)],fill=(40,41,44),width=7 if k%5==0 else 3)
        a=t*v*.52; 
        for aa,l,wd,c in((a/12+.9,.52,15,(34,35,38)),(a,.80,8,(34,35,38))): d.line([x-R*.12*math.sin(aa),y+R*.12*math.cos(aa),x+R*l*math.sin(aa),y-R*l*math.cos(aa)],fill=c,width=wd)
        d.ellipse([x-11,y-11,x+11,y+11],fill=(34,35,38)); d.text((x,y+R+(52 if s.V else 62)),nm,font=font(MED,40),fill=(96,99,105),anchor='mm')
    return np.asarray(L).astype(np.float32)[...,::-1].copy()
def levels(s,t,T):
    """碳的能量階梯：剛剛好那一階亮起來"""
    W,H=s.W,s.H; im=np.zeros((H,W,3),np.float32); im[:]=(12,10,9); x0,x1=(150,W-150) if s.V else (W*.40,W*.86); yb,yt=(H*.66,H*.24) if s.V else (H*.76,H*.16); y=lambda e:yb-(yb-yt)*e/9.; L=np.zeros((H,W,3),np.uint8); q=ease((t-T*.35)/.7)
    for e,c in((0,170),(4.44,120),(9.0,90)): cv2.line(L,(int(x0),int(y(e))),(int(x1),int(y(e))),(c,c,c),5,cv2.LINE_AA)
    n=int(x0+(x1-x0)*q); cv2.line(L,(int(x0),int(y(7.65))),(max(int(x0),n),int(y(7.65))),(255,214,150),9,cv2.LINE_AA); yb2=y(7.28); 
    for k in range(18): a=x0+(x1-x0)*k/18; cv2.line(L,(int(a),int(yb2)),(int(a+(x1-x0)/36),int(yb2)),(110,150,235),3,cv2.LINE_AA)
    im=bloom(im+L.astype(np.float32),1.0,10); s.text(im,x0,y(0)+18,'碳',MED,46,(210,212,216)); s.text(im,x0,y(7.28)+14,'三顆氦合起來的能量',MED,38,(235,170,130)); s.text(im,x0,y(7.65)-74,'剛剛好的那一階',MED,50,(170,220,255),q); return np.clip(im,0,300)
SC=dict(blackhole=blackhole(),bh2=blackhole(15,9,14,70,-14),spacetime=spacetime,galaxies=galaxies,ignite=ignite,tunnel=tunnel,carbon=carbon,repel=repel,onion=onion,clocks=clocks,levels=levels)
if __name__=='__main__':
    import time; from film2 import Film2
    o=[]
    for m in 'LV':
        s=Film2(m); s.subs=[]; r=[]
        for k in sys.argv[2:] or SC:
            for u in(.35,.85):
                a=time.time(); im=SC[k](s,6*u,6.); print(m,k,u,round(time.time()-a,2)); r.append(cv2.resize(np.clip(im,0,255).astype(np.uint8),(400,225) if m=='L' else (225,400)))
        c=4 if m=='L' else 7
        while len(r)%c: r.append(np.zeros_like(r[0]))
        o.append(np.vstack([np.hstack(r[i:i+c]) for i in range(0,len(r),c)]))
    w=max(x.shape[1] for x in o); cv2.imwrite(sys.argv[1],np.vstack([np.pad(x,((0,0),(0,w-x.shape[1]),(0,0))) for x in o]))
