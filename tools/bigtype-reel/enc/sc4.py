"""第 4 集場景。f(s,t,T)->BGR float32"""
import sys,os
import sc3
from sc3 import *; from sc3 import _ball,_balls,_noise
def _xy(s): yy,xx=np.mgrid[0:s.H,0:s.W].astype(np.float32); return xx,yy
def _gyri(n=640,it=46):
    """腦溝紋路：反覆模糊再加強對比，長出迷宮狀的摺"""
    fn=CA+'gyri.npy'
    if os.path.exists(fn): return np.load(fn)
    g=np.random.default_rng(8).normal(0,1,(n,n)).astype(np.float32)
    for i in range(it): d=cv2.GaussianBlur(g,(0,0),5.2)-cv2.GaussianBlur(g,(0,0),9.4); g=np.tanh(d/d.std()*1.5)
    g=cv2.GaussianBlur(g,(0,0),2.4); np.save(fn,g); return g
def split(s,t,T):
    """左右腦（俯視）：中間的連線斷開；左邊一直在放光（說話）"""
    W,H=s.W,s.H; cx,cy=ctr(s,.60,.45,.41); S=min(W,H)*(.43 if s.V else .40); xx,yy=_xy(s); u=ease((t-.5)/(T*.45)); gap=.015+.11*u; im=dark(s); X,Y=(xx-W*cx)/S,(yy-H*cy)/S; im+=(np.exp(-(X*X+Y*Y)/2.6)*26)[...,None]*np.array([1.1,1,.9],np.float32); G=_gyri(); n=G.shape[0]
    Lk=np.zeros((H,W,3),np.uint8)
    for i in range(30):
        y=-.44+i*.030; q=np.clip((u*1.5-(i*7%11)/22)/.5,0,1)
        for sg in(-1,1): x1=sg*(gap+.06); x0=sg*(gap*q); cv2.line(Lk,(int(cx*W+x1*S),int(cy*H+y*S)),(int(cx*W+x0*S),int(cy*H+(y+q*.03*math.sin(i*3.1))*S)),(196,204,222),max(1,int(S*.006)),cv2.LINE_AA)
    im+=Lk.astype(np.float32)*.8
    for sg,c,gl in((-1,(150,164,214),(60,140,255)),(1,(206,188,170),(255,190,120))):
        x=(X-sg*gap)*sg; wob=.018*np.sin(Y*9+sg)+.012*np.sin(Y*21); el=(np.hypot(x/.66,(Y+.03)/(.90+.05*np.clip(Y,0,1)))-1)*.66+wob; a_,b_=el,-x+.012; k=.16; h_=np.clip(.5+.5*(a_-b_)/k,0,1); d=b_*(1-h_)+a_*h_+k*h_*(1-h_); m=np.clip(-d*S+.5,0,1)
        g=cv2.remap(G,((x*.62+.16)*n*.95).astype(np.float32),((Y*.47+.5)*n*.95).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); dome=np.sqrt(np.clip(-d*3.0,0,1)); ht=(dome*.42+np.tanh(g*1.9)*.030*np.clip(-d*14,0,1)).astype(np.float32); ht=cv2.GaussianBlur(ht,(0,0),S/300); nx=-cv2.Sobel(ht,cv2.CV_32F,1,0,ksize=3)/8*S; ny=-cv2.Sobel(ht,cv2.CV_32F,0,1,ksize=3)/8*S; il=1/np.sqrt(nx*nx+ny*ny+1); L=np.clip((-.50*nx-.58*ny+.64)*il,0,1); sp=np.clip((-.28*nx-.34*ny+.90)*il,0,1)**38; ao=.34+.66*np.clip(g*1.1+.75,0,1); p=(.5+.5*math.sin(t*5.2)*math.sin(t*2.1)) if sg<0 else .0; f=np.exp(-((x-.42)**2+(Y-.02)**2)/.055)*p*u
        col=np.array(c,np.float32)*((.10+.98*L)*ao)[...,None]+(sp*90)[...,None]+(f*(.35+ao))[...,None]*np.array(gl,np.float32)*.95; im=im*(1-m[...,None])+col*m[...,None]
    return np.clip(bloom(im,.35),0,300)
