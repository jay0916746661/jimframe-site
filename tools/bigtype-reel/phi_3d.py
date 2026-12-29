"""哲學101 全 3D 版：哪一集哪一句用哪個場景（場景庫見 phi_bl2.py／phi_bl3.py）＋每景音效。
  python3 phi_3d.py <key> [s]   出 $OUT/<key>.mp4（s＝只出縮圖）；影格讀 /tmp/bl/hd/<場景>/*.jpg"""
import sys,os,json,re,subprocess,zlib
os.environ['PAL']='A'

from phi_batch import *
import phi_batch as B
from glob import glob
def m(s):return {int(a):b for a,b in(x.split(':') for x in s.split())}
MP={k:m(v) for k,v in(l.split('|') for l in """phi-a08|4:domino 5:sculpt 8:moon 9:sprout
phi-c09|1:river 3:shatter 4:crowd
psy14|2:talk 3:spot 4:ship 5:moon 6:fight 7:shatter 9:iceberg 10:door 11:atoms 12:crowd
phi-c10|2:eyes 3:domino 4:hourglass
psy15|2:candle 3:talk 4:door 5:stairs 6:crowd 9:spot 10:scale 11:metro
phi-c11|2:cave 4:phone
psy16|3:coins 5:hourglass 6:metro 7:domino 11:atoms 12:cage
phi-c12|2:sculpt 3:float 4:phone
psy17|2:door 4:gears 5:cage 6:hourglass 8:stairs 9:domino 11:scale
phi-c13|3:notebook 4:sprout
phi-c14|2:fight 3:corridor 4:crowd
psy19|1:talk 2:door 3:crowd 4:coins 5:chunks 6:phone 8:stairs 10:candle 11:scale 12:cage
phi-c15|1:scale 2:eyes 3:fight
psy20|2:crowd 3:pendulum 5:domino 6:gears 8:talk 9:fight 11:scale 12:iceberg
phi-c16|2:gears 3:crowd 4:hourglass
psy-s2-01|1:maze 2:hourglass 4:iceberg 5:stairs
phi-c17|2:float 3:notebook 4:sprout
psy-s2-02|1:talk 2:ship 3:chunks 4:twins 5:notebook
phi-c18|2:pendulum 3:candle 4:coins
psy-s2-03|2:atoms 3:chunks 4:phone 5:notebook
phi-c19|1:notebook 2:candle 3:cave 4:hourglass
psy-s2-04|2:talk 3:shatter 4:notebook 5:fight
phi-c20|1:river 3:candle 4:door
psy-s2-05|2:anomaly 3:crowd 4:spot 5:phone
phi-c21|2:mask 3:iceberg 4:talk 5:door
psy-s2-06|2:pyramid 3:gears 4:stairs 5:mirror
phi-c22|1:talk 2:mirror 3:scale 4:spot 5:float
psy-s2-07|3:twins 4:sprout 5:talk
phi-c23|1:mirror 3:spot 4:talk 5:moon
psy-s2-08|1:notebook 2:candle 3:door 5:stairs
phi-c24|1:crowd 2:eyes 3:anomaly 4:spot 5:hourglass
psy18|4:metro 5:domino 7:door 11:scale 12:spot
phi-d05|2:eyes 3:phone 4:gears
phi-d06|2:chain 3:float
phi-d03|2:scale 3:fight 4:mask
phi-d19|1:candle 2:moon 3:chain 4:mirror
phi-d01|2:coins 3:phone
phi-d09|2:door 4:sprout
phi-d08|3:hourglass 4:sprout
phi-d02|1:scale 2:gears 3:chunks 4:domino
phi-d04|2:veil 3:coins 4:scale
phi-d16|2:stairs 3:moon 4:corridor
phi-d18|1:scale 2:twins 3:pendulum 4:float
phi-d13|2:mirror 3:talk 4:scale
phi-d11|1:float 2:river 3:spot 4:mirror
phi-d07|2:scale 3:crowd 4:anomaly
phi-d10|1:crowd 2:gears 4:domino
phi-d14|2:scale 4:chunks
phi-d15|2:sprout 3:stairs
phi-d12|4:sprout
phi-d17|1:atoms 3:gears 4:iceberg
phi-d20|2:chunks 3:anomaly 4:stairs
phi-e01|2:crowd 3:hourglass 4:anomaly
phi-e02|2:gears 4:maze
phi-e05|1:mirror 2:domino 3:atoms
phi-e08|2:domino 3:notebook 4:chain
phi-e04|2:hourglass 3:domino 4:scale
phi-e16|1:sculpt 2:phone 4:chunks
phi-e13|1:float 4:mirror
phi-e03|2:anomaly 3:shatter 4:door
phi-e10|2:talk 3:sprout 4:scale
phi-e11|3:chunks 4:sculpt
phi-e07|2:float 3:hourglass
phi-e20|1:twins 2:mirror 3:iceberg 4:talk
phi-e09|1:atoms 2:pendulum 4:candle
phi-e06|1:chunks 4:stairs
phi-e17|1:gears 2:talk 3:notebook 4:chunks
phi-e18|1:eyes 3:shatter
phi-e12|2:candle 3:fight 4:phone
phi-e14|1:twins 2:chunks 3:iceberg 4:stairs
phi-e19|2:veil 4:hourglass
phi-e15|1:cage 3:notebook 4:corridor""".split('\n'))}
# 大字和旁白對不上的，改成照旁白講
TX={('phi-e15',1):([(0,'關在\n城堡一年','')],''),('phi-c15',1):([(0,'被畏懼\n比較安全','兩者不可兼得時')],''),('psy-s2-02',1):([(0,'接力重寫\n一個傳說','')],'')}
G0=dict(eyes=470,crowd=470,notebook=430,anomaly=500,door=560,spot=560,river=520,mask=600,moon=600)   # 亮的場景，壓暗從更上面開始
UP=dict(moon=60,iceberg=0,ship=40,scale=130,notebook=270,corridor=130,mask=330,door=330,sprout=230,phone=260,maze=270,eyes=300,cage=250,crowd=270,spot=250,float=110,twins=130,gears=150,river=60,cave=230,candle=210,mirror=230,chain=90,anomaly=300)
_f={}
def frm(sc,t,T,flip=False,pp=False):
    """第 t 秒的原圖；鏡頭比素材長就放慢（相鄰格混合），pp＝來回播"""
    fs=_f.setdefault(sc,sorted(glob(f'/tmp/bl/hd/{sc}/*.jpg')));assert fs,sc
    n=len(fs)
    if pp:x=(t*30)%(2*n-2);x=x if x<n-1 else 2*n-2-x
    else:x=min(t*30*min(1,(n-1)/max(1,T*30)),n-1)
    i=int(x);r=x-i;o=cv2.imread(fs[i])
    if r>.08 and i+1<n:o=cv2.addWeighted(o,1-r,cv2.imread(fs[i+1]),r,0)
    if o.shape[1]!=W:o=cv2.resize(o,(W,H),interpolation=cv2.INTER_CUBIC)
    return o[:,::-1].copy() if flip else o
