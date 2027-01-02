import cv2,numpy as np
S=2600/1500
M='/home/claude/enc/av/q/media-fetch/'
g=cv2.cvtColor(cv2.imread(M+'c318054.jpg'),cv2.COLOR_BGR2GRAY).astype(np.float32)
ink=1-np.clip((g-60)/(190-60),0,1)
H,W=g.shape
def hx(s): return np.array([int(s[i:i+2],16) for i in (5,3,1)],np.float32)
def poly(p):
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[(np.array(p)*S).astype(np.int32)],255,cv2.LINE_AA); return cv2.GaussianBlur(m,(0,0),1).astype(np.float32)[...,None]/255
def lay(a,m,c): return a*(1-m)+hx(c)*m
arc=[(800,95),(715,170),(640,246),(575,316),(520,383),(470,452),(425,522),(380,600),(335,688),(295,772),(262,848),(235,920),(205,1000),(180,1070),(150,1160)]
NAVY,RED,CREAM,BLUE,GOLD,GREEN='#101C3A','#F0552B','#FFF1D6','#2F6FB5','#FFC93C','#2E8B7A'
base=np.zeros((H,W,3),np.float32)+hx(RED)
sky=poly(arc+[(1500,1160),(1500,95)])
base=lay(base,sky,BLUE)
# 星星：天空裡夠厚的留白
paper=(ink<.3).astype(np.uint8)
op=cv2.morphologyEx(paper,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
n,lb,st,_=cv2.connectedComponentsWithStats(op,connectivity=4)
star=np.zeros((H,W),np.uint8)
for i in range(1,n):
    if st[i,4]<6000 and st[i,2]<110 and st[i,3]<110:
        b=(lb==i).astype(np.uint8); x,y,w,hh=st[i,:4]; c=max(cv2.findContours(b[y:y+hh,x:x+w],cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea)
        if .65<w/hh<1.5 and st[i,4]>350 and cv2.contourArea(c)/max(1,cv2.contourArea(cv2.convexHull(c)))<.84: star[lb==i]=255
star=cv2.dilate(star,np.ones((13,13),np.uint8))&(paper*255)
star=(star.astype(np.float32)/255)[...,None]*sky
star[int(835*S):]=0
base=lay(base,star,GOLD)
ground=poly([(285,800+50),(330,850),(520,838),(700,828),(1000,828),(1400,828),(1400,1160),(150,1160),(200,1020),(262,850)])
base=lay(base,ground,GREEN)
man=poly([(262,965),(330,880),(375,848),(440,855),(500,895),(560,960),(600,985),(700,985),(740,980),(780,1030),(775,1045),(720,1020),(640,1060),(545,1085),(560,1130),(530,1142),(480,1095),(470,1130),(400,1142),(325,1120),(318,1050),(330,1010),(290,1060),(215,1080),(195,1050),(230,990)])
base=lay(base,man,CREAM)
head=poly([(212,785),(240,778),(262,790),(262,815),(240,870),(222,882),(195,860),(185,820),(192,795)]); base=lay(base,head,CREAM)
hand=poly([(216,715),(236,722),(232,700),(250,697),(262,715),(282,735),(288,760),(270,780),(244,766),(228,748)]); base=lay(base,hand,CREAM)
img=base*(1-ink[...,None])+hx(NAVY)*ink[...,None]
def crop(im,cx,cy,r,f):
    c=(np.array([cx,cy])*S); r=r*S; A=np.float32([[540/r,0,540-c[0]*540/r],[0,540/r,540-c[1]*540/r]])
    o=cv2.warpAffine(im,A,(1080,1080),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); cv2.imwrite(f,np.clip(o,0,255).astype(np.uint8))
crop(img,318,800,205,'1.png')
# 太陽：只取臉與圓環，光芒重畫
def sun(bg,rc,rg,fn):
    global rr,xx,yy
    yy,xx=np.mgrid[0:1080,0:1080].astype(np.float32); ss=2
    Y,X=np.mgrid[0:2160,0:2160].astype(np.float32); X=(X-1080)/2;Y=(Y-1080)/2; r=np.hypot(X,Y); t=np.arctan2(Y,X)
    o=np.zeros((2160,2160,3),np.float32)+hx(bg)
    k=16; ph=(t/(2*np.pi)*k)%1; d=np.abs(ph-.5)*2
    long=(np.round(t/(2*np.pi)*k-.5).astype(int)%2==0); R=np.where(long,500,400)
    ray=(r<R)&(d<np.clip((R-r)/(R-225),0,1)*.95); o[ray]=hx(rc)
    o=cv2.resize(o,(1080,1080),interpolation=cv2.INTER_AREA)
    q=62.0; z=245/q/S; cx,cy=1332*S,661*S
    fc=cv2.warpAffine(ink,np.float32([[z,0,540-cx*z],[0,z,540-cy*z]]),(1080,1080),flags=cv2.INTER_CUBIC)[...,None]
    rr=np.hypot(xx-540,yy-540)
    ring=np.clip(262-rr,0,1)[...,None]; o=o*(1-ring)+hx(rg)*ring
    dk=np.clip(240-rr,0,1)[...,None]; face=hx(CREAM)*(1-np.clip(fc,0,1))+hx(NAVY)*np.clip(fc,0,1); o=o*(1-dk)+face*dk
    cv2.imwrite(fn,np.clip(o,0,255).astype(np.uint8))
sun(RED,GOLD,NAVY,'2.png'); sun(NAVY,GOLD,RED,'4.png')
# 放射蟲
h=cv2.imread(M+'c3447392.jpg').astype(np.float32); k=1973/885; cx,cy=(1938-1500)*k,627*k; z=430/(120*k)
o=cv2.warpAffine(h,np.float32([[z,0,540-cx*z],[0,z,540-cy*z]]),(1080,1080),flags=cv2.INTER_LANCZOS4)
m=np.clip((446-rr)/10,0,1)[...,None]; o=np.clip(o*1.12,0,255)*m+hx('#0A0A0C')*(1-m)
cv2.imwrite('3.png',np.clip(o,0,255).astype(np.uint8))