def libet(s,t,T):
    """左：鐘面上的光點；右（直式在下）：腦訊號先升起，想動的感覺後到，手最後動"""
    W,H=s.W,s.H; im=Image.new('RGB',(W,H),(246,245,245)); d=ImageDraw.Draw(im); R=W*.22 if s.V else H*.19; cx,cy=(W*.5,H*.235) if s.V else (W*.25,H*.40); ink=(30,31,34); gr=(176,178,184); red=(214,60,48); blu=(40,110,200); S=1 if not s.V else 1.05
    d.ellipse([cx-R,cy-R,cx+R,cy+R],outline=ink,width=5)
    for i in range(60): a=i*math.pi/30; q=.90 if i%5 else .84; d.line([cx+R*q*math.sin(a),cy-R*q*math.cos(a),cx+R*.95*math.sin(a),cy-R*.95*math.cos(a)],fill=ink if i%5==0 else gr,width=4 if i%5==0 else 2)
    a=t*2*math.pi/2.56; r=R*.066; px,py=cx+R*.72*math.sin(a),cy-R*.72*math.cos(a); d.ellipse([px-r,py-r,px+r,py+r],fill=red)
    x0,x1=(W*.10,W*.90) if s.V else (W*.47,W*.93); yb=H*.56 if s.V else H*.56; am=H*.115 if s.V else H*.27; u=np.clip(t/(T*.72),0,1); n=400; xs=np.linspace(0,1,n); rg=np.random.default_rng(5); nz=np.convolve(rg.normal(0,1,n+30),np.ones(9)/9,'valid')[:n]*.055; ys=nz+np.clip((xs-.38)/.46,0,1)**1.7; m=max(2,int(n*u)); P=[(x0+(x1-x0)*xs[i],yb-am*ys[i]) for i in range(m)]; d.line([x0,yb,x1,yb],fill=gr,width=2); d.line(P,fill=blu,width=7,joint='curve')
    f=font(MED,40 if s.V else 34)
    for q,lab,c in((.44,'腦訊號出現',blu),(.70,'覺得想動',red),(.84,'手動了',ink)):
        e=out((u-q)/.05)
        if u>q: X=x0+(x1-x0)*q; d.line([X,yb+10,X,yb+10+(70+ (58 if lab=='覺得想動' else 0))*e],fill=c,width=4); d.text((X,yb+(88 if lab!='覺得想動' else 146)),lab,font=f,fill=tuple(int(246-(246-v)*e) for v in c),anchor='mt')
    return np.asarray(im).astype(np.float32)[...,::-1].copy()
def drift(s,t,T):
    """雜訊高高低低，剛好越過線就動"""
    W,H=s.W,s.H; im=dark(s); n=900; rg=np.random.default_rng(21); z=np.zeros(n)
    for i in range(1,n): z[i]=z[i-1]*.985+rg.normal(0,.052)
    z=np.convolve(z,np.ones(5)/5,'same'); z/=np.abs(z).max(); L=np.zeros((H,W,3),np.uint8); cy=H*(.42 if s.V else .46); am=H*(.13 if s.V else .24); th=.62; off=t*58; vis=int(W*.86); x0=W*.07; yt=cy-am*th
    for x in range(int(x0),int(x0+vis),26): cv2.line(L,(x,int(yt)),(x+13,int(yt)),(120,124,132),2,cv2.LINE_AA)
    N=260; P=[]; i0=(off)%(n-N-2); xs=x0+np.arange(N)/N*vis*.92; iz=i0+np.arange(N); v=np.interp(iz,np.arange(n),z); ys=cy-am*v; pts_=np.stack([xs*16,ys*16],1).astype(np.int32); cv2.polylines(L,[pts_],False,(225,180,110),4,cv2.LINE_AA,4); im+=L.astype(np.float32); G=np.zeros((H,W,3),np.float32)
    hot=v>th
    for i in np.where(hot)[0][::2]: cv2.circle(G,(int(xs[i]),int(ys[i])),6,(70,150,255),-1,cv2.LINE_AA)
    hd=(int(xs[-1]),int(ys[-1])); cv2.circle(G,hd,13 if v[-1]<th else 24,(255,235,210) if v[-1]<th else (90,180,255),-1,cv2.LINE_AA); return np.clip(im+G+cv2.GaussianBlur(G,(0,0),14)*2.4+cv2.GaussianBlur(G,(0,0),50)*2,0,300)
