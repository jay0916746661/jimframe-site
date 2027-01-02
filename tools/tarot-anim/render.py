import sys,json,importlib,numpy as np,subprocess
from multiprocessing import Pool
ep=sys.argv[1];M=importlib.import_module(ep);J=json.load(open(f'work/{ep}.json'));M.SC=[(s[0],J['dur'][i],*s[2:]) for i,s in enumerate(M.SC)];C=np.array(J['cuts']);n=round(C[-1]*30)
def fr(i): T=i/30+1e-4;k=min(9,int(np.searchsorted(C,T,'right')-1));return np.clip(M.draw(k,T-C[k]),0,255).astype('u1')
def part(a):
    i,x,y=a;P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p',f'work/{ep}_{i}.mp4'],stdin=subprocess.PIPE)
    for q in range(x,y): P.stdin.write(fr(q).tobytes())
    P.stdin.close();P.wait()
if __name__=='__main__':
    import os,cv2;cv2.setNumThreads(1);w=os.cpu_count();e=np.linspace(0,n,w+1).astype(int)
    with Pool(w) as p: p.map(part,[(i,e[i],e[i+1]) for i in range(w)])
    open(f'work/{ep}.txt','w').write(''.join(f"file '{ep}_{i}.mp4'\n" for i in range(w)));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'work/{ep}.txt','-c','copy',f'work/{ep}.mp4'],check=True);print(n,'格')
