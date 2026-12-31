"""攝影這件事 長片03：8 個小故事。橫式 1920x1080，沿用短片配音與分鏡"""
import sys,os,json,subprocess;sys.path.insert(0,'/tmp/vv');os.chdir('/tmp/vv')
import numpy as np,cv2,soundfile as sf
import jf13,rv
from rv import C,CK,INK,CRM,ea,io,cl,TC,TM,BK,AN,FCL
W,H=1920,1080;GD=None
CRED=[];_v={};_ph={}
KEEP={'lynn2','konica','dag3','camold','jshb','jshf','chv','er0c','rice2','orear'}
FULL={'er4','tk0','tk0b','tk3','tk3b','xphill','tk1','tk2','tk2b'}
def cover(x,w,h,fy=.5):
    a,b=x.shape[:2];s=max(w/b,h/a);x=cv2.resize(x,(int(b*s+.5),int(a*s+.5)),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC);oy=int((x.shape[0]-h)*fy);ox=(x.shape[1]-w)//2;return x[oy:oy+h,ox:ox+w]
def blur(x):
    x=cv2.resize(cover(x,480,270),(48,27),interpolation=cv2.INTER_AREA).astype(np.float32);x=cv2.resize(cv2.GaussianBlur(x,(0,0),2.2),(W,H),interpolation=cv2.INTER_CUBIC);return np.clip(x*min(.55,46/max(1,x.mean())),0,255).astype(np.uint8)
def vf(n,t):
    c=_v.get(n)
    if c is None:
        p=next(d+n+'.mp4' for d in FCL if os.path.exists(d+n+'.mp4'));cap=cv2.VideoCapture(p);c=_v[n]=dict(c=cap,n=int(cap.get(7)),k=-1,x=None,f=cap.get(5) or 30,g=None,b=None)
    k=int(t*c['f']);m=max(1,c['n']-3);k%=2*m;k=k if k<m else 2*m-k-1
    if k!=c['k']:
        if k!=c['k']+1:c['c'].set(1,k)
        ok,x=c['c'].read();c['k']=k
        if ok:
            c['x']=x;l=x[::16,::16].mean();q=min(1.,max(.4,78/max(l,1)));c['g']=q if c['g'] is None else c['g']*.95+q*.05
    return c['x'],c['g']
_x=np.arange(W,dtype=np.float32);_y=np.arange(H,dtype=np.float32)
SH=((1-.42*np.clip((1000-_x)/800,0,1))[None,:]*(1-.45*np.clip((_y-800)/200,0,1))[:,None])[:,:,None]
def fit(g,big,x,ybot,mw,mx):
    L=big.split('\n');fam=lambda s:rv.fam(s);sz=min(mx,min(mx*mw/max(1,g.tw(l,fam(l),mx)) for l in L));return L,sz
def ttl(g,t,big,sub,x,ybot,mw,mx):
    if not big:return
    L,sz=fit(g,big,x,ybot,mw,mx);y=ybot-(len(L)-1)*sz*1.16-(62 if sub else 0)
    for i,l in enumerate(L):g.rise(l,x,y+i*sz*1.16,sz,(t-.1-i*.1)/.5,fam=rv.fam(l),c=CRM)
    if sub:g.tx(sub,x+2,ybot,40,A_[0],BK,a=ea((t-.4)/.3),mw=mw)
A_=[(.88,.72,.33)]
def crd(g,s):
    if s:w=g.tw(s,TC,20);g.rect(W-60-w-24,34,w+24,36,INK,.55,6);g.tx(s,W-60-w-12,60,20,CRM,a=.85)