def star(s,t,T,split_=.40):
    """鏡中描星：第一天歪，第三天準"""
    W,H=s.W,s.H; im=Image.new('RGB',(W,H),(246,245,245)); d=ImageDraw.Draw(im); R=W*.20 if s.V else H*.25; C=[(W*.5,H*.20),(W*.5,H*.50)] if s.V else [(W*.29,H*.42),(W*.71,H*.42)]; f=font(MED,42)
    def sp(R): return [(R*(1 if i%2==0 else .42)*math.sin(i*math.pi/5),-R*(1 if i%2==0 else .42)*math.cos(i*math.pi/5)) for i in range(11)]
    for j,(cx,cy) in enumerate(C):
        o=ease((t-(0 if j==0 else T*split_))/.5); 
        if o<=0: continue
        col=int(246-60*o)
        for r in(R*1.0,R*.80): p=[(cx+x,cy+y) for x,y in sp(r)]; d.line(p,fill=(col,col+1,col+5),width=3,joint='curve')
        u=np.clip((t-(.3 if j==0 else T*split_+.3))/(T*(split_-.06 if j==0 else 1-split_-.12)),0,1); base=np.array(sp(R*.90)); n=420; q=np.linspace(0,10,n); xx=np.interp(q,range(11),base[:,0]); yy=np.interp(q,range(11),base[:,1]); rg=np.random.default_rng(4+j); w=lambda k:np.convolve(rg.normal(0,1,n+k-1),np.ones(k)/k**.5,'valid')
        am=R*(.060 if j==0 else .006); xx=xx+w(21)*am; yy=yy+w(21)*am; m=max(2,int(n*u)); d.line([(cx+a,cy+b) for a,b in zip(xx[:m],yy[:m])],fill=(214,60,48) if j==0 else (40,110,200),width=7,joint='curve'); x_,y_=cx+xx[m-1],cy+yy[m-1]; d.ellipse([x_-9,y_-9,x_+9,y_+9],fill=(30,31,34)); d.text((cx,cy+R*1.18),'第一天' if j==0 else '第三天',font=f,fill=tuple(int(246-(246-v)*o) for v in(60,61,66)),anchor='mt')
    return np.asarray(im).astype(np.float32)[...,::-1].copy()
# ---- 手印
def _hand(X,Y):
    """手掌的距離場（單位：掌寬約 1）"""
    def cap(ax,ay,bx,by,ra,rb): px,py=X-ax,Y-ay; dx,dy=bx-ax,by-ay; h=np.clip((px*dx+py*dy)/(dx*dx+dy*dy),0,1); return np.hypot(px-dx*h,py-dy*h)-(ra+(rb-ra)*h)
    d=np.hypot(X/1.0,(Y-.10)/1.12)-.50
    for a in[(-.36,-.20,-.60,-1.05,.135,.095),(-.13,-.34,-.20,-1.36,.14,.10),(.12,-.34,.17,-1.42,.14,.10),(.35,-.18,.52,-1.14,.135,.092),(.30,.34,.98,-.26,.165,.105),(0,.35,.02,1.5,.34,.33)]:
        q=cap(*a); k=.10; h=np.clip(.5+.5*(q-d)/k,0,1); d=q*(1-h)+d*h-k*h*(1-h)
    return d
