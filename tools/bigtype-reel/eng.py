import cairocffi as cairo,cv2,numpy as np,json,math,subprocess,sys,glob,os
W,H,FPS=1920,1080,24
INK,CRM=(.075,.067,.06),(.95,.91,.835)
hx=lambda s:tuple(int(s[i:i+2],16)/255 for i in(1,3,5))
AC=[hx(x) for x in('#E2A33B','#D9482B','#2E78B8','#E2A33B','#4F8F7A','#C8553D','#3A6DB5','#D98E5F','#D9482B','#3E8E86','#2E78B8','#E2A33B')]
AL=json.load(open('al.json'))
NM=['','四小節交換','裝飾奏','引用','哼聲','錄音室','前奏','二重奏','幽靈音符','重配和聲','備用錄音','']
EN=['','TRADING FOURS','CADENZA','QUOTING','HUMMING','THE ROOM','INTRO','DUO','GHOST NOTE','REHARMONIZATION','ALTERNATE TAKE','']
cl=lambda x,a=0,b=1:max(a,min(b,x))
ea=lambda x:1-(1-cl(x))**3
io=lambda x:(lambda y:y*y*(3-2*y))(cl(x))
D=glob.glob('dl/media*')[0]
def fp(k):
    for f in glob.glob(D+'/*')+glob.glob('nl/*.jpg')+glob.glob('ph/*.jpg'):
        if k in f:return f
    raise KeyError(k)
