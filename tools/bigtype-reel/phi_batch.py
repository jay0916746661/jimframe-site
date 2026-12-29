"""哲學101 整批轉大字版型：讀 reel-render 的舊腳本＋秒數表＋照片表，沿用原片音軌重出畫面。
  python3 phi_batch.py <key> [s]     s＝只出縮圖
照片表 phi_pick.json：{key:{"cover":[檔,焦點x,焦點y,放大,署名,示意0/1], "句號":[...]}}；秒數表 phi_tim.json。"""
import sys,json,os,re
HERE=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=['/tmp/vv',HERE]
from rv import *
import phi_s1 as s1,phi_over as OV
R='/home/claude/jimframe-site/';EP=R+'tools/reel-render/episodes/phi101/'
S2={'01':'s21','02':'s25','03':'s26','04':'s27','05':'s28','06':'s22','07':'s23','08':'s24'}
TIM=json.load(open(HERE+'/phi_tim.json'));PK=json.load(open(HERE+'/phi_pick.json'))
# 配色：phi/psy 主色、照片 tint|color|bw、色塊 acc（主色）|crm（米白）
PALS={'0':('#8E7BD8','#E8703A','tint','acc'),'A':('#C9A25E','#C9A25E','color','crm'),'B':('#3F5F8A','#3F5F8A','bw','crm'),'C':('#5E8C7A','#C08A5A','color','acc'),'D':('#D8B36A','#D8B36A','bw','ink')}
PAL=PALS[os.environ.get('PAL','0')];AC2={'phi':hx(PAL[0]),'psy':hx(PAL[1])};PH_,PB=PAL[2],PAL[3]
bm=lambda b:PB if b=='acc' else b
def wrapbig(s,n=6):
    """大字斷行：最多兩行"""
    if '\n' in s or lat(s):return s
    s=s.strip()
    if '／' in s:return '\n'.join(x.strip() for x in s.split('／')[:2])
    if len(s)<=n:return s
    if '，' in s:return s.replace('，','\n',1)
    for x in '：:':
        if x in s[1:-1]:return s.replace(x,'\n',1)
    m=(len(s)+1)//2;return s[:m]+'\n'+s[m:]
def under(g,t,x,y,A,c=None):g.rect(x,y,190*ea((t-.35)/.5),14,c or A)
def fsz(g,L,mw,mx):return min(mx,min(mx*mw/max(1,g.tw(l,fam(l),mx)) for l in L))
FIRST=[0]
def raw(fn,base):
    base=bm(base)
    off=1. if FIRST[0] else .1
    def d(F,t,T,A):
        t+=off;bg(F,{'ink':INK,'acc':A,'crm':CRM}[base]);g=C(F);fn(g,t,T,A,CRM if base!='crm' else INK)
    d.dk=base!='ink';return d
def T_(big,sub,base='ink',year=''):
    base=bm(base)
    """純大字：滿版字＋細格線，字一行一行升起"""
    L=big.split('\n')
    def f(g,t,T,A,c):
        hi=INK if base=='acc' else A
        z=1+.03*t/T;q=g.c;q.save();q.translate(64,900);q.scale(z,z);q.translate(-64,-900)
        sz=fsz(g,L,940,330 if len(L)==1 else (235 if year else 285) if len(L)==2 else 185);h=sz*1.14;y=1000-(len(L)-1)*h
        if len(L)==1:y=930
        if year:g.rise(year,66,y-sz*1.05,84,(t-.05)/.4,c=hi,fam=fam(year))
        for i,l in enumerate(L):
            x=64
            for j,ch in enumerate(l):
                w=g.tw(ch,fam(l),sz);g.rise(ch,x,y+i*h,sz,(t-.05-i*.14-j*.035)/.42,fam=fam(l),c=c if i==0 or len(L)==1 else hi);x+=w
        q.restore();by=y+(len(L)-1)*h;under(g,t,66,by+62,A,hi)
        if sub:g.tx(sub,66,by+146,46,INK if base=='acc' else c,TM,a=ea((t-.4)/.4),mw=940)
    return raw(f,base)
