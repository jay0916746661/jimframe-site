"""粒子動畫：加法疊光、景深、拖尾。全部是示意，不代表真實比例。"""
import numpy as np,cv2,math
HOT=[14,44,98]
RGB=np.array([[70,95,255],[110,235,130],[255,140,60]],np.float32)  # BGR：紅綠藍「色荷」示意
def splat(buf,x,y,col,r):
    """每顆畫成柔光點；r 為半徑（像素）"""
    H,W=buf.shape[:2]
    for px,py,c,q in zip(x,y,col,r):
        R=int(max(3,q*4)); x0,y0=int(px)-R,int(py)-R
        a0,b0,a1,b1=max(0,x0),max(0,y0),min(W,x0+2*R+1),min(H,y0+2*R+1)
        if a1<=a0 or b1<=b0: continue
        yy=np.arange(b0,b1)-py; xx=np.arange(a0,a1)-px; d2=yy[:,None]**2+xx[None]**2; g=np.exp(-d2/(q*q))+.16*np.exp(-d2/(q*q*5)); buf[b0:b1,a0:a1]+=g[...,None]*c
def glow(b,W,H,k):
    s=cv2.resize(b,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA); g=cv2.GaussianBlur(s,(0,0),6)*.55+cv2.GaussianBlur(s,(0,0),24)*.75; b=b+cv2.resize(g,(b.shape[1],b.shape[0])); return cv2.resize(b,(W,H),interpolation=cv2.INTER_CUBIC) if k!=1 else b
class Soup:
    """夸克湯：到處亂跑、碰撞、變大變冷"""
    def __init__(s,W,H,n=420,seed=2,hot=1.0):
        r=np.random.default_rng(seed); s.W,s.H=W,H; s.p=r.uniform(-1.25,1.25,(n,3)); s.v=r.normal(0,1,(n,3)); s.v/=np.linalg.norm(s.v,axis=1,keepdims=True); s.c=r.integers(0,3,n); s.ph=r.uniform(0,9,(n,3)); s.sz=r.uniform(.7,1.4,n)
    def pos(s,t,sp): 
        q=s.p+s.v*t*sp+.09*np.sin(s.ph+t*np.array([5.1,4.3,6.2])*sp); return (q+1.25)%2.5-1.25
    def draw(s,t,sp=.9,zoom=1,cool=0,bg=1,trail=4,dens=1):
        k=2; W,H=s.W//k,s.H//k; b=np.zeros((H,W,3),np.float32); f=.62*max(W,H)*zoom; n=int(len(s.p)*dens)
        yy,xx=np.mgrid[0:H,0:W].astype(np.float32); d=np.hypot(xx-W/2,yy-H*.45)/max(W,H); hot=np.array(HOT,np.float32)*(1-cool)+np.array([26,12,5],np.float32)*cool; b+=np.exp(-(d/.42)**2)[...,None]*hot*bg
        for j in range(trail):
            q=s.pos(t-j*.011,sp)[:n]; z=q[:,2]+2.1; x=W/2+q[:,0]*f/z; y=H*.45+q[:,1]*f/z; r=np.clip(s.sz[:n]*9.5/z,1.2,20)*(zoom**.5); a=(.95-.22*j)*np.clip(1.7-z*.42,.10,1); c=RGB[s.c[:n]]*a[:,None]*.62; m=(z>.35)&(x>-60)&(x<W+60)&(y>-60)&(y<H+60); splat(b,x[m],y[m],c[m],r[m])
        return np.clip(glow(b,s.W,s.H,k),0,400)
def trio(W,H,t,join=1.0,scale=1.0,spin=2.6,cx=.5,cy=.42,amp=1,storm=1.0,shell=1.0):
    """三個夸克＋把它們拉住的力。join 0＝散開，1＝抱在一起"""
    k=2; w,h=W//k,H//k; b=np.zeros((h,w,3),np.float32); R=min(w,h)*.21*scale; X,Y=w*cx,h*cy
    def P(i,t):
        a=t*spin+i*2.0944; rr=R*(1+.17*math.sin(t*5.3+i*2.1)*amp)*(1+(1-join)*3.4); wob=a+.35*math.sin(t*3.1+i*1.7)*amp; return X+rr*math.cos(wob),Y+rr*math.sin(wob)*(.80+.16*math.sin(t*1.1))
    if shell>0:
        yy,xx=np.mgrid[0:h,0:w].astype(np.float32); d=np.hypot(xx-X,yy-Y)/R; b+=(np.exp(-((d-1.55)/.20)**2)*34+np.exp(-(d/1.35)**2)*60)[...,None]*np.array([.22,.5,1],np.float32)*join*shell
    r=np.random.default_rng(5)
    if join>.35:   # 強力場：很多條抖動的線
        L=np.zeros((h,w,3),np.uint8); ps=[P(i,t) for i in range(3)]; c0=(X,Y)
        for i in range(3):
            for m in range(11):
                ph=r.uniform(0,6.28,4); u=np.linspace(0,1,110); ax,ay=ps[i]; bx,by=ps[(i+1)%3]; e=np.sin(np.pi*u); am=R*.34*storm*(m/10+.12)
                nx=ax+(bx-ax)*u+e*am*(np.sin(u*7+ph[0]+t*13)+.45*np.sin(u*13+ph[1]-t*19)); ny=ay+(by-ay)*u+e*am*(np.cos(u*6+ph[2]-t*15)+.45*np.sin(u*14+ph[3]+t*17)); q=(join-.35)/.65*(1-.055*m)
                cv2.polylines(L,[(np.stack([nx,ny],1)*16).astype(np.int32)],False,(int(60*q),int(150*q),int(255*q)),1,cv2.LINE_AA,4)
        b+=L.astype(np.float32)*.85
    for i in range(3):
        for j in range(12):
            x,y=P(i,t-j*.013); splat(b,[x],[y],[RGB[i]*(1.5 if j==0 else .42*(1-j/12))],[R*.125*(1-.04*j)])
        x,y=P(i,t); splat(b,[x],[y],[np.array([210,225,235])*1.0],[R*.055])
    return np.clip(glow(b,W,H,k),0,420)
