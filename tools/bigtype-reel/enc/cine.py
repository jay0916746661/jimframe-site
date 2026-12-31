"""電影鏡頭層：在新版型分鏡上插入實拍與公有領域老電影（Jim 12/31：電影畫面太少）。
python3 cine.py <段> V|L sheet|render out"""
import sys,os,glob; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import new; from film2 import *
M='/home/claude/enc/mx/'; MOON='《月球旅行記》，梅里葉，1902 年，公有領域'; EIN='《愛因斯坦相對論》，1923 年，公有領域'; ATO='《A is for Atom》，1953 年，Prelinger Archives'
# (起, 訖, 素材, 起點秒, 速度, 水平焦點)；同一段不重複用同一支
CUTS={
1:[(0,1.5,'41180',0,1,.55),(4.04,5.8,'51945',0,1,.42),(13.3,16.0,'1964',2,1,.5),(21.6,23.6,'3465',5,1,.5),(26.0,26.8,'4396',1,1,.5),(26.8,27.6,'lavasea',14,1,.35),(27.6,28.4,'50847',1,1,.5),(28.4,30.9,'4401',8,1,.5),(30.9,32.36,'1038',1,1,.5),(35.2,36.4,'lava',12,1,.8),(36.4,37.3,'iss',14,2,.5),(37.3,39.5,'43331',.5,1,.45)],
2:[(2.4,4.5,'22707',1,1,.6),(4.5,6.64,'4616',.5,1,.5),(6.64,10.0,'4124',0,2,.5),(10.0,12.3,'moonbw','A',1,.5),(12.3,14.9,'einstein',6.05,1,.55),(17.6,19.0,'einstein',702.5,1,.45),(26.6,28.2,'39822',1,3,.45),(35.4,37.9,'682',.3,1,.5),(40.22,42.5,'lava2',18,1,.55),(42.5,45.2,'2709',2,1,.3)],
3:[(2.8,5.45,'43374',.4,1,.62),(11.0,13.1,'2649',0,1,.55),(17.2,18.3,'4180',1,1,.5),(27.8,29.1,'41375',2,2,.5),(34.4,36.1,'lava',20,1,.8),(41.4,43.6,'682',4,1,.5)],
4:[(3.24,5.1,'3128',0,2,.37),(5.1,6.64,'lava2',23,1,.5),(8.6,10.26,'682',6,1,.5),(11.3,12.88,'icegold',88,1,.55),(24.1,26.7,'3465',9,1,.5),(31.4,32.5,'4401',4,1,.4),(32.5,34.5,'iss',17,2,.5),(36.0,37.2,'43330',1,1,.4)],
5:[(11.3,13.3,'4369',1,1,.49),(24.9,27.4,'atomhq','E',1,.5),(43.4,45.6,'iss',4,2,.5)],
6:[(1.5,3.12,'2709',2,1,.3),(7.7,9.8,'icegold',30,1,.5),(9.8,12.4,'3465',10,1,.5),(21.6,23.4,'iss',8,2,.5),(23.4,25.38,'50847',3,1,.5),(32.2,33.7,'lava',27,1,.8),(34.9,36.0,'39822',4,4,.45),(36.0,38.7,'4747',1,1.3,.5)],
7:[(2.5,4.2,'4747',5,1,.5),(4.2,5.76,'4326',1,1,.4),(11.3,13.4,'slit',8,20,.5),(15.94,17.3,'1280',2,1,.5),(17.3,18.56,'106',3,1,.5),(22.6,25.5,'4616',2,1,.5),(30.94,33.5,'atomhq','O',1,.5),(42.3,45.2,'18308',.5,1,.35),(45.2,47.6,'3352',4,1,.5)],
8:[(6.6,9.3,'fogsf',2,1.5,.55),(9.3,11.6,'22728',1,1,.4),(13.9,15.7,'3128',2,2,.4),(15.7,18.28,'4124',5,2,.5),(20.4,23.36,'2648',.5,1,.5),(27.0,28.94,'41180',3,1,.55),(32.4,33.68,'1962',2,1,.5),(35.0,37.0,'cosmos',5,2,.5),(37.0,38.6,'154',2,1,.4),(38.6,42.7,'cosmos',12,2.2,.5)]}
FILM={'moonbw':'《Excursion dans la lune》，Segundo de Chomón，1908 年，公有領域','einstein':'《The Einstein Theory of Relativity》，1923 年，公有領域','atomhq':'動畫《A is for Atom》，1953 年，公有領域','slit':'真實實驗影像：Bach 等人，2013 年，CC BY 3.0','cosmos':'電腦模擬：NCSA / NASA，CC BY 3.0','fogsf':'Eugenia Loli，CC BY 3.0','lava':'USGS，公有領域','lava2':'USGS，公有領域','lavasea':'夏威夷火山國家公園，公有領域','iss':'NASA，從國際太空站拍攝','icegold':'NASA，公有領域'}
OLD=('moonbw','einstein','einstein_o','atomhq'); POS={}   # 老電影的秒數在 main 之前依實際檔案填
if os.path.exists(M+'pos.json'):
    import json; POS=json.load(open(M+'pos.json'))