def stencil(s,t,T,hold=.62):
    """噴顏料，手拿開，牆上留下手印"""
    W,H=s.W,s.H; cx,cy=ctr(s,.60,.50,.45); S=min(W,H)*(.235 if s.V else .235); xx,yy=_xy(s); X,Y=(xx-W*cx)/S,(yy-H*cy)/S
    if not hasattr(s,'_hs'):
        n=sum(_noise(X*f+f,Y*f,f)/f**.75 for f in(.7,1.6,3.5,8,19)); g=cv2.GaussianBlur(n.astype(np.float32),(0,0),1.1); gx=cv2.Sobel(g,cv2.CV_32F,1,0,ksize=3); gy=cv2.Sobel(g,cv2.CV_32F,0,1,ksize=3); L=np.clip(.86-(cv2.GaussianBlur(gx,(0,0),1.6)*.9+cv2.GaussianBlur(gy,(0,0),1.6)*1.1)*3.0,.45,1.3); wall=np.array([118,150,178],np.float32)*(.80+.20*n)[...,None]*L[...,None]; rg=np.random.default_rng(3); sp=rg.uniform(0,1,(H,W)).astype(np.float32); sp=cv2.GaussianBlur(sp,(0,0),.9); sp=(sp-sp.min())/(sp.max()-sp.min()); s._hs=(wall,_hand(X,Y),sp,n)
    wall,d,sp,n=s._hs; u=np.clip(t/(T*hold),0,1); ang=np.arctan2(Y+.1,X); q=np.clip(u*1.35-(.5+.5*np.sin(ang*1.0+.6))*.35,0,1); dn=np.exp(-np.clip(d-.02,0,9)**1.2/.42)*q*(1.0+.35*n); cov=np.clip((dn*1.55-sp)*5,0,1)*(d>.005); cov=np.maximum(cov,np.clip(dn*1.1-.15,0,1)*(d>.005)*.75); red=np.array([34,48,128],np.float32)*(.85+.25*n)[...,None]; im=wall*(1-cov[...,None]*.88)+red*cov[...,None]*.88
    o=1-ease((t-T*hold)/.9)
    if o>0:
        sh=1-ease((t-T*hold)/.9); X2,Y2=X-.0-(1-sh)*.9,Y-(1-sh)*2.6; dh=_hand(X2,Y2); m=np.clip(-dh*S*.5+.5,0,1)[...,None]; hh=np.sqrt(np.clip(-dh*3.2,0,1)); gx=cv2.Sobel(cv2.GaussianBlur(hh.astype(np.float32),(0,0),3),cv2.CV_32F,1,0,ksize=5)/30; gy=cv2.Sobel(cv2.GaussianBlur(hh.astype(np.float32),(0,0),3),cv2.CV_32F,0,1,ksize=5)/30; L=np.clip(.62-(-gx*3.2-gy*4.2)*-1,.12,1.25); shd=np.clip(1-np.clip(_hand(X2-.07,Y2-.10),0,9)/.16,0,1)[...,None]*.55; im=im*(1-shd*(1-m)); sk=np.array([62,84,120],np.float32)*L[...,None]; sk=sk*(1-.35*np.clip(q-.2,0,1)[...,None]*(sp>.52)[...,None])+np.array([30,42,112],np.float32)*(.35*np.clip(q-.2,0,1)[...,None]*(sp>.52)[...,None]); im=im*(1-m)+sk*m
    fl=.90+.10*math.sin(t*9)*math.sin(t*5.3); lx,ly=-1.6,-1.3; im=im*(1.28*np.exp(-((X-lx*.3)**2+(Y-ly*.2)**2)/13)+.10)[...,None]*fl*np.array([.78,.95,1.12],np.float32); return np.clip(im,0,290)
