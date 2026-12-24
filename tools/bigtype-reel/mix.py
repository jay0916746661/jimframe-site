import json,numpy as np,subprocess as sp,sys
sys.path.insert(0,'.');from mus import T
SR=48000;J=json.load(open('tl.json'));N=int(J['end']*SR);rd=lambda f,ch=2:np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,ch)
st=T(80,0);[st.n(0,0,3,k,84,0) for k in('C3','Bb3','D4','G4')];st.n(1,0,2,'C2',96,0);st.n(9,0,2,59,70,0);st.save('st',{0:0,1:32})
mx=np.zeros((N,2),np.float32);bed=np.zeros((N,2),np.float32);G=np.full(N,.0,np.float32)
def put(b,a,t,g=1):i=int(t*SR);n=min(len(a),N-i);b[i:i+n]+=a[:n]*g
for u in range(12):sp.run(['ffmpeg','-v','error','-y','-i',f'a/{u}.wav','-af','highpass=f=75,acompressor=threshold=-20dB:ratio=2:attack=8:release=120,loudnorm=I=-16:TP=-2','-ar','48000',f'a/{u}_n.wav'])
for k,u,t in J['au']:put(mx,rd(f'a/{u}_n.wav') if k=='v' else rd(f'm/d{u}.wav')*.95,t)
s=rd('m/st.wav')[:int(3.4*SR)].copy();s[-SR:]*=np.linspace(1,0,SR)[:,None]
B={0:'b1',1:'b3',2:'b2',3:'b1',4:'b2',5:'b3',6:'b2',7:'b1',8:'b3',9:'b2',10:'b3',11:'b1'};seg={}
for a,b,k,u in J['tl']:
    if k=='card':put(mx,s,a,.5)
    if k!='d':seg.setdefault(u,[a,b]);seg[u][1]=b
    G[int(a*SR):int(b*SR)]={'card':.26,'s':.085,'d':0}[k]
for u,(a,b) in seg.items():
    x=rd(f'm/{B[u]}.wav');off=int((u*7%30)*SR);x=x[off:off+int((b-a+.6)*SR)].copy();f=int(.8*SR);x[:f]*=np.linspace(0,1,f)[:,None];x[-f:]*=np.linspace(1,0,f)[:,None];put(bed,x,a)
w=int(.5*SR);c=np.cumsum(np.r_[np.zeros(w),G,np.zeros(w)]);G=((c[2*w:]-c[:-2*w])/(2*w))[:N];mx+=bed*G[:,None]
mx[-SR:]*=np.linspace(1,0,SR)[:,None]
sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-af','loudnorm=I=-14:TP=-1.2:LRA=9','-ar','48000','mix.wav'],input=mx.astype(np.float32).tobytes())
