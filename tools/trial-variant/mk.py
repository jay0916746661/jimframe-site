import subprocess as sp,numpy as np,json,os,sys
from concurrent.futures import ThreadPoolExecutor
S={'gs_ep64':[(35.58,40.24),(4.12,35.36)],'gs_ep65':[(11,15.52),(4.4,10.48),(15.82,35.06)],'gs_ep66':[(29.04,34.4),(4.7,29.0),(34.52,38.98)],
'gs_ep67':[(25.56,29.74),(5.32,25.5),(30.26,39.86)],'gs_ep68':[(31.38,36.32),(5.14,31.36),(36.34,41.72)],'gs_ep69':[(23.06,28.24),(6.54,23.04),(28.74,49.98)],
'gs_ep70':[(24.94,30.06),(5.04,24.92),(30.08,41.86)],'gs_ep71':[(23.2,28.0),(0,6.04),(11.18,22.56),(28.08,45.42)],'gs_ep72':[(21.14,25.06),(5.06,20.72),(25.66,41.68)],
'gs_ep73':[(24.46,30.32),(5.66,24.08),(30.34,36.72)],'gs_ep74':[(20.06,24.08),(5.78,19.64),(24.6,44.42)],'gs_ep75':[(22.36,29.48),(4.44,21.78),(30.02,40.06)],
'gs_ep76':[(33.76,38.02),(6.02,33.28),(38.62,44.0)],'gs_ep77':[(20.74,23.4),(6.84,20.36),(23.78,38.94)],'gs_ep78':[(26.96,32.2),(5.66,26.92),(32.68,42.24)],
'b2_15_ella':[(9.42,14.78),(0,8.9),(15.18,29.82)],'b2_16_minuet':[(18.02,24.14),(0,18.0),(24.16,30.32)],'b2_17_jitterbug':[(15.14,20.0),(0,14.66),(20.04,34.0)],
'b2_18_lambada-case':[(17.46,22.5),(3.66,17.44),(22.52,31.34)],'b2_19_stompin-savoy':[(25.32,28.0),(0,24.98)],'b2_20_brazilian-zouk':[(6.82,12.94),(0,3.32),(13.4,32.02)],
'mh55':[(24.72,32.5),(4.5,24.2),(32.78,49.22)],'mh60':[(30.66,34.44),(3.84,30.36),(34.82,40.8)]}
SR=48000;rg=np.random.default_rng(3)
def whoosh(d=.42):
    n=int(d*SR);x=rg.normal(0,1,n);k=lambda a,m:np.convolve(a,np.ones(m)/m,'same');y=k(x,8)-k(x,60);t=np.linspace(0,1,n);y*=np.where(t<.65,(t/.65)**2,((1-t)/.35));return (y/np.abs(y).max()*.22)[:,None]
def go(k):
    import cv2
    f=f'src/{k}.mp4';D=float(sp.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
    a=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
    fr=lambda t:round(t*30)/30
    sg=[(fr(max(0,x-.12)),fr(min(D,y+.12))) for x,y in S[k]];sg[-1]=(sg[-1][0],fr(min(D,sg[-1][1]+(.5 if D-sg[-1][1]<3 else .14))))
    out=[];n=int(.03*SR);marks=[];pos=0
    for x,y in sg:
        p=a[int(round(x*SR)):int(round(y*SR))].copy();e=np.linspace(0,1,n)[:,None];p[:n]*=e;p[-n:]*=e[::-1];out.append(p);pos+=len(p);marks.append(pos)
    o=np.concatenate(out);w=whoosh()
    for m in marks[:-1]:s=m-int(.27*SR);o[s:s+len(w)]+=w[:len(o)-s]
    q=int(.25*SR);o[-q:]*=np.linspace(1,0,q)[:,None]
    g=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f,'-vf','fps=30,scale=36:64','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout,np.uint8).reshape(-1,64*36).astype(int)
    d=np.abs(np.diff(g,axis=0)).mean(1);cuts=[(i+1)/30 for i in range(len(d)) if d[i]>18]
    vs=[]
    for x,y in sg:
        c=[t for t in cuts if x<t<=x+.5];e=[t for t in cuts if y-.4<=t<y];vs.append((c[-1] if c else x,e[0] if e else y))
    inp=[]
    for (vx,vy) in vs:inp+=['-ss',f'{max(0,vx-.005):.4f}','-t',f'{vy-vx:.4f}','-i',f]
    N=len(sg)
    fc=''.join(f'[{i}:v]fps=30,setpts=PTS-STARTPTS,tpad=start_mode=clone:start_duration={vx-x:.4f}:stop_mode=clone:stop_duration={y-vy:.4f}[v{i}];' for i,((x,y),(vx,vy)) in enumerate(zip(sg,vs)))+''.join(f'[v{i}]' for i in range(len(sg)))+f'concat=n={len(sg)}:v=1[v]'
    # 接點閃白，遮掉跳接
    exp='+'.join(f'between(t,{m/SR:.3f},{m/SR+.1:.3f})' for m in marks[:-1]);fc+=f";[v]eq=brightness='0.28*({exp})':eval=frame[z]"
    os.makedirs('out',exist_ok=True)
    sp.run(['ffmpeg','-v','error','-y',*inp,'-f','f32le','-ar',str(SR),'-ac','2','-i','-','-filter_complex',fc+f';[{N}:a]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]','-map','[z]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-maxrate','5M','-bufsize','10M','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','160k','-movflags','+faststart',f'out/{k}_t.mp4'],input=o.astype(np.float32).tobytes(),check=True)
    b=f'out/{k}_t.mp4';print(k,round(D,1),'->',round(len(o)/SR,1),os.path.getsize(b)//1000,'KB',flush=True)
if __name__=='__main__':
    for k in (sys.argv[1:] or [k for k in S if S[k]]):go(k)