class Field:
    """星系遠離／倒帶：真實哈伯影像裡的小星系當貼圖"""
    def __init__(s,W,H,path,n=1100,seed=4):
        im=cv2.imread(path).astype(np.float32); s.W,s.H=W,H; r=np.random.default_rng(seed); g=cv2.GaussianBlur(im.mean(-1),(0,0),5); s.t=[]
        for _ in range(46):
            y,x=np.unravel_index(np.argmax(g),g.shape); R=26
            if R<x<im.shape[1]-R and R<y<im.shape[0]-R:
                p=im[y-R:y+R,x-R:x+R]; yy,xx=np.mgrid[-R:R,-R:R]; w=np.clip(1.25-np.hypot(xx,yy)/R*1.35,0,1)[...,None]; s.t.append(np.clip(p-52,0,255)*1.15*w)
            g[max(0,y-34):y+34,max(0,x-34):x+34]=0
        a=r.uniform(0,6.283,n); d=np.sqrt(r.uniform(.002,1,n)); s.x=np.cos(a)*d; s.y=np.sin(a)*d; s.k=r.integers(0,len(s.t),n); s.z=r.uniform(.5,1.5,n); s.r=r.uniform(0,360,n)
    def draw(s,sc,streak=0,hot=0,cx=.5,cy=.44,yaw=0):
        W,H=s.W,s.H; b=np.zeros((H,W,3),np.float32); D=max(W,H)*.75
        for i in range(len(s.x)):
            x=W*cx+s.x[i]*D*sc; y=H*cy+s.y[i]*D*sc; 
            for q in range(1+3*(streak>0)):
                f=1-q*.05*streak; X=W*cx+(x-W*cx)*f; Y=H*cy+(y-H*cy)*f; z=max(.12,s.z[i]*(.45+.75*min(1.4,sc))); S=int(31*z*z); S=max(4,S); x0,y0=int(X-S/2),int(Y-S/2)
                if x0<-S or y0<-S or x0>=W or y0>=H: continue
                t=cv2.resize(s.t[s.k[i]],(S,S),interpolation=cv2.INTER_AREA if S<52 else cv2.INTER_CUBIC); t=cv2.warpAffine(t,cv2.getRotationMatrix2D((S/2,S/2),s.r[i],1),(S,S)); a0,b0,a1,b1=max(0,x0),max(0,y0),min(W,x0+S),min(H,y0+S)
                if a1>a0 and b1>b0: b[b0:b1,a0:a1]+=t[b0-y0:b1-y0,a0-x0:a1-x0]*(.9 if q==0 else .30/q)
        if hot>0:
            yy,xx=np.mgrid[0:H//4,0:W//4].astype(np.float32); d=np.hypot(xx*4-W*cx,yy*4-H*cy)/D; g=(np.exp(-(d/(.05+.55*sc))**2)*330*hot)[...,None]*np.array([.30,.62,1],np.float32); b+=cv2.resize(g,(W,H))
        return b
def fuse(W,H,t,T,cx=.5,cy=.42):
    """質子（橘）＋中子（灰藍）先兩兩黏住，再黏成氦"""
    k=2;w,h=W//k,H//k;b=np.zeros((h,w,3),np.float32);X,Y=w*cx,h*cy;R=min(w,h)*.06;e=lambda a,d:(lambda u:u*u*(3-2*u))(min(1,max(0,(t/T-a)/d)))
    j1,j2=e(.10,.22),e(.48,.24); P=np.array([90,150,255.]);N=np.array([235,190,150.]); big=min(w,h)*.38
    for s_,c0 in((-1,0),(1,1)):
        px=X+s_*(big*(1-j2)+R*.62*j2); py=Y+s_*(-14)*(1-j2)*1.0
        for q,col in((-1,P),(1,N)):
            sp=(R*3.4*(1-j1)+R*.78); a=t*(1.6+2.0*j1)*s_+(0 if q<0 else math.pi)+c0*1.57*j2; x=px+math.cos(a)*sp*(1-.15*j2); y=py+math.sin(a)*sp*(1-.15*j2); splat(b,[x],[y],[col*1.15],[R]); splat(b,[x-R*.25],[y-R*.3],[np.array([200,215,225.])*.55],[R*.35])
    f=math.exp(-((t/T-.33)/.022)**2)+1.6*math.exp(-((t/T-.725)/.03)**2); yy,xx=np.mgrid[0:h,0:w].astype(np.float32); b+=(np.exp(-(np.hypot(xx-X,yy-Y)/(R*(4+5*f)))**2)*210*f)[...,None]*np.array([.4,.7,1],np.float32); return np.clip(glow(b,W,H,k),0,430)
class Gas:
    """暗裡的氣體：某些地方多一點點，重力慢慢把它拉攏"""
    def __init__(s,W,H,n=260000,seed=8):
        r=np.random.default_rng(seed); s.W,s.H=W,H; s.p=r.uniform(-1,1,(n,2))*np.array([1.25,1.0]) if W>H else r.uniform(-1,1,(n,2))*np.array([1.0,1.25]); s.c=np.array([[.30,-.12],[-.42,.18],[.05,.42],[-.15,-.42]]) if W>H else np.array([[.0,-.10],[-.30,.32],[.32,.36],[.2,-.62]]); s.m=np.array([1,.62,.5,.45]); s.ph=r.uniform(0,6.28,(n,2)); s.b=r.uniform(.25,1,n)
    def draw(s,t,u,zoom=1.0,heat=0):
        k=2;W,H=s.W//k,s.H//k;q=s.p+.012*np.sin(s.ph+t*.7); 
        for i,(c,m) in enumerate(zip(s.c,s.m)):
            d=q-c; r=np.linalg.norm(d,axis=1,keepdims=True); g=m*u*np.exp(-(r/.42)**2); a=g[:,0]*1.7; ca,sa=np.cos(a),np.sin(a); d=np.stack([d[:,0]*ca-d[:,1]*sa,d[:,0]*sa+d[:,1]*ca],1); q=c+d*(1-np.clip(g*.93,0,.93))
        c0=s.c[0]; q=(q-c0*(1-1/zoom))*zoom; f=max(W,H)*.5; x=W/2+q[:,0]*f; y=H*.45+q[:,1]*f; b=np.zeros((H,W,3),np.float32); m=(x>1)&(x<W-2)&(y>1)&(y<H-2); xi,yi=x[m].astype(int),y[m].astype(int); col=np.array([150,95,52],np.float32)*s.b[m][:,None]; np.add.at(b,(yi,xi),col*.42*(1+7*(s.b[m][:,None]>.985)))
        b=cv2.GaussianBlur(b,(0,0),1.0)*1.5+cv2.GaussianBlur(b,(0,0),4)*1.1+cv2.GaussianBlur(b,(0,0),22)*1.6; l=b.mean(-1,keepdims=True); b=b*(1-heat*np.clip(l/140,0,1))+l*np.array([.35,.8,1.7],np.float32)*heat*np.clip(l/140,0,1); return np.clip(cv2.resize(b,(s.W,s.H),interpolation=cv2.INTER_CUBIC),0,400)
def ripple(W,H,t,cx=.5):
    """兩個開口後面的機率波（真的用兩個波源相加算出來）"""
    k=3;w,h=W//k,H//k;y,x=np.mgrid[0:h,0:w].astype(np.float32);V=H>W
    if V: a,bb=y/h,(x/w-.5)*w/h
    else: a,bb=x/h*.62,(y/h-.46)
    x0=.10 if V else .16; d=.055; r1=np.hypot(a-x0,bb-d);r2=np.hypot(a-x0,bb+d);K=2*np.pi/.030;om=t*7; w1=np.cos(K*r1-om)/np.sqrt(r1+.03);w2=np.cos(K*r2-om)/np.sqrt(r2+.03); on=(a>x0); I=np.abs(np.exp(1j*K*r1)/np.sqrt(r1+.03)+np.exp(1j*K*r2)/np.sqrt(r2+.03))**2
    z=np.where(on,(w1+w2)*.5+1.0,0)*np.clip(I/9,0,1.2)*on; z0=np.where(~on,(np.cos(K*a-om)*.5+.5)*.55,0); wall=(np.abs(a-x0)<.005)&~((np.abs(np.abs(bb)-d))<.013)
    im=z[...,None]*np.array([70,120,235],np.float32)*.55+(z**2)[...,None]*np.array([60,70,60],np.float32)*.3+z0[...,None]*np.array([200,110,50],np.float32)*.7; im[wall]=(200,215,225); g=cv2.GaussianBlur(im,(0,0),9); return cv2.resize(im+g*.5,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
