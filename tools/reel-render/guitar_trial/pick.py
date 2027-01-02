import json,shutil,os,re
M={}
for i in list(range(6))+['r0','r1','r2','r3']:
    p=f'cand/{i}/meta.json'
    if os.path.exists(p):
        for k,v in json.load(open(p)).items():
            for c in v: M.setdefault(c['file'][:-4] if i in range(6) else 'r:'+c['file'][:-4],(i,c))
P=json.load(open('pick.json')); os.makedirs('pics',exist_ok=True); C={}
for k,src in P.items():
    i,c=M[src]; shutil.copy(f"cand/{i}/{c['file']}",f'pics/{k}.jpg')
    a=re.sub(r'\s+',' ',c['artist']); a=re.sub(r'(?i)no machine-readable author provided\.?|unknown author.*','',a).strip(' .'); a=a.split(' from ')[0]
    if re.search(r'\.jpg|\(by|:',a): 
        mm=re.search(r'(?:by |: )([A-Za-z0-9_ .]+)\)?$',a); a=mm.group(1) if mm else a.split('.jpg: ')[-1]
    C[k]='照片：'+(a[:40]+'・' if a else '')+c['license']+'・Wikimedia Commons'
C.update({'m1':'照片：Joseph Brent・CC BY-SA 2.0・Wikimedia Commons','k4':'照片：UK Ministry of Information・Public domain・Wikimedia Commons','m4':'照片：International Talent Associates・Public domain・Wikimedia Commons','k2':'照片：Frankenschulz・CC BY-SA 3.0・Wikimedia Commons','shop2':'照片：David Blaikie・CC BY 2.0・Wikimedia Commons'})
import cv2
for k,t in(('m2',.42),('m4',.30)):
    a=cv2.imread(f'pics/{k}.jpg'); h=a.shape[0]; n=int(h*t); b=cv2.copyMakeBorder(a,n,int(h*.25),0,0,cv2.BORDER_REPLICATE); b[:n]=cv2.GaussianBlur(b[:n],(0,0),25); b[n+h:]=cv2.GaussianBlur(b[n+h:],(0,0),25); cv2.imwrite(f'pics/{k}.jpg',b)
json.dump(C,open('credits.json','w'),ensure_ascii=False,indent=1)
miss=[l['img'] for e in json.load(open('eps.json')).values() for l in e['lines'] if l['img'] not in P]
print('缺',miss)

