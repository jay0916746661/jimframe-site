"""念音檢查：會認聲調的音標辨識（sherpa-onnx KWS 3.3M，免費）逐字比對旁白，回傳每個字的懷疑分數。"""
import sherpa_onnx,numpy as np,subprocess,glob,re,difflib,os,json
from pypinyin import pinyin,lazy_pinyin,Style
K=(glob.glob(os.environ.get('MODELS','')+'/sherpa*kws*')+glob.glob('/home/claude/vs/lis/sherpa*kws*'))[0]
def rd(f,r=16000):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar',str(r),'-ac','1','-f','f32le','-'],capture_output=True).stdout,'float32')
def mk_ph(e='epoch-12-avg-2'):return sherpa_onnx.OnlineRecognizer.from_transducer(tokens=K+'/tokens.txt',encoder=K+f'/encoder-{e}-chunk-16-left-64.onnx',decoder=K+f'/decoder-{e}-chunk-16-left-64.onnx',joiner=K+f'/joiner-{e}-chunk-16-left-64.onnx',num_threads=1,decoding_method='modified_beam_search',max_active_paths=8)
def ph(m,y):
    s=m.create_stream();y=y/max(.05,np.abs(y).max())*.6;s.accept_waveform(16000,np.r_[np.zeros(4800,'float32'),y,np.zeros(12800,'float32')].astype('float32'));s.input_finished()
    while m.is_ready(s):m.decode_stream(s)
    return list(m.tokens(s)),list(m.timestamps(s))
INI=['zh','ch','sh']+list('bpmfdtnlgkhjqxrzcsyw')
import unicodedata
def strip(s):
    t={'\u0304':1,'\u0301':2,'\u030c':3,'\u0300':4};o='';n=5
    for c in unicodedata.normalize('NFD',s):
        if c in t:n=t[c]
        else:o+=c
    return unicodedata.normalize('NFC',o),n
def spl(p):
    for i in INI:
        if p.startswith(i):return i,p[len(i):]
    return '',p
