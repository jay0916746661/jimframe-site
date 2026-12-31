import sys,os,json,subprocess
sys.path.insert(0,'/tmp/jl');os.chdir('/tmp/jl')
import eng;eng.W,eng.H,eng.FPS=1080,1920,30
from eng import *
W,H,FPS=1080,1920,30;os.chdir('/tmp/vv');M=math;TC='Noto Sans CJK TC';TM='Noto Sans CJK TC Medium'
_p={}
OLDH={}
def HV(big):return 800 if '\n' in big else 840
def im(k,w,h,fx=.5,fy=.5,z=1,tint=None,color=False,crop=None,vf=0):
    key=(k,w,h,fx,fy,z,tint,color,crop,vf)
    if key in _p:return _p[key]
    g=cv2.imread(f's/{k}.jpg',1)
    if crop:hh,ww=g.shape[:2];g=g[int(crop[1]*hh):int(crop[3]*hh),int(crop[0]*ww):int(crop[2]*ww)]
    s=(max(w/g.shape[1],800/g.shape[0])*z if vf else max(w/g.shape[1],h/g.shape[0])*z)*1.12;s=max(s,h*1.12/g.shape[0]);g=cv2.resize(g,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
    ww,hh=int(w*1.12),int(h*1.12);x=int(cl(fx*g.shape[1]-ww/2,0,g.shape[1]-ww));y0=1100*1.12 if vf else hh;y=int(cl(fy*g.shape[0]-y0/2,0,g.shape[0]-hh));g=g[y:y+hh,x:x+ww]
    if color:o=cv2.cvtColor(g,cv2.COLOR_BGR2BGRA)
    else:
        g=cv2.cvtColor(g,cv2.COLOR_BGR2GRAY);lo,hi=np.percentile(g,(1,99));g=np.clip((g.astype(np.float32)-lo)/(hi-lo)*255,0,255).astype(np.uint8)
        v=np.linspace(0,1,256)[:,None]**1.05;a=np.array(INK)*.75;c=np.array(CRM);L=a*(1-v)+c*v
        if tint:m=np.array(tint);L=np.where(v<.55,a*(1-v/.55)+m*(v/.55),m*(1-(v-.55)/.45)+c*(v-.55)/.45)
        L=(L[:,::-1]*255).clip(0,255).astype(np.uint8);L=np.hstack([L,np.full((256,1),255,np.uint8)]);o=cv2.LUT(cv2.merge([g]*4),L.reshape(256,1,4))
    _p[key]=o;return o
fam=lambda s:AN if lat(s) else BK
def title(g,t,big,x,y,mw,mx=230,c=CRM,al=0,d=.1):
    L=big.split('\n');sz=min(mx,min(mx*mw/max(1,g.tw(l,fam(l),mx)) for l in L));
    for i,l in enumerate(L):g.rise(l,x,y+i*sz*1.16,sz,(t-d-i*.1)/.5,fam=fam(l),c=c,al=al)
    return y+(len(L)-1)*sz*1.16,sz
def cred(g,s,y=None):
    if s:w=g.tw(s,TC,20);g.rect(40,(y or 1186)-26,w+24,36,INK,.55,6);g.tx(s,52,y or 1186,20,CRM,a=.85)
def V(k,big,sub='',year='',tint=True,credit='',first=False,**q):
    """上圖下字"""
    def d(F,t,T,A):
        h=HV(big);paste(F,im(k,W,H,tint=A if tint else None,vf=1,**q),0,0,W,H,cl(t/T+.0),1);g=C(F);g.grad(0,H,0,H*.22,.92,0);g.grad(0,1120,0,480,.5,0);g.grad(0,0,0,300,.45,0);t2=t+(1 if first else 0)
        g.rect(66,h-6,150*ea((t2-.05)/.4),12,A)
        L=big.split('\n');mx=(104 if year else 118) if len(L)>1 else 150;sz=min(mx,min(mx*950/max(1,g.tw(l,fam(l),mx)) for l in L));y=h+40
        if year:g.rise(year,64,y+52,58,(t2-.05)/.5,c=CRM,fam=fam(year));y+=70
        by,sz=title(g,t2,big,64,y+sz*.9,950,mx)
        if sub:g.tx(sub,66,by+64,40,CRM,TM,a=ea((t2-.4)/.4),mw=940)
        cred(g,credit,1412)
    return d
def B(k,big,sub='',year='',tint=True,credit='',first=False,ty=860,**q):
    """滿版圖"""
    def d(F,t,T,A,ty=ty):
        paste(F,im(k,W,H,tint=A if tint else None,**q),0,0,W,H,cl(t/T),1);g=C(F);g.grad(0,H,0,H*.22,.92,0);g.grad(0,1120,0,480,.5,0);g.grad(0,0,0,420,.55,0);t2=t+(1 if first else 0)
        L=big.split('\n');sz=min(200,min(200*950/max(1,g.tw(l,fam(l),200)) for l in L))
        ty=1035-(len(L)-1)*sz*1.16-430
        if year:g.rise(year,64,ty+430-sz*1.08,84,(t2-.05)/.5,c=CRM,fam=fam(year))
        by,sz=title(g,t2,big,64,ty+430,950,200);g.rect(66,by+40,150*ea((t2-.3)/.5),12,A)
        if sub:g.tx(sub,66,by+118,44,CRM,TM,a=ea((t2-.4)/.4),mw=940)
        cred(g,credit,1412)
    return d
# ── 實拍底：N() 字卡不再用純色底
import os as _os
FCL=['/tmp/vv/mx/','/home/claude/L/film/clip/'];FOOT=[];_fc={};_fi=[0]
OX={}
def fframe(n,t):
    """讀素材第 t 秒，cover 成 1080x1920 BGR；播完來回播"""
    c=_fc.get(n)
    if c is None:
        p=next(d+n+'.mp4' for d in FCL if _os.path.exists(d+n+'.mp4'));cap=cv2.VideoCapture(p);N_=int(cap.get(7));c=_fc[n]=[cap,N_,-1,None,cap.get(5) or 30]
    k=int(t*c[4]);m=max(1,c[1]-3);k=k%(2*m);k=k if k<m else 2*m-k-1
    if k!=c[2]:
        if k!=c[2]+1:c[0].set(1,k)
        ok,x=c[0].read();c[2]=k
        if ok:
            h,w=x.shape[:2];s=max(1080/w,1920/h);x=cv2.resize(x,(int(w*s+.5),int(h*s+.5)),interpolation=cv2.INTER_LINEAR);ox=int((x.shape[1]-1080)*OX.get(n,.5));oy=(x.shape[0]-1920)//2;c[3]=x[oy:oy+1920,ox:ox+1080];l=c[3][::16,::16].mean();q=min(.95,max(.34,64/max(l,1)));c.append(q) if len(c)<6 else c.__setitem__(5,c[5]*.95+q*.05)
    return c[3]
_yy=np.arange(1920,dtype=np.float32);_dm=(1-.25*np.clip((_yy-1000)/400,0,1))[:,None,None]
class CK(C):
    def tx(s,t,x,y,sz,c=CRM,fam='Noto Sans CJK TC',a=1,al=0,mw=0):
        if tuple(c)!=tuple(INK) and a>.05 and not getattr(s,'ns',0):
            for d_,k_ in((max(2,sz*.03),.55),(max(4,sz*.06),.28)):s.ns=1;C.tx(s,t,x+d_*.5,y+d_,sz,(0,0,0),fam,a*k_,al,mw);s.ns=0
        return C.tx(s,t,x,y,sz,c,fam,a,al,mw)
class CS(CK):
    def tx(s,t,x,y,sz,c=CRM,fam='Noto Sans CJK TC',a=1,al=0,mw=0):
        if tuple(c)==tuple(INK):
            C.tx(s,t,x+max(1,sz*.015),y+max(2,sz*.035),sz,(0,0,0),fam,a*.5,al,mw)
        return C.tx(s,t,x,y,sz,c,fam,a,al,mw)
    def col(s,c,a=1):
        c=tuple(c)
        if c==tuple(INK):c=CRM
        elif c==tuple(CRM):c=INK
        super().col(c,a)
def low(F,h):
    """照片下方：延伸照片的模糊暗部，不用純黑"""
    x=cv2.resize(F[max(0,h-520):h,:,:3][::-1],(27,20),interpolation=cv2.INTER_AREA).astype(np.float32);x=cv2.resize(cv2.GaussianBlur(x,(0,0),3),(1080,1920-h),interpolation=cv2.INTER_CUBIC);k=(.5*np.clip(np.arange(1920-h)/320.,0,1))[:,None,None].astype(np.float32);i=np.float32([INK[2]*255,INK[1]*255,INK[0]*255]);F[h:,:,:3]=np.clip(x*k+i*(1-k),0,255).astype(np.uint8);F[h:,:,3]=255
def N(fn,base='ink'):
    k=_fi[0];_fi[0]+=1
    def d(F,t,T,A):
        n=d.clip or (FOOT[k%len(FOOT)] if FOOT else None)
        if n:x_=fframe(n,t+d.ss);F[:]=cv2.cvtColor(cv2.convertScaleAbs(x_,alpha=_fc[n][5]),cv2.COLOR_BGR2BGRA);g=(CK if base=='ink' else CS)(F)
        else:bg(F,{'ink':INK,'acc':A,'crm':CRM}[base]);g=C(F)
        q=g.c;q.save();q.translate(540,190);q.scale(.78,.78);q.translate(-540,-170);fn(g,t,T,A);q.restore()
    d.n=1;d.dk=False;d.clip=None;d.ss=.5;d.card=1;return d
_bk={}
def bgi(F,im,key):
    """用照片自己的模糊放大版當底"""
    if key not in _bk:
        a=im if not isinstance(im,str) else cv2.imread(im);h,w=a.shape[:2];s=max(27/w,48/h)*1.15;a=cv2.resize(a,(max(27,int(w*s)),max(48,int(h*s))),interpolation=cv2.INTER_AREA);y=(a.shape[0]-48)//2;x=(a.shape[1]-27)//2;a=cv2.GaussianBlur(a[y:y+48,x:x+27].astype(np.float32),(0,0),2.2);a=cv2.resize(a,(1080,1920),interpolation=cv2.INTER_CUBIC);_bk[key]=np.clip(a*min(.6,58/max(1,a.mean())),0,255).astype(np.uint8)
    F[:,:,:3]=_bk[key];F[:,:,3]=255
CY=1230
def render(name,A,shots,caps,src,out,tag,dur,stills=None):
    GR=np.random.default_rng(3).normal(0,3.6,(H,W)).clip(-9,9);gp=cv2.merge([np.maximum(GR,0).astype(np.uint8)]*4);gn=cv2.merge([np.maximum(-GR,0).astype(np.uint8)]*4)
    def fr(t):
        F=np.zeros((H,W,4),np.uint8);i=max(j for j,s in enumerate(shots) if s[0]<=t);a=shots[i][0];b=shots[i+1][0] if i+1<len(shots) else dur;shots[i][1](F,t-a,b-a,A);g=C(F)
        
        if not hasattr(shots[i][1],'n'):w=g.tw(tag,AN,30);g.rect(60,296,w+40,52,INK,.6,26);g.tx(tag,80,333,30,CRM,AN)
        for j,(x,zh,en) in enumerate(caps):
            e=caps[j+1][0] if j+1<len(caps) else dur
            if x<=t<e and zh:
                z=58;wz=g.tw(zh,TM,z);z=min(z,z*830/wz);wz=min(wz,830);lu=F[CY:CY+130,120:960,:3].mean();dk=getattr(shots[i][1],'dk',lu>175);c1=INK if dk else (1,1,1);c2=INK if dk else CRM
                if not dk:
                    for ox,oy,al_ in((0,3,.55),(2,2,.35),(-2,2,.35),(0,6,.25)):g.tx(zh,540+ox,CY+62+oy,z,(0,0,0),TM,al=.5,a=al_);g.tx(en,540+ox*.7,CY+112+oy*.7,30,(0,0,0),'Inter',a=al_,al=.5,mw=900)
                g.tx(zh,540,CY+62,z,c1,TM,al=.5);g.tx(en,540,CY+112,30,c2,'Inter',a=.92,al=.5,mw=900)
        return cv2.subtract(cv2.add(F,gp),gn)
    if stills:
        cv2.imwrite(stills,np.hstack([cv2.resize(fr(s[0]+((shots[i+1][0] if i+1<len(shots) else dur)-s[0])*.75)[:,:,:3],(300,533),interpolation=3) for i,s in enumerate(shots)]));cv2.imwrite(stills+'0.png',fr(0));return
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i',src,'-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','24','-maxrate','6M','-bufsize','12M','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart','-t',str(dur),out],stdin=subprocess.PIPE)
    for n in range(int(round(dur*30))):p.stdin.write(cv2.cvtColor(fr(n/30),cv2.COLOR_BGRA2RGB).data)
    p.stdin.close();p.wait()
