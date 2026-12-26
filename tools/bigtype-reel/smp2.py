from rv import *
import glob
fs=[cv2.imread(f) for f in sorted(glob.glob('/tmp/gm/f/*.jpg'))]
hexb=lambda s:np.array([int(s[i:i+2],16) for i in(5,3,1)],np.float32)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def ht(p,a):c,s=M.cos(a),M.sin(a);return (np.sin((xx*c+yy*s)*2*M.pi/p)*np.sin((-xx*s+yy*c)*2*M.pi/p)+1)/2
HT=ht(15,.5);rg=np.random.default_rng(4)
PAP=[cv2.resize(rg.normal(0,1,(H//3,W//3)).astype(np.float32),(W,H)) for _ in range(4)]
def crop(t,p):
    g=fs[min(len(fs)-1,int(t*30))];h,w=g.shape[:2];cw=h*W/H;x=(w-cw)*(.12+.70*p);return cv2.warpAffine(g,np.float32([[H/h,0,-x*H/h],[0,H/h,0]]),(W,H),flags=cv2.INTER_CUBIC)
def lum(o):
    o=cv2.bilateralFilter(cv2.resize(o,(540,960),interpolation=3),9,45,9);o=cv2.bilateralFilter(o,9,45,9);l=cv2.cvtColor(o,cv2.COLOR_BGR2GRAY).astype(np.float32);hsv=cv2.cvtColor(o,cv2.COLOR_BGR2HSV)
    warm=((hsv[...,1]>120)&(hsv[...,2]>95)&(hsv[...,0]<22)).astype(np.float32)
    return cv2.resize(l,(W,H)),cv2.GaussianBlur(cv2.resize(warm,(W,H)),(0,0),4)
sm=lambda x,a,b:np.clip((x-a)/(b-a),0,1)
def poster(o,k):
    l,wm=lum(o);l=np.clip((l-14)*1.75,0,255);P=[hexb(c) for c in('#F3E6C8','#E2562B','#1E6F78','#14202E')]
    bgk=cv2.GaussianBlur(l,(0,0),60)
    im_=np.empty((H,W,3),np.float32);im_[:]=P[3]
    sh=lambda a,dx,dy:np.roll(np.roll(a,dx,1),dy,0)
    a=sm(sh(l,5,-3)+HT*46,72,80)[...,None];im_=im_*(1-a)+P[2]*a            # 青色版＋網點
    a=sm(sh(wm,-5,4),.45,.55)[...,None];im_=im_*(1-a)+P[1]*a               # 橘色版
    a=(sm(l-bgk*.35+HT*26,150,160)*(1-.0*wm))[...,None];im_=im_*(1-a)+P[0]*a # 米色版
    return im_+PAP[k%4][...,None]*5
def ink(o,k):
    l,wm=lum(o);g=np.clip((l-14)*1.9,0,255).astype(np.uint8);e=cv2.GaussianBlur(g,(0,0),2.2).astype(np.float32)-cv2.GaussianBlur(g,(0,0),5.5).astype(np.float32)
    r=np.random.default_rng(k%3);dx=cv2.resize(r.normal(0,1,(24,14)).astype(np.float32),(W,H),interpolation=3)*2.6;dy=cv2.resize(r.normal(0,1,(24,14)).astype(np.float32),(W,H),interpolation=3)*2.6
    e=cv2.remap(np.abs(e),xx+dx,yy+dy,cv2.INTER_LINEAR);ln=sm(e,2.6,6)[...,None]
    P=[hexb(c) for c in('#F1E4C9','#D9772B','#C9B48C','#231A17')];im_=np.empty((H,W,3),np.float32);im_[:]=P[0]
    d=sm(118-cv2.remap(g,xx+dx*2,yy+dy*2,1).astype(np.float32),0,90);bgd=sm(cv2.GaussianBlur(g,(0,0),25).astype(np.float32),18,60)
    a=(sm(g.astype(np.float32),60,75)*.55)[...,None];im_=im_*(1-a)+P[2]*a
    a=sm(cv2.remap(wm,xx-7+dx,yy+5+dy,1),.4,.6)[...,None];im_=im_*(1-a)+P[1]*a
    im_=im_*(1-ln)+P[3]*ln
    return im_+PAP[k%4][...,None]*6
CA={}
def G(fn,light):
    def d(F,t,T,A):
        k=int(t*12)
        if CA.get('k')!=k:
            tt=k/12;p=tt/T;p=p*p*(3-2*p);CA['k']=k;CA['f']=cv2.cvtColor(np.clip(fn(crop(tt,p),k),0,255).astype(np.uint8),cv2.COLOR_BGR2BGRA)
        F[:]=CA['f'];q=C(F);c=INK if light else CRM
        if not light:q.grad(0,H,0,H*.3,.8,0)
        else:
            z=F[930:1370].astype(np.float32);F[930:1370]=(z*.25+np.array([201,228,241,255])*.75).astype(np.uint8)
        by,s=title(q,t+1,'先聽這五張',64,1000,950,200,c=c);q.rect(66,by+36,150,12,A);q.tx('爵士入門',66,by+112,44,c,TM,mw=940);cred(q,'AI 動畫示意（Gemini）',1412)
    if light:d.dk=True
    return d
if __name__=='__main__':
  for nm,fn,li in(('版畫',poster,0),('手繪',ink,1)):
    CA.clear();a=dict(name='x',A=hx('#E2562B'),shots=[(0,G(fn,li))],caps=[(0,'不知道從哪一張開始聽爵士','Not sure where to start with jazz?'),(2.36,'先聽這五張','Start with these five.')],src='/tmp/gm/j83.mp4',out=f'/home/claude/out/爵士五張入門_{nm}動畫感樣片.mp4',tag='JAZZ 101',dur=3.8)
    render(**a)