OV={'樂團':'yuè tuán','爵士樂':'jué shì yuè','樂手':'yuè shǒu','音樂':'yīn yuè','樂隊':'yuè duì'}
from pypinyin import load_phrases_dict
import opencc;T2S=opencc.OpenCC('t2s')
_PD=({'教人':[['jiāo'],['rén']],'教你':[['jiāo'],['nǐ']],'教我':[['jiāo'],['wǒ']],'教他':[['jiāo'],['tā']],'卻得':[['què'],['děi']],'還得':[['hái'],['děi']],'得先':[['děi'],['xiān']],'得靠':[['děi'],['kào']],'都得':[['dōu'],['děi']],'就得':[['jiù'],['děi']],'必得':[['bì'],['děi']],'得把':[['děi'],['bǎ']],'得等':[['děi'],['děng']],'得從':[['děi'],['cóng']],'得回':[['děi'],['huí']],'種下':[['zhòng'],['xià']],'種了':[['zhòng'],['le']],'種它':[['zhòng'],['tā']],'種植':[['zhòng'],['zhí']],'種在':[['zhòng'],['zài']],'繼續種':[['jì'],['xù'],['zhòng']],'小規模種':[['xiǎo'],['guī'],['mó'],['zhòng']],'重新':[['chóng'],['xīn']],'重返':[['chóng'],['fǎn']],'重組':[['chóng'],['zǔ']],'重奏':[['chóng'],['zòu']],'重錄':[['chóng'],['lù']],'重回':[['chóng'],['huí']],'重建':[['chóng'],['jiàn']],'重播':[['chóng'],['bō']],'重現':[['chóng'],['xiàn']],'重拼':[['chóng'],['pīn']],'調式':[['diào'],['shì']],'曲調':[['qǔ'],['diào']],'音調':[['yīn'],['diào']],'長笛':[['cháng'],['dí']],'差勁':[['chà'],['jìn']],'行家':[['háng'],['jiā']],'樂手':[['yuè'],['shǒu']],'樂團':[['yuè'],['tuán']],'樂隊':[['yuè'],['duì']],'爵士樂':[['jué'],['shì'],['yuè']],'樂迷':[['yuè'],['mí']],'樂器':[['yuè'],['qì']],'栽種':[['zāi'],['zhòng']],'種咖啡':[['zhòng'],['kā'],['fēi']],'軍樂隊':[['jūn'],['yuè'],['duì']],'軍樂':[['jūn'],['yuè']],'樂章':[['yuè'],['zhāng']],'樂句':[['yuè'],['jù']],'聲樂':[['shēng'],['yuè']],'咖啡':[['kā'],['fēi']],'說服':[['shuō'],['fú']],'電吉他':[['diàn'],['jí'],['tā']],'吉他':[['jí'],['tā']],'传记':[['zhuàn'],['jì']],'自传':[['zì'],['zhuàn']],'乐团':[['yuè'],['tuán']],'乐谱':[['yuè'],['pǔ']],'管乐':[['guǎn'],['yuè']],'乐队':[['yuè'],['duì']],'乐手':[['yuè'],['shǒu']],'乐师':[['yuè'],['shī']],'乐坛':[['yuè'],['tán']],'乐器行':[['yuè'],['qì'],['háng']],'吹奏':[['chuī'],['zòu']],'长约':[['cháng'],['yuē']],'长曲':[['cháng'],['qǔ']],'挑高':[['tiāo'],['gāo']],'朝圣':[['cháo'],['shèng']],'弹奏':[['tán'],['zòu']],'弹这':[['tán'],['zhè']],'薄片':[['báo'],['piàn']],'共鸣':[['gòng'],['míng']],'处理':[['chǔ'],['lǐ']],})
load_phrases_dict({T2S.convert(k):v for k,v in _PD.items()})
import sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from norm import norm
def numzh(s):
    d='零一二三四五六七八九'
    def yr(m):return ''.join(d[int(c)] for c in m[1])+'年'
    s=re.sub(r'(\d{4})(?= ?年)',lambda m:''.join(d[int(c)] for c in m[1]),s)
    s=re.sub(r'(?<![\d,.])(1[4-9]\d\d|20[0-3]\d)(?![\d,.]| ?(?:萬|億|人|袋|磅|件|幅|公|英|荷|元|美|箱|年前))',lambda m:''.join(d[int(c)] for c in m[1]),s)
    def n(m):
        x=int(m[0].replace(',',''))
        def f(x):
            if x<10:return d[x]
            if x<20:return '十'+(d[x-10] if x>10 else '')
            o='';
            for b,u in((10**8,'億'),(10**4,'萬'),(1000,'千'),(100,'百'),(10,'十')):
                if x>=b:
                    q,r=divmod(x,b);return f(q)+u+(('零' if r<b//10 else '')+f(r) if r else '')
        return f(x)
    return re.sub(r'\d[\d,]*',n,s)
def exp(s):
    "回傳 [(char, idx, ini, fin, tone)]，非中文標 None"
    s2=numzh(s);assert len(T2S.convert(s2))==len(s2),s2;P=[[x] for x in lazy_pinyin(T2S.convert(s2),style=Style.TONE,tone_sandhi=True,errors=lambda e:list(e))];assert len(P)==len(s2);L=[]
    for n,c in enumerate(s2):
        if c=='著' and s2[n:n+2] not in('著名','著作','著稱','著迷','著手','著重','著陸','著落','著色') and s2[max(0,n-1):n+1] not in('名著','顯著','土著','巨著','原著','專著'):P[n]=['zhe']
    for c,p in zip(s2,P):
        if '\u4e00'<=c<='\u9fff':
            i,f=spl(p[0]);b,t=strip(f);L.append((c,i,b,t))
        else:L.append((c,None,None,None))
    return s2,L
def units(tok):
    "辨識 token → 音節 [(ini,fin,tone,pos)]"
    O=[];i=0
    while i<len(tok):
        if tok[i] in INI:
            if i+1<len(tok) and tok[i+1] not in INI and not tok[i+1].isupper():b,t=strip(tok[i+1]);O.append((tok[i],b,t));i+=2
            else:O.append((tok[i],'',0));i+=1
        elif tok[i].isupper() and len(tok[i])==1:O.append(('#',tok[i],0));i+=1
        else:b,t=strip(tok[i]);O.append(('',b,t));i+=1
    return O
def cost(a,b):
    if a[1] is None:return .7
    c=0
    c+=.5*(a[1]!=b[0]);c+=.6*(a[2]!=b[1]);c+=.3*(a[3]!=b[2] and 5 not in(a[3],b[2]))
    return c
def ali(E,U):
    n,m=len(E),len(U);D=np.zeros((n+1,m+1));gd=lambda e:.15 if e[1] is None else 1.
    for i in range(1,n+1):D[i,0]=D[i-1,0]+gd(E[i-1])
    for j in range(1,m+1):D[0,j]=D[0,j-1]+.9
    for i in range(1,n+1):
        for j in range(1,m+1):D[i,j]=min(D[i-1,j-1]+cost(E[i-1],U[j-1]),D[i-1,j]+gd(E[i-1]),D[i,j-1]+(.2 if E[i-1][1] is None else .9))
    i,j=n,m;R=[None]*n
    while i or j:
        if i and j and abs(D[i,j]-D[i-1,j-1]-cost(E[i-1],U[j-1]))<1e-9:R[i-1]=U[j-1];i-=1;j-=1
        elif i and abs(D[i,j]-D[i-1,j]-gd(E[i-1]))<1e-9:i-=1
        else:j-=1
    return R
def bad(E,R):
    "每字 0 對 1 聲調錯 2 聲母/韻母錯 3 漏"
    o=[]
    for e,r in zip(E,R):
        if e[1] is None:o.append(0);continue
        if r is None:o.append(3);continue
        se=e[1]!=r[0] or e[2]!=r[1];te=e[3]!=r[2] and 5 not in(e[3],r[2]);o.append(2 if se else 1 if te else 0)
    return o
TW=dict(期=2,識=4,質=2,擊=2,究=4,研=2,息=2,惜=2,微=2,危=2,夕=4,亞=4,跡=1,績=1,突=2,俗=2,播=4,企=4,暫=4,液=4,及=2,寂=2,昔=2,析=2,熄=2,蜥=2,綜=4,儲=2,室=4,寧=2,叔=2,逮=4,髮=3,瀑=4,框=1,拎=1,帆=2,藉=4,嚼=2,崖=2,菌=4,雌=1,召=4,潛=2,召4=4,諷=4,癌=2,檔=3)
soft=lambda i:{'zh':'z','ch':'c','sh':'s','r':'l'}.get(i,i)
def sf(f):return {'ing':'in','eng':'en','ong':'ong'}.get(f,f)
def W(o,i,E=None):
    c=o['s'][i]
    if not '\u4e00'<=c<='\u9fff':return 0
    p,s,f,r=[o[x][i] for x in('p1','sv','pf','r1')];h=o['p1r'][i];e=(E or exp(o['s'])[1])[i]
    if s==3 and f==3 and False:pass
    if p and h:
        m=re.match(r'(zh|ch|sh|[bpmfdtnlgkhjqxrzcsyw]?)(\D*)(\d)',h)
        if m:
            i2,f2,t2=m[1],m[2],int(m[3]);seg=soft(e[1])!=soft(i2) or sf(e[2])!=sf(f2);tone=t2!=e[3] and 5 not in(t2,e[3]) and TW.get(c)!=t2
            if e[3]==5 and seg is False:tone=False
            p=2 if seg else 1 if tone else 0
    v=(s>0)+(f>0)
    if p==0:w=.5*v
    elif p==1:w=(.3 if r else 1)+.7*v
    else:w=(.6 if r else 1.4)+.7*v
    return round(w,1)

def check(m,s,y16):
    "回傳 (總分, [(字,聽到,分)])"
    s2,E=exp(s);R=ali(E,units(ph(m,y16)[0]));n=len(s2);o=dict(s=s2,p1=bad(E,R),p1r=[r and ''.join(map(str,r)) for r in R],sv=[0]*n,pf=[0]*n,r1=[0]*n)
    X=[(c,o['p1r'][i],W(o,i,E),i) for i,c in enumerate(s2)];X=[x for x in X if x[2]];return round(sum(x[2] for x in X),1),X