# ── 文字底：暗金絲綢／飄落紙頁
def abg(kind,off,flip,dim):
    y=np.arange(H,dtype=np.float32);a=dim*(1-.55*np.clip((y-1080)/200,0,1));a=a[:,None,None];ink=np.array(INK)[::-1]*255
    def d(F,t,T):o=frm(kind,t+off,99,flip,True).astype(np.float32);F[:,:,:3]=(o*a+ink*(1-a)).clip(0,255);F[:,:,3]=255
    return d
CUR=[None]
def raw3(fn,base):
    off=1. if B.FIRST[0] else .1;bgk=CUR[0]
    def d(F,t,T,A):bgk(F,t,T);fn(C(F),t+off,T,A,CRM)
    return d
B.raw=raw3;B.bm=lambda b:'ink'
# ── 照片景深：深度圖決定每個點移多少，鏡頭往前推＋橫移
_dm=[None];_dc={}
def depth(key,g):
    p=f'/tmp/ph/dep/{key}.npy'
    if os.path.exists(p):return np.load(p)
    if _dm[0] is None:
        import onnxruntime as ort;so=ort.SessionOptions();so.intra_op_num_threads=1;_dm[0]=ort.InferenceSession('/tmp/m/midas.onnx',so)
    m=_dm[0];i=cv2.resize(cv2.cvtColor(g,cv2.COLOR_BGR2RGB),(256,256)).astype(np.float32)/255;i=((i-[.485,.456,.406])/[.229,.224,.225]).astype(np.float32).transpose(2,0,1)[None]
    d=m.run(None,{m.get_inputs()[0].name:i})[0][0];lo,hi=np.percentile(d,(2,98));d=np.clip((d-lo)/(hi-lo+1e-6),0,1).astype(np.float32);d=cv2.dilate(d,np.ones((5,5)));d=cv2.GaussianBlur(d,(0,0),4.5)
    os.makedirs('/tmp/ph/dep',exist_ok=True);np.save(p,d);return d
