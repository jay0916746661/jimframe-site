import sys,os,json,subprocess,glob,re,math as M,difflib
sys.path.insert(0,'/tmp/jl');_d=os.getcwd();os.chdir('/tmp/jl')
import eng
from eng import *
os.chdir('/home/claude/L/film2');W,H,FPS=1920,1080,30;eng.FPS=30
TC='Noto Sans CJK TC';TM='Noto Sans CJK TC Medium';GD=hx('#E3B75B');RD=hx('#D8432F');L='/home/claude/L/'
CC=L+'raw/52638878659/commons-candidates/'
fam=lambda s:AN if lat(s) else BK
PC={}
def reg(src,b):
    for k in src:
        for x in src[k]:
            if x.get('file'):PC[x['file'].rsplit('.',1)[0]]=(b+x['file'],x)
reg(json.load(open(CC+'meta.json')),CC)
for d in('p1','p2'):
    g=glob.glob(L+d+'/**/meta.json',recursive=True)[0];reg(json.load(open(g)),os.path.dirname(g)+'/')
for g in ('/tmp/ph2/commons-candidates/','/tmp/ph3/commons-candidates/'):
    if os.path.exists(g+'meta.json'):reg(json.load(open(g+'meta.json')),g)
def pcred(k,note=''):
    x=PC[k][1];a=re.sub('.*[Uu]nknown.*|unattributed.*','作者不詳',x['artist'].replace('&amp;','&').replace('photographer: ',''));a=re.sub('The original uploader was (\\w+).*',r'\1 上傳',a);a={'Héliogravure von Dujardin, nac':'Dujardin（依畫像製版）'}.get(a[:30],a);a=re.split(r'[,;（(]| from ',a)[0].strip()[:30];l=x['license'].replace('Public domain','公有領域')
    return (note+'｜' if note else '')+f'{a}｜{l}｜Wikimedia Commons'
