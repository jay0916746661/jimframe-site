"""把第 1、2、3、4、6、7、8 段的舊分鏡換成新版型：白底照片卡、置中標題、角落小標、滿版無字輪流用；沒有橘色。
python3 new.py <段> V|L sheet|render out"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from film2 import *; import part,s3,s4,rest
ICE=(150,205,255); part.HOT=[118,74,40]; part.RGB=np.array([[255,190,90],[255,240,225],[190,235,60]],np.float32)
def heroN(s,t,T):
    """黑暗裡一顆冰白色的光點＋玻璃殼的細光環"""
    W,H=s.W,s.H;k=2;y,x=np.mgrid[0:H//k,0:W//k].astype(np.float32);cx,cy=W/k*(.5 if s.V else .60),H/k*(.40 if s.V else .42);dx,dy=x-cx,y-cy;r=np.hypot(dx,dy)*k;b=1+.10*math.sin(t*5.2);g=ease(t/.9)
    c=np.exp(-(r/16)**2)*380+np.exp(-(r/46)**1.25)*120*b+70/(1+(r/60)**2)*b+14/(1+(r/300)**2); R=190+5*math.sin(t*2); a=np.arctan2(dy,dx); arc=(np.clip(np.cos(a+1.9+.12*math.sin(t*.8)),0,1)**7*1.0+np.clip(np.cos(a-.55),0,1)**12*.55+np.clip(np.cos(a+2.9),0,1)**16*.35)
    ring=np.exp(-((r-R)/1.7)**2)*210*arc+np.exp(-((r-R)/1.2)**2)*24+np.exp(-((r-R)/16)**2)*12*arc
    im=(c[...,None]*np.array([1.0,.74,.42],np.float32)+ring[...,None]*np.array([1,.95,.88],np.float32))*g+np.exp(-(r/14)**2)[...,None]*np.array([90,190,255],np.float32)*g; return cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC)
class FilmN(Film2):
    ORD=['card','center','none','corner','none','center','card','none']
    def still(s,*a,**k): f=super().still(*a,**k); g=lambda t,T:f(t,T); g.st=True; return g
    def portrait(s,*a,**k): f=super().portrait(*a,**k); g=lambda t,T:f(t,T); g.st=True; return g
    def shot(s,t0,f,big=None,credit='',tag='',scrim=True,pos=None,delay=.12,grade=True,dark=False,L=None):
        i=len(s.shots); big=big or []; st=getattr(f,'st',False); n=sum(x['lay']=='card' for x in s.shots); num=big and big[0][1]=='num'
        lay='plain' if dark else 'number' if num and i and not st else 'center' if i==0 and not st else ('card' if (i-s.lastcard)>=2 or i==0 else 'none') if st else ('none' if s.shots[-1]['lay'] not in('none',) and not delay>1.2 else 'corner' if i%2 else 'center')
        if lay=='card': s.lastcard=i
        if i==0 and st: lay='card'; s.lastcard=0
        super().shot(t0,f,light=lay in('card','plain'),over=lambda s,im,q,T,b=big,d=delay,l=lay,c=credit,g=tag:s.lay(im,q,T,b,d,l,c,g,i),low=lay not in('card','plain')); s.shots[-1]['lay']=lay; s.shots[-1]['f']=f
        if lay=='card': s.shots[-1]['f']=lambda t,T:s.cardf(f,t,T)
    lastcard=-9
    def cardf(s,f,t,T):
        im=np.zeros((s.H,s.W,3),np.float32); im[:]=(244,242,242); u=out(t/.6) if t<.6 else 1; P=(56,440,968,1010) if s.V else (760,96,1064,780); a=np.clip(f(t,T),0,255).astype(np.uint8); tile(s,im,a,*P,.35+.65*u,1.0,.5,.30 if s.V else .4,48,dy=(1-u)*46); return im
    def lay(s,im,q,T,big,d,l,credit,tag,i):
        V=s.V; m=64 if V else 96; lt=l in('card','plain'); w=[x[0] for x in big]; q2=q-d if i else q+.5; ink=(29,29,31) if lt else (255,255,255)
        cr='　'.join(x for x in(tag,credit) if x)
        if cr: s.text(im,m,(150 if V else (s.H-60)),cr,MD,25 if V else 20,ink,.60*out(q/.4),sh=not lt)
        if not big or l in('none','plain'): return
        if w==['最初的','百萬分之幾秒']: w=['宇宙最初的','百萬分之幾秒']
        if w==['物質','反物質']: w=['碰在一起就消失','物質和反物質']
        if not lt:   # 上方漸暗，讓標題在亮畫面上也清楚
            g=1-.62*out(q2/.5)*np.clip(1-np.arange(s.H,dtype=np.float32)/(s.H*(.30 if V else .52)),0,1)[:,None,None]**.8; im*=g
        main=w[-1] if len(w)>1 and big[-1][3]=='a' else w[0]; sub='、'.join(x for x in w if x!=main) if len(w)>1 else ''
        if l=='number': main,sub=w[0],(w[1] if len(w)>1 else '')
        if l=='number':
            x=70 if V else 110; y=330; u=out(q2/.7); s.grad(im,main,IS,260,SIL,x,y+(1-u)*36,u,'lm'); s.grad(im,sub,MD,46,(PALE,PALE),x+8,y+190,out((q2-.2)/.7),'lm')
        elif l=='corner' or (not V and l!='card'):
            y=260 if V else 170; u=out(q2/.7); s.grad(im,main,BD,82,SIL,m,y+(1-u)*24,u,'lm'); n=int(300*u); im[y+66:y+68,m:m+n]=im[y+66:y+68,m:m+n]*.4+110
            if sub: s.grad(im,sub,MD,38,(PALE,PALE),m,y+108,out((q2-.2)/.7),'lm')
        elif l=='card':
            if V:
                nm=big[0][1]=='num'; u=out(q2/.7); s.grad(im,main if not nm else w[0],IS if nm else BD,150 if nm else 108,INK,s.W/2,(292 if sub or nm else 312)+(1-u)*28,u)
                if sub or nm: s.grad(im,sub if not nm else w[1],MD,42,(GR,GR),s.W/2,392,out((q2-.18)/.7))
            else:
                nm=big[0][1]=='num'; u=out(q2/.7); M=main if not nm else w[0]; sz=150 if nm else 104
                while font(IS if nm else BD,sz).getlength(M)>610: sz-=4
                s.grad(im,M,IS if nm else BD,sz,INK,m,430+(1-u)*28,u,'lm')
                if sub or nm: s.grad(im,sub if not nm else w[1],MD,42,(GR,GR),m+4,430+sz*.95,out((q2-.18)/.7),'lm')
        else: s.title(im,q2,main,sub,False,300 if V else 190,124 if V else 112)
for M in(s3,s4,rest): M.Film=FilmN; M.ACC=ICE; M.hero=heroN
s3.CRM=rest.CRM=(255,255,255)
import s5
s5.Film=FilmN; s5.ACC=ICE; s5.hero=heroN; s5.CRM=(255,255,255)
_rp=part.ripple; part.ripple=lambda *a,**k:_rp(*a,**k)[...,::-1].copy()
_pc={}
def trioN(W,H,t,join=1,scale=1.,*a,**k):
    """改用網站錄下來的玻璃質子；scale 決定鏡頭遠近"""
    d=A+'/bl/prot'+('' if H>W else 'h'); n=360; i=int(t*30)%(2*n-2); i=i if i<n else 2*n-2-i
    if (d,i) not in _pc:
        if len(_pc)>8: _pc.clear()
        _pc[(d,i)]=cv2.imread(f'{d}/{i:05d}.jpg')
    im=_pc[(d,i)]; z=min(2.6,max(1.0,scale)); cx,cy=(.5,.43) if H>W else (.63,.5); vw,vh=W/z,H/z; M=np.array([[z,0,-(W*cx-vw*cx)*z],[0,z,-(H*cy-vh*cy)*z]],np.float32); return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)*(.25+.75*ease(join))
part.trio=trioN
from s3 import A
def fogclear(s):
    a=cv2.imread(rest.C2+'/fog/7.jpg'); b=cv2.imread(rest.C2+'/person/0.jpg')
    def f(t,T):
        u=ease((t-.5)/(T*.62)); x=s.cover(a,1.06+.10*t/T,.5,.45).astype(np.float32); x=x.mean(-1,keepdims=True)*np.array([1.04,1,.95],np.float32); y=s.cover(b,1.14-.08*t/T,.5,.3).astype(np.float32)*1.5; return x*(1-u)+y*u
    return f
def make(n,mode):
    s,D=_make(n,mode); h='' if mode=='V' else 'h'; L=lambda k:A+f'/bl/{k}{h}/*.jpg'; st=[x['t'] for x in s.shots]+[D]
    if n==8:
        s.shots[2]['f']=fogclear(s); s.shots[2]['over']=lambda s,im,q,T:s.lay(im,q,T,[('霧散了','zh',1,'a')],1.6,'center','Famartin，CC BY-SA 4.0；NPS，公有領域','',2)
        s.shots[-3]['f']=s.frames(L('gas0'),glow=.2); T2,T1=st[-2]-st[-3],st[-1]-st[-2]; s.shots[-2]['f']=s.frames(L('gas'),0,4.9/T2,glow=.2); s.shots[-1]['f']=s.frames(L('gas'),4.9,3.3/T1,glow=.12)
    if n==5: s.shots[6]['f']=s.frames(L('e5s'),0,7.9/(st[7]-st[6]),glow=0); s.shots[6]['light']=True; s.shots[6]['low']=False; s.shots[6]['over']=None
    return s,D
def _make(n,mode):
    if n==5: return s5.build(mode),s5.DUR
    return __make(n,mode)
def __make(n,mode):
    return (s3.build(mode),s3.DUR) if n==3 else (s4.build(mode),s4.DUR) if n==4 else (rest.build(n,mode),rest.DUR[n])
if __name__=='__main__':
    n=int(sys.argv[1]);m,what,dst=sys.argv[2:5];s,D=make(n,m);st=[x['t'] for x in s.shots]+[D]
    if what=='sheet': s.sheet([st[i]+(st[i+1]-st[i])*.80 for i in range(len(st)-1)],D,dst,400 if m=='V' else 300)
    else: s.render(dst,D)
