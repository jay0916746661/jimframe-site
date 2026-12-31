"""一次 API 請求查一批 Commons 檔名的授權並下載；另抓 NASA 圖庫照片縮圖。fetch3.py x q.json"""
import sys,json,time,subprocess,re,os,urllib.parse as U
from fetch2 import get
Q=json.load(open('q.json')); os.makedirs('out',exist_ok=True); L=[]
def api(p):
    for k in range(12):
        x=get('https://commons.wikimedia.org/w/api.php?action=query&format=json&prop=imageinfo&iiprop=url|size|extmetadata&iiurlwidth=2400&'+p)
        try:
            j=json.loads(x)
            if 'query' in j: return j
        except Exception: pass
        print('wait',x[:80],flush=True); time.sleep(15)
    return {}
def take(P,q=''):
    for p in P:
        if 'imageinfo' not in p: print('無',p.get('title')); continue
        I=p['imageinfo'][0]; m=I.get('extmetadata',{}); lic=m.get('LicenseShortName',{}).get('value') or '?'; x=dict(q=q,k='ci',id=f"c{p['pageid']}",t=p['title'][5:],lic=lic,wh=[I['width'],I['height']],by=re.sub('<[^>]+>','',m.get('Artist',{}).get('value','')).strip()[:80])
        ok=re.search(r'Public|CC|PD|No restr',lic) and I['size']; 
        if ok: ok=get(I.get('thumburl') or I['url'],f"out/{x['id']}.jpg"); time.sleep(1.2)
        x['ok']=bool(ok); L.append(x); print(x['id'],x['t'],lic,bool(ok),flush=True)
if Q.get('titles'): take(api('titles='+U.quote('|'.join('File:'+t for t in Q['titles']))).get('query',{}).get('pages',{}).values(),'指定')
for q in Q.get('ci',[]): take(sorted(api('generator=search&gsrnamespace=6&gsrlimit=7&gsrsearch='+U.quote(q+' filetype:bitmap')).get('query',{}).get('pages',{}).values(),key=lambda p:p.get('index',9)),q); time.sleep(3)
for q in Q.get('nasaimg',[]):
    try: d=json.loads(get('https://images-api.nasa.gov/search?media_type=image&page_size=7&q='+U.quote(q)))
    except Exception: continue
    for x in d['collection']['items']:
        D=x['data'][0]; i='p%d'%len(L); h=x['links'][0]['href'].replace(' ','%20'); a=json.loads(get('https://images-api.nasa.gov/asset/'+U.quote(D['nasa_id'])) or '{}').get('collection',{}).get('items',[]); a=[y['href'] for y in a if re.search(r'~(large|medium)\.jpg$|~orig\.jpe?g$',y['href'])]; a.sort(key=lambda u:('~large' not in u,'~orig' not in u)); u=(a or [h])[0].replace('http:','https:').replace(' ','%20'); get(u,f'out/{i}.jpg'); L.append(dict(q='NASA '+q,k='pi',id=i,t=D['title'],lic='NASA',by=D.get('secondary_creator') or D.get('center',''))); print(i,D['title'][:60],flush=True)
subprocess.run("for f in out/*.jpg; do ffmpeg -v error -y -i $f -vf \"scale='min(2600,iw)':-2\" -frames:v 1 -q:v 2 /tmp/x.jpg && mv /tmp/x.jpg $f; done",shell=True)
json.dump(L,open('out/list.json','w'),ensure_ascii=False,indent=1)
