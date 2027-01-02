import sys,json,difflib,subprocess as sp,numpy as np,soundfile as sf,librosa,pyloudnorm as L,importlib,re
from scipy.ndimage import gaussian_filter1d as gf
import sfx as X
sr=44100
CFG={'ep3':dict(seg=[('T3x','a',[0,1,2]),('T3x','b',[3,4]),('T3y','c',[5,6]),('T3y','d',[7,8,9])],mn=[3.2,2.2,3.4,3,2.4,3,2.5,3.1,3.1,3.1],bgm='pamela'),
'ep1':dict(seg=[('T1x','a',[0,1,2]),('T1x','b',[3,4]),('T1y','c',[5,6]),('T1y','d',[7,8,9])],mn=[2.9,2.4,4.3,4.2,2.9,4.3,2.9,3.3,3.2,3.2],bgm='tarot_table'),
'ep4':dict(seg=[('T4x','a',[0,1]),('T4x','b',[2,3]),('T4y','c',[4,5,6]),('T4z','d',[7,8,9])],mn=[3.0,2.8,3.0,3.8,3.2,4.0,2.8,2.6,3.2,3.6],bgm='hanged'),
'ep5':dict(seg=[('T5x','a',[0,1]),('T5x','b',[2,3]),('T5y','c',[4,5]),('T5y','d',[6,7,8,9])],mn=[2.6,3.4,3.6,2.9,3.2,3.6,3.8,3.8,2.3,3.4],bgm='card_swap')}
def norm(s):
    for a,b in [('一九零九','1909'),('一九五一','1951'),('一五零零','1500'),('一七八一','1781'),('十五','15'),('第十一','第11'),('第八','第8'),('章','張')]: s=s.replace(a,b)
    return re.sub(r'[^\w]','',s).lower()
def prep(ep,tk):
    M=importlib.import_module(ep);W=json.load(open('words.json'));c=CFG[ep];parts=[];st=[];en=[]
    for g,l,ids in c['seg']:
        f=f'dl/dv-{g}/{g}_{l}_{tk.get(l,0)}.wav';y,_=librosa.load(f,sr=sr);ref='';own=[]
        for i in ids: n=norm(M.SC[i][2]);ref+=n;own+=[i]*len(n)
        hy='';ht=[]
        for a,b,w in W[f]:
            w=norm(w)
            for q,ch in enumerate(w): hy+=ch;ht.append((a+(b-a)*q/len(w),a+(b-a)*(q+1)/len(w)))
        mp={}
        for a,b,n in difflib.SequenceMatcher(None,ref,hy,autojunk=False).get_matching_blocks():
            for k in range(n): mp[a+k]=b+k
        env=gf(np.abs(y),sr*.012);th=env.max()*.035
        bd=[]
        for a,b in zip(ids,ids[1:]):
            la=max(k for k in mp if own[k]==a);fb=min(k for k in mp if own[k]==b)
            lo,hi=ht[mp[la]][0]+.05,ht[mp[fb]][1];z=env[int(lo*sr):int(hi*sr)];w=gf(z,sr*.03);bd.append(int(lo*sr)+int(np.argmin(w)))
        cut=[0]+bd+[len(y)]
        for i,a,b in zip(ids,cut,cut[1:]):
            p=y[a:b].copy();e=env[a:b];on=np.where(e>th)[0];s0,s1=max(0,on[0]-int(.04*sr)),min(len(p),on[-1]+int(.10*sr));p=p[s0:s1]
            k=int(.015*sr);p[:k]*=np.linspace(0,1,k);k=int(.05*sr);p[-k:]*=np.linspace(1,0,k);parts.append(p)
            print(ep,i,f.split('/')[-1],'%.2f'%(len(p)/sr),'字/秒 %.1f'%(sum(o==i for o in own)/(len(p)/sr)))
    t=.28;S=[];n=len(parts);tail=[]
    for i,p in enumerate(parts):
        d=len(p)/sr;S.append(t);step=max(d+.42,c['mn'][i]);t+=step
    tot=S[-1]+max(len(parts[-1])/sr+.95,c['mn'][-1]);cuts=[0]+[s-.2 for s in S[1:]]+[tot];cuts=[round(x*30)/30 for x in cuts]
    v=np.zeros(int(cuts[-1]*sr)+10)
    for s,p in zip(S,parts): a=int(s*sr);v[a:a+len(p)]+=p[:len(v)-a]
    dur=[b-a for a,b in zip(cuts,cuts[1:])];json.dump(dict(dur=dur,cuts=cuts,gaps=[round(S[i+1]-S[i]-len(parts[i])/sr,2) for i in range(n-1)]),open(f'work/{ep}.json','w'));sf.write(f'work/{ep}_v.wav',v,sr)
    print('總長',cuts[-1],'句間停頓',json.load(open(f'work/{ep}.json'))['gaps'])
