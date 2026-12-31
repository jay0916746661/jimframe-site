"""百科全書影片引擎：同一份分鏡出直式 1080x1920（V）與橫式 1920x1080（L）。
畫面＝實拍／歷史照片／NASA 影片／Blender 影格；統一調色、顆粒、暗角、大字、雙語字幕、署名。"""
import cv2,numpy as np,math,subprocess,os,glob
from PIL import Image,ImageDraw,ImageFont
FPS=30; ACC=(255,122,40); CRM=(244,238,224)
F='/usr/share/fonts/opentype/'; ANTON=os.environ.get('ANTON') or os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../reel-render/styles/fonts/Anton-Regular.ttf'); BLK=(F+'noto/NotoSansCJK-Black.ttc',3); MED=(F+'noto/NotoSansCJK-Medium.ttc',3); INT=(F+'inter/Inter-Medium.otf',0); INB=(F+'inter/Inter-Bold.otf',0)
_fc={}
def font(f,s):
    k=(f,int(s)); 
    if k not in _fc: _fc[k]=ImageFont.truetype(f[0],int(s),index=f[1])
    return _fc[k]
ease=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x))); out=lambda x:1-(1-min(1,max(0,x)))**4
class Film:
    def __init__(s,mode):
        s.V=mode=='V'; s.W,s.H=(1080,1920) if s.V else (1920,1080)
        W,H=s.W,s.H; y,x=np.mgrid[0:H,0:W].astype(np.float32); d=np.hypot((x-W/2)/(W*.62),(y-H/2)/(H*.62)); s.vig=(1-.42*np.clip(d-.35,0,1)**1.6)[...,None]
        r=np.random.default_rng(3); s.gr=[cv2.GaussianBlur(r.normal(0,1,(H,W)).astype(np.float32),(0,0),.8)[...,None]*7.5 for _ in range(6)]
        a=np.clip((y-H*(.44 if s.V else .42))/(H*(.40 if s.V else .52)),0,1); s.scr=(1-.80*a**1.15)[...,None]
        s.shots=[];s.subs=[]
    # ---- 畫面來源 ----
    def cover(s,im,z=1,fx=.5,fy=.5,rot=0):
        h,w=im.shape[:2]; k=max(s.W/w,s.H/h)*z; vw,vh=s.W/k,s.H/k; x0=(w-vw)*fx; y0=(h-vh)*fy
        M=np.array([[k,0,-x0*k],[0,k,-y0*k]],np.float32)
        if rot: R=np.vstack([cv2.getRotationMatrix2D((s.W/2,s.H/2),rot,1),[0,0,1]]); M=(R@np.vstack([M,[0,0,1]]))[:2].astype(np.float32)
        return cv2.warpAffine(im,M,(s.W,s.H),flags=cv2.INTER_AREA if k<.7 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    def still(s,path,z=(1.05,1.18),a=(.5,.5),b=(.5,.5),mono=0,gain=1,rot=(0,0)):
        im=cv2.imread(path); assert im is not None,path
        k=max(s.W/im.shape[1],s.H/im.shape[0])*max(z)
        if k<.5: im=cv2.resize(im,None,fx=k*2,fy=k*2,interpolation=cv2.INTER_AREA)
        if mono:
            g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32); tn=np.stack([g*.93,g*.985,g*1.04],-1); im=np.clip(im*(1-mono)+tn*mono,0,255).astype(np.uint8)
        def f(t,T): u=t/T; q=ease(u)*.35+u*.65; L=lambda p,r:p+(r-p)*q; return s.cover(im,L(*z),L(a[0],b[0]),L(a[1],b[1]),L(*rot)).astype(np.float32)*gain
        return f
    def portrait(s,path,cx=.72,z=(1.0,1.07),mono=1,gain=1):
        """橫式放直式人像：整張放右側，左側用同一張的暗色模糊延伸"""
        if s.V: return s.still(path,(1.0,1.14),(.5,.15),(.5,.12),mono=mono,gain=gain)
        im=cv2.imread(path); g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32); im=np.stack([g*.93,g*.985,g*1.04],-1); h,w=im.shape[:2]; bg=cv2.GaussianBlur(s.cover(im,1.3),(0,0),40)*.42; x=np.arange(s.W,dtype=np.float32)
        def f(t,T):
            k=s.H/h*(z[0]+(z[1]-z[0])*t/T); M=np.array([[k,0,s.W*cx-w*k/2],[0,k,-(h*k-s.H)*.25]],np.float32); fg=cv2.warpAffine(im,M,(s.W,s.H),flags=cv2.INTER_CUBIC); hw=w*k/2; a=np.clip((hw-np.abs(x-s.W*cx))/230,0,1); a=(a*a*(3-2*a))[None,:,None]; return (bg*(1-a)+fg*a)*gain
        return f
    def clip(s,path,t0=0,speed=1,z=(1,1.06),fx=.5,fy=.5,gain=1):
        cap=cv2.VideoCapture(path); fps=cap.get(5); N=max(1,int(cap.get(7))-2); st={'i':-1,'im':None}
        def f(t,T):
            n=int((t0+t*speed)*fps)%N
            if n<st['i'] or n-st['i']>60: cap.set(1,n); st['i']=n-1
            while st['i']<n:
                ok,im=cap.read(); st['i']+=1
                if ok: st['im']=im
            return s.cover(st['im'],z[0]+(z[1]-z[0])*t/T,fx,fy).astype(np.float32)*gain
        return f
    def frames(s,pat,t0=0,speed=1,z=(1,1),gain=1,lift=0,glow=.35):
        fl=sorted(glob.glob(pat)); assert fl,pat
        def f(t,T):
            k=min(len(fl)-1,max(0,int((t0+t*speed)*FPS+1e-4))); im=s.cover(cv2.imread(fl[k]),z[0]+(z[1]-z[0])*t/T).astype(np.float32)
            if glow: sm=cv2.resize(im,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA); b=np.clip(sm-120,0,255); b=cv2.GaussianBlur(b,(0,0),7)*.6+cv2.GaussianBlur(b,(0,0),26)*.7; im+=cv2.resize(b,(s.W,s.H))*glow
            return im*gain+lift
        return f
    def fn(s,g): return lambda t,T:g(s,t,T)
    # ---- 組片 ----
    def shot(s,t0,f,big=None,credit='',tag='',scrim=True,pos=None,delay=.12,grade=True,dark=False): s.shots.append(dict(t=t0,f=f,big=big or [],credit=credit,tag=tag,scrim=scrim,pos=pos,delay=delay,grade=grade,dark=dark,L=None))
    def layer(s,sh):
        """大字層：每行一張 RGBA，逐行推上來"""
        if sh['L'] is not None: return sh['L']
        m=64 if s.V else 96; mw=s.W-2*m if s.V else int(s.W*.62); R=[]; y=0
        for txt,kind,size,col in sh['big']:
            fnt={'zh':BLK,'num':(ANTON,0),'en':INB,'sm':MED}[kind]; size=size if s.V else int(size*.80); ft=font(fnt,size)
            while ft.getlength(txt)>mw: size-=4; ft=font(fnt,size)
            b=ft.getbbox(txt); w,h=b[2]-b[0]+40,b[3]-b[1]+40; im=Image.new('RGBA',(w,h)); ImageDraw.Draw(im).text((20-b[0],20-b[1]),txt,font=ft,fill=(ACC if col=='a' else CRM)+(255,)); a=np.asarray(im).astype(np.float32); R.append((a[...,2::-1],a[...,3:]/255,y)); y+=h-40+int(size*(.20 if kind!='sm' else .5))
        base=(1452 if s.V else 872)-y if not sh['pos'] else sh['pos'][1 if s.V else 0]
        sh['L']=[(c,a,m-20,base+yy-20) for c,a,yy in R]; return sh['L']
    def text(s,img,x,y,txt,f,size,col,al=1,anchor='la',sh=True):
        ft=font(f,size); b=ft.getbbox(txt,anchor=anchor); w,h=b[2]-b[0]+24,b[3]-b[1]+24; k=('T',txt,f,int(size),col,anchor)
        if k not in _fc:
            im=Image.new('L',(w,h)); ImageDraw.Draw(im).text((12-b[0],12-b[1]),txt,font=ft,fill=255,anchor=anchor); a=np.asarray(im).astype(np.float32)/255; _fc[k]=(a,cv2.GaussianBlur(a,(0,0),5))
        a,bl=_fc[k]; X,Y=int(x+b[0]-12),int(y+b[1]-12); x0,y0=max(0,X),max(0,Y); x1,y1=min(s.W,X+w),min(s.H,Y+h)
        if x1<=x0 or y1<=y0: return
        A=a[y0-Y:y1-Y,x0-X:x1-X,None]*al; B=bl[y0-Y:y1-Y,x0-X:x1-X,None]*al*.75; r=img[y0:y1,x0:x1]
        if sh: r*=1-B
        r*=1-A; r+=A*np.array(col[::-1],np.float32)
    def frame(s,t,dur,k):
        i=max(j for j,x in enumerate(s.shots) if x['t']<=t+1e-6); sh=s.shots[i]; e=s.shots[i+1]['t'] if i+1<len(s.shots) else dur; q=t-sh['t']; T=e-sh['t']
        im=sh['f'](q,T)
        if q<.10 and i: im=im*(1+.45*(1-q/.10))      # 剪接點極短的亮度呼吸
        if sh['grade']:
            x=np.clip(im,0,255)/255; l=x.mean(-1,keepdims=True); x=x*np.array([1.03,1,.985],np.float32)*(1-l)+x*np.array([.955,1,1.035],np.float32)*l; x=x*x*(3-2*x)*.45+x*.55; im=x*255
        im=im*s.vig
        if sh['scrim']: im=im*s.scr
        im+=s.gr[k%6]*(.55+.45*(1-np.clip(im.mean(-1,keepdims=True)/255,0,1)))
        for n,(c,a,x,y) in enumerate(s.layer(sh)):
            u=out((q-sh['delay']-n*.10)/.42) if i or n else 1
            if i==0: u=1
            if u<=0: continue
            v=max(0,(q-(T-.16))/.16) if e<dur else 0; al=a*u*(1-v); dy=int((1-u)*70); Y=y+dy; h,w=a.shape[:2]; w=min(w,s.W-x); r=im[Y:Y+h,x:x+w]; al=al[:r.shape[0],:w]
            b=cv2.GaussianBlur(al,(0,0),9)
            r*=1-.55*(b if b.ndim==3 else b[...,None]); r*=1-al; r+=al*c[:r.shape[0],:w]
        m=64 if s.V else 96; ty=1690 if s.V else 1040
        if sh['credit']: s.text(im,m,(150 if s.V else 58),sh['credit'],MED,27 if s.V else 22,CRM,.80*out(q/.4))
        if sh['tag']:
            w=font(MED,27 if s.V else 22).getlength(sh['tag']); s.text(im,s.W-m-w if not s.V else m,(192 if s.V else 58),sh['tag'],MED,27 if s.V else 22,ACC,.95*out(q/.4))
        for a,b,zh,en in s.subs:
            if a<=t<b:
                u=min(1,(t-a)/.10); zs,es=(54,31) if s.V else (50,29); zy,ey=(1520,1598) if s.V else (918,990)
                while font(BLK,zs).getlength(zh)>s.W-110: zs-=2
                while font(INT,es).getlength(en)>s.W-110: es-=1
                s.text(im,(s.W-font(BLK,zs).getlength(zh))/2,zy,zh,BLK,zs,(22,20,20) if sh['dark'] else (255,255,255),u,sh=not sh['dark']); s.text(im,(s.W-font(INT,es).getlength(en))/2,ey,en,INT,es,(60,56,52) if sh['dark'] else CRM,u*.92,sh=not sh['dark'])
        return np.clip(im,0,255).astype(np.uint8)
    def render(s,dst,dur,a=0,b=None):
        N=round((b or dur)*FPS); p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{s.W}x{s.H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','11','-pix_fmt','yuv420p',dst],stdin=subprocess.PIPE)
        for k in range(round(a*FPS),N): p.stdin.write(s.frame(k/FPS,dur,k).tobytes())
        p.stdin.close(); p.wait()
    def sheet(s,ts,dur,dst,h=640):
        L=[cv2.resize(s.frame(t,dur,int(t*30)),(int(h*s.W/s.H),h),interpolation=cv2.INTER_AREA) for t in ts]; c=6 if s.V else 3
        while len(L)%c: L.append(np.zeros_like(L[0]))
        cv2.imwrite(dst,np.vstack([np.hstack(L[i:i+c]) for i in range(0,len(L),c)]))
def moll_inv(lon,lat):
    th=lat.copy()
    for _ in range(6): th-=(2*th+np.sin(2*th)-np.pi*np.sin(lat))/(2+2*np.cos(2*th)+1e-4)
    return 2*np.sqrt(2)/np.pi*lon*np.cos(th),np.sqrt(2)*np.sin(th)
class Sky:
    """把 Planck 全天圖（Mollweide）投回球面：outside＝看一顆球，inside＝站在球心往外看"""
    def __init__(s,p,x0=68,x1=3532,y0=36,y1=1764): s.im=cv2.imread(p); s.b=(x0,x1,y0,y1)
    def look(s,lon,lat):
        lon=(lon+np.pi)%(2*np.pi)-np.pi; x,y=moll_inv(lon,lat); x0,x1,y0,y1=s.b; cx,cy=(x0+x1)/2,(y0+y1)/2
        mx=cx+x/(2*np.sqrt(2))*(x1-x0)/2*.997; my=cy-y/np.sqrt(2)*(y1-y0)/2*.997
        return cv2.remap(s.im,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    def ball(s,W,H,R,yaw,cx=.5,cy=.42,tilt=.35):
        k=2; w,h=W//k,H//k; y,x=np.mgrid[0:h,0:w].astype(np.float32); X=(x-w*cx)/(R/k); Y=-(y-h*cy)/(R/k); r2=X*X+Y*Y; m=r2<1; Z=np.sqrt(np.clip(1-r2,0,1)); c,q=math.cos(tilt),math.sin(tilt); Y2=Y*c+Z*q; Z2=Z*c-Y*q
        im=s.look(np.arctan2(X,Z2)+yaw,np.arcsin(np.clip(Y2,-1,1))); im*=(.25+.85*Z)[...,None]; e=np.clip((1-np.sqrt(r2))*R/k,0,1)[...,None]; halo=np.exp(-np.clip(np.sqrt(r2)-1,0,9)*7)[...,None]*np.array([20,60,110],np.float32)
        return cv2.resize(im*e+halo*(1-e),(W,H),interpolation=cv2.INTER_CUBIC)
    def inside(s,W,H,yaw,pit,fov):
        f=.5*max(W,H)/math.tan(fov/2); y,x=np.mgrid[0:H,0:W].astype(np.float32); X=(x-W/2)/f; Y=-(y-H/2)/f; Z=np.ones_like(X); n=np.sqrt(X*X+Y*Y+1); X/=n;Y/=n;Z/=n; c,q=math.cos(pit),math.sin(pit); Y2=Y*c+Z*q; Z2=Z*c-Y*q
        return s.look(np.arctan2(X,Z2)+yaw,np.arcsin(np.clip(Y2,-1,1)))
