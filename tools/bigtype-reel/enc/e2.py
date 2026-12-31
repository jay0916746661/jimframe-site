"""百科全書長片第 2 集《點燈》分鏡。python3 e2.py <段> V|L sheet|render out
每鏡＝(字幕編號 或 (編號,位移), 種類, 素材, 選項)。種類：v 影片、p 照片滿版、c 照片白卡、s 物理場景、h 主角、f 影格"""
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import new,cine,sc2,ep2,subs; from film2 import *; from new import FilmN,heroN
A=os.environ.get('ENC','/home/claude/enc'); PH=A+'/e2/ph/'; MX=A+'/mx/'; SH='示意動畫'; IL='示意影像'
CR=json.load(open(PH+'credits.json')) if os.path.exists(PH+'credits.json') else {}
VCR={**cine.FILM,**{k:'NASA' for k in('bhfly','bhfall','bhfly2')},'einstein_o':cine.FILM['einstein'],'eclipse':'NASA','sunfl':'NASA','snfl':'NASA','crabfl':'NASA','bhnasa':'NASA','webblab':'NASA','ringneb':'NASA','pulsar':'NASA','ppdisk':'NASA'}; VCR['bhfly']=VCR['bhfall']=VCR['bhfly2']='電腦模擬：NASA Goddard'
def S(k,**o): return ('s',k,o)
def V(k,t0=0,sp=1,fx=.5,**o): return ('v',k,dict(t0=t0,sp=sp,fx=fx,**o))
def P(k,**o): return ('p',k,o)
def C(k,**o): return ('c',k,o)
H=('h','',{})
def h(**o): return ('h','',o)
SHOTS={
1:[(0,C('einpat',ti='1907',sub='瑞士伯恩，專利局',num=1)),(1,V('39822',2,1,.45)),(2,V('petals',1,1,.45)),(3,P('zerog')),(4,C('ein',ti='愛因斯坦')),(5,V('2385',0,1,.42)),(6,V('4616',.4,1)),(7,S('spacetime',ti='不是拉，是彎',d=2.2,to=10)),(10,V('eclipse',24,2.2,fv=1)),((10,1.9),P('ecl')),(11,V('einstein',607.6,2,.75,fv=1)),(12,V('cosmos',6,1.6)),(13,S('ignite',at=1.6)),(14,h()),(15,V('30069',0,1,.5,ti='還差很多',d=.8))],
2:[(0,C('rubin',ti='1970',sub='薇拉・魯賓',num=1)),(1,P('andromeda')),(2,S('galaxies',sw=99)),(3,V('einstein_o',0,1,.5)),(4,S('galaxies',to=6,sw=.8,ti='外圈一樣快',d=1.3)),(6,V('horses',1,1.4)),(8,P('m51')),(9,V('30069',1,.8,.6)),(10,V('4619',1,1,.42)),(11,V('1964',3,1)),(12,V('web',30,2,.5,ti='暗物質',d=.2,fit=1)),(13,('n','5 倍',dict(sub='大約是普通物質的五倍'))),(14,V('43331',.5,1,.45)),(15,V('cosmos',2.2,2.4)),(17,h()),(18,S('ignite',at=1.25))],
3:[(0,V('1964',1,1)),(1,S('ignite',to=2,at=2.2)),(2,V('bike1|bike2',0,1,.4)),((2,1.7),V('bike2|bike1',1,1,.5)),(3,V('3465',2,1)),(4,S('ignite',at=1.45)),(5,('f','e6',dict())),(6,S('ignite',at=.10,ti='第一顆星',d=.9)),(7,V('sunfl',9,1)),(8,('n','100 倍',dict(sub='有些可能超過太陽的一百倍'))),(9,V('52304',2,1)),(10,V('682',5,1)),(11,('n','2026.12',dict(sub='韋伯太空望遠鏡，找到強力線索'))),(12,V('webblab',.5,1.6)),(13,P('deepf')),(14,V('4124',0,3)),(15,S('ignite',at=.02)),(16,V('18308',.5,1,.5)),(17,S('repel'))],
4:[(0,V('sunfl2|sunfl|3128',12,1,ti='1,500 萬度',d=.3)),(1,V('lava',14,1,.8)),(2,S('repel',to=4,ti='碰不到',d=1.0)),(4,C('edd',ti='愛丁頓',sub='1920 年代')),(5,V('3128',0,2,.38)),(6,V('4180',1,1,.45)),(7,V('lava2',18,1,.5)),(8,V('4619',.5,1,.42)),(9,('f','e9',dict(ti='機率的雲',d=.4))),(10,S('tunnel',to=13,ti='穿過去了',d=6.4)),(13,V('39822',3,5,.45)),(15,V('4401',8,1)),(16,V('sunfl2|sunfl',30,1,ti='每秒六億噸',d=.6)),(17,V('5030',0,1)),(18,V('2385',4,1,.42))],
5:[(0,V('1038',0,1)),(1,V('sunfl|lava',20,1)),(2,V('52304',2,1)),(3,S('carbon',at=.62,ti='碳',d=1.9)),(4,V('4619',1,1,.42)),(5,V('44818',2,1)),(6,C('hoyle',ti='霍伊爾',sub='倒過來想')),(7,V('50847',1,1)),(8,S('levels')),(9,V('4747',1,1.3)),(10,V('43330',.5,1,.4)),(11,V('2846',1,1,.4)),(12,V('4326',1,1,.45)),(13,S('levels',off=4)),(14,h()),(15,S('carbon',at=.5)),(16,V('lava',26,1,.8)),(17,V('3465',11,1))],
6:[(0,C('songmap',ti='1054',sub='宋朝',num=1)),(1,V('4124',2,3)),(2,V('3128',0,1.6,.38,ti='23 天',d=.5)),(3,P('dunhuang')),(4,V('1964',5,1)),(5,S('onion',to=11,at=.62,ti='中心是鐵',d=.8,off_ti=3.6)),(10,V('snfl',1.3,1.1)),(11,P('crab',ti='蟹狀星雲',d=.6)),(12,V('snfl',4.2,1)),(13,V('41180',0,1,.55)),(14,V('682',8,1)),(15,h()),(16,V('1964',8,1)),(17,S('bhfar'))],
7:[(0,S('blackhole',to=2,ti='黑洞',d=2.4)),(2,V('bhfly2',14,1.5)),(3,C('schwarz',ti='史瓦西',sub='1915 年')),(4,V('1962',2,1)),(5,S('clocks')),(6,V('bhnasa',34.5,1)),(7,S('clocks',off=3.5)),(8,S('bh2')),(9,V('4180',2,1,.45)),(10,P('sat')),(11,V('4326',1,1,.45,ti='38 微秒',d=.4)),(12,V('41375',5,2)),(13,P('m87',ti='2019',d=.4)),(14,V('bhfall',26,2.2)),(16,S('wh',to=17,short=1))],
8:[(0,V('4124',1,2)),(1,C('sagan',ti='卡爾・薩根',sub='寫一本小說')),(2,V('bhfly',18,2)),(3,C('thorne',ti='索恩')),(4,S('bh2')),(5,V('1622',2,1)),(6,V('43330',2,1,.4)),(7,S('wh',to=9,ti='蟲洞',d=2.3)),(9,V('4616',2,1)),(10,V('1610',1,2)),(12,C('hawking',ti='2009',sub='霍金的派對',num=1)),(13,V('682',.5,1)),(14,V('39822',6,3,.45)),(15,V('4747',5,1,ti='沒有人來',d=.3)),(16,V('22728',1,1,.4)),(17,P('ppdart')),(18,V('4396',1,1))]}
EP='e2'; SOPT={}
SKY1=PH+'sky1.jpg'; SKY2=PH+'sky2.jpg'
def ex(k,photo=False):
    for q in k.split('|'):
        for p in((PH+q+'.jpg',) if photo else(MX+q+'.mp4',)):
            if os.path.exists(p): return q
    return None
