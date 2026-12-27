import sys,librosa,numpy as np,soundfile as sf,subprocess as sp,pyloudnorm as L
from scipy.ndimage import gaussian_filter1d as gf
def fit(f,du,hold=1.2,at=None):
    y,sr=librosa.load(f,sr=44100,mono=False);y=y.T;m=y.mean(1);e=np.abs(m);on=np.argmax(e>.03);y=y[max(0,on-900):];m=y.mean(1)
    t,b=librosa.beat.beat_track(y=m,sr=sr,units='samples');r=librosa.feature.rms(y=m,frame_length=4096,hop_length=1024)[0]
    end=len(r)-np.argmax(r[::-1]>r.max()*.05);end=end*1024;want=int((du-.15)*sr)
    print('曲長',end/sr,'要',du)
    over=end-want
    if over>0:  # 拿掉整數小節
        per=np.median(np.diff(b));n=int(np.ceil(over/per/4))*4 if over>per else 0
        c=librosa.feature.chroma_cqt(y=m,sr=sr,hop_length=512)
        best=min((( np.linalg.norm(c[:,b[i]//512:b[i]//512+90]-c[:,b[i+n]//512:b[i+n]//512+90])+abs(b[i]/sr-(at or du*.5))*.15,i) for i in range(8,len(b)-n-12)))[1] if n else 0
        if n:
            i,j=b[best],b[best+n];x=1300;w=np.linspace(0,1,x)[:,None];y=np.vstack([y[:i],y[i:i+x]*(1-w)+y[j:j+x]*w,y[j+x:]]);print('接點',i/sr,'拿掉',(j-i)/sr)
    o=np.zeros((int(du*sr),2));k=min(len(o),len(y));o[:k]=y[:k];f_=int(.5*sr);o[-f_:]*=np.linspace(1,0,f_)[:,None];return o
def mix(voice,music,video,out,sfx=None,under=-34,gap=-21):
    sr=44100;v,_=sf.read(voice);du=float(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',video]));n=int(du*sr);v=np.pad(v,((0,max(0,n-len(v))),(0,0)))[:n]
    M=L.Meter(sr);v=L.normalize.loudness(v,M.integrated_loudness(v),-14.5);m=fit(music,du);m=L.normalize.loudness(m,M.integrated_loudness(m),gap)
    e=np.sqrt(gf((v.mean(1)**2)[::100],8));sp_=(e>.02).astype(float);k=np.ones(35);sp_=np.minimum(1,np.convolve(sp_,k,'same'));g=1-gf(sp_,55)*(1-10**((under-gap)/20));g=np.repeat(g,100)[:n];g=np.pad(g,(0,n-len(g)),mode='edge')
    x=v+m*g[:,None]+(sfx[:n] if sfx is not None else 0);pk=np.abs(x).max();x=x*min(1,10**((-14.5-M.integrated_loudness(x))/20));x=np.tanh(x*1.0/.97)*.97 if np.abs(x).max()>.97 else x
    sf.write('/tmp/ace/mx.wav',x,sr);sp.run(['ffmpeg','-v','error','-y','-i',video,'-i','/tmp/ace/mx.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',str(du),out],check=True);print(out,'LUFS',round(M.integrated_loudness(x),1),'peak',round(np.abs(x).max(),2),'人聲下音樂',round(20*np.log10(np.sqrt(((m*g[:,None])[5*sr:12*sr]**2).mean())),1),'人聲',round(20*np.log10(np.sqrt((v[5*sr:12*sr]**2).mean())),1))
