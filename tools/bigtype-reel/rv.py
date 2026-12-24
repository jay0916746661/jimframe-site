import sys,os,json,subprocess
sys.path.insert(0,'/tmp/jl');os.chdir('/tmp/jl')
import eng;eng.W,eng.H,eng.FPS=1080,1920,30
from eng import *
W,H,FPS=1080,1920,30;os.chdir('/tmp/vv');M=math;TC='Noto Sans CJK TC';TM='Noto Sans CJK TC Medium'
_p={}
OLDH={}
def HV(big):return 800 if '\n' in big else 840
def im(k,w,h,fx=.5,fy=.5,z=1,tint=None,color=False,crop=None):
    key=(k,w,h,fx,fy,z,tint,color,crop)
    if key in _p:return _p[key]
    g=cv2.imread(f's/{k}.jpg',1)
    if crop:hh,ww=g.shape[:2];g=g[int(crop[1]*hh):int(crop[3]*hh),int(crop[0]*ww):int(crop[2]*ww)]
    s=max(w/g.shape[1],h/g.shape[0])*z*1.12;g=cv2.resize(g,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
    ww,hh=int(w*1.12),int(h*1.12);x=int(cl(fx*g.shape[1]-ww/2,0,g.shape[1]-ww));y0=1010*1.12 if h in(800,840) else hh;y=int(cl(cl(fy*g.shape[0]-y0/2,0,max(0,g.shape[0]-y0))+.3*(y0-hh),0,g.shape[0]-hh));g=g[y:y+hh,x:x+ww]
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
        bg(F,INK);h=HV(big);paste(F,im(k,W,h,tint=A if tint else None,**q),0,0,W,h,cl(t/T+.0),1);g=C(F)
        g.rect(0,h,W*(1 if first else ea(t/.4)),14,A);t2=t+(1 if first else 0)
        L=big.split('\n');mx=(104 if year else 118) if len(L)>1 else 150;sz=min(mx,min(mx*950/max(1,g.tw(l,fam(l),mx)) for l in L));y=h+40
        if year:g.rise(year,64,y+52,58,(t2-.05)/.5,c=A,fam=fam(year));y+=70
        by,sz=title(g,t2,big,64,y+sz*.9,950,mx)
        if sub:g.tx(sub,66,by+64,40,CRM,TM,a=ea((t2-.4)/.4),mw=940)
        cred(g,credit,h-14)
    return d
def B(k,big,sub='',year='',tint=True,credit='',first=False,ty=860,**q):
    """滿版圖"""
    def d(F,t,T,A,ty=ty):
        paste(F,im(k,W,H,tint=A if tint else None,**q),0,0,W,H,cl(t/T),1);g=C(F);g.grad(0,H,0,H*.22,.97,0);g.grad(0,0,0,420,.55,0);t2=t+(1 if first else 0)
        L=big.split('\n');sz=min(200,min(200*950/max(1,g.tw(l,fam(l),200)) for l in L))
        ty=1035-(len(L)-1)*sz*1.16-430
        if year:g.rise(year,64,ty+430-sz*1.08,84,(t2-.05)/.5,c=CRM,fam=fam(year))
        by,sz=title(g,t2,big,64,ty+430,950,200);g.rect(66,by+40,150*ea((t2-.3)/.5),12,A)
        if sub:g.tx(sub,66,by+118,44,CRM,TM,a=ea((t2-.4)/.4),mw=940)
        cred(g,credit,1412)
    return d
def N(fn,base='ink'):
    def d(F,t,T,A):bg(F,{'ink':INK,'acc':A,'crm':CRM}[base]);g=C(F);q=g.c;q.save();q.translate(540,190);q.scale(.78,.78);q.translate(-540,-170);fn(g,t,T,A);q.restore()
    return d
CY=1230
def render(name,A,shots,caps,src,out,tag,dur,stills=None):
    GR=np.random.default_rng(3).normal(0,3.6,(H,W)).clip(-9,9);gp=cv2.merge([np.maximum(GR,0).astype(np.uint8)]*4);gn=cv2.merge([np.maximum(-GR,0).astype(np.uint8)]*4)
    def fr(t):
        F=np.zeros((H,W,4),np.uint8);i=max(j for j,s in enumerate(shots) if s[0]<=t);a=shots[i][0];b=shots[i+1][0] if i+1<len(shots) else dur;shots[i][1](F,t-a,b-a,A);g=C(F)
        w=g.tw(tag,AN,34);g.rect(48,110,w+48,60,INK,.72,30);g.tx(tag,72,153,34,CRM,AN)
        for j,(x,zh,en) in enumerate(caps):
            e=caps[j+1][0] if j+1<len(caps) else dur
            if x<=t<e and zh:
                z=52;wz=g.tw(zh,TM,z);z=min(z,z*900/wz);wz=min(wz,900);we=min(g.tw(en,'Inter',28),900);ww=max(wz,we);g.rect(540-ww/2-34,CY,ww+68,132,INK,.82,14);g.tx(zh,540,CY+62,z,(1,1,1),TM,al=.5);g.tx(en,540,CY+110,28,CRM,'Inter',a=.75,al=.5,mw=900)
        g.rect(0,H-8,W*t/dur,8,A);return cv2.subtract(cv2.add(F,gp),gn)
    if stills:
        cv2.imwrite(stills,np.hstack([cv2.resize(fr(s[0]+((shots[i+1][0] if i+1<len(shots) else dur)-s[0])*.75)[:,:,:3],(300,533),interpolation=3) for i,s in enumerate(shots)]));cv2.imwrite(stills+'0.png',fr(0));return
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i',src,'-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','24','-maxrate','6M','-bufsize','12M','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart','-t',str(dur),out],stdin=subprocess.PIPE)
    for n in range(int(round(dur*30))):p.stdin.write(cv2.cvtColor(fr(n/30),cv2.COLOR_BGRA2RGB).data)
    p.stdin.close();p.wait()
