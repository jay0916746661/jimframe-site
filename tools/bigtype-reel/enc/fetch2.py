"""第 2 集素材。fetch2.py list <查詢.json>：Commons 影片／圖片、NASA 影片、Mixkit（只留 Free License）→ 縮圖＋清單；fetch2.py get <清單.json>：下載選好的"""
import sys,re,os,json,time,subprocess,urllib.parse as U
UA='jimframe-media-fetch/1.0 (https://github.com/jay0916746661/jimframe-site)'
def get(u,o=None,m=600):
    r=subprocess.run(['curl','-sSL','-m',str(m),'-A',UA]+(['-f','-o',o] if o else [])+[u],capture_output=True); return r.returncode==0 if o else r.stdout.decode('utf8','ignore')
def js(u):
    for k in range(4):
        x=get(u)
        try:
            j=json.loads(x)
            if 'error' not in j: return j
        except Exception: pass
        print('  重試',x[:90].replace(chr(10),' '),flush=True); time.sleep(20*(k+1))
    return {}
if __name__!="__main__": sys.argv=["x","-","q.json"]
os.makedirs("out",exist_ok=True); Q=json.load(open(sys.argv[2])); L=[]
def commons(q,kind):
    d=js('https://commons.wikimedia.org/w/api.php?action=query&format=json&generator=search&gsrnamespace=6&gsrlimit=8&prop=imageinfo&iiprop=url|size|extmetadata&iiurlwidth=420&gsrsearch='+U.quote(q+' filetype:'+kind)); r=sorted(d.get('query',{}).get('pages',{}).values(),key=lambda p:p.get('index',9)); n=0
    for p in r:
        I=p['imageinfo'][0]; m=I.get('extmetadata',{}); L.append(dict(q=q,k='cv' if kind=='video' else 'ci',id=f"c{p['pageid']}",t=p['title'][5:],u=I['url'].split('?')[0],th=I.get('thumburl'),mb=round(I['size']/1e6,1),d=I.get('duration'),wh=[I.get('width'),I.get('height')],lic=m.get('LicenseShortName',{}).get('value'),by=re.sub('<[^>]+>','',m.get('Artist',{}).get('value','')).strip()[:70])); n+=1
    print(kind,q,n,flush=True); time.sleep(4)
if sys.argv[1]=='list':
    for q in Q.get('cv',[]): commons(q,'video')
    for q in Q.get('ci',[]): commons(q,'bitmap')
    for q in Q.get('nasa',[]):
        d=js('https://images-api.nasa.gov/search?media_type=video&page_size=8&q='+U.quote(q)); n=0
        for x in d.get('collection',{}).get('items',[])[:8]:
            D=x['data'][0]; h=[l['href'] for l in x.get('links',[]) if l.get('render')=='image']; L.append(dict(q='NASA '+q,k='nv',id='n%d'%len(L),t=D['title'],nid=D['nasa_id'],th=h[0].replace(' ','%20') if h else None,lic='NASA',by=D.get('center',''))); n+=1
        print('nasa',q,n,flush=True)
    seen=set()
    for q in Q.get('mix',[]):
        h=get(f'https://mixkit.co/free-stock-video/{q}/'); c=[s for s in dict.fromkeys(re.findall(r'/free-stock-video/([a-z0-9-]+-\d+)/',h)) if s not in seen][:9]; n=0
        for s in c:
            seen.add(s); p=get(f'https://mixkit.co/free-stock-video/{s}/'); time.sleep(3)
            if 'Stock Video Free License' not in p or 'Restricted' in p: continue
            i=s.split('-')[-1]; L.append(dict(q='mix '+q,k='mv',id='m'+i,t=s,th=f'https://assets.mixkit.co/videos/{i}/{i}-thumb-360-0.jpg',lic='Mixkit Free',by='')); n+=1
            if n>=6: break
        print('mix',q,n,'/',len(c),flush=True)
    for x in L:
        if x.get('th'): get(x['th'],f"out/{x['id']}.jpg",60); time.sleep(.5)
    json.dump(L,open('out/list.json','w'),ensure_ascii=False,indent=1)
elif sys.argv[1]=="get":
    for x in Q:
        n=x['n']; t0=x.get('ss',0); d=x.get('dur',40)
        if x['k']=='ci':
            f=f'/tmp/{n}.img'; ok=get(x['u'],f); subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-vf',"scale='min(3000,iw)':-2",'-frames:v','1','-q:v','2',f'out/{n}.jpg']); print(n,ok,flush=True); time.sleep(3); continue
        if x['k']=='nv':
            a=[y['href'] for y in js('https://images-api.nasa.gov/asset/'+U.quote(x['nid'])).get('collection',{}).get('items',[]) if y['href'].endswith('.mp4')]; pr=[s for w in('~large','~orig','~medium','~mobile') for s in a if w in s]; u=(pr or a or [''])[0].replace('http://','https://').replace(' ','%20')
        elif x['k']=='mv':
            i=x['id'][1:]; u=f'https://assets.mixkit.co/videos/{i}/{i}-1080.mp4'
        else: u=x['u']
        ok=get(u,f'/tmp/{n}.v',900)
        if not ok and x['k']=='mv': ok=get(u.replace('-1080','-720'),f'/tmp/{n}.v')
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t0),'-t',str(d),'-i',f'/tmp/{n}.v','-an','-r','30','-vf',"scale='if(gt(iw/ih,1),-2,1080)':'if(gt(iw/ih,1),min(1080,ih),-2)'",'-c:v','libx264','-crf','20','-preset','veryfast',f'out/{n}.mp4']); print(n,ok,u,flush=True); os.path.exists(f'/tmp/{n}.v') and os.remove(f'/tmp/{n}.v'); time.sleep(1.5)
