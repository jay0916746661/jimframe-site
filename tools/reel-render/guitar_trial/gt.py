"""六弦101 試驗新題引擎：滿版真實照片＋超大字（猜題／清單／故事），一支一色。
python3 gt.py <id> prep|sheet|render"""
import json,sys,os,subprocess,math,re,difflib
import numpy as np, cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
cv2.setNumThreads(1)
W,H,FPS,SR=1080,1920,30,48000
HERE=os.path.dirname(os.path.abspath(__file__))
def F(k,s):
    if k=='en': return ImageFont.truetype(HERE+'/Anton-Regular.ttf',s)
    p='/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc'%('Black' if k=='zh' else 'Bold' if k=='b' else 'Regular')
    return ImageFont.truetype(p,s,index=3)
def hexc(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))
def ease(x): x=min(1,max(0,x)); return 1-(1-x)**3
def eio(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def back(x):
    x=min(1,max(0,x)); c=1.5; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def tw(t,f): return f.getlength(t)
def wrap(t,f,mw):
    out=[]
    for para in t.split('\n'):
        toks=re.findall(r'[A-Za-z0-9][A-Za-z0-9.,\'’/&-]*\s?|.',para); cur=''
        for k in toks:
            if tw(cur+k.rstrip(),f)>mw and cur:
                if k in '，。？！、」）：': cur+=k; continue
                out.append(cur.strip()); cur=k.lstrip()
            else: cur+=k
        if cur.strip(): out.append(cur.strip())
    return out
def balance(t,f,mw):
    L=wrap(t,f,mw)
    if len(L)==2 and '\n' not in t:
        c=[m.end() for m in re.finditer('[，。？！；]|, |: |\\. |\\? ',t) if m.end()<len(t)-1]
        c=[x for x in c if max(tw(t[:x].strip(),f),tw(t[x:].strip(),f))<=mw and min(tw(t[:x],f),tw(t[x:],f))>.28*tw(t,f)]
        if c:
            x=min(c,key=lambda x:abs(tw(t[:x],f)-tw(t[x:],f))); return [t[:x].strip(),t[x:].strip()]
        for w in range(int(tw(t,f)/2),mw,12):
            M=wrap(t,f,w)
            if len(M)==2: return M
    return L
def layer(): return Image.new('RGBA',(W,H),(0,0,0,0))
def crop(im):
    a=np.array(im); ys,xs=np.where(a[...,3]>0)
    if len(ys)==0: return None
    y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    b=a[y0:y1,x0:x1].astype(np.float32); return (b[...,:3][...,::-1]*(b[...,3:]/255),b[...,3:]/255,x0,y0)
def put(fr,L,al=1,dx=0,dy=0,sc=1):
    if L is None or al<=0.003: return
    c,a,x,y=L
    if abs(sc-1)>.002:
        h,w=a.shape[:2]; nw,nh=max(1,int(w*sc)),max(1,int(h*sc))
        c=cv2.resize(c,(nw,nh)); a=cv2.resize(a,(nw,nh))[...,None]; x+= (w-nw)//2; y+=(h-nh)//2
    x=int(round(x+dx)); y=int(round(y+dy)); h,w=a.shape[:2]
    X0,Y0,X1,Y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if X1<=X0 or Y1<=Y0: return
    s=(slice(Y0-y,Y1-y),slice(X0-x,X1-x)); R=fr[Y0:Y1,X0:X1]
    R[:]=R*(1-a[s]*al)+c[s]*al
def load(ep): return json.load(open(f'{HERE}/eps.json'))[ep]
META=lambda: json.load(open(f'{HERE}/credits.json'))
# ---------- 對時 ----------
MODEL={}
def norm(s): return re.sub(r'[\W_]','',s).lower()
def prep(ep):
    E=load(ep); mp3=f'{HERE}/voice/{ep}.mp3'; wav=f'{HERE}/voice/{ep}.wav'
    subprocess.run(['ffmpeg','-y','-v','error','-i',mp3,'-ar',str(SR),'-ac','1',wav],check=True)
    from faster_whisper import WhisperModel
    m=MODEL.setdefault('m',None) or WhisperModel('medium',device='cpu',compute_type='int8',local_files_only=True); MODEL['m']=m
    a16=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',wav,'-ar','16000','-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,dtype=np.float32)
    segs,_=m.transcribe(a16,language='zh',word_timestamps=True,initial_prompt='以下是繁體中文的吉他故事。'+''.join(E.get('hint','')))
    ch=[]
    txt=''
    for s in segs:
        txt+=s.text
        for w in s.words:
            k=norm(w.word)
            for i,c in enumerate(k): ch.append((c,w.start+(w.end-w.start)*i/len(k),w.start+(w.end-w.start)*(i+1)/len(k)))
    ref=''; b=[]
    for l in E['lines']: b.append(len(ref)); ref+=norm(l.get('say',l['zh']))
    b.append(len(ref)); hyp=''.join(c[0] for c in ch)
    mp={}
    for i,j,n in difflib.SequenceMatcher(None,ref,hyp,autojunk=False).get_matching_blocks():
        for k in range(n): mp[i+k]=j+k
    import soundfile as sf
    x,_=sf.read(wav); hop=SR//100; rms=np.sqrt(np.convolve(x**2,np.ones(hop)/hop,'same')[::hop]+1e-12)
    sil=np.convolve(rms,np.ones(8)/8,'same')
    cuts=[0]
    for bi in b[1:-1]:
        pr=[mp[k] for k in range(bi-1,max(-1,bi-12),-1) if k in mp][:1]; nx=[mp[k] for k in range(bi,min(len(ref),bi+12)) if k in mp][:1]
        t0=ch[pr[0]][2] if pr else cuts[-1]+.5; t1=ch[nx[0]][1] if nx else t0+.3
        lo,hi=int(max(cuts[-1]+.3,min(t0,t1)-.25)*100),int((max(t0,t1)+.25)*100)
        cuts.append((lo+int(np.argmin(sil[lo:hi])))/100)
    cuts.append(len(x)/SR)
    json.dump({'cuts':cuts,'asr':txt},open(f'{HERE}/voice/{ep}.json','w'),ensure_ascii=False)
    print(ep,'比對率 %.2f'%(len(mp)/len(ref)),'長 %.1f'%cuts[-1]); print('  ',txt)
    print('  ',[round(c,2) for c in cuts])
