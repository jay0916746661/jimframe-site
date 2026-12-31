"""在 GitHub runner 上抓電影感素材。
fetch.py thumbs           每個關鍵字抓 Mixkit 清單縮圖＋找老電影檔案清單
fetch.py clips <id...>    抓選好的 Mixkit 影片（只收 Free License），film:<網址>#起-長 會剪段"""
import sys,re,os,json,time,subprocess,urllib.parse
UA='jimframe-media-fetch/1.0 (https://github.com/jay0916746661/jimframe-site)'
def get(u,o=None):
    r=subprocess.run(['curl','-sSL','--retry','2','-m','600','-A',UA]+(['-f','-o',o] if o else [])+[u],capture_output=True); return r.returncode==0 if o else r.stdout.decode('utf8','ignore')
os.makedirs('out',exist_ok=True); w=sys.argv[1]
TERMS='water-drop,water,ocean,waves,underwater,rain,ice,smoke,fog,fire,sparks,explosion,lava,volcano,sun,sunrise,stars,milky-way,night-sky,galaxy,space,planet,earth,moon,astronaut,ink,particles,bubbles,light,lens-flare,laser,laboratory,scientist,microscope,science,electricity,lightning,church,priest,library,book,old,blackboard,writing,train,city-night,new-york,pigeon,birds,radio,antenna,telescope,observatory,forest,leaf,desert,mountain,rock,hand,eye,face,silhouette,walking,crowd,baby,child,family,tunnel,road,car-night,window,candle,match,cooking,steam,clock,dust,glass,mirror,gym,scale,jumping,wind,snow,aurora,sand,beach,swimming,diving,dark'.split(',')
if w=='thumbs':
    J={}; seen=set()
    for t in TERMS:
        h=get(f'https://mixkit.co/free-stock-video/{t}/'); L=[]
        for s in re.findall(r'/free-stock-video/([a-z0-9-]+-\d+)/',h):
            if s not in L and s not in seen: L.append(s)
        J[t]=L[:9]; seen|=set(J[t])
        for s in J[t]:
            i=s.split('-')[-1]
            for k in('thumb-360-0','thumb-720-0','thumb-large'):
                if get(f'https://assets.mixkit.co/videos/{i}/{i}-{k}.jpg',f'out/{i}.jpg'): break
        print(t,len(J[t]),flush=True); time.sleep(.4)
    F={}
    for q in ['A Trip to the Moon 1902 Melies','Einstein Theory of Relativity 1923 Fleischer','A is for Atom 1953','bubble chamber film','Trinity test film','Metropolis 1927 film','Man with a Movie Camera','Apollo 11 launch film','Aelita 1924','Karl Jansky radio telescope','cloud chamber','Crookes tube','aurora timelapse ISS','Milky Way timelapse','Sun SDO ultra HD','Moon Apollo lunar rover']:
        d=json.loads(get('https://commons.wikimedia.org/w/api.php?action=query&format=json&generator=search&gsrnamespace=6&gsrlimit=8&prop=imageinfo&iiprop=url|size|extmetadata&gsrsearch='+urllib.parse.quote(q+' filetype:video')) or '{}')
        F[q]=[dict(t=p['title'],u=p['imageinfo'][0]['url'],mb=round(p['imageinfo'][0]['size']/1e6),d=p['imageinfo'][0].get('duration'),wh=(p['imageinfo'][0].get('width'),p['imageinfo'][0].get('height')),lic=p['imageinfo'][0]['extmetadata'].get('LicenseShortName',{}).get('value'),by=re.sub('<[^>]+>','',p['imageinfo'][0]['extmetadata'].get('Artist',{}).get('value',''))[:60]) for p in d.get('query',{}).get('pages',{}).values()]
        time.sleep(1)
    IA={}
    for i in ['isforAto1953','AisforAtom','a_trip_to_the_moon_1902','ATripToTheMoon1902','TheEinsteinTheoryOfRelativity1923']:
        IA[i]=[(f['name'],f.get('size')) for f in json.loads(get('https://archive.org/metadata/'+i) or '{}').get('files',[]) if f['name'].lower().endswith(('.mp4','.mpeg','.ogv','.webm'))]
    for q in ['title:(A is for Atom)','title:(Einstein theory of relativity) AND date:1923','title:(trip to the moon) AND melies']:
        IA[q]=[(x['identifier'],x.get('title')) for x in json.loads(get('https://archive.org/advancedsearch.php?output=json&rows=12&fl[]=identifier&fl[]=title&q='+urllib.parse.quote(q+' AND mediatype:movies')) or '{}').get('response',{}).get('docs',[])]
    json.dump(dict(mix=J,commons=F,ia=IA),open('out/list.json','w'),ensure_ascii=False,indent=1)