def fitclip(s,p,t0,sp,k):
    """整格放在黑底上，像在看一面銀幕"""
    c=cv2.VideoCapture(p); fps=c.get(5); st={'i':-1,'im':None}
    def f(t,T):
        n=int((t0+t*sp)*fps)
        if n<st['i'] or n-st['i']>60: c.set(1,n); st['i']=n-1
        while st['i']<n:
            ok,im=c.read(); st['i']+=1
            if ok: st['im']=im
        a=st['im']; h,w=a.shape[:2]; a=a[:int(h*.965)] if k=='slit' else a; h=a.shape[0]
        q=min(1080/w,1100/h) if s.V else min(1700/w,800/h); q*=1+.03*t/T; w2,h2=int(w*q),int(h*q); a=cv2.resize(a,(w2,h2),interpolation=cv2.INTER_CUBIC); o=np.zeros((s.H,s.W,3),np.float32); x=(s.W-w2)//2; y=int((s.H*.42 if s.V else 460)-h2/2); sx=max(0,-x); x=max(0,x); y=max(0,y); a=a[:,sx:sx+s.W]; o[y:y+h2,x:x+a.shape[1]]=a; return o
    return f
def foot(s,k,t0,sp,fx,i):
    fitE=k=='atomhq' and t0=='E'
    if isinstance(t0,str): t0=POS[k+t0]
    p=M+k+('_o' if k=='einstein' and t0<20 else '')+'.mp4'; old=k in OLD
    if k=='einstein' and t0<20: t0=0
    if s.V: fx={'43331':.24,'18308':.60,'4180':.35,'einstein':.42}.get(k,fx)
    fit=k=='slit' or fitE
    z=[(1.0,1.09),(1.10,1.0),(1.04,1.12)][i%3]
    if old or k in('lava','lava2','bhnasa'): z=(1.10,1.17)
    g=s.clip(p,t0,sp,z,fx,.45) if not fit else fitclip(s,p,t0,sp,k)
    def f(t,T):
        im=g(t,T)/255
        l=im.mean(-1,keepdims=True)
        if old: im=l*np.array([.86,.96,1.03],np.float32) if k!='atomhq' else l+(im-l)*.8; im=np.clip(im*1.06-.02,0,1); im=im*(.965+.035*math.sin(t*37)*math.sin(t*23))
        else: im=l+(im-l)*.80; im=im*(np.array([1.05,1.0,.95],np.float32)*(1-l)+np.array([.96,1.0,1.03],np.float32)*l)
        im=np.clip(im,0,1); im=im*.62+(im*im*(3-2*im))*.38; return im*255*s.vig2
    return f
def make(n,mode):
    if n==5 and mode=='V':
        import s5n; s,D=s5n.build(mode),s5n.DUR
    else: s,D=new.make(n,mode)
    W,H=s.W,s.H; y,x=np.mgrid[0:H,0:W].astype(np.float32); r=np.hypot((x-W/2)/(W/2),(y-H/2)/(H/2)); s.vig2=(1-.30*np.clip((r-.55)/.9,0,1)**1.5)[...,None]
    base=s.shots; st=[b['t'] for b in base]+[D]; C=[c for c in CUTS[n] if os.path.exists(M+c[2]+'.mp4')]; miss=[c[2] for c in CUTS[n] if c not in C]
    if miss: print('段',n,'缺',miss,file=sys.stderr)
    s.shots=[]; ev=[]
    for i,b in enumerate(base):
        a,e=st[i],st[i+1]; cur=a
        for c in [c for c in C if c[0]<e-.05 and c[1]>a+.05]+[(e,e)]:
            if c[0]-cur>.12: ev.append((cur,b,cur-a,e-a))
            cur=max(cur,min(e,c[1]))
    for i,c in enumerate(C): ev.append((c[0],c,None,None))
    for t,b,off,T0 in sorted(ev,key=lambda v:v[0]):
        if off is None:
            i=C.index(b); k=b[2]; cr=FILM[k] if k in FILM else '示意影像'
            s.shots.append(dict(t=t,f=foot(s,k,b[3],b[4],b[5],i),light=False,over=lambda s,im,q,T,cr=cr:s.text(im,64 if s.V else 96,150 if s.V else H-60,cr,MD,25 if s.V else 20,(255,255,255),.60*out(q/.3)),credit='',low=True,cine=1))
        else:
            d=dict(b); f0,o0=b['f'],b['over']; d['t']=t; d['f']=(lambda q,T,f=f0,o=off,T0=T0:f(q+o,T0)); d['over']=(lambda s,im,q,T,g=o0,o=off,T0=T0:g(s,im,q+o,T0)) if o0 else None; s.shots.append(d)
    return s,D
if __name__=='__main__':
    n=int(sys.argv[1]);m,what,dst=sys.argv[2:5];s,D=make(n,m);st=[x['t'] for x in s.shots]+[D]
    if what=='sheet': s.sheet([st[i]+(st[i+1]-st[i])*.6 for i in range(len(st)-1)],D,dst,400 if m=='V' else 240)
    else: s.render(dst,D)