# ---------- 時間軸 ----------
def timeline(E,ep):
    p=f'{HERE}/voice/{ep}.json'
    cuts=json.load(open(p))['cuts'] if os.path.exists(p) else list(np.cumsum([0]+[max(1.6,len(l['zh'])*.2) for l in E['lines']]))
    t=0; S=[]
    for i,l in enumerate(E['lines']):
        d=cuts[i+1]-cuts[i]; g=l.get('gap',0); 
        if i==len(E['lines'])-1: g+=1.3
        S.append({**l,'t0':t,'vd':d,'t1':t+d+g,'src':cuts[i],'gap':g}); t+=d+g
    return S,t
# ---------- 場景 ----------
IM={}
def img(k):
    if k not in IM:
        a=cv2.imread(f'{HERE}/pics/{k}.jpg'); assert a is not None,k
        m=max(a.shape[:2]); 
        if m>2600: a=cv2.resize(a,None,fx=2600/m,fy=2600/m,interpolation=cv2.INTER_AREA)
        IM[k]=a
    return IM[k]
def cam(k,cx,cy,z,rot=0):
    """cx,cy：照片相對座標置中點；z=1 剛好鋪滿"""
    a=img(k); h,w=a.shape[:2]; s=max(W/w,H/h)*z
    if z<1: s=max(s,min(W/w,H/h))
    c,si=math.cos(rot)*s,math.sin(rot)*s
    x,y=cx*w,cy*h
    hw,hh=W/2/s,H/2/s
    x=min(max(x,hw),w-hw) if w>=2*hw else w/2
    y=min(max(y,hh),h-hh) if h>=2*hh else h/2
    M=np.float32([[c,-si,W/2-c*x+si*y],[si,c,H/2-si*x-c*y]])
    fl=cv2.INTER_AREA if s<.6 else cv2.INTER_LINEAR
    return cv2.warpAffine(a,M,(W,H),flags=fl,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
yy=np.linspace(0,1,H)[:,None,None]
SH_T=(1-.80*np.clip((.44-yy)/.34,0,1)); SH_B=(1-.86*np.clip((yy-.56)/.30,0,1))
SHADE=(SH_T*SH_B).astype(np.float32)
rng=np.random.default_rng(3); GR=[cv2.resize(rng.normal(0,3,(H//2,W//2)).astype(np.float32),(W,H))[...,None] for _ in range(4)]
def build(E,S):
    ac=hexc(E['accent']); C=META()
    for i,s in enumerate(S):
        # 大字
        s['T']=[]
        y=250
        if s.get('num'):
            f=F('en',330); im=layer(); d=ImageDraw.Draw(im); d.text((70,y-70),str(s['num']),font=f,fill=ac+(255,)); s['N']=crop(im); nx=int(tw(str(s['num']),f))+110
        else: nx=70; s['N']=None
        if s.get('big'):
            mw=W-70-nx; sz=s.get('sz',150 if nx==70 else 104)
            f=F('zh',sz); L=balance(s['big'],f,mw)
            while (len(L)>(3 if nx==70 else 2) or max(tw(q,f) for q in L)>mw) and sz>56: sz-=4; f=F('zh',sz); L=balance(s['big'],f,mw)
            yy0=y if nx==70 else y+10
            for q in L:
                im=layer(); d=ImageDraw.Draw(im)
                hl=s.get('hl','')
                x=nx
                parts=re.split('('+re.escape(hl)+')',q) if hl else [q]
                for pt in parts:
                    sh=layer(); ImageDraw.Draw(sh).text((x,yy0+6),pt,font=f,fill=(0,0,0,235),stroke_width=6,stroke_fill=(0,0,0,235)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(11)))
                    d=ImageDraw.Draw(im); d.text((x,yy0),pt,font=f,fill=(ac if pt==hl and hl else (255,255,255))+(255,),stroke_width=0); x+=tw(pt,f)
                s['T'].append(crop(im)); yy0+=int(sz*1.16)
            if s.get('sub'):
                f=F('b',46); im=layer(); d=ImageDraw.Draw(im)
                ty=yy0+22
                for q in wrap(s['sub'],f,W-nx-90):
                    w=tw(q,f); d.rectangle((nx,ty,nx+w+36,ty+70),fill=ac+(255,)); d.text((nx+18,ty+1),q,font=f,fill=(18,18,18,255)); ty+=78
                s['T'].append(crop(im))
        # 字幕
        im=layer(); d=ImageDraw.Draw(im); f=F('zh',56); L=balance(s['zh'],f,W-150)
        if len(L)>2: f=F('zh',50); L=balance(s['zh'],f,W-120)
        fe=F('b',33); Le=balance(s['en'],fe,W-170)
        y0=1508-len(L)*74-len(Le)*44
        for q in L: d.text((W/2,y0),q,font=f,fill=(255,255,255,255),anchor='ma',stroke_width=5,stroke_fill=(0,0,0,210)); y0+=74
        y0+=10
        for q in Le: d.text((W/2,y0),q,font=fe,fill=(225,225,225,255),anchor='ma',stroke_width=3,stroke_fill=(0,0,0,190)); y0+=44
        s['CAP']=crop(im)
        im=layer(); d=ImageDraw.Draw(im)
        c=C.get(s['img'],''); c=s.get('tag','')+c
        fc=F('r',22)
        for j,q in enumerate(wrap(c,fc,W-140)[:2]): d.text((70,1566+j*30),q,font=fc,fill=(215,215,215,235),stroke_width=2,stroke_fill=(0,0,0,150))
        s['CR']=crop(im)
    im=layer(); d=ImageDraw.Draw(im); f=F('en',34); d.text((70,168),'THE GUITAR STORY 101',font=f,fill=(255,255,255,230)); E['BR']=crop(im)
def draw(E,S,t,total):
    i=max(k for k,s in enumerate(S) if t>=s['t0']-1e-6); s=S[i]; u=t-s['t0']; d=s['t1']-s['t0']
    ac=np.float32(hexc(E['accent'])[::-1])
    k=s.get('cam',[.5,.5,1.0,1.14]); m=s.get('mode','full'); p=u/d
    if m=='reveal':
        q=ease(u/.55); pr=S[i-1]['cam']; z=pr[3]*(1-q)+k[2]*q+(k[3]-k[2])*p; cx=pr[0]*(1-q)+k[0]*q; cy=pr[1]*(1-q)+k[1]*q; fr=cam(s['img'],cx,cy,z)
    else:
        z=k[2]+(k[3]-k[2])*p; dx=k[4]*p if len(k)>4 else 0; dy=k[5]*p if len(k)>5 else 0
        punch=.10*(1-ease(u/.35)) if i else .16*(1-ease(u/.5))
        fr=cam(s['img'],k[0]+dx,k[1]+dy,z*(1+punch))
    if s.get('dim'): fr*=s['dim']
    fr=fr*SHADE
    # 場景切換：色條掃過
    if i and m!='reveal' and u<.22:
        q=u/.22; x0=int(W*(q*1.5-.5)); x1=int(W*q*1.5); fr[:,max(0,x0):max(0,min(W,x1))]=ac
    put(fr,E['BR'],1)
    if s['N'] is not None: q=(u-.05)/.32; put(fr,s['N'],min(1,max(0,q*3)),sc=max(.3,back(q)))
    for j,L in enumerate(s['T']):
        st=.10+j*.11; q=(u-st)/.3
        if i==0: q=(u+.25-j*.08)/.3
        put(fr,L,ease(q*1.6),dy=46*(1-back(q)))
    q=u/.15 if i else 1
    # 倒數
    if s['gap']>0 and i<len(S)-1:
        g0=s['vd']; g=(u-g0)/s['gap']
        if g>=0:
            if s.get('count'):
                n=s['count']-int(min(.999,g)*s['count']); fq=(g*s['count'])%1
                c=(W//2,1010); cv2.circle(fr,c,170,(18,18,18),-1,cv2.LINE_AA); cv2.ellipse(fr,c,(150,150),-90,0,360*(1-g),tuple(map(float,ac)),22,cv2.LINE_AA)
                key=f'cd{n}'
                if key not in E:
                    im=layer(); ImageDraw.Draw(im).text((W/2,1010),str(n),font=F('en',190),fill=(255,255,255,255),anchor='mm'); E[key]=crop(im)
                put(fr,E[key],1,sc=1+.35*(1-ease(fq*3)))
            if s.get('demo') is not None and 'WAV' in E:
                w=E['WAV'].get(i)
                if w is not None:
                    N=54; pos=g*s['gap']; seg=int(len(w)/N)
                    for b in range(N):
                        ph=b/N; amp=w[int(ph*(len(w)-1))]; hh=int(16+200*amp); x=80+int(b*(W-160)/N); col=ac if ph<=g else np.float32([235,235,235])
                        fr[1020-hh:1020+hh,x:x+10]=col
    put(fr,s['CAP'],q); put(fr,s['CR'],q)
    fr[H-12:,:int(W*t/total)]=ac
    fr+=GR[int(t*FPS)%4]
    return np.clip(fr,0,255).astype(np.uint8)
def main():
    ep,cmd=sys.argv[1:3]
    if cmd=='prep': return [prep(x) for x in ep.split(',')]
    E=load(ep); S,total=timeline(E,ep); build(E,S)
    if cmd in('sheet',):
        os.makedirs('sheets',exist_ok=True); th=[]
        E['WAV']={i:np.abs(np.sin(np.linspace(0,20,54))) for i in range(len(S))}
        for s in S:
            th.append(cv2.resize(draw(E,S,s['t0']+min(s['vd']*.75,2.2),total),(324,576)))
            if s.get('count') or s.get('demo') is not None: th.append(cv2.resize(draw(E,S,s['t0']+s['vd']+s['gap']*.45,total),(324,576)))
        n=6
        while len(th)%n: th.append(np.zeros_like(th[0]))
        cv2.imwrite(f'sheets/{ep}.jpg',np.vstack([np.hstack(th[a:a+n]) for a in range(0,len(th),n)]),[1,82]); print(ep,'%.1fs'%total); return
    import audio
    E['WAV']=audio.mix(E,S,total,ep)
    os.makedirs('out',exist_ok=True); v=f'out/{ep}_v.mp4'
    pr=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','20','-maxrate',f'{int(min(4600,188000/total-260))}k','-bufsize','6M','-pix_fmt','yuv420p',v],stdin=subprocess.PIPE)
    for n in range(int(total*FPS)): pr.stdin.write(draw(E,S,n/FPS,total).tobytes())
    pr.stdin.close(); pr.wait()
    for tag in('music','sfx'):
        subprocess.run(['ffmpeg','-y','-v','error','-i',v,'-i',f'out/{ep}_{tag}.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f'out/{ep}_{tag}.mp4'],check=True)
    print(ep,'done %.1fs'%total)
if __name__=='__main__': main()