def framed(F,x,t,T,big,sub,credit):
    """模糊底＋照片整張放右邊"""
    k=id(x);
    if k not in _ph:_ph[k]=blur(x)
    F[:,:,:3]=_ph[k];F[:,:,3]=255
    h,w=x.shape[:2];z=1+.05*t/max(T,.1);bw,bh=1060,820;s=min(bw/w,bh/h);w2,h2=int(w*s),int(h*s);cx,cy=1250,480
    M=np.float32([[s*z,0,w2/2-s*z*w/2],[0,s*z,h2/2-s*z*h/2]]);im=cv2.warpAffine(x,M,(w2,h2),flags=cv2.INTER_AREA if s<.7 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    p=ea(t/.45);x0,y0=cx-w2//2+int(40*(1-p)),cy-h2//2;g=CK(F);g.rect(x0-8,y0-8,w2+16,h2+16,CRM,.95,4);F[y0:y0+h2,x0:x0+w2,:3]=im
    ttl(g,t,big,sub,96,600,max(420,x0-96-50),150);crd(g,credit)
def hvid(n,big='',sub='',ss=.5,draw=None,first=False,credit='',y=None,mx=160,gain=1.25,spd=1.):
    CRED.append(credit)
    def d(F,t,T,A):
        x,g_=vf(n,ss+t*spd)
        if x.shape[0]>x.shape[1]:
            # 直式素材：右側放直式畫面
            k='v'+n
            if k not in _ph:_ph[k]=blur(x)
            F[:,:,:3]=_ph[k];F[:,:,3]=255;w2=640;im=cover(x,w2,850);im=np.clip(im*min(1,g_*1.25),0,255).astype(np.uint8);F[50:900,1090:1090+w2,:3]=im;g=CK(F);ttl(g,t+(1 if first else 0),big,sub,96,600,920,150)
        else:
            F[:,:,:3]=np.clip(cover(x,W,H)*(SH*min(1.12,g_*(1+(gain-1.25)*.5)+.14)),0,255).astype(np.uint8);F[:,:,3]=255;g=CK(F);ttl(g,t+(1 if first else 0),big,sub,96,800,1100,150)
        crd(g,credit)
    d.key=n;return d
def htop(k,big,sub,credit,crop,h=930,first=False):
    CRED.append(credit)
    def d(F,t,T,A):
        if ('p',k) not in _ph:
            a=cv2.imread(f's/{k}.jpg');hh,ww=a.shape[:2]
            if k in KEEP:a=a[int(crop[1]*hh):int(crop[3]*hh),int(crop[0]*ww):int(crop[2]*ww)]
            if k in FULL:a=cover(a,2112,1188,.35)
            elif a.shape[0]>1400:s=1400/a.shape[0];a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
            _ph[('p',k)]=a
        a=_ph[('p',k)];t2=t+(1 if first else 0)
        if k in FULL:
            z=(1+.08*t/max(T,.1))/1.1;F[:,:,:3]=np.clip(cv2.warpAffine(a,np.float32([[z,0,960-z*1056],[0,z,540-z*594]]),(W,H),flags=cv2.INTER_LINEAR)*SH,0,255).astype(np.uint8);F[:,:,3]=255;g=CK(F);ttl(g,t2,big,sub,96,800,1100,150);crd(g,credit)
        else:framed(F,a,t2,T,big,sub,credit)
    d.key=k;return d
jf13.vid=hvid;jf13.top=htop
import jf17,jf18,jf19
import eng;eng.W,eng.H=1920,1080
SRC={'k03':(jf19,37.62),'i02':(jf17,37.4),'j02':(jf18,34.72),'k02':(jf19,39.16),'j03':(jf18,38.6),'j01':(jf18,34.46),'i01':(jf17,33.98),'i03':(jf17,40.36)}
CH=[('k03','1850 年代','老照片的人\n為什麼都不笑？','dag1'),('i02','1943','拍立得\n是小女孩問出來的','sx0'),('j02','1968','最有名的地球照片\n本來不在計畫裡','er4'),('k02','1972','為什麼一拍照\n就比 YA？','chv'),('j03','1991','第一台網路攝影機\n拍的是一壺咖啡','mx4991'),('j01','1996','一張\n停車拍的桌布','mx4070'),('i01','2000','關不掉的\n快門聲','jsh'),('i03','2013','有人從天上\n拍台灣','tk0')]
# ── 聲音
def rd(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
SR=48000;BR=rd('/tmp/w/nbr.mp3')
def quiet(a,t,r=.22):
    i=int((t-r)*SR);j=int((t+r)*SR);e=np.convolve(a[i:j]**2,np.ones(960)/960,'same');return t-r+int(np.argmin(e))/SR
B=[0]+[quiet(BR,x) for x in(15.66,19.86,24.52,29.02,31.98,35.26,40.42,42.76)]+[len(BR)/SR]
def norm(a):
    r=np.sqrt(np.mean(a[np.abs(a)>.01]**2));return a*.11/r
SHOTS=[];CAPS=[];CHS=[];AU=[];T0=0.
def aud(a):
    a=a.copy();n=int(.02*SR);a[:n]*=np.linspace(0,1,n);a[-n:]*=np.linspace(1,0,n);AU.append((T0,norm(a)))
def cap(L,off,a,b):
    for i,(t,z,e) in enumerate(L):
        if a<=t<b-.05:CAPS.append((T0+t-off,z,e))
CB=[(0,'你手機裡，現在有幾張照片？','How many photos are on your phone?'),(2.52,'可是在一百多年前','But over 100 years ago,'),(4.02,'很多人一輩子，只拍過一張','many people had just one in a lifetime.'),(6.72,'我們是怎麼從那個時候','How did we get from there'),(8.5,'變成現在這樣，什麼都要拍一下的？','to photographing everything?'),(11.48,'這支影片，講八個小故事','Here are eight small stories.'),(13.88,'先從一個問題開始','It starts with a question.'),(15.7,'大家開始愛拍照了','People began to love taking photos.'),(17.72,'可是拍完，還是要等','But they still had to wait.'),(19.9,'可以馬上看到照片以後','Once photos were instant,'),(21.92,'人類也把相機，帶到更遠的地方','we took cameras much farther.'),(24.55,'過了幾年，在地球上','A few years later, back on Earth,'),(26.66,'拍照開始有了一個固定的姿勢','photos got a standard pose.'),(29.05,'接下來，相機開始不用人拿著了','Then cameras no longer needed a hand.'),(32.0,'不過有些照片，還是要有人，願意停下來','Yet some photos still need someone to stop.'),(35.3,'後來，每個人的口袋裡，都有了一台相機','Then everyone had a camera in their pocket.'),(38.56,'麻煩，也跟著來','And trouble came along.'),(40.45,'最後一個故事，發生在台灣','The last story is from Taiwan.'),(42.78,'回頭看這八個故事','Looking back at these eight stories,'),(44.7,'很多都不是從器材開始的','many didn\'t start with gear.'),(47.04,'是從一個很小的念頭開始的','They started with a small thought.'),(49.44,'有人想馬上看到','Someone wanted to see it now.'),(50.98,'有人不想白跑一趟','Someone hated a wasted trip.'),(52.76,'有人，只是停了車','Someone just stopped the car.'),(54.5,'所以下次，你拿起手機的時候','So next time you pick up your phone,'),(57.0,'不用想太多','don\'t overthink it.'),(58.14,'看到了，就拍','See it, shoot it.'),(59.54,'這裡是，攝影這件事','This is 攝影這件事.'),(61.9,'我們下次見','See you next time.')]
GR_=[(0,7),(7,9),(9,11),(11,13),(13,14),(14,15),(15,17),(17,18),(18,99)]
def br(a,b,k):
    aud(BR[int(a*SR):int(b*SR)])
    for t,z,e in CB[GR_[k][0]:GR_[k][1]]:CAPS.append((T0+max(0,t-a),z,e))
IN=[(0,hvid('p8207','你手機裡\n有幾張照片？','',ss=0,first=True)),(2.45,htop('meif','一百多年前','','1940 年代的全家福｜公有領域',(0,0,1,1))) ,(4.0,htop('dag4','一輩子\n只拍一張','','1850 年代｜公有領域',(0,0,1,1))),(6.7,hvid('mx4401','怎麼變成\n什麼都要拍？','',ss=1)),(11.4,hvid('mx51538','8 個\n小故事','',ss=0))]
IN[1]=(2.45,htop('vic0','一百多年前','','約 1890 年｜公有領域',(0,0,1,1)))
for t,f in IN:SHOTS.append((T0+t,f,''))
br(0,B[1],0);T0+=B[1]+.25
def card(i,yr,big,key):
    img=hvid(key,ss=1) if key.startswith('mx') else None
    def d(F,t,T,A):
        if img:img(F,t,T,A)
        else:
            k=('c',key)
            if k not in _ph:_ph[k]=cv2.GaussianBlur(cover(cv2.imread(f's/{key}.jpg'),2112,1188,.3),(0,0),3)
            z=(1.1-.06*t/max(T,.1))/1.1;F[:,:,:3]=cv2.warpAffine(_ph[k],np.float32([[z,0,960-z*1056],[0,z,540-z*594]]),(W,H));F[:,:,3]=255
        g=CK(F);g.rect(0,0,W,H,INK,.52);g.rise(str(i),96,430,330,(t-.05)/.5,fam=AN,c=A_[0]);x=150+g.tw(str(i),AN,330);g.rise(yr,x,250,84,(t-.15)/.5,fam=rv.fam(yr),c=A_[0])
        for j,l in enumerate(big.split('\n')):g.rise(l,x,250+(j+1)*150,120,(t-.25-j*.1)/.5,fam=BK,c=CRM)
        g.rect(96,860,1728,6,CRM,.25);g.rect(96,860,1728*i/8*ea(t/.8),6,A_[0])
    d.key='ch%d'%i;return d
for i,(k,yr,big,key) in enumerate(CH):
    CHS.append((T0,big.replace('\n','')));SHOTS.append((T0,card(i+1,yr,big,key),'ch'))
    if i:T0+=.35;br(B[i],B[i+1],i);T0+=B[i+1]-B[i]+.35
    else:T0+=2.2
    m,cut=SRC[k];S,Cp,du=m.EP[k]
    for t,f in S:
        if t<cut-.4:SHOTS.append((T0+t,f,''))
    cap(Cp,0,-1,cut);aud(rd(f'/tmp/w/n{k}.mp3')[:int(cut*SR)]);T0+=cut+.45
CHS.append((T0,'看到了，就拍'));o=B[8]
OUT=[(0,htop('er0c','回頭看\n這八個故事','','NASA／Bill Anders，1968｜公有領域',(.42,.38,.76,.72))),(1.95,hvid('mx50635','很多都不是\n從器材開始','',ss=1)),(4.3,hvid('mx40938','一個很小的\n念頭','',ss=1)),(6.65,hvid('mx43331','想馬上看到','',ss=0,credit='示意畫面')),(8.2,hvid('mx88004','不想\n白跑一趟','',ss=1)),(10.0,hvid('mx42523','只是\n停了車','',ss=1.5)),(11.75,hvid('p8207','拿起手機','',ss=1)),(14.2,hvid('mx4437','不用\n想太多','',ss=0)),(15.4,hvid('mx4070','看到了\n就拍','',ss=3)),(16.8,hvid('mx50635','攝影這件事','每個人都能懂的攝影小故事',ss=2))]
for t,f in OUT:SHOTS.append((T0+t,f,'end' if t==0 else ''))
br(o,B[9],8);END=T0+(B[9]-o)+4.
def voice():
    v=np.zeros(int(END*SR),np.float32)
    for t,a in AU:i=int(t*SR);v[i:i+len(a)]+=a
    sf.write('/tmp/h/voice.wav',v,SR)
def fr(t,G=[None]):
    F=np.zeros((H,W,4),np.uint8);i=max(j for j,s in enumerate(SHOTS) if s[0]<=t+1e-6);a=SHOTS[i][0];b=SHOTS[i+1][0] if i+1<len(SHOTS) else END;SHOTS[i][1](F,t-a,b-a,A_[0]);g=C(F)
    if SHOTS[i][2]!='ch':w=g.tw('攝影這件事',BK,26);g.rect(60,34,w+36,44,INK,.6,22);g.tx('攝影這件事',78,65,26,CRM,BK)
    c=[c for c in CAPS if c[0]<=t+.02]
    if c:
        x,zh,en=c[-1];z=54;wz=g.tw(zh,TM,z);z=min(z,z*1500/wz)
        for ox,oy,al_ in((0,3,.6),(2,2,.35),(-2,2,.35),(0,6,.3)):g.tx(zh,960+ox,975+oy,z,(0,0,0),TM,al=.5,a=al_);g.tx(en,960+ox*.7,1022+oy*.7,30,(0,0,0),'Inter',a=al_,al=.5)
        g.tx(zh,960,975,z,(1,1,1),TM,al=.5);g.tx(en,960,1022,30,CRM,'Inter',a=.92,al=.5)
    return F
if __name__=='__main__':
    m=sys.argv[1]
    if m=='plan':
        voice();json.dump(dict(END=END,cuts=[(s[0],s[2]) for s in SHOTS],ch=CHS,caps=CAPS,cred=sorted(set(CRED))),open('/tmp/h/tl.json','w'),ensure_ascii=False);print(END,len(SHOTS));[print(round(t,1),x) for t,x in CHS]
    elif m=='st':
        import math;R=[]
        for i,s in enumerate(SHOTS):
            b=SHOTS[i+1][0] if i+1<len(SHOTS) else END;R.append(cv2.resize(fr(s[0]+(b-s[0])*.75)[:,:,:3],(384,216),interpolation=cv2.INTER_AREA))
        while len(R)%8:R.append(np.zeros((216,384,3),np.uint8))
        rows=[np.hstack(R[i:i+8]) for i in range(0,len(R),8)];n=(len(rows)+1)//2;cv2.imwrite('/tmp/h/s1.jpg',np.vstack(rows[:n]));cv2.imwrite('/tmp/h/s2.jpg',np.vstack(rows[n:]))
    else:
        a,b,out=float(sys.argv[2]),min(END,float(sys.argv[3])),sys.argv[4];n0,n1=int(round(a*30)),int(round(b*30))
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','21','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for n in range(n0,n1):p.stdin.write(fr(n/30).data)
        p.stdin.close();p.wait()