# ---- 大水槽
def tank(s,t,T):
    """站在大水槽裡面：牆上滿滿的金色感光球，水裡一顆質子。簡化示意"""
    if not hasattr(s,'_tk'):
        P=[];N=72
        for r in range(26):
            for i in range(N): a=i*6.2832/N; P.append((math.cos(a)*4,(r-12.5)*.33,math.sin(a)*4,-math.cos(a),0,-math.sin(a)))
        for y,ny in((-4.3,1),(4.3,-1)):
            for i in np.arange(-3.7,3.8,.35):
                for j in np.arange(-3.7,3.8,.35):
                    if i*i+j*j<3.75**2: P.append((i,y,j,0,ny,0))
        s._tk=np.array(P,np.float32)
    A=s._tk; cx,cy=.5,(.43 if s.V else .46); yaw=.3+t*.055; im=np.zeros((s.H,s.W,3),np.float32); im[:]=(20,13,7); k=2; W,H=s.W//k,s.H//k; c,q=math.cos(yaw),math.sin(yaw); x=A[:,0]*c-A[:,2]*q; z=A[:,0]*q+A[:,2]*c; y=A[:,1]; nx=A[:,3]*c-A[:,5]*q; nz=A[:,3]*q+A[:,5]*c; ny=A[:,4]; z=z+2.6; f=.62*max(W,H) if not s.V else .62*H; m=z>.55; B=np.zeros((H,W,3),np.float32); X=W*cx+f*x/np.maximum(z,.1); Y=H*cy+f*y/np.maximum(z,.1); o=np.argsort(-z); ring=(t*1.1)%3.2
    for i in o:
        if not m[i]: continue
        R=f*.145/z[i]
        if X[i]<-R or X[i]>W+R or Y[i]<-R or Y[i]>H+R: continue
        fo=abs(nx[i]*x[i]+ny[i]*y[i]+nz[i]*(z[i]))/math.sqrt(x[i]**2+y[i]**2+z[i]**2); fg=math.exp(-z[i]/7.5); ax=(max(1,int(R*16)),max(1,int(R*16*max(.30,fo)) if abs(ny[i])>.5 else int(R*16))); ax2=ax if abs(ny[i])>.5 else (max(1,int(R*16*max(.30,fo))),int(R*16)); p=(int(X[i]*16),int(Y[i]*16)); hue=np.array([40,120,196.])*(.22+.95*fg)
        cv2.ellipse(B,p,ax2,0,0,360,tuple(float(v) for v in hue*.55),-1,cv2.LINE_AA,4); cv2.ellipse(B,(p[0]-int(R*3),p[1]-int(R*4)),(max(1,int(ax2[0]*.62)),max(1,int(ax2[1]*.62))),0,0,360,tuple(float(v) for v in hue*1.15),-1,cv2.LINE_AA,4); cv2.ellipse(B,(p[0]-int(R*5),p[1]-int(R*6)),(max(1,int(ax2[0]*.2)),max(1,int(ax2[1]*.2))),0,0,360,tuple(float(v) for v in hue*1.9+30*fg),-1,cv2.LINE_AA,4)
    im+=up(cv2.GaussianBlur(B,(0,0),.7),s); xx,yy=_xy(s); S=min(s.W,s.H); r=np.hypot(xx-s.W*cx,yy-s.H*cy)/S; pu=1+.12*math.sin(t*3); im=im*(1-.45*np.exp(-(r/.3)**2))[...,None]+(np.exp(-(r/.011)**2)*400+50*np.exp(-(r/(.05*pu))**1.3)+14/(1+(r/.1)**2))[...,None]*np.array([1,.86,.66],np.float32)+(np.exp(-((r-.085)/.0022)**2)*60)[...,None]; return np.clip(im,0,310)
def fade(s,t,T):
    """星星一顆一顆熄掉，最後剩一顆紅的"""
    if not hasattr(s,'_fd'): r=np.random.default_rng(12); n=2600; s._fd=(r.uniform(0,1,n),r.uniform(0,1,n),r.power(.45,n)*-1+1,r.uniform(0,1,n),r.uniform(0,1,n))
    x,y,b,o,c=s._fd; u=ease(t/(T*.92)); k=2; W,H=s.W//k,s.H//k; on=np.clip((1.02-u*1.05-o*.98+.0)/.05+.0,0,1); on=np.clip(((1-o)-u*1.04+.04)/.04,0,1); die=np.clip(1-np.abs(((1-o)-u*1.04)/.05),0,1); B=np.zeros((H,W,3),np.float32); red=np.clip(u*1.3,0,1); cb=np.stack([255-170*np.maximum(c*.6,red*.9),230-110*np.maximum(c*.5,red*.8),225+30*red+0*c],1); v=(b**2*420+50)*on*(1+die*1.6); np.add.at(B,((y*(H-1)).astype(int),(x*(W-1)).astype(int)),(cb*v[:,None]/255).astype(np.float32)); im=B+cv2.GaussianBlur(B,(0,0),1.3)*3.2+cv2.GaussianBlur(B,(0,0),6)*5; im=up(im,s)+np.array([9,7,6],np.float32); cx,cy=ctr(s,.5,.42,.40); xx,yy=_xy(s); r=np.hypot(xx-s.W*cx,yy-s.H*cy)/min(s.W,s.H); im+=((np.exp(-(r/.006)**2)*420+70*np.exp(-(r/.03)**1.2)))[...,None]*np.array([.22,.42,1],np.float32)*(.45+.55*u)*(.9+.1*math.sin(t*4)); return np.clip(im,0,300)