def build(n,mode):
    s=FilmN(mode); s.V=mode=='V'; W,Hh=s.W,s.H; W0=json.load(open(A+f'/{EP}/w{n}.json')); D=round(DUR[n],2); s.subs=subs.align(W0,ep2.CH[n],D); T=[x[0] for x in s.subs]+[D]; at=lambda k:T[k] if not isinstance(k,tuple) else T[k[0]]+k[1]
    y,x=np.mgrid[0:Hh,0:W].astype(np.float32); r=np.hypot((x-W/2)/(W/2),(y-Hh/2)/(Hh/2)); s.vig2=(1-.30*np.clip((r-.55)/.9,0,1)**1.5)[...,None]
    s.shots=[]; L=SHOTS[n]; st=[at(a) for a,_ in L]+[D]; miss=[]
    for i,(a,(k,nm,o)) in enumerate(L):
        cr=o.get('cr',''); light=False; low=True; lay='corner' if o.get('ti') else 'none'; t0=st[i]; d=o.get('d',.3); T1=T[o['to']]-t0 if 'to' in o else st[i+1]-t0
        if k=='v':
            q=ex(nm)
            if not q: miss.append(nm); q='1610'
            tt=o['t0']; f=cine.foot(s,q,tt,o['sp'],o['fx'],i) if not(o.get('fit') or (s.V and o.get('fv'))) else cine.fitclip(s,MX+q+'.mp4',tt,o['sp'],'x'); cr=VCR.get(q,IL)
        elif k in 'pc':
            q=ex(nm,1)
            if not q: miss.append('照片 '+nm); f=heroF
            else:
                cr=CR.get(q,''); im=cv2.imread(PH+q+'.jpg'); fx,fy=FC.get(q,(.5,.35)); fx=.46 if q=='sat' and s.V else fx; g=s.still(PH+q+'.jpg',(1.02,1.14) if i%2 else (1.14,1.02),(fx,fy),(fx,fy),mono=MONO.get(q,0))
                f=g if k=='p' else (lambda t,T,im=im,fx=fx,fy=fy:card2(s,im,t,T,fx,fy)); 
                if k=='c': light=True; low=False; lay='card'
        elif k=='s':
            if nm in('wh',): g=sc2.wormhole(SKY1 if os.path.exists(SKY1) else None,SKY2 if os.path.exists(SKY2) else None,l0=11. if o.get('short') else 9.,l1=6. if o.get('short') else 1.6)
            elif nm=='bhfar': g=sc2.blackhole(46,30,8,60,-8)
            elif nm=='galaxies': g=lambda s,t,T,sw=o['sw']:sc2.galaxies(s,t,T,sw)
            elif nm in('ignite','carbon','onion') and 'at' in o: b=getattr(sc2,nm); g=lambda s,t,T,b=b,a=o['at']:b(s,t,T,a)
            elif 'at' in o: b=sc2.SC[nm]; g=lambda s,t,T,b=b,a=o['at']:b(s,t,T,a)
            else: g=sc2.SC[nm]
            of=o.get('off',0); f=(lambda t,T,g=g,of=of,T1=T1:g(s,t+of,T1+of)); cr=SH if nm not in('blackhole','bh2','bhfar','wh') else '示意動畫，光線路徑依相對論公式計算'
            if nm=='tunnel': cr='示意動畫，解薛丁格方程式得到，穿過的部分放大畫'
            if nm=='galaxies': cr='示意動畫：先照看得見的質量算，再換成實際量到的'
            if nm in SOPT: q_=SOPT[nm]; cr=q_.get('cr',SH); light=q_.get('light',light); low=q_.get('low',low); lay=q_.get('lay',lay)
            if nm=='clocks': light=True; low=False; lay='plain'; cr='示意動畫，比例 7：1'
        elif k=='f': h_='' if s.V else 'h'; f=s.frames(A+f'/bl/{nm}{h_}/*.jpg',0,7.9/max(2,T1)*(1 if nm=='e6' else .5),glow=.3); cr='3D 示意動畫'
        elif k=='n':
            low=False; light=True; lay='big'; f=lambda t,T:s.blank()
        else: f=heroF; cr=SH
        big=[]
        if o.get('ti'): big=[(o['ti'],'num' if o.get('num') else 'zh',1,'w')]+([(o['sub'],'zh',1,'w')] if o.get('sub') else [])
        if lay=='big':
            def ov(s,im,q,T,a=nm,b=o['sub']):
                u=out((q-.1)/.6); s.grad(im,a,BD,min(300 if s.V else 330,int(3.0*s.W/max(3,sum(1 if c>'~' else .56 for c in a))*(.30))),INK,s.W/2,(s.H*.40 if s.V else s.H*.40)+(1-u)*50,u); s.grad(im,b,MD,46,(GR,GR),s.W/2,(s.H*.40+230) if s.V else s.H*.40+240,out((q-.35)/.6))
        else:
            z=o.get('off_ti'); ov=lambda s,im,q,T,b=big,d=d,l=lay,c=cr,i=i,z=z: s.lay(im,q,T,b if not z or q<z else [],d,l,c,'',i)
        Film2.shot(s,t0,(lambda t,T,f=f:f(t,T)) if k!='h' else (lambda t,T:heroN(s,t,T)),light=light,over=ov,low=low); s.shots[-1]['lay']=lay
    s.blank=lambda:np.full((Hh,W,3),(244,242,242),np.float32)
    if miss: print('段',n,'缺',miss,file=sys.stderr)
    return s,D
def card2(s,im,t,T,fx,fy):
    """照片卡：直的人像用窄卡，不切頭"""
    o=np.full((s.H,s.W,3),(244,242,242),np.float32); u=out(t/.6) if t<.6 else 1; tall=im.shape[0]>im.shape[1]*1.1; P=(56,440,968,1010) if s.V else ((1010,84,700,800) if tall else (760,96,1064,780)); z=1.03+.06*t/T; tile(s,o,im,*P,.35+.65*u,z,fx,fy,48,dy=(1-u)*46); return o
heroF=lambda t,T:None
FC={}; MONO={}
if os.path.exists(PH+'focus.json'): _f=json.load(open(PH+'focus.json')); FC=_f['fc']; MONO=_f['mono']
DUR={1:45.6,2:50.6,3:49.8,4:50.0,5:47.0,6:42.8,7:45.8,8:51.6}
if __name__=='__main__':
    n=int(sys.argv[1]);m,what,dst=sys.argv[2:5];s,D=build(n,m);st=[x['t'] for x in s.shots]+[D]
    if what=='sheet': s.sheet([st[i]+(st[i+1]-st[i])*.72 for i in range(len(st)-1)],D,dst,400 if m=='V' else 240)
    else: s.render(dst,D)