_p={}
def ph(k,w,h,z=1.,fx=.5,fy=.5,crop=None,cover=True):
    key=(k,w,h,z,fx,fy,crop,cover)
    if key in _p:return _p[key]
    g=cv2.imread(PC[k][0]) if k in PC else cv2.imread(k)
    if crop:hh,ww=g.shape[:2];g=g[int(crop[1]*hh):int(crop[3]*hh),int(crop[0]*ww):int(crop[2]*ww)]
    if len(_p)>10:_p.clear()
    if not cover:
        s=min(w/g.shape[1],h/g.shape[0]);g=cv2.resize(g,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
    else:
        s=max(w/g.shape[1],h/g.shape[0])*z*1.14;g=cv2.resize(g,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC);ww,hh=int(w*1.14),int(h*1.14)
        x=int(cl(fx*g.shape[1]-ww/2,0,g.shape[1]-ww));y=int(cl(fy*g.shape[0]-hh/2,0,g.shape[0]-hh));g=g[y:y+hh,x:x+ww]
    o=cv2.cvtColor(g,cv2.COLOR_BGR2BGRA);_p[key]=o;return o
def move(im,w,h,s,cx,cy):
    A=np.float32([[s,0,w/2-s*cx],[0,s,h/2-s*cy]]);return cv2.warpAffine(im,A,(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
VC={}
def vframe(f,t):
    """預先切好的 30fps 片段，循序讀"""
    k=int(t*30);c=VC.get(f)
    if c is None or k<c[1] or k>c[1]+40:
        cap=cv2.VideoCapture(f'clip/{f}.mp4');cap.set(1,k);c=[cap,k-1,None];VC.clear();VC[f]=c
    while c[1]<k:
        ok,im=c[0].read();c[1]+=1
        if ok:c[2]=im
    return cv2.cvtColor(c[2],cv2.COLOR_BGR2BGRA)
def cr(g,s):
    if not s:return
    w=g.tw(s,TC,19);g.rect(W-w-52,28,w+24,34,INK,.6,6);g.tx(s,W-w-40,52,19,CRM,a=.9)
def big(g,t,s,x,y,mw,mx,c=CRM,al=0,d=.12):
    if not s:return
    l=s.split('\n');sz=min(mx,min(mx*mw/max(1,g.tw(q,fam(q),mx)) for q in l));y-=(len(l)-1)*sz*1.16
    for i,q in enumerate(l):g.rise(q,x,y+i*sz*1.16,sz,(t-d-i*.1)/.5,fam=fam(q),c=c,al=al)
    return sz
def shade(g):g.grad(0,H,0,H*.42,.93,0);g.grad(0,0,0,150,.45,0)
def V(f,txt='',cred='',dark=0):
    def d(F,t,T):
        F[:]=vframe(f,t);g=C(F);shade(g)
        if dark:g.rect(0,0,W,H,INK,dark)
        if txt:g.rect(90,870,120*ea((t-.1)/.4),10,GD);big(g,t,txt,86,838,1300,150)
        cr(g,cred)
    return d
def VP(f,txt='',cred='',side=1):
    def d(F,t,T):
        im=vframe(f,t);b=cv2.GaussianBlur(cv2.resize(im,(64,36),interpolation=3),(0,0),4);F[:]=cv2.resize(b,(W,H));g=C(F);g.rect(0,0,W,H,INK,.72)
        w=500;h=888;x=1230 if side else 190;q=cv2.resize(im,(w,h),interpolation=3);del g;F[40:40+h,x:x+w]=q;g=C(F);g.box(x,40,w,h,GD,6);xx=110 if side else 800;big(g,t,txt,xx,560,1000,190);g.rect(xx+4,600,140*ea((t-.3)/.4),12,GD);cr(g,cred) if not side else g.tx(cred,110,900,20,CRM,a=.8)
    return d
def PF(k,txt='',note='',z=(1,1.1),fx=.5,fy=.5,crop=None,pan=0,cred=1):
    def d(F,t,T):
        im=ph(k,W,H,1,fx,fy,crop);e=io(t/T)*.6+.4*t/T;s=(z[0]+(z[1]-z[0])*e)/1.14*1.0;s=max(s,W/im.shape[1]*1.001,H/im.shape[0]*1.001);F[:]=move(im,W,H,s,im.shape[1]/2+pan*(e-.5)*80,im.shape[0]/2);g=C(F);shade(g)
        if txt:g.rect(90,870,120*ea((t-.1)/.4),10,GD);big(g,t,txt,86,838,1300,150)
        if cred:cr(g,pcred(k,note) if k in PC else note)
    return d
def PS(k,txt='',note='',side=1,crop=None,base='ink',sub='',mw=0):
    """照片完整不裁，一側大字"""
    def d(F,t,T):
        b={'ink':INK,'acc':GD,'crm':CRM}[base];c=CRM if base=='ink' else INK;bg(F,b);im=ph(k,900,770,crop=crop,cover=False);h,w=im.shape[:2];s=1+.035*t/T;x=(1440 if side else 480)-w//2;y=500-h//2
        p=ea(t/.45);m=move(im,w,h,s,w/2,h/2);F[y:y+h,x:x+w]=m;g=C(F);g.rect(x-2,y-2,w+4,(h+4)*(1-p),b);g.box(x,y,w,h,c,5,a=p);X=110 if side else 1010
        big(g,t,txt,X,510 if '\n' not in txt else 600,mw or (1440-w/2-190 if side else 820),200,c=c);yy=560 if '\n' not in txt else 650;g.rect(X+4,yy,140*ea((t-.3)/.4),12,GD if base!='acc' else INK)
        if sub:g.tx(sub,X,yy+80,42,c,TM,a=ea((t-.5)/.4),mw=720)
        s_=pcred(k,note);g.tx(s_,110 if side else 1810,905,19,c,al=0 if side else 1,a=.75)
    return d
def D(fn,base='ink'):
    def d(F,t,T):b={'ink':INK,'acc':GD,'crm':CRM}[base];bg(F,b);g=C(F);fn(g,t,T,CRM if base=='ink' else INK)
    d.F=1;return d
def CH(n,ttl,en):
    def d(F,t,T):
        bg(F,GD);g=C(F);g.rise(f'{n:02d}',130,560,420,t/.5,fam=AN,c=INK);big(g,t,ttl,700,520,1100,150,INK);g.rect(704,570,1080*ea((t-.2)/.7),8,INK);g.tx(en,704,650,46,INK,TM,a=ea((t-.5)/.4));k=ea((t-T+.25)/.25);g.rect(0,0,W*k,H,INK)
    return d
