from sb import *
import re,urllib.parse as U,cv2,os,glob,shutil
S=load();u=json.load(open('map.json'));M={}
for m in glob.glob('art/**/meta.json',recursive=True):
    for k,v in json.load(open(m)).items():
        if v:M[k]=(v[0],os.path.join(os.path.dirname(m),v[0]['file']))
miss=[t for t,k in u.items() if k not in M]
os.makedirs('/tmp/vv/s',exist_ok=True);small={}
for k,(v,f) in M.items():
    g=cv2.imread(f)
    if g is None:miss.append(k);continue
    cv2.imwrite(f'/tmp/vv/s/{k}.jpg',g,[1,95])
    if v['w']<900:small[k]=(v['w'],v['h'],v['title'])
def tit(d):
    m=re.search(r'File(?::|%3A)([^\s?#]+(?: [^\n]*)?)',d['Commons 檔案頁']);return U.unquote(m[1].strip()).replace('_',' ') if m else None
def cr(k,d):
    v=M[k][0];a=re.sub(r'\s+',' ',(d['作者'] if len(d['作者'])<42 else v['artist'])).split('（')[0].strip()[:42] or '作者不詳';l=v['license'].replace('Public domain','公有領域');n=d['是否示意']
    p='示意：' if n.startswith('是｜') or not n.startswith('否｜') and re.search('示意|非本|非特定|不是本|同類|同款|非原|非 Dyer|同年代|同品牌',n) and not n.startswith('本人') else ''
    return f'{p}{a}｜{l}｜Wikimedia Commons'
ROWS=json.load(open('rows.json')) if os.path.exists('rows.json') else {}
FIX={('jazz-ep106-c',2):{'年份':''},('jazz-ep117-c',2):{'大字':'觀眾坐在台上'},('jazz-ep601-c',1):{'大字':'七和弦\n五種表情'},('jazz-ep97-c',1):{'大字':'一張唱片\n長到三小時'},('jazz-ep94-c',1):{'大字':'十七歲那年\n偶像邀她上台'},('jazz-ep96-c',1):{'大字':'爵士唱片\n拿下 R&B 獎'}}
out={};rej={}
for i,x in S.items():
    q=Q.get(i)
    if not q or q['status']!='待發' or q['publish_at']<'2027-01-01':continue
    ks=[u.get(tit(d)) if tit(d) else None for d in x];ks=[k if k in M else None for k in ks];have=[k for k in ks if k]
    if not have or i in('guitar-ep98-c',):rej[i]='照片不夠';continue
    L=[]
    for n,d in enumerate(x):
        d={**d,**FIX.get((i,n+1),{})};k=ks[n]
        s={'版型':d['版型'],'年份':d['年份'].strip(),'大字':d['大字'].strip(),'l1':d['內文第 1 行'].strip(),'l2':d['內文第 2 行'].strip()}
        r=ROWS.get(f'{i}/{n+1}')
        if r:s['rows']=r
        if not k:  # 圖解改用同一則裡最少用到的真照片
            c=C.Counter(ks+[y.get('k') for y in L]);k=min([h for h in dict.fromkeys(have)],key=lambda h:(c[h],L and L[-1].get('k')==h));dd=x[ks.index(k)];s['swap']=1
        else:dd=d
        s['k']=k;s['credit']=cr(k,dd);L.append(s)
    out[i]=L
# 不重複：第二次出現的換成 pick.py 選的新照片
from pick import PICK
pm=json.load(open('pickmap.json'));P3={}
for f in glob.glob('art3/**/meta.json',recursive=True):
    for k,v in json.load(open(f)).items():
        if v:P3[k]=(v[0],os.path.join(os.path.dirname(f),v[0]['file']))
C1=json.load(open('cand.json'));nm=json.load(open('needmap.json'))
for key,t in PICK.items():
    i,n=key.split('/')
    if i not in out:continue
    if t[0]=='@':a,j=t[1:].rsplit(':',1);v=C1[nm[a]][int(j)];f=v['path'];kk='q'+nm[a][1:]+j
    else:
        kk=pm[key]
        if kk not in P3:print('缺',key,t);continue
        v,f=P3[kk]
    g=cv2.imread(f)
    if g is None:print('讀不到',key);continue
    cv2.imwrite(f'/tmp/vv/s/{kk}.jpg',g,[1,95]);x=out[i][int(n)-1];subj=x['大字']+x['l1']
    a=re.sub(r'\s+',' ',v['artist'])[:42].strip() or '作者不詳';people='''+repr("Metheny Norah Hancock Herbie Chuck Esperanza santana Iommi 'Les Paul, Fat' Collier Joni Batiste Morello Pharoah Edge Akiyoshi Oscar Albert Krall Connick Lalah Samara Laufey Mehldau Brian Cobham Slash Hiromi Rodgers Elvis BadBad Ezra Kamasi Kendrick Gordon RG Zeppelin Parker McLaughlin Derek")+'''.split()
    real=any(p in v['title'] for p in people) or key in('coffee-tp18-c/6','jazz-ep112-c/2','guitar-ep91-c/2','jazz-ep116-c/2','jazz-ep101-c/2','jazz-ep101-c/4','art-guide-museums-c/6','guitar-ep92-c/4','guitar-ep75-c/3','guitar-ep87-c/2','jazz-ep106-c/3','guitar-ep70-c/3','guitar-ep96-c/3','guitar-ep81-c/2')
    x['k']=kk;x['credit']=('' if real else '示意：')+f"{a}｜{v['license'].replace('Public domain','公有領域')}｜Wikimedia Commons";x.pop('swap',None)
out['guitar-ep97-c'][2].update(k='b046',credit=[y['credit'] for y in out['guitar-ep77-c'] if y['k']=='b046'][0]);json.dump(out,open('slides.json','w'),ensure_ascii=False,indent=0);print(len(out),'缺圖',miss,'\n小圖',small,'\n',rej)