PH={'rollins':('rollins.jpg','Milestone Records 宣傳照，1974','公有領域'),'rollins09':('Sonny_Rollins_at','Bengt Nyman，2009','CC BY 2.0'),'trane':('John_Coltrane_1963','Hugo van Gelderen／Anefo，1963','CC0'),
'tape':('Telefunken','Badseed','CC BY-SA 3.0'),'ella40':('Ella_Fitzgerald_6','Carl Van Vechten，約 1940','公有領域'),'ella46':('ella46_0','William P. Gottlieb，約 1946','公有領域'),
'jarrett':('Keith_Jarrett_2003','Olivier Bruchez，2003','CC BY-SA 2.0'),'jarrett7':('nl/koln','ABC／Impulse! 宣傳照','公有領域'),'opera':('Oper_K','Raimond Spekking，2010','CC BY-SA 4.0'),
'vinyl':('Minimal','Lee Campbell','CC0'),'rvg':('RogerDawson','Stephborel','公有領域'),'miles':('Miles_Davis_by','Tom Palumbo','CC BY-SA 2.0'),'evans':('nl/evans','Steve Schapiro，1961','公有領域'),
'hall':('Guitarist_jim','tom.beetz','CC BY 2.0'),'parker':('Portrait_of_Charlie_Parker_in','William P. Gottlieb，1947','公有領域'),'parkerb':('Charlie_Parker%2C','William P. Gottlieb，1947','公有領域'),
'parker3':('Portrait_of_Charlie_Parker%2C','William P. Gottlieb，約 1947','公有領域'),'morgan':('Lee_Morgan_%281959','Herbert Behrens／Anefo，1959','CC BY-SA 3.0 NL'),'morgan3':('Jymie','Herbert Behrens／Anefo','CC0'),
'vill':('village','Alwin Tong，2018','CC BY-SA 4.0'),'kit':('nl/kit','Giovanni Decot Galgano','CC BY-SA 4.0'),'monk':('nl/monk','William P. Gottlieb，1947','公有領域')}
_c={}
def photo(k,w,h,fx,fy,z,tint,crop=None):
    """回傳放大 1.14 倍的 BGRA 底，焦點 fx,fy（0-1），z=在滿版基礎上再放大"""
    key=(k,w,h,fx,fy,z,tint)
    if key in _c:return _c[key]
    g=cv2.imdecode(np.fromfile(fp(PH[k][0]),np.uint8),0)
    if crop:hh,ww=g.shape;g=g[int(crop[1]*hh):int(crop[3]*hh),int(crop[0]*ww):int(crop[2]*ww)]
    lo,hi=np.percentile(g,(1,99));g=cv2.LUT(g,np.clip((np.arange(256)-lo)/(hi-lo)*255,0,255).astype(np.uint8))
    s=max(w/g.shape[1],h/g.shape[0])*z*1.12
    g=cv2.resize(g,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
    ww,hh=int(w*1.12),int(h*1.12);x=int(cl(fx*g.shape[1]-ww/2,0,g.shape[1]-ww));y=int(cl(fy*g.shape[0]-hh/2,0,g.shape[0]-hh));g=g[y:y+hh,x:x+ww]
    v=np.linspace(0,1,256)[:,None]**1.05;a=np.array(INK)*.75;c=np.array(CRM)
    L=a*(1-v)+c*v
    if tint:m=np.array(tint);L=np.where(v<.55,a*(1-v/.55)+m*(v/.55),m*(1-(v-.55)/.45)+c*(v-.55)/.45)
    L=(L[:,::-1]*255).clip(0,255).astype(np.uint8);L=np.hstack([L,np.full((256,1),255,np.uint8)])
    o=cv2.LUT(cv2.merge([g]*4),L[:,None,:].reshape(256,1,4));
    if len(_c)>8:_c.clear()
    _c[key]=o;return o
def paste(F,im,x,y,w,h,p,mv=0,vig=0):
    """p 0→1 推近；mv 橫移方向"""
    e=p;s=1.0/1.12*(1+.10*e);iw,ih=im.shape[1],im.shape[0]
    cx=iw/2+mv*(e-.5)*iw*.03;s=max(s,1/1.12*1.03)
    M=np.float32([[s,0,w/2-s*cx],[0,s,h/2-s*ih/2]])
    F[y:y+h,x:x+w]=cv2.warpAffine(im,M,(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
class C:
    def __init__(s,F):
        s.F=F;s.s=cairo.ImageSurface.create_for_data(memoryview(F.reshape(-1)),cairo.FORMAT_RGB24,W,H,W*4);s.c=cairo.Context(s.s)
    def col(s,c,a=1):s.c.set_source_rgba(*c,a)
    def rect(s,x,y,w,h,c,a=1,r=0):
        if w<=0 or h<=0:return
        q=s.c;s.col(c,a);r=min(r,w/2,h/2)
        if r:
            q.new_sub_path();q.arc(x+w-r,y+r,r,-math.pi/2,0);q.arc(x+w-r,y+h-r,r,0,math.pi/2);q.arc(x+r,y+h-r,r,math.pi/2,math.pi);q.arc(x+r,y+r,r,math.pi,1.5*math.pi);q.close_path()
        else:q.rectangle(x,y,w,h)
        q.fill()
    def box(s,x,y,w,h,c,lw=3,a=1):s.col(c,a);s.c.set_line_width(lw);s.c.rectangle(x,y,w,h);s.c.stroke()
    def dot(s,x,y,r,c,a=1):
        if r>0:s.col(c,a);s.c.new_path();s.c.arc(x,y,r,0,7);s.c.fill()
    def ring(s,x,y,r,c,lw=3,a=1):s.col(c,a);s.c.set_line_width(lw);s.c.new_path();s.c.arc(x,y,max(r,.1),0,2*math.pi);s.c.stroke()
    def line(s,P,c,lw=3,a=1):
        q=s.c;s.col(c,a);q.set_line_width(lw);q.set_line_cap(cairo.LINE_CAP_ROUND);q.set_line_join(cairo.LINE_JOIN_ROUND);q.move_to(*P[0]);[q.line_to(*z) for z in P[1:]];q.stroke()
    def f(s,fam,sz):s.c.select_font_face(fam);s.c.set_font_size(sz)
    def tw(s,t,fam,sz):s.f(fam,sz);return s.c.text_extents(t)[4]
    def tx(s,t,x,y,sz,c=CRM,fam='Noto Sans CJK TC',a=1,al=0,mw=0):
        if mw:
            w=s.tw(t,fam,sz)
            if w>mw:sz*=mw/w
        s.f(fam,sz);w=s.c.text_extents(t)[4];s.col(c,a);s.c.move_to(x-w*al,y);s.c.show_text(t);return w
    def rise(s,t,x,y,sz,p,**k):
        """從遮罩下緣升起"""
        q=s.c;q.save();q.rectangle(0,y-sz*1.12,W,sz*1.42);q.clip();s.tx(t,x,y+(1-ea(p))*sz*1.35,sz,**k);q.restore()
    def grad(s,x0,y0,x1,y1,a0,a1,c=INK):
        g=cairo.LinearGradient(x0,y0,x1,y1);g.add_color_stop_rgba(0,*c,a0);g.add_color_stop_rgba(1,*c,a1);s.c.set_source(g);s.c.paint()
lat=lambda s:all(ord(c)<256 for c in s)
AN='Anton';BK='Noto Sans CJK TC Black';SF='Noto Serif CJK TC'
def bg(F,c):F[:]=[int(c[2]*255),int(c[1]*255),int(c[0]*255),255]
mix=lambda a,b,t:tuple(a[i]*(1-t)+b[i]*t for i in range(3))
def credit(g,k,extra='',c=CRM,side='r'):
    n=PH[k];s=f'照片：{n[1]}｜{n[2]}'+('｜'+extra if extra else '')
    w=g.tw(s,'Noto Sans CJK TC',19);x=W-40-w if side=='r' else 40;g.rect(x-10,1040,w+20,30,INK,.5,6);g.tx(s,x,1062,19,c,a=.8)
# ── 版型 ──
def P(k,big,sub='',year='',side='L',fx=.5,fy=.35,z=1,duo=False,ex='',crop=None):
    def d(F,t,T,u):
        A=AC[u];bg(F,INK);pw=1080;x=0 if side=='L' else W-pw
        paste(F,photo(k,pw,H,fx,fy,z,A if duo else None,crop),x,0,pw,H,cl(t/T),1 if side=='L' else -1)
        g=C(F);g.rect(x+(pw if side=='L' else -14),0,14,H*ea(t/.7),A);X=1170 if side=='L' else 110;mw=640
        L=big.split('\n');sz=min(190,min(190*mw/max(1,g.tw(l,AN if lat(l) else BK,190)) for l in L));y=430-(len(L)-1)*sz*.55
        if year:g.rise(year,X,y-sz*1.02,54,(t-.1)/.6,c=A,fam=AN)
        for i,l in enumerate(L):g.rise(l,X,y+i*sz*1.12,sz,(t-.12-i*.12)/.7,fam=AN if lat(l) else BK)
        yy=y+(len(L)-1)*sz*1.12+74;g.rect(X,yy-20,120*ea((t-.5)/.6),6,A)
        for i,l in enumerate(sub.split('\n') if sub else []):g.tx(l,X,yy+62+i*62,42,CRM,a=ea((t-.55-i*.15)/.5),mw=680)
        credit(g,k,ex,side='l' if side=='L' else 'r')
    return d
def Fu(k,big,sub='',year='',fx=.5,fy=.5,z=1,duo=False,ex='',mv=1,crop=None,dk=.86):
    def d(F,t,T,u):
        A=AC[u];paste(F,photo(k,W,H,fx,fy,z,A if duo else None,crop),0,0,W,H,cl(t/T),mv);g=C(F);g.grad(0,0,1250,0,dk,0);g.grad(0,H,0,H-420,.8,0)
        L=big.split('\n');sz=min(170,min(170*900/max(1,g.tw(l,AN if lat(l) else BK,170)) for l in L));y=520-(len(L)-1)*sz*.5
        if year:g.rise(year,110,y-sz*1.05,56,(t-.1)/.6,c=A,fam=AN)
        for i,l in enumerate(L):g.rise(l,110,y+i*sz*1.14,sz,(t-.15-i*.12)/.7,fam=AN if lat(l) else BK)
        yy=y+(len(L)-1)*sz*1.14+70;g.rect(110,yy-16,120*ea((t-.5)/.6),6,A)
        for i,l in enumerate(sub.split('\n') if sub else []):g.tx(l,110,yy+62+i*62,42,CRM,a=ea((t-.55-i*.15)/.5))
        credit(g,k,ex)
    return d
def P2(k1,k2,n1,n2,hl=None,ex='',f1=(.5,.3,1),f2=(.5,.3,1)):
    def d(F,t,T,u):
        A=AC[u];bg(F,INK);w=W//2-4;o1=ea(t/.6);o2=ea((t-(hl or 0))/.6)
        paste(F,photo(k1,w,H,*f1,A),0,0,w,H,cl(t/T),1)
        if o2>0:paste(F,photo(k2,w,H,*f2,None),W-w,0,w,H,cl(t/T),-1)
        g=C(F);g.grad(0,H,0,H-520,.92,0);g.rect(0,0,W//2,H*(1-o1),INK);g.rect(W-w,0,w,H*(1-o2),INK);g.rect(W/2-4,0,8,H,A)
        g.rise(n1,80,870,120,(t-.3)/.6,fam=AN if lat(n1) else BK,mw=800);g.rise(n2,W/2+80,870,120,(t-.3-(hl or 0))/.6,fam=AN if lat(n2) else BK,mw=800);g.tx(f'照片：{PH[k1][1]}｜{PH[k2][1]}'+('｜'+ex if ex else ''),W-40,1062,19,CRM,a=.8,al=1)
    return d
def G(fn,base='ink'):
    def d(F,t,T,u):
        A=AC[u];b={'ink':INK,'acc':mix(A,INK,.12),'crm':CRM}[base];bg(F,b);g=C(F);fn(g,t,T,A)
    return d
def head(g,t,a,b='',c=CRM,A=None):
    g.rise(a,110,235,96,t/.6,c=c,fam=AN if lat(a) else BK)
    if b:g.tx(b,114,305,40,c,a=.8*ea((t-.3)/.5))