_ki=B.kimg
def photo3(p,big,sub,year,first=False,A=None):
    f,fx,fy,z,cr,sh=p[:6];cr=(cr or '')+('｜示意' if sh else '')+'｜景深動態為後製';ty=470 if first else 420;sg=1 if zlib.crc32(f.encode())%2 else -1
    X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(1200,dtype=np.float32))
    def d(F,t,T,A):
        bg(F,INK);o=_ki(f,A,fx,fy,z,ty);h,iw=o.shape[:2]
        k=(f,ty)
        if k not in _dc:dd=depth(f'{f}_{ty}',np.ascontiguousarray(o[:min(h,1000),:,:3]));dd=cv2.resize(dd,(iw,min(h,1000)));_dc[k]=np.vstack([dd,np.repeat(dd[-1:],max(0,h-1000),0)]) if h>1000 else dd
        D=_dc[k];e=t/T;e=.7*e+.3*(e*e*(3-2*e));s=(1.0+.07*e)*.985;xs=(X-W/2)/s+iw/2;ys=(Y+20*e)/s
        q=cv2.remap(D,xs,ys,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)-.45
        ax=sg*(e-.5)*84;xs=xs+q*ax-(X-W/2)*q*.075*e;ys=ys-(Y-520)*q*.075*e+q*10*(e-.5)
        r=cv2.remap(o,xs,ys,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);r[1100:]=(int(INK[2]*255),int(INK[1]*255),int(INK[0]*255),255);F[:1200]=r
        g=C(F);g.grad(0,0,0,260,.4,0);t2=t+(1 if first else .08);L=big.split('\n');mx=(172 if len(L)>1 else 225) if first else (132 if len(L)>1 else 190);sz=fsz(g,L,950,mx);last=1040 if sub else 1085;y=last-(len(L)-1)*sz*1.14
        if year:g.rise(year,66,y-sz*1.02,72,(t2-.05)/.45,c=A,fam=AN)
        else:g.rect(66,y-sz*1.0-34,150*ea((t2-.05)/.4),12,A)
        for i,l in enumerate(L):g.rise(l,64,y+i*sz*1.14,sz,(t2-.08-i*.1)/.45,fam=fam(l))
        if sub:g.tx(sub,66,1122,44,CRM,TM,a=ea((t2-.4)/.4),mw=940)
        cred(g,cr,1412)
    return d
