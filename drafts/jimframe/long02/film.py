from story import *
J=json.load(open('tl.json'));END=J['END'];d=json.load(open('/home/claude/ptts/tools/free-tts/scripts/photo-leica.json'))['sections']
SH=[];SUB=[];EN=[];HD=[];CUT=[]
for x in J['TL']:
    if x['k']=='ch':SH.append((x['t'],CH(x['i']+1,*CHT[x['i']]),'ch'))
    elif x['k']=='ttl':SH.append((x['t']-.1,ttl,'ttl'))
    else:
        i,j,t0,a=x['i'],x['j'],x['t'],x['a'];show=d[i]['chunks'][j]['show'];en,sh=S[i][j]
        for m,(k,fn) in enumerate(sh):
            p=show.index(k) if k else 0;SH.append((max(0,t0+a[p]-.22) if p else max(0,t0-.3),fn,'s'))
        # 字幕：逗號切，18 字內合併
        U=[];b=0
        for m in re.finditer(r'[^，。？！：、]+[，。？！：、]+',show):
            if U and len(show[U[-1][0]:m.end()])<=21 and show[U[-1][1]-1] not in '。？！':U[-1][1]=m.end()
            else:U.append([m.start(),m.end()])
        for q,(s0,s1) in enumerate(U):SUB.append((t0+a[s0]-.08,t0+(a[U[q+1][0]]-.08 if q+1<len(U) else x['d']+.2),show[s0:s1].rstrip('，。：、')))
        E=[m.span() for m in re.finditer(r'[^。？！]+[。？！]',show)];es=en.split('|');assert len(E)==len(es),(i,j)
        for q,(s0,s1) in enumerate(E):EN.append((t0+a[s0]-.08,t0+(a[E[q+1][0]]-.08 if q+1<len(E) else x['d']+.2),es[q]))
        for h in HUD[i]:
            if h[0]==j:HD.append((t0+.4,h[1],h[2]))
SH.sort(key=lambda s:s[0])
chs=[s[0] for s in SH if s[2]=='ch']
GR=np.random.default_rng(3).normal(0,3.0,(H,W)).clip(-8,8);gp=cv2.merge([np.maximum(GR,0).astype(np.uint8)]*4);gn=cv2.merge([np.maximum(-GR,0).astype(np.uint8)]*4)
def split(g,s,fam,sz,mw):
    if g.tw(s,fam,sz)<=mw:return [s]
    w=s.split(' ');best=min(range(1,len(w)),key=lambda k:abs(g.tw(' '.join(w[:k]),fam,sz)-g.tw(' '.join(w[k:]),fam,sz)));return [' '.join(w[:best]),' '.join(w[best:])]
def frame(t):
    F=np.zeros((H,W,4),np.uint8);i=max(k for k,s in enumerate(SH) if s[0]<=t or k==0);a=SH[i][0] if i else 0;b=SH[i+1][0] if i+1<len(SH) else END;SH[i][1](F,t-a,b-a);g=C(F)
    if SH[i][2]=='s':
        z=[s for s in SUB if s[0]<=t<s[1]];e=[s for s in EN if s[0]<=t<s[1]]
        if z or e:
            g.rect(0,932,W,148,INK,.84)
            if z:g.tx(z[0][2],W/2,995,50,(1,1,1),TM,al=.5,mw=1780)
            if e:g.tx(e[0][2],W/2,1047,29,CRM,TC,al=.5,a=.88,mw=1840)
        h=[x for x in HD if x[0]<=t and not any(x[0]<c<=t for c in chs)]
        if h and not hasattr(SH[i][1],'F'):
            x=h[-1];p=ea((t-x[0])/.4);w=g.tw(x[2],BK,30);wy=g.tw(x[1],AN,40);g.rect(40,28,(wy+w+70)*p,58,INK,.78,10);g.c.save();g.c.rectangle(40,28,(wy+w+70)*p,58);g.c.clip();g.tx(x[1],60,72,40,GD,AN);g.tx(x[2],60+wy+22,68,30,CRM,BK);g.c.restore()
    g.rect(0,H-5,W*t/END,5,GD);k=ea((END-t)/.8)
    if t>END-.8:g.rect(0,0,W,H,INK,1-k)
    return cv2.subtract(cv2.add(F,gp),gn)
def render(t0,t1,out):
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-maxrate','9M','-bufsize','18M','-pix_fmt','yuv420p','-g','60',out],stdin=subprocess.PIPE)
    for k in range(round(t0*30),round(t1*30)):p.stdin.write(frame(k/30).tobytes())
    p.stdin.close();p.wait()
if __name__=='__main__':
    if sys.argv[1]=='st':
        R=[]
        for i,s in enumerate(SH):
            b=SH[i+1][0] if i+1<len(SH) else END;f=frame(min(b-.05,s[0]+(b-s[0])*.82));f=cv2.resize(f[:,:,:3],(480,270),interpolation=3);cv2.putText(f,f'{i} {s[0]:.0f}s {b-s[0]:.1f}',(4,262),0,.45,(0,255,255),1);R.append(f)
        n=int(sys.argv[2]);R=R[n:n+35];
        while len(R)%5:R.append(R[0]*0)
        cv2.imwrite(sys.argv[3],np.vstack([np.hstack(R[i:i+5]) for i in range(0,len(R),5)]));print(len(SH))
    else:render(float(sys.argv[1]),min(END,float(sys.argv[2])),sys.argv[3])
