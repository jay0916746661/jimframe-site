"""@jimframe：把程式算的 3D 段換成 Gemini 生成影像（滿版），數字由程式疊上"""
import sys;sys.path.insert(0,'/tmp/vv')
import jf7,os
from jf7 import *
from rv import title,cred
_a={}
def _im(n):
    if n not in _a:
        a=cv2.imread(f'/tmp/vv/ai/{n}.jpg');h,w=a.shape[:2];b=int(h*.03);s=1080*1.25/w;_a[n]=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
    return _a[n]
def shot(n,t,T,z0=1.,z1=1.1,fy=.5,dy=0,rot=0,dx=0):
    """z=1 剛好滿版；fy＝推近中心；dy＝整體上移(px)"""
    a=_im(n);h,w=a.shape[:2];k=t/T;z=(z0+(z1-z0)*(k*k*(3-2*k)*.35+k*.65))/1.25
    M_=cv2.getRotationMatrix2D((w/2,h*fy),rot,z);M_[0,2]+=540-w/2+dx;M_[1,2]+=1920*fy-h*fy+dy
    return cv2.warpAffine(a,M_,(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
_y=np.arange(1920,dtype=np.float32)
SC=(1-.72*np.clip((560-_y)/420,0,1)-.62*np.clip((_y-1080)/260,0,1))[:,None,None]
def ai(hd,shots,tx=(),big=150,foot='',ov=None):
    """shots: [(起點秒, 圖名, dict)]，切換用 0.5 秒溶接。tx: (字,x,y,大小,'a'/'c',字型,對齊,起,迄)"""
    def d(F,t,T,A):
        i=max(j for j,s in enumerate(shots) if t>=s[0] or j==0);s=shots[i];e=shots[i+1][0]+.5 if i+1<len(shots) else T
        f=lambda q:q(t) if callable(q) else q
        x=shot(s[1],t-s[0],max(.1,e-s[0]),**{k:f(v) for k,v in s[2].items()}).astype(np.float32)
        if i and t-s[0]<.5:
            p=shots[i-1];k=(t-s[0])/.5;x=x*k+(1-k)*shot(p[1],t-p[0],max(.1,s[0]+.5-p[0]),**{q:f(v) for q,v in p[2].items()})
        F[:1920,:,:3]=(x*SC).astype(np.uint8);g=C(F);title(g,t+.1,hd,64,390,950,big)
        for w,X,Y,sz,c,fam_,al,t0,t1 in tx:
            a=ea((t-t0)/.3)*(1-ea((t-t1)/.25) if t1 else 1)
            if a>.01:g.tx(w,X,Y+(1-ea((t-t0)/.3))*26,sz,A if c=='a' else CRM,fam_,al=al,a=a,mw=950)
        if ov:ov(g,t,T,A)
        cred(g,(foot+'｜' if foot else '')+'AI 生成示意圖（Gemini）',1452)
    d.n=1;return d
EP={k:(list(v[0]),v[1],v[2]) for k,v in jf7.EP.items()}
def put(ep,t0,sc):
    S=EP[ep][0];i=min(range(len(S)),key=lambda j:abs(S[j][0]-t0));assert abs(S[i][0]-t0)<.06,(ep,t0);S[i]=(S[i][0],sc)
# F01
put('f01',2.9,ai('外面一樣',[(0,'twin',dict(z0=1.02,z1=1.10))],[('US$1,799',285,700,104,'c',AN,.5,.2,0),('US$3,900',800,700,104,'a',AN,.5,2.35,0)],foot='美國上市價，約數'))
put('f01',10.35,ai('裡面不一樣',[(0,'sens',dict(z0=1.02,z1=1.16))],[('小',285,720,170,'c',BK,.5,2.9,0),('大',800,720,170,'a',BK,.5,2.1,0)],foot='示意，非實機'))
# E06
def roll(g,t,T,A):
    if t<4.9:v=cl((t-.6)/2.2);g.tx('2010',64,520,90,CRM,AN);g.tx('1.09 億台',64,660,150,A,BK,a=ea((t-2.4)/.3))
    else:g.tx('2025',64,520,90,CRM,AN);g.tx('244 萬台',64,660,150,A,BK,a=ea((t-6.4)/.3))
put('e06',10.8,ai('不能換鏡頭的相機',[(0,'full',dict(z0=1.12,z1=1.0,fy=.6)),(4.9,'empty',dict(z0=1.0,z1=1.5,fy=.615))],ov=roll,foot='全球一年出貨，CIPA 統計'))
# E03
put('e03',14.75,ai('一樣大的一片',[(0,'many2',dict(z0=1.02,z1=1.03,dy=95)),(1.3,'few2',dict(z0=1.03,z1=1.08,dy=95))],[('格子多，每格小',540,490,76,'c',BK,.5,.1,1.3),('格子少，每格大',540,490,76,'a',BK,.5,1.6,3.5),('收到的光比較多',540,490,76,'a',BK,.5,3.8,0)],foot='示意，格數為比例簡化'))
# F02
sh=lambda t:1 if t<4.3 else max(0,1-(t-4.3)/.7)
put('f02',18.0,ai('風一吹就晃',[(0,'drone',dict(z0=1.12,z1=1.2,rot=lambda t:sh(t)*(2.2*M.sin(t*9)+1.2*M.sin(t*15.3)),dx=lambda t:sh(t)*(16*M.sin(t*11)+9*M.sin(t*23)),dy=lambda t:sh(t)*14*M.cos(t*13)-40))],[('畫面不要晃',64,530,100,'a',BK,0,4.7,0)]))
if __name__=='__main__':
    k=sys.argv[1];S,Cp,du=EP[k]
    if len(sys.argv)>2:render('jf',A,S,Cp,sys.argv[2],sys.argv[3],'JIMFRAME',du)
    else:render('jf',A,S,Cp,None,None,'JIMFRAME',du,stills=f'st{k}.jpg')