B.photo_=photo3
def S3(sc,st,year='',flip=False):
    up=UP.get(sc,200);y_=np.arange(H,dtype=np.float32);al=1-.80*np.clip((y_-G0.get(sc,700))/(1060-G0.get(sc,700)),0,1)**1.1;al*=1-.42*np.clip((300-y_)/300,0,1);al*=np.clip((H-up-20-y_)/420,0,1);al=al[:,None,None];ink=np.array(INK)[::-1]*255
    def d(F,t,T,A):
        o=frm(sc,t,T,flip);z=1+.09*(1-ea(t/.32));o=cv2.warpAffine(o,np.float32([[z,0,W/2*(1-z)],[0,z,H*.35*(1-z)-up]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        F[:,:,:3]=(o.astype(np.float32)*al+ink*(1-al)).clip(0,255);F[:,:,3]=255;g=C(F);ks=[j for j,x in enumerate(st) if t>=x[0]*T];k=ks[-1];t0,big,sub=st[k];t2=t-t0*T+.08;L=big.split('\n');sz=fsz(g,L,950,128 if len(L)>1 else 180);last=1046 if sub else 1085;y=last-(len(L)-1)*sz*1.14
        if year:g.rise(year,66,y-sz*1.02,72,(t2-.05)/.45,c=A,fam=AN)
        else:g.rect(66,y-sz-34,150*ea((t+.03)/.4),12,A)
        for i,l in enumerate(L):g.rise(l,64,y+i*sz*1.14,sz,(t2-.08-i*.1)/.45,fam=fam(l),c=A if k else CRM)
        if sub:g.tx(sub,66,1122,44,CRM,TM,a=ea((t2-.4)/.4),mw=940)
        cred(g,'3D 示意動畫',1412)
    return d
# ── 記住每個純文字鏡頭原本的字，換場景時沿用
LAST=[None]
def rec(n):
    f=getattr(B,n)
    def w(*a,**k):LAST[0]=(n,a,k);return f(*a,**k)
    setattr(B,n,w)
def I3(k,big,sub='',base='ink'):return B.T_(B.wrapbig(big),sub)
B.I_=I3
for n in('T_','Y_','N_','C_'):rec(n)
def words(me):
    n,a,k=me;a=list(a)+['']*6
    if n=='T_':
        b=a[0] if '\n' in a[0] or len(a[0])<=6 or lat(a[0]) else B.wrapbig(a[0]);L=b.split('\n')
        return [(0,'\n'.join(L[:2]) if len(L)<=2 else L[0]+'\n'+'、'.join(L[1:]),a[1])],(a[3] or k.get('year',''))
    if n=='Y_':s=a[1];return [(0,B.wrapbig(s,8),'')],a[0]
    if n=='N_':return [(0,f'{a[4]}{a[0]}{(a[1] or "").strip()}',a[2])],''
    def cut(s):
        for x in '：:':
            if x in s:p=s.split(x,1);return p[1].strip(),p[0].strip()
        return s,''
    (v1,n1),(v2,n2)=cut(a[0]),cut(a[1]);return [(0,B.wrapbig(v1,8),n1),(.42,B.wrapbig(v2,8),n2)],''
def conv(k):
    """逐句攔截：先照舊邏輯做一次拿到字，再決定換成哪個 3D 場景或文字底"""
    mp=MP.get(k,{});h=zlib.crc32(k.encode())
    # 每句開始時記下上一句的 LAST
    class F2(list):
        def __init__(s):super().__init__([0]);s.n=-1;s.M=[]
        def __setitem__(s,i,v):
            if s.n>=0:s.M.append(LAST[0])
            s.n+=1;j=s.n;LAST[0]=None;kd='pages' if (h+j)%4==0 else 'silk';CUR[0]=abg(kd,((h>>3)+j*37)%60/10,bool((h+j)%2),.62 if kd=='silk' else .38);super().__setitem__(i,v)
    fz=F2();B.FIRST=fz;tag,L=B.convert(k);fz.M.append(LAST[0]);out=[];used=[]
    for i,(zh,en,sh) in enumerate(L):
        sc=mp.get(i);me=fz.M[i]
        if sc and me:st,yr=TX.get((k,i)) or words(me);sh=S3(sc,st,yr,bool((h+i)%2) and sc not in('notebook',));used.append((i,sc))
        elif sc:print('略過（這句是照片）',k,i,sc)
        out.append((zh,en,sh))
    return tag,out,used
# ── 音效（全部程式合成）
from scipy.signal import butter,sosfilt
SR=48000
def sfx(ev,dur,seed):
    N=int(dur*SR);O=np.zeros((N,2));R=np.random.RandomState(seed%2**31)
    bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x);nz=lambda d:R.normal(0,1,max(8,int(d*SR)))
    def put(x,t,g,p=0):
        i=int(t*SR)
        if i<0:x=x[-i:];i=0
        n=min(len(x),N-i)
        if n>0:O[i:i+n]+=np.c_[x[:n]*(1-max(0,p)),x[:n]*(1+min(0,p))]*g
    def fade(x,a=.3,b=.4):n=len(x);t=np.arange(n)/SR;return x*np.minimum(1,t/a)*np.minimum(1,(n/SR-t)/b)
    def ring(f,d,h=(1,2.76,5.4),a=(1,.45,.2)):n=int(d*3*SR);t=np.arange(n)/SR;return sum(k*np.sin(2*np.pi*f*q*t)*np.exp(-t/d*(1+i)) for i,(q,k) in enumerate(zip(h,a)))
    def thud(t,g=.12,f=90):n=int(.4*SR);q=np.arange(n)/SR;put(np.sin(2*np.pi*(f*q+18*np.exp(-q*30)/30))*np.exp(-q/.09)+.25*bp(nz(.4),120,600)[:n]*np.exp(-q/.03),t,g)
    def click(t,g=.09,f=1900,p=0):n=int(.06*SR);q=np.arange(n)/SR;put(bp(nz(.07),1200,5000)[:n]*np.exp(-q/.010)+ring(f,.02)[:n]*.4,t,g,p)
    def whoosh(t,g=.05):x=nz(.5);w=np.linspace(0,1,len(x));put((bp(x,250,900)*(1-w)+bp(x,900,3500)*w)*np.sin(np.pi*w**.6)**2,t-.25,g)
    def chime(t,g=.016,fs=(523,659,784)):put(sum(fade(ring(f,1.2,(1,2,3),(1,.25,.08)),.02,.5) for f in fs),t,g)
    def paper(t,g=.035):n=int(.12*SR);q=np.arange(n)/SR;put(bp(nz(.13),1500,6000)[:n]*np.minimum(1,q/.01)*np.exp(-q/.03),t,g,R.uniform(-.7,.7))
    def bed(t,d,a,b,g):put(fade(bp(nz(d),a,b),min(.5,d/4),min(.6,d/4)),t,g)
    def pop(t,g=.05,f=420):q=np.arange(int(.09*SR))/SR;put(np.sin(2*np.pi*(f*q+2400*q*q))*np.exp(-q/.03),t,g)
    for sc,t,d,k in ev:   # k＝這景放慢的倍率
        whoosh(t);E=lambda *x:[t+y*k for y in x if y*k<d-.05]
        if sc=='domino':[click(x,.10,900+40*i) for i,x in enumerate(E(*[.8+i*.23 for i in range(19)]))]
        elif sc in('pyramid','chunks'):[thud(x,.16) for x in E(*([.68+i*.55 for i in range(5)] if sc=='pyramid' else (2.2,2.9,3.6)))]
        elif sc=='sculpt':[thud(x,.06,R.uniform(90,160)) for x in E(*np.linspace(.8,4.2,16))]
        elif sc=='stairs':[thud(x,.07,150) for x in E(*np.linspace(.5,6.2,14))]
        elif sc=='metro':[click(x,.13,1500) for x in E(*np.arange(.29,7,.588))]
        elif sc=='pendulum':[thud(x,.07,70) for x in E(*np.arange(.67,7,1.337))]
        elif sc=='gears':[click(x,.05,1300) for x in E(*np.arange(.2,7,.35))]
        elif sc=='coins':[put(ring(R.uniform(1700,2600),.12),x,.022,R.uniform(-.5,.5)) for x in E(*np.linspace(.5,4.2,24))]
        elif sc=='chain':[put(ring(R.uniform(700,1100),.10),x,.035,R.uniform(-.5,.5)) for x in E(*[.5+i*.28 for i in range(12)])]
        elif sc=='cage':[(thud(x,.12,110),put(ring(900,.2),x,.02)) for x in E(3.1)]
        elif sc=='shatter':
            for x in E(1.0):
                put(bp(nz(.7),2500,9000)*np.exp(-np.arange(int(.7*SR))/SR/.12),x,.16)
                for _ in range(26):put(ring(R.uniform(2400,5200),.06),x+R.exponential(.5),.014,R.uniform(-.8,.8))
        elif sc=='hourglass':bed(t,d,3000,8000,.014)
        elif sc=='river':bed(t,d,300,2200,.030)
        elif sc=='ship':bed(t,d,150,1400,.028)
        elif sc in('candle','cave'):[put(bp(nz(.03),1500,7000)*np.exp(-np.arange(int(.03*SR))/SR/.004),x,.10,R.uniform(-.4,.4)) for x in E(*np.cumsum(R.exponential(.16,40)))]
        elif sc in('talk','fight'):[pop(x,.05,f) for x,f in zip(E(*((.05,1.45,2.85,4.25,5.65) if sc=='talk' else(.05,.55))),(420,560)*3)]
        elif sc=='phone':[put(ring(1320,.18,(1,2,3),(1,.2,.05)),x,.020) for x in E(*[.6+i*.62 for i in range(9)])]
        elif sc=='notebook':
            x=t+.2
            while x<t+d-.2:n=int(R.uniform(.05,.12)*SR);put(bp(nz(.13),2500,7500)[:n]*np.hanning(n),x,.032,.3);x+=R.uniform(.08,.15)
        elif sc in('twins','float','moon','atoms','mirror'):chime(t+.2,fs=dict(float=(392,523,587),atoms=(440,554,659)).get(sc,(523,659,784)))
        elif sc=='anomaly':[put(ring(1050,.5),x,.022) for x in E(2.4)]
        elif sc=='iceberg':bed(t,d,60,320,.055)
        elif sc in('door','mask'):[put(fade(bp(nz(.9),300,1100),.1,.3)*(1+np.sin(np.arange(int(.9*SR))/SR*195)),x,.026) for x in E(2.1)]
        elif sc=='veil':[bed(x,min(2.4,d-1.4),500,2600,.022) for x in E(1.3)]
        elif sc in('crowd','spot'):[thud(x,.06,130) for x in E(2.0,2.67,3.33,4.0)]
        elif sc=='scale':[(put(ring(f,.35),x,.035,-.5),thud(x,.09)) for x,f in zip(E(.52,.84,1.16),(820,980,1230))]
        elif sc=='maze':[pop(x,.02,700) for x in E(*np.linspace(.4,6,18))]
        elif sc=='sprout':chime(t+.4,.010,(659,784,988))
        elif sc=='corridor':[thud(x,.08,60) for x in E(*np.arange(.3,7,.86))]
    return np.tanh(O*4.5)
def main3(k,still=False):
    tag,L,used=conv(k);t=TIM[k]['t'];dur=TIM[k]['dur'];assert len(t)==len(L);shots=[(a,l[2]) for a,l in zip(t,L)];caps=[]
    for i,l in enumerate(L):caps+=split(l[0],l[1],t[i],t[i+1] if i+1<len(t) else dur)
    kd='psy' if k.startswith('psy') or k in('phi-c21','phi-c22','phi-c23','phi-c24') else 'phi';A=B.AC2[kd];O=os.environ.get('OUT','/tmp/ph/o3');os.makedirs(O,exist_ok=True);src=os.environ.get('SRC','/tmp/ph/src')+f'/{k}.mp4'
    tg='PSYCHOLOGY 101' if kd=='psy' else 'PHILOSOPHY 101'
    if still:return render(k,A,shots,caps,src,None,tg,dur,stills=f'/tmp/ph/t3_{k}.jpg')
    tmp=f'{O}/_{k}.mp4';render(k,A,shots,caps,src,tmp,tg,dur);tt=t+[dur];ev=[]
    for i,sc in used:T=tt[i+1]-tt[i];n=len(_f[sc])/30;ev.append((sc,tt[i],T,max(1,T/n)))
    x=sfx(ev,dur,zlib.crc32(k.encode())).astype(np.float32)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-i',tmp,'-f','f32le','-ar','48000','-ac','2','-i','-','-filter_complex','[0:a]aresample=48000[a];[a][1:a]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95:level=0[m]','-map','0:v','-map','[m]','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',f'{O}/{k}.mp4'],stdin=subprocess.PIPE);p.communicate(x.tobytes());assert p.returncode==0;os.remove(tmp)
if __name__=='__main__':main3(sys.argv[1],len(sys.argv)>2)