def nzroar():
    t=X.T(1.1);return X.nz(X.lp(X.N(1.1),420)*(.5+.5*np.sin(2*np.pi*31*t))*np.sin(np.pi*t/1.1)**1.5)
def events(ep,C,D):
    E=[];a=lambda k,t,s,g,p=0:E.append((C[k]+t,s,g,p))
    if ep=='ep3':
        for k in range(3): a(0,.50+k*.42,X.whoosh(.22,600,4000),.35,(-.4,0,.4)[k]);a(0,.70+k*.42,X.sword(1+.07*k),.75,(-.4,0,.4)[k])
        a(0,1.85,X.thump(),.5)
        for i in range(5): a(1,.05+i*.09,X.flick(.9+.1*i),.5,(i-2)*.3)
        a(1,.45,X.whoosh(.5),.25)
        for i in range(0,78): a(2,.25+i*.030,X.flick(.8+.5*X.R.random()),.16+.06*X.R.random(),(i%10-4.5)/6)
        a(2,2.65,X.slap(.8),.5)
        for i in range(int(D[3]/.604)): a(3,.3+i*.604,X.thump(70,16),.3,(-1)**i*.3)
        a(3,1.0,X.pencil(.9),.28)
        for i in range(int(D[4]*9)): a(4,i/9,X.flick(.7+.3*(i%3)),.22,(-1)**i*.6)
        a(4,0,X.whoosh(1.2,250,1800),.3)
        for k,(t,p) in enumerate([(.25,-.4),(1.15,-.4)]): a(5,t,X.whoosh(.35),.3,p);a(5,t+.28,X.slap(1+.1*k),.65,p)
        for i in range(int(D[6]*7/6.283)+1): a(6,i*6.283/7,X.tick(.9),.35,.5)
        a(7,0,X.wind(D[7]),.34);a(7,.15,X.bell(523,2.4),.25)
        a(8,.30,X.whoosh(1.2,250,3200),.5);a(8,1.5,X.pencil(.5,5),.55);a(8,1.98,X.bell(1319,1.2),.2)
        for i in range(6): a(9,.08+i*.13,X.slap(1+.06*i),.42,(-1)**(i+1)*.35)
        a(9,1.3,X.bell(1047,1.6),.28)
    elif ep=='ep4':
        a(0,.45,X.whoosh(1.1,200,2600),.6);a(0,1.45,X.slap(.85),.8);a(0,1.72,X.tick(.6),.3)
        for i in range(3): a(1,.1+i*1.2,X.whoosh(.9,160,900),.35,(-1)**i*.4)
        a(1,1.2,X.pencil(.45,5),.5);a(2,.1,X.wind(D[2]*.6),.2);a(2,D[2]*.62+.05,X.slap(.6),1.);a(2,D[2]*.62+.05,X.thump(48,5),.9)
        for i in range(3): a(3,.25+i*.85,X.pencil(.8,6),.5,(i-1)*.5);a(3,.25+i*.85,X.slap(.7),.25,(i-1)*.5)
        a(4,0,X.thump(55,6),.5);a(4,.3,X.pencil(1.0,7),.25);a(4,D[4]*.72+.04,X.slap(.62),.95);a(4,D[4]*.72+.04,X.thump(50,6),.7)
        a(5,1.25,X.whoosh(1.1,250,2400),.45);a(5,D[5]*.55,X.pencil(.55,5),.5)
        for i in range(4): a(5,.3+i*.7,X.tick(.7),.2)
        a(6,0,X.flick(.6),.6);a(6,.1,X.whoosh(.6,400,5000),.45);a(6,.5,X.whoosh(1.3,250,2200),.35);a(6,min(D[6]-.9,2.0),X.bell(784,1.6),.25)
        a(7,.35,X.whoosh(.7,250,2600),.55,.4);a(7,1.0,X.slap(.85),.75,.4)
        a(8,D[8]*.38,X.whoosh(1.1,300,2000),.35);a(8,D[8]*.38+.5,X.shimmer(1.4),.38);a(8,D[8]*.38+.9,X.bell(1047,2.),.25)
        a(9,.45,X.slap(.9),.45,-.4);a(9,D[9]*.40,X.whoosh(1.1,200,2200),.5);a(9,D[9]*.5,X.slap(1.1),.4,.4);a(9,D[9]-1.3,X.bell(659,1.3),.22)
    elif ep=='ep5':
        a(0,.65,X.whoosh(.95,300,3000),.55);a(0,1.55,X.slap(1),.6,-.4);a(0,1.63,X.slap(.9),.6,.4)
        for t,p in((.1,-.4),(D[1]*.55,.4)): a(1,t,X.whoosh(.35,400,3000),.35,p);a(1,t+.25,X.slap(1),.65,p)
        for t,p in((D[2]*.34,-.4),(D[2]*.64,.4)): a(2,t,X.whoosh(.45,500,4200),.45,p);a(2,t+.36,X.slap(.9),.7,p)
        a(3,.4,X.whoosh(.9,300,2600),.45);a(3,1.3,X.slap(1.15),.5,-.3);a(3,1.36,X.slap(1.05),.5,.3);a(3,D[3]*.55,X.thump(56,6),.7)
        a(4,.05,X.flick(.6),.5);a(4,.25,X.pencil(1.1,8),.35);a(4,D[4]*.5,X.pencil(.8,5),.6)
        for i in range(22): a(5,.03*i,X.flick(.8+.02*i),.28,(i%6-2.5)*.25)
        a(5,.9,X.whoosh(1.0,300,1500),.35);a(5,D[5]*.62,X.whoosh(.8,300,1700),.35,-.3);a(5,D[5]*.62+.85,X.bell(988,1.4),.3)
        a(6,0,X.wind(D[6]),.22)
        for t,p in((D[6]*.30,-.4),(D[6]*.64,.4)): a(6,t,X.shimmer(.8),.35,p);a(6,t,X.bell(880 if p<0 else 1175,1.6),.25,p)
        h=D[7]*.48
        for t in(0,h): a(7,t,X.whoosh(.9,250,2600),.45);a(7,t+.75,X.pencil(.45,5),.55)
        a(7,.5,nzroar(),.35)
        a(8,0,X.whoosh(.38,500,5000),.5);a(8,.38,X.slap(.75),1.);a(8,.38,X.thump(60,6),.7);a(8,.45,X.bell(1047,1.5),.35)
        for i in range(int((D[9]-.6)/.75)): a(9,.5+i*.75,X.whoosh(.4,500,3800),.35);a(9,.9+i*.75,X.flick(.8),.5)
        a(9,D[9]-1.0,X.bell(784,1.2),.25)
    else:
        for i in range(2): a(0,.15+i*1.3,X.whoosh(.75,250,2600),.5,(-1)**i*.4)
        for k in range(3): a(1,.25+k*.5,X.whoosh(.3,500,3000),.25,(k-1)*.4);a(1,.5+k*.5,X.flick(1+.1*k),.7,(k-1)*.4)
        for k in range(4): a(2,.33+k*.92,X.whoosh(.24,500,3500),.3,(-.4,.4)[k%2]);a(2,.56+k*.92,X.slap((1,1.06,.95,.8)[k]),(.75,.75,.75,1)[k],(-.4,.4)[k%2])
        a(2,3.95,X.bell(1047,.8),.18)
        for i in range(5): a(3,.95+i*.2,X.snip(),.45,(i-2)*.25)
        a(3,2.1,X.whoosh(1.1,300,2200),.4)
        for i in range(8): a(3,2.5+i*.07,X.flick(.9+.05*i),.25,(i%4-1.5)*.4)
        for k in range(3): a(4,.05+k*.55,X.whoosh(.25),.25,(-.4,.4,0)[k]);a(4,.24+k*.55,X.slap(1-.06*k),.65,(-.4,.4,0)[k])
        a(5,.05,X.whoosh(.6,200,1500),.3);a(5,.35,X.thump(50,6),.7);a(5,3.3,X.shimmer(1.0),.28)
        a(6,0,X.thunder(),.9);a(7,.1,X.whoosh(min(2.8,D[7]-.2),200,1600),.35);a(7,.3,X.shimmer(1.6),.2)
        a(8,.5,X.whoosh(.55,400,3000),.5);a(8,1.0,X.slap(.9),.6)
        t=.05;i=0
        while t<D[9]-.3: a(9,t,X.tick(.8),.42,.2);i+=1;t+=.13+.012*i
        a(9,D[9]-1.1,X.bell(784,1.4),.25)
    return E
