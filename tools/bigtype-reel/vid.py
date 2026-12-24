from rv import *
import glob
_v={}
def frames(k,t0,n,w,h,fx=.5,fy=.5,z=1,crop='',fps=30):
    """讀 n 秒，裁成 w:h，回傳灰階幀陣列（寬 540）"""
    key=(k,t0,n,w,h,fx,z)
    if key in _v:return _v[key]
    f=glob.glob('g/'+k)[0];iw,ih=map(int,subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',f]).decode().strip().strip(',').split(',')[:2])
    ch=ih/z;cw=ch*w/h
    if cw>iw:cw=iw;ch=cw*h/w
    x=cl(fx*iw-cw/2,0,iw-cw);y=cl(fy*ih-ch/2,0,ih-ch);ow,oh=540,int(540*h/w)//2*2
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-t',str(n),'-i',f,'-an','-vf',f'crop={cw:.0f}:{ch:.0f}:{x:.0f}:{y:.0f},scale={ow}:{oh}:flags=lanczos,fps={fps},hqdn3d=2:1:3:3,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    a=np.frombuffer(r,np.uint8).reshape(-1,oh,ow);lo,hi=np.percentile(a[::9],(1,99.3));L=np.clip((np.arange(256)-lo)/(hi-lo)*255,0,255).astype(np.uint8);_v[key]=(a,L);return _v[key]
def tone(tint):
    v=np.linspace(0,1,256)[:,None]**1.05;a=np.array(INK)*.75;c=np.array(CRM);L=a*(1-v)+c*v
    if tint:m=np.array(tint);L=np.where(v<.55,a*(1-v/.55)+m*(v/.55),m*(1-(v-.55)/.45)+c*(v-.55)/.45)
    L=(L[:,::-1]*255).clip(0,255).astype(np.uint8);return np.hstack([L,np.full((256,1),255,np.uint8)]).reshape(256,1,4)
def putv(F,V,t,w,h,tint,sp=None,T=1):
    a,L=V;s=t if not sp else (sp[0]*t+(sp[1]-sp[0])*t*t/(2*T));g=a[min(len(a)-1,int(s*30))];g=cv2.resize(cv2.LUT(g,L),(w,h),interpolation=cv2.INTER_CUBIC);F[0:h,0:w]=cv2.LUT(cv2.merge([g]*4),tone(tint))
def VV(k,t0,n,big,sub='',year='',tint=True,credit='',sp=None,first=False,**q):
    base=V('__',big,sub,year,tint,credit,first)
    def d(F,t,T,A):
        Vd=frames(k,t0,n,W,H,**dict(q,z=max(1,q.get('z',1)*.62)));import rv
        o=rv.paste;oi=rv.im;rv.im=lambda *a,**k2:None;rv.paste=lambda F,*a,**k2:putv(F,Vd,t,W,H,A if tint else None,sp,T)
        try:base(F,t,T,A)
        finally:rv.paste=o;rv.im=oi
    return d
def VB(k,t0,n,big,sub='',year='',tint=True,credit='',sp=None,first=False,ty=860,**q):
    base=B('__',big,sub,year,tint,credit,first,ty)
    def d(F,t,T,A):
        Vd=frames(k,t0,n,W,H,**q);import rv;o=rv.paste;oi=rv.im;rv.im=lambda *a,**k2:None;rv.paste=lambda F,*a,**k2:putv(F,Vd,t,W,H,A if tint else None,sp,T)
        try:base(F,t,T,A)
        finally:rv.paste=o;rv.im=oi
    return d
def split(k1,k2,w1,w2,q1={},q2={},t2=0,credit=''):
    def d(F,t,T,A):
        h=958;paste(F,im(k1,W,h,color=True,**q1),0,0,W,h,cl(t/T));paste(F,im(k2,W,h,color=True,**q2),0,H-h,W,h,cl(t/T),-1);g=C(F);g.grad(0,1330,0,1130,.62,0)
        g.rect(0,955,W,10,A);p=ea((t-.1)/.35);q=ea((t-t2)/.35)
        for s,y,pp,c in((w1,850,p,A),(w2,1120,q,INK)):
            w=g.tw(s,BK,120);g.rect(0,y-125,(w+110)*pp,170,c,.92);g.tx(s,64,y,120,CRM,BK,a=pp)
        cred(g,credit,1900)
    return d
