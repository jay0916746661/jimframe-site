"""整批出輪播：讀分鏡表（Dot 寫的 JSON）＋照片，全自動套大字版型。python3 batch.py <貼文編號…>
分鏡：/tmp/cv/slides.json {編號:[{版型,年份,大字,l1,l2,k,credit,tags}]}；照片：s/<k>.jpg"""
from car import *
def rows(big,L):
    def d(F,A):
        bg(F,INK);g=C(F);title(g,9,big,64,270,950,140);n=len(L);h=min(300,(900-18*(n-1))/n);y0=340+(900-h*n-18*(n-1))/2
        for i,(a,b) in enumerate(L):
            y=y0+i*(h+18);f=A if i%2==0 else CRM;g.rect(64,y,952,h,f,1,14);c=CRM if i%2==0 and A[0]*.3+A[1]*.59+A[2]*.11<.42 else INK;g.tx(a,96,y+h/2+24,68,c,BK,mw=290);g.tx(b,420,y+h/2+18,48,c,TM,mw=570)
    return d
FD=cv2.FaceDetectorYN.create('/tmp/cv/yunet2.onnx','',(320,320),.75)
_f={}
OV=json.load(open('/tmp/cv/ov.json')) if os.path.exists('/tmp/cv/ov.json') else {}
CH=''
def focus(k,w,h,at=.4,z=1):
    if k in OV and 'x' in OV[k]:
        o=OV[k];H0,W0=cv2.imread(f's/{k}.jpg').shape[:2];zz=max(z,o.get('z',1));s=max(w/W0,h/H0)*1.12*zz;return dict(fx=o['x'],fy=cl(o['y']+(.5-at)*h*1.12/(H0*s),0,1),z=zz)
    q=focus0(k,w,h,at,z);q['z']=z;return q
def focus0(k,w,h,at=.4,z=1):
    """有臉：臉放在高度 at 的位置；沒臉：正中間。回傳 im() 的 fx, fy, z"""
    if k not in _f:
        g=cv2.imread(f's/{k}.jpg');H0,W0=g.shape[:2];s=min(1,900/max(H0,W0));q=cv2.resize(g,None,fx=s,fy=s);FD.setInputSize((q.shape[1],q.shape[0]));_,R=FD.detect(q)
        R=[] if R is None else [r for r in R if r[3]>=max(x[3] for x in R)*.6];_f[k]=(W0,H0,[(float((r[0]+r[2]/2)/s),float((r[1]+r[3]/2)/s),float(r[3]/s)) for r in R])
    W0,H0,R=_f[k];s=max(w/W0,h/H0)*1.12*z
    if not R:return dict(fx=.5,fy=.5)
    cx=sum(r[0] for r in R)/len(R);cy=min(r[1] for r in R);return dict(fx=cl(cx/W0,0,1),fy=cl(cy/H0+(.5-at)*h*1.12/(H0*s),0,1))
def colorful(k):
    if CH in('art','coffee') or OV.get(k,{}).get('c'):return True
    g=cv2.cvtColor(cv2.imread(f's/{k}.jpg'),cv2.COLOR_BGR2HSV);return float(g[:,:,1].mean())>38
def cover_(k,big,sub,cr,person):
    def d(F,A):
        q=focus(k,W,HH,.34);c=colorful(k) and (not person or CH in('art','coffee') or bool(OV.get(k,{}).get('c')));paste(F,im(k,W,HH,tint=None if c else A,color=c,**q),0,0,W,HH,0);g=C(F);g.grad(0,HH,0,HH*.38,.96,0);g.grad(0,0,0,240,.5,0)
        L=big.split('\n');n=len(L);sz=min(190,min(190*950/max(1,g.tw(l,fam(l),190)) for l in L));y=HH-250-(n-1)*sz*1.16;title(g,9,big,64,y,950,190)
        g.rect(66,HH-206,150,12,A);g.tx(sub,66,HH-122,48,CRM,TM,mw=850);g.tx('→',1016,HH-118,80,A,BK,al=1);cred(g,cr,HH-36)
    return d
def pic_(k,year,big,l,cr,h,z=1):
    def d(F,A):
        bg(F,INK);c=colorful(k);paste(F,im(k,W,h,color=c,**focus(k,W,h,.42,z)),0,0,W,h,0);g=C(F);g.grad(0,0,0,170,.45,0);g.rect(0,h,W,14,A)
        n=len(l);sz=150*min(1,950/max(1,g.tw(big,fam(big),150)));blk=(110 if year else 0)+sz+60*n+30;y=h+14+(HH-h-14-blk)/2
        if year:g.tx(year,64,y+84,88 if lat(year) else 66,A,fam(year));y+=118
        title(g,9,big,64,y+sz*.86,950,150);body(g,l,66,y+sz+70,44,lh=1.42);cred(g,cr,h-14)
    return d
def last_(k,big,l,cta,cr,h=690):
    def d(F,A):
        bg(F,INK);c=colorful(k);paste(F,im(k,W,h,color=c,tint=None if c else A,**focus(k,W,h,.42)),0,0,W,h,0);g=C(F);g.grad(0,0,0,170,.45,0);g.rect(0,h,W,14,A);sz=140*min(1,950/max(1,g.tw(big,fam(big),140)))
        blk=sz+70*len(l)+50;y=h+14+(1180-h-14-blk)/2;title(g,9,big,64,y+sz*.86,950,140);body(g,l,66,y+sz+72,44);g.rect(64,1180,952,120,A,1,16);ic=CRM if A[0]*.3+A[1]*.59+A[2]*.11<.42 else INK;g.tx(cta,540,1258,48,ic,BK,al=.5,mw=890);cred(g,cr,h-14)
    return d
PAL=['#D9772B','#3A7FC4','#C8323A','#3E93B8','#E2A33B','#C2527A','#4F9E8F','#D9482B'];GPAL=['#E08A2C','#3E9BC0','#D65A8A','#4F9E8F','#D9482B','#E2A33B','#C3CF3A','#C8553D']
TAG=dict(jazz=('JAZZ 101',PAL),guitar=('THE GUITAR STORY 101',GPAL),coffee=('COFFEE STORY 101',['#DB8A55']),art=('ART 101',['#D9472B','#3A7FC4','#4F9E8F']))
def make(i,X):
    global CH
    ks=[s['k'] for s in X if not s.get('rows')]
    if len(ks)!=len(set(ks)):print('重複照片',i)  # Jim 12/27：同一個畫面只用一次
    ch=CH=i.split('-')[0];tag,P=TAG[ch];A=hx(P[sum(map(ord,i))%len(P)]);S=[]
    for n,s in enumerate(X):
        l=[t for t in(s['l1'],s['l2']) if t]
        if s['版型']=='封面':S.append(cover_(s['k'],s['大字'],s['l1'],s['credit'],bool(_f.get(s['k'],(0,0,0))[2]) if focus(s['k'],W,HH) else 0))
        elif s['版型']=='結尾' or n==len(X)-1:S.append(last_(s['k'],s['大字'],l[:-1] or [],l[-1] if l else '留言告訴我',s['credit']))
        elif s.get('rows'):S.append(rows(s['大字'],s['rows']))
        else:S.append(pic_(s['k'],s['年份'],s['大字'],l,s['credit'],760 if s['年份'] else 820,1.6 if n>1 and s['k']==X[n-1]['k'] else 1))
    slides('/tmp/cv/n/'+i,A,tag,S)
if __name__=='__main__':
    D=json.load(open('/tmp/cv/slides.json'))
    for i in sys.argv[1:] or D:
        try:make(i,D[i])
        except Exception as e:print('失敗',i,repr(e))