def Y_(yr,sub,base='ink'):
    base=bm(base)
    n=int(re.sub(r'\D','',yr) or 0)
    def f(g,t,T,A,c):
        p=ea(t/.7);v=int(round(n-(1-p)*24)) if n>60 else n;s=str(v);sz=fsz(g,[s],950,520)
        hi=INK if base=='acc' else A
        # 時間軸刻度
        for i in range(-14,15):
            x=540+i*74-(1-p)*24*30%74;g.rect(x-2,1040,4,54 if i%5==0 else 28,c,.35)
        g.rect(537,1024,6,90,hi);g.tx(s,540,950,sz,c,AN,al=.5);g.tx(sub,540,410,52,INK if base=='acc' else c,TM,al=.5,a=ea((t-.35)/.4),mw=940)
    return raw(f,base)
def N_(v,unit,sub,base='acc',pre=''):
    base=bm(base)
    def f(g,t,T,A,c):
        n=float(v);p=ea(t/.8);s=str(int(round(n*p)));hi=INK if base=='acc' else A
        su=(unit or '').strip();lz=140;wu=g.tw(su,BK,lz) if su else 0;w0=g.tw(str(int(n)),AN,620);sz=min(620,620*(900-wu)/w0);w=g.tw(s,AN,sz)
        x=540-(g.tw(str(int(n)),AN,sz)+wu+(26 if su else 0))/2
        if n<=60:   # 用一格一格讓數量看得見
            k=int(n);cols=min(k,10);cw=900/max(cols,6);rows=-(-k//cols)
            if rows<=3:
                for i in range(k):
                    a=ea((t-.12-i*.5/k)/.25);xx=540-cols*cw/2+(i%cols)*cw;g.rect(xx+5,1040+(i//cols)*34,cw-10,22,hi,a)
        if pre:g.tx(pre,x,1000-sz*1.0,64,hi,BK,a=ea((t-.1)/.3))
        g.tx(s,x,985,sz,c,AN);g.tx(su,x+g.tw(str(int(n)),AN,sz)+26,985,lz,hi,BK,a=ea((t-.25)/.3))
        if sub:g.tx(sub,540,400,52,INK if base=='acc' else c,TM,al=.5,a=ea((t-.4)/.4),mw=940)
    return raw(f,base)
def C_(a,b,sub):
    """上下對照兩塊"""
    def cut(s):
        for x in '：:':
            if x in s:p=s.split(x,1);return p[0].strip(),p[1].strip()
        return '',s
    def f(g,t,T,A,c):
        d=min(1.1,T*.3);h=440
        for k,(s,y,tt) in enumerate(((a,330,t),(b,330+h+16,t-d))):
            p=ea(tt/.4)
            if p<=0:continue
            col=(.16,.15,.14) if k==0 else A;g.rect(0,y,W*p,h,col);n,v=cut(s);fc=CRM if k==0 else INK
            if n:g.tx(n,66,y+106,56,fc,TM,a=.85*ea((tt-.12)/.3),mw=900)
            L=wrapbig(v,8).split('\n');sz=fsz(g,L,940,170 if len(L)==1 else 132);y0=y+(300 if len(L)==1 else 236)+(0 if n else -40)
            for i,l in enumerate(L):g.rise(l,64,y0+i*sz*1.15,sz,(tt-.15-i*.1)/.4,c=fc,fam=fam(l))
        if sub:g.tx(sub,66,262,1,CRM,TM,a=0)
    return raw(f,'ink')
_il={}
def ill(k):
    if k in _il:return _il[k]
    im_=cv2.imread(EP+f'img/{k}.jpg').astype(np.float32);bgc=np.median(im_[200:1200:40,::60].reshape(-1,3),axis=0)
    hsv=cv2.cvtColor(im_.astype(np.uint8),cv2.COLOR_BGR2HSV);v=hsv[:,:,2].astype(np.float32);s=hsv[:,:,1]
    al=np.clip((v-48)/120,0,1);glow=np.zeros_like(al);glow[:260]=1  # 上緣的光暈不要
    al[:150]=0
    m=al>.55;ys,xs=np.where(m)
    x0,x1=np.percentile(xs,(.4,99.6));y0,y1=np.percentile(ys,(.4,99.6));x0,x1=max(0,x0-40),min(1880,x1+40);y0,y1=max(150,y0-36),min(1400,y1+36)
    sat=((s>70)&(v>60)).astype(np.float32);sat=cv2.GaussianBlur(sat,(3,3),0)
    c=lambda a:a[int(y0):int(y1),int(x0):int(x1)]
    a,st_=c(al),c(sat);z=min(1000/a.shape[1],600/a.shape[0]);a=cv2.resize(a,None,fx=z,fy=z,interpolation=cv2.INTER_AREA if z<1 else cv2.INTER_CUBIC);st_=cv2.resize(st_,(a.shape[1],a.shape[0]))
    _il[k]=(a.clip(0,1),st_.clip(0,1));return _il[k]
def I_(k,big,sub='',base='ink'):
    base=bm(base)
    """原創圖解重新上色放大＋下方大字"""
    def d(F,t,T,A):
        t+=.12;b={'ink':INK,'acc':A,'crm':CRM}[base];bg(F,b);a,s=ill(k);h,w=a.shape;z=1+.045*t/T;p=ea(t/.75)
        hi=CRM if base=='acc' else A;lo=CRM if base=='ink' else INK
        hh,ww=int(h*z),int(w*z);a2=cv2.resize(a,(ww,hh));s2=cv2.resize(s,(ww,hh));x=(W-ww)//2;y=max(372,372+(600-hh)//2)
        x0=max(0,-x);x1=min(ww,W-x);a2,s2=a2[:,x0:x1],s2[:,x0:x1]
        a2=a2*np.clip((p*1.15-np.linspace(0,1,a2.shape[1]))*8,0,1)[None]
        col=np.array(lo)[None,None]*(1-s2[...,None])+np.array(hi)[None,None]*s2[...,None];roi=F[y:y+hh,x+x0:x+x1,:3].astype(np.float32)
        F[y:y+hh,x+x0:x+x1,:3]=(roi*(1-a2[...,None])+col[:,:,::-1]*255*a2[...,None]).clip(0,255).astype(np.uint8)
        g=C(F);L=big.split('\n');sz=fsz(g,[big],950,150) if len(L)==1 else 100;g.rect(66,996,150*ea(t/.4),12,hi)
        g.rise(big.replace('\n',''),64,1016+min(sz,150)*.98,min(sz,150),(t-.1)/.45,c=lo,fam=fam(big))
    d.dk=base!='ink';return d
_k={};HC=cv2.CascadeClassifier('/tmp/ph/haar.xml')
def face(g,fx,fy):
    z=500/max(g.shape);q=cv2.resize(g,None,fx=z,fy=z);r=HC.detectMultiScale(q,1.08,7,minSize=(45,45))
    if len(r):
        x,y,w,h=max(r,key=lambda a:a[2]*a[3]);u,v=(x+w/2)/q.shape[1],(y+h/2)/q.shape[0]
        if abs(u-fx)<.3 and v<.6:return u,v
    return fx,fy
def kimg(k,A,fx,fy,z,ty):
    key=(k,ty)
    if key in _k:return _k[key]
    gc=cv2.imread(f'/tmp/vv/s/{k}.jpg',1);g=cv2.cvtColor(gc,cv2.COLOR_BGR2GRAY);fx,fy=face(g,fx,fy);s=max(W/g.shape[1],1080/g.shape[0])*1.1*z
    g=cv2.resize(g,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC);lo,hi=np.percentile(g,(1,99));g=np.clip((g.astype(np.float32)-lo)/(hi-lo)*235,0,255).astype(np.uint8)
    w2=int(W*1.1);x=int(cl(fx*g.shape[1]-w2/2,0,g.shape[1]-w2));y=int(max(0,min(fy*g.shape[0]-ty,g.shape[0]-1080)));g=g[y:y+2112,x:x+w2]
    s_=s;v=np.linspace(0,1,256)[:,None]**1.05;a=np.array(INK)*.75;c=np.array(CRM);m=np.array(A);L=np.where(v<.55,a*(1-v/.55)+m*(v/.55),m*(1-(v-.55)/.45)+c*(v-.55)/.45)
    
    if PH_=='bw':L=a*(1-v)+c*v
    o=(L[:,::-1]*255).clip(0,255)[g]
    if PH_=='color':
        gc=cv2.resize(gc,None,fx=s_,fy=s_,interpolation=cv2.INTER_AREA if s_<1 else cv2.INTER_CUBIC)[y:y+2112,x:x+w2].astype(np.float32);o=(gc*.88+gc.mean(axis=2,keepdims=True)*.12)*np.array([.93,.97,1.])*.94
    h=o.shape[0];top=480 if ty<450 else 560
    al=np.ones(h);e=min(h,1000 if ty<450 else 1080);yy=np.arange(h);al=1-np.clip((yy-top)/(e-top),0,1)**.8*.97;al[yy>=e]=.03 if h>e else 0
    ink=np.array(INK)[::-1]*255;o=o*al[:,None,None]+ink*(1-al[:,None,None]);o=np.dstack([o,np.full(o.shape[:2],255.)]).astype(np.uint8)
    _k[key]=o;return o
def photo_(p,big,sub,year,first=False,A=None):
    f,fx,fy,z,cr,sh=p[:6];cr=cr+('｜示意' if sh else '')
    def d(F,t,T,A):
        bg(F,INK);o=kimg(f,A,fx,fy,z,470 if first else 420);e=t/T;s=(1+.075*e)/1.1*1.02;iw=o.shape[1]
        M_=np.float32([[s,0,W/2-s*iw/2],[0,s,-20*e]]);F[:]=cv2.warpAffine(o,M_,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(int(INK[2]*255),int(INK[1]*255),int(INK[0]*255),255))
        g=C(F);g.grad(0,0,0,260,.4,0);t2=t+(1 if first else .08);L=big.split('\n');mx=(178 if len(L)>1 else 230) if first else (132 if len(L)>1 else 190);sz=fsz(g,L,950,mx)
        last=1085 if not sub else 1040
        y=last-(len(L)-1)*sz*1.14
        if year:g.rise(year,66,y-sz*1.02,72,(t2-.05)/.45,c=A,fam=AN)
        else:g.rect(66,y-sz*1.0-34,150*ea((t2-.05)/.4),12,A)
        for i,l in enumerate(L):g.rise(l,64,y+i*sz*1.14,sz,(t2-.08-i*.1)/.45,fam=fam(l))
        if sub:g.tx(sub,66,1122,44,CRM,TM,a=ea((t2-.4)/.4),mw=940)
        cred(g,cr,1412)
    return d
_bf={}
def BL_(d3,big,sub='',year=''):
    """Blender 鏡頭（d3＝圖檔資料夾）＋下方大字"""
    fs=sorted(__import__('glob').glob(f'/tmp/bl/{d3}/*.png'));mid=f'/tmp/bl/{d3}_30.npy'
    if not os.path.exists(mid):np.save(mid,np.stack([cv2.imread(f) for f in fs]))
    V_=np.load(mid,mmap_mode='r')
    def d(F,t,T,A):
        o=cv2.resize(np.asarray(V_[min(len(V_)-1,int(t*30+.5))]),(W,H),interpolation=cv2.INTER_CUBIC);F[:,:,:3]=o;F[:,:,3]=255
        g=C(F);g.grad(0,1010,0,640,.93,0);g.rect(0,1010,W,H-1010,INK,.93);t2=t+.08;L=big.split('\n');sz=fsz(g,L,950,150 if len(L)>1 else 200);last=1040 if sub else 1085;y=last-(len(L)-1)*sz*1.14
        if year:g.rise(year,66,y-sz*1.02,72,(t2-.05)/.45,c=A,fam=AN)
        else:g.rect(66,y-sz-34,150*ea((t2-.05)/.4),12,A)
        for i,l in enumerate(L):g.rise(l,64,y+i*sz*1.14,sz,(t2-.08-i*.1)/.45,fam=fam(l))
        if sub:g.tx(sub,66,1122,44,CRM,TM,a=ea((t2-.4)/.4),mw=940)
        cred(g,'3D 示意動畫',1412)
    return d
def BH_(sc,st,year='',cr='3D 示意動畫',first=False,dk=.80,up=130,g0=760):
    """整集 3D：/tmp/bl/hd/<場景>/*.jpg 逐格原圖。st＝[(起秒,大字,小字)]，對照句會換第二段字"""
    fs=sorted(__import__('glob').glob(f'/tmp/bl/hd/{sc}/*.jpg'));assert fs,sc
    y_=np.arange(H,dtype=np.float32);al=1-dk*np.clip((y_-g0)/(1090-g0),0,1)**1.3;al*=1-.42*np.clip((300-y_)/300,0,1);al*=np.clip((H-up-20-y_)/420,0,1);al=al[:,None,None];ink=np.array(INK)[::-1]*255
    R_=np.random.RandomState(7);gr=[R_.normal(0,3.2,(H//2,W//2)).astype(np.float32) for _ in range(6)]
    def d(F,t,T,A):
        i=min(len(fs)-1,int(t*30+.5));o=cv2.imread(fs[i]);z=1 if first else 1+.09*(1-ea(t/.32))   # 切點推一下
        o=cv2.warpAffine(o,np.float32([[z,0,W/2*(1-z)],[0,z,H*.35*(1-z)-up]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE) if z>1.001 else np.vstack([o[up:],np.repeat(o[-1:],up,0)])
        n=cv2.resize(gr[i%6],(W,H))[:,:,None];o=o.astype(np.float32)*al+ink*(1-al)+n;F[:,:,:3]=o.clip(0,255);F[:,:,3]=255
        g=C(F);k=max(j for j,x in enumerate(st) if t>=x[0]);t0,big,sub=st[k];t2=t-t0+(1 if first else .08);L=big.split('\n');sz=fsz(g,L,950,(152 if first else 128) if len(L)>1 else 180);last=1046 if sub else 1085;y=last-(len(L)-1)*sz*1.14
        if year:g.rise(year,66,y-sz*1.02,72,(t2-.05)/.45,c=A,fam=AN)
        else:g.rect(66,y-sz-34,150*ea((t-st[0][0]+.03+(1 if first else 0))/.4),12,A)
        for i,l in enumerate(L):g.rise(l,64,y+i*sz*1.14,sz,(t2-.08-i*.1)/.45,fam=fam(l),c=A if k else CRM)
        if sub:g.tx(sub,66,1122,44,CRM,TM,a=ea((t2-.4)/.4),mw=940)
        cred(g,cr,1412)
    return d
P3='｜景深動態為後製'
BHS={'psy13':{0:dict(sc='cover',st=[(0,'只印了\n600 本','他自認最重要的書')],cr='Max Halberstadt｜公有領域'+P3,first=True,up=235),
 1:dict(sc='books',st=[(0,'賣了 8 年','600 本才賣完，據說')]),2:dict(sc='book',st=[(0,'夢的解析','書上印的是 1900 年')],year='1899'),
 3:dict(sc='notebook',st=[(0,'分析\n自己的夢','父親過世之後')]),4:dict(sc='moon',up=60,st=[(0,'夢是願望\n的滿足','佛洛伊德的核心主張')]),
 5:dict(sc='mask',up=330,st=[(0,'白天\n不敢想','慾望先藏起來'),(1.55,'晚上\n換了偽裝','溜進夢裡')]),
 6:dict(sc='couch',up=60,g0=560,st=[(0,'通往\n潛意識','他說，解夢是康莊大道')],cr='ROBERT HUFFSTUTTER｜CC BY 2.0'+P3,dk=1),7:dict(sc='iceberg',up=0,st=[(0,'看不到\n的地方','你大部分的心思')]),
 8:dict(sc='salon',up=0,g0=470,st=[(0,'每週三\n聚會','讀者慢慢找上門')],cr='C.Stadler/Bwag｜CC BY-SA 4.0'+P3,dk=1),9:dict(sc='count',up=60,st=[(0,'第二版','終於出了')],year='1909'),
 10:dict(sc='corridor',st=[(0,'惡夢\n不是願望','他自己後來也承認')]),11:dict(sc='scale',st=[(0,'潛意識處理','大致成立'),(2.75,'夢是願望','證據很薄弱')]),12:dict(sc='ship',up=40,st=[(0,'接班人\n起了裂痕','下一集')])}}
BLS={'psy13':{1:('booksF','賣了 8 年','600 本才賣完，據說',''),2:('bookF','夢的解析','書上印的是 1900 年','1899'),7:('icebergF','看不到\n的地方','你大部分的心思','')}}
def convert(k):
    """回傳 [(句,英,shot)]、標籤"""
    pk=PK.get(k,{});out=[]
    if k in s1.T:
        tag,Ls=s1.ep(k)
        pv=''
        for i,l in enumerate(Ls):
            FIRST[0]=i==0;x,big,sub,yr=l['k'],l['big'],l['sub'],l['year'];p=pk.get('cover' if i==0 else str(i));bs='ink' if pv in('acc','cmp') else 'acc';pv='cmp' if x=='c' else 'ph' if x[0]=='p' and p else bs
            if x[0]=='p':sh=photo_(p,big,sub,yr,i==0) if p else T_(big,sub,bs,yr)
            elif x in 'wW':sh=T_(big,sub,bs)
            elif x=='y':sh=Y_(big,sub,bs)
            elif x=='n':sh=N_(big,sub,yr,bs)
            elif x=='c':sh=C_(big,sub,yr)
            if i in BLS.get(k,{}):sh=BL_(*BLS[k][i]);pv='ph'
            if i in BHS.get(k,{}) and os.path.isdir('/tmp/bl/hd'):sh=BH_(**BHS[k][i]);pv='ph'
            out.append((l['zh'],l['en'],sh))
        return tag,out
    d=json.load(open(EP+('phi101_'+k[4:] if k[:4]=='phi-' else 'psy101_'+S2[k[-2:]])+'.json'))
    n=len(d['lines']);prev='ink'
    for i,l in enumerate(d['lines']):
        FIRST[0]=i==0;v=[x for x in l['v']];p=pk.get('cover' if i==0 else str(i));ov={};b0=OV.B.get(k,{}).get(i);b0=b0.replace('/','\n') if b0 else None;ov=dict(big=b0) if b0 else {};il=OV.I.get(k,{}).get(i);base='ink' if prev in('acc','cmp') else 'acc'
        kind=v[0];big=ov.get('big') or {'year':'','num':'','cmp':'','q':'','chips':''}.get(kind,v[2] if kind=='photo' else v[1]);sub=ov.get('sub','')
        if i==n-1:sh=T_('哲學101' if len(d['lines'])<11 else '每天一個\n煩惱','追蹤 @philosophy101.tw，每天想通一件事',base);prev=base
        elif i==0:
            if kind=='num' and not big:big=f'{v[1]}{v[3]}' if v[3] and '±' not in str(v[3]) else '只記得\n七樣？'
            big=big or v[1];sh=photo_(p,wrapbig(big),sub,'',True) if p else T_(wrapbig(big),sub,'acc');prev='photo'
        elif p:
            yr=v[1] if kind=='year' else '';b=(p[6].replace('/','\n') if len(p)>6 else '') or ov.get('big') or (v[2].replace('｜','\n') if kind in('year','photo') else v[1] if kind=='word' else '')
            sh=photo_(p,wrapbig(b,8),sub,yr);prev='photo'
        elif kind=='year':sh=Y_(v[1],v[2],base);prev=base
        elif kind=='num':sh=N_(v[1],v[3] if len(v)>3 else '',v[4] if len(v)>4 else '',base,'' if v[2] in('',None) else v[2]);prev=base
        elif kind=='cmp':sh=C_(v[1],v[2],v[3] if len(v)>3 else '');prev='cmp'
        elif kind=='chips':sh=T_('\n'.join(v[1][:5]) if len(v[1])<=3 else '同時\n存在',' '.join(v[1]) if len(v[1])>3 else '',base);prev=base
        elif kind=='q':sh=T_(wrapbig(ov.get('big','你呢？')),'留言告訴我',base);prev=base
        elif il:sh=I_(il,(ov.get('big') or v[2].replace(' ','')).replace('\n',''),'',base);prev=base
        elif kind=='photo':sh=T_(wrapbig(big),sub,base);prev=base
        else:sh=T_(wrapbig(big),sub,base);prev=base
        out.append((l['zh'],l.get('en',''),sh))
    return d['tag'],out
def split(zh,en,a,b):
    """長句切成兩三段字幕，照字數分時間；英文照逗號切"""
    if len(zh)<=19:return [(a,zh.rstrip('。，'),en)]
    ps=[x for x in re.split(r'(?<=[，。？：；])',zh) if x];cut=[''];m=max(1,round(len(zh)/16))
    for x in ps:
        if cut[-1] and len(cut[-1])+len(x)>19:cut.append(x)
        else:cut[-1]+=x
    if len(cut)>1 and len(cut[-1])<4:x=cut.pop();cut[-1]+=x
    o=[];n=0
    w=en.split(' ');tot=len(zh)
    for i,x in enumerate(cut):
        e0=round(len(w)*n/tot);n+=len(x);o.append((round(a+(b-a-.2)*(n-len(x))/tot,2),x.rstrip('。，'),en if len(en)<62 else None))
    if len(en)>=62:
        idx=[0];acc=0
        for x in cut[:-1]:
            acc+=len(x)/tot;t=acc*len(w);c=[j for j in range(idx[-1]+2,len(w)-1)] or [idx[-1]+1]
            idx.append(min(c,key=lambda j:abs(j-t)-(2.2 if w[j-1][-1] in ',.:;?' else 0)+(3 if w[j][:1].isdigit() else 0)+(1.6 if w[j-1].lower() in ('in','of','the','a','to','and','on','at','for','his','was','is','but','by','with','from','that') else 0)))
        idx.append(len(w));o=[(s[0],s[1],' '.join(w[idx[i]:idx[i+1]])) for i,s in enumerate(o)]
    return o
def main(k,still=None,out=None):
    tag,L=convert(k);t=TIM[k]['t'];dur=TIM[k]['dur'];assert len(t)==len(L),(k,len(t),len(L))
    shots=[(a,l[2]) for a,l in zip(t,L)];caps=[]
    for i,l in enumerate(L):caps+=split(l[0],l[1],t[i],t[i+1] if i+1<len(t) else dur)
    kd='psy' if k.startswith('psy') or k in('phi-c21','phi-c22','phi-c23','phi-c24') else 'phi';A=AC2[kd]
    render(k,A,shots,caps,R+f'social/media/philosophy101/{k}.mp4',out or f'{os.environ.get("OUT","/tmp/ph/out")}/{k}.mp4',('PSYCHOLOGY 101' if kd=='psy' else 'PHILOSOPHY 101'),dur,stills=still)
if __name__=='__main__':
    os.makedirs('/tmp/ph/out',exist_ok=True);k=sys.argv[1]
    main(k,f'/tmp/ph/st_{k}.jpg' if len(sys.argv)>2 else None)