def mix(ep,bs,name):
    J=json.load(open(f'work/{ep}.json'));C,D=J['cuts'],J['dur'];n=int(C[-1]*sr);m=L.Meter(sr)
    v=sf.read(f'work/{ep}_v.wav')[0][:n];v=np.pad(v,(0,n-len(v)));v=np.stack([v,v],1);v=L.normalize.loudness(v,m.integrated_loudness(v),-16)
    fx=np.zeros((n,2))
    for t,s,g,p in events(ep,C,D):
        a=int(t*sr);s=s[:max(0,n-a)];fx[a:a+len(s),0]+=s*g*np.sqrt((1-p)/2);fx[a:a+len(s),1]+=s*g*np.sqrt((1+p)/2)
    env=gf(np.sqrt(gf(v.mean(1)**2,sr*.02)),sr*.06);k=np.clip(env/.05,0,1)
    b,_=librosa.load(f'dl/bgm-{CFG[ep]["bgm"]}/{CFG[ep]["bgm"]}_{bs}.wav',sr=sr,mono=False);b=b.T;on=np.argmax(np.abs(b.mean(1))>.02);b=b[on:on+n];b=np.pad(b,((0,n-len(b)),(0,0)))
    b=L.normalize.loudness(b,m.integrated_loudness(b),-19);b*=(1-.50*gf(k,sr*.10))[:,None];f=int(1.2*sr);b[-f:]*=np.linspace(1,0,f)[:,None]**1.3
    fx*=.29*(1-.25*k)[:,None]/.35
    rm=np.stack([X.room(n),X.room(n)],1)*.006
    for tag,x in [('配音配樂版',v+b+fx*.85),('配音音效版',v+fx*1.15+rm)]:
        w=f'work/{ep}_{tag}.wav';x=x*10**((-13.1-m.integrated_loudness(x))/20);sf.write(w,x,sr,subtype='FLOAT')
        out=f'out/{name}_{tag}.mp4'
        sp.run(['ffmpeg','-v','error','-y','-i',f'work/{ep}.mp4','-i',w,'-map','0:v','-map','1:a','-c:v','libx264','-crf','20','-maxrate','5M','-bufsize','10M','-preset','slow','-pix_fmt','yuv420p','-af','aresample=192000,alimiter=limit=0.74:level=0:attack=4:release=70,aresample=48000','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',out],check=True)
        r=sp.run(['ffmpeg','-hide_banner','-i',out,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr[-900:];print(out,re.findall(r'I:\s+(-?[\d.]+)',r)[-1],'LUFS 峰值',re.findall(r'Peak:\s+(-?[\d.]+)',r)[-1])
    q=k>.6;db=lambda z:round(20*np.log10(np.sqrt((z[q]**2).mean())),1);print('講話時 人聲',db(v),'配樂',db(b),'音效',db(fx))
if __name__=='__main__':
    if sys.argv[1]=='prep': prep(sys.argv[2],json.loads(sys.argv[3]) if len(sys.argv)>3 else {})
    else: mix(sys.argv[2],sys.argv[3],sys.argv[4])