def curl(s,t,T):
    """平面放大：每一點上都捲著小小的圈"""
    cx,cy=ctr(s,.56,.46); z=ease(t/(T*.72)); d=17*(1-z)+8.2*z; yaw=.35+t*.05; g=np.arange(-9,9.01,1.); P=[];C=[]; n=230
    for a in g:
        q=np.linspace(-9,9,500); P+=[np.stack([q,0*q,0*q+a],1),np.stack([0*q+a,0*q,q],1)]; C+=[np.tile([150,112,70],(1000,1))]
    R=.36; rv=ease((t-T*.22)/(T*.4)); w=np.linspace(0,6.283,n)
    if rv>0:
        for a in g:
            for b in g:
                if abs(a)+abs(b)>11: continue
                ph=(a*.7+b*.4); P.append(np.stack([a+R*rv*np.sin(w)*math.cos(ph),R*rv*(1-np.cos(w)),b+R*rv*np.sin(w)*math.sin(ph)],1)); h=(.5+.5*np.cos(w-t*2.6-ph))**4; C.append(np.stack([70+110*h,130+110*h,235+20*h],1)*(.55+1.3*h)[:,None])
    P=np.vstack(P);C=np.vstack(C).astype(np.float32); x,y,zz=cam3(P,s,yaw,.42,d,44,cx,cy); fg=np.clip(1.5-zz/ (d*1.9),.06,1); return np.clip(dark(s)+pts(s,P,C*fg[:,None],yaw,.42,d,cx,cy,gain=.5,b1=1.1,b2=8),0,300)
def crunch(s,t,T):
    """倒帶：網格和光點往中間擠，最後方程式的格子碎掉"""
    u=(t/T)**1.3; cx,cy=ctr(s,.5,.44,.41); S=min(s.W,s.H); r=np.random.default_rng(4); n=15000
    if not hasattr(s,'_cr'): q=r.normal(0,1,(n,3)); q/=np.linalg.norm(q,axis=1,keepdims=True); s._cr=q*r.uniform(0,1,(n,1))**(1/3)*3.6,r.uniform(.2,1,n)
    P,b=s._cr; k=(1-u)**1.6+.035; a=u*2.2; R=np.array([[math.cos(a),0,math.sin(a)],[0,1,0],[-math.sin(a),0,math.cos(a)]]); jit=r.normal(0,1,(n,3))*.05*np.clip((u-.72)/.28,0,1); Q=(P*k)@R.T+jit; h=u; col=np.stack([255-90*h+0*b,190+40*h-0*b,150+105*h+0*b],1)*b[:,None]; col=col*(1-.0*h); im=dark(s)+pts(s,Q,col,.2,.2,8,cx,cy,gain=.20+.05*h,b1=1.2,b2=9); xx,yy=_xy(s); rr=np.hypot(xx-s.W*cx,yy-s.H*cy)/S; im+=(np.exp(-(rr/(.03+.10*u))**1.2)*330*u**2.2)[...,None]*np.array([.72,.9,1],np.float32); return np.clip(im,0,320)
SC=dict(split=split,libet=libet,drift=drift,star=star,stencil=stencil,tank=tank,fade=fade,curl=curl,crunch=crunch)
if __name__=='__main__':
    import time; from film2 import Film2
    o=[]
    for m in 'LV':
        s=Film2(m); s.subs=[]; r=[]
        for k in sys.argv[2:] or SC:
            for u in map(float,os.environ.get('US','.3,.6,.95').split(',')):
                a=time.time(); im=SC[k](s,6*u,6.); print(m,k,u,round(time.time()-a,2),flush=True); r.append(cv2.resize(np.clip(im,0,255).astype(np.uint8),(480,270) if m=='L' else (225,400)))
        c=6 if m=='L' else 12
        while len(r)%c: r.append(np.zeros_like(r[0]))
        o.append(np.vstack([np.hstack(r[i:i+c]) for i in range(0,len(r),c)]))
    w=max(x.shape[1] for x in o); cv2.imwrite(sys.argv[1],np.vstack([np.pad(x,((0,0),(0,w-x.shape[1]),(0,0))) for x in o]))