else:
    for s in sys.argv[2:]:
        if s.startswith('cq:'):         # Commons 影片搜尋：縮圖＋清單
            F={}
            for q in s[3:].split(','):
                q=q.replace('_',' '); d=json.loads(get('https://commons.wikimedia.org/w/api.php?action=query&format=json&generator=search&gsrnamespace=6&gsrlimit=9&prop=imageinfo&iiprop=url|size|extmetadata&iiurlwidth=420&gsrsearch='+urllib.parse.quote(q+' filetype:video')) or '{}'); F[q]=[]
                for p in d.get('query',{}).get('pages',{}).values():
                    I=p['imageinfo'][0]; m=I.get('extmetadata',{}); F[q].append(dict(id=p['pageid'],t=p['title'],u=I['url'],mb=round(I['size']/1e6),d=I.get('duration'),wh=(I.get('width'),I.get('height')),lic=m.get('LicenseShortName',{}).get('value'),by=re.sub('<[^>]+>','',m.get('Artist',{}).get('value',''))[:60])); get(I.get('thumburl',''),f"out/{p['pageid']}.jpg"); time.sleep(.6)
                print(q,len(F[q]),flush=True); time.sleep(1)
            json.dump(F,open('out/commons.json','w'),ensure_ascii=False,indent=1); continue
        if s.startswith('terms:'):      # 補抓清單縮圖，放慢
            J={}
            for t in s[6:].split(','):
                h=get(f'https://mixkit.co/free-stock-video/{t}/'); L=list(dict.fromkeys(re.findall(r'/free-stock-video/([a-z0-9-]+-\d+)/',h)))[:9]; J[t]=L; print(t,len(L),len(h),h[:80].replace(chr(10),' ') if not L else '',flush=True)
                for x in L: i=x.split('-')[-1]; get(f'https://assets.mixkit.co/videos/{i}/{i}-thumb-360-0.jpg',f'out/{i}.jpg')
                time.sleep(6)
            json.dump(dict(mix=J),open('out/list.json','w')); continue
        if s.startswith('ia:'):         # archive.org：挑 300MB 以下最大的 mp4
            n,i=s[3:].split('=',1); fs=[(int(f.get('size',0)),f['name']) for f in json.loads(get('https://archive.org/metadata/'+i) or '{}').get('files',[]) if f['name'].lower().endswith('.mp4')]; print(i,fs,json.loads(get('https://archive.org/metadata/'+i)).get('metadata',{}).get('licenseurl'),flush=True); fs=sorted(f for f in fs if f[0]<3.2e8) or sorted(fs)[:1]
            if not fs: continue
            s=f'film:{n}=https://archive.org/download/{i}/'+urllib.parse.quote(fs[-1][1])
        if s.startswith('film:'):
            n,u=s[5:].split('=',1); ok=get(u,f'/tmp/{n}'); subprocess.run(['ffmpeg','-v','error','-y','-i',f'/tmp/{n}','-an','-r','30','-vf',"scale=-2:'min(1080,ih)'",'-c:v','libx264','-crf','21','-preset','veryfast',f'out/film_{n}.mp4']); print(n,ok,flush=True); continue
        i=s.split('-')[-1]; h=get(f'https://mixkit.co/free-stock-video/{s}/')
        if 'Stock Video Free License' not in h or re.search(r'available under the[^.]*Restricted',h): print('SKIP',s,len(h),'Restricted' if 'Restricted' in h else 'no-licence-text',flush=True); time.sleep(3); continue
        for r in(1080,720):
            if get(f'https://assets.mixkit.co/videos/{i}/{i}-{r}.mp4',f'/tmp/{i}.mp4'): break
        else: print('NOFILE',s); continue
        subprocess.run(['ffmpeg','-v','error','-y','-t','14','-i',f'/tmp/{i}.mp4','-an','-r','30','-vf',"scale='if(gt(iw/ih,1),-2,1080)':'if(gt(iw/ih,1),1080,-2)'",'-c:v','libx264','-crf','19','-preset','veryfast',f'out/mx{i}.mp4']); print('ok',s,flush=True); time.sleep(2.5)
