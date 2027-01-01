import sys,os,json,time,numpy as np,torch,soundfile as sf,opencc
torch.set_grad_enabled(False);H=os.path.dirname(os.path.abspath(__file__));c=json.load(open(H+"/cast.json"))[sys.argv[1]]
from voxcpm import VoxCPM
S=opencc.OpenCC("t2s").convert;m=VoxCPM.from_pretrained("openbmb/VoxCPM2",load_denoiser=False,optimize=False,device="cpu");sr=m.tts_model.sample_rate;O="out";os.makedirs(O,exist_ok=True);n=sys.argv[1];R=[]
def say(t,o,sd,**k):
    t0=time.time();torch.manual_seed(sd);y=m.generate(text=t,cfg_value=2.0,inference_timesteps=16,**k);sf.write(o,np.asarray(y).squeeze(),sr,subtype="PCM_24");print(o,round(len(y)/sr,1),round(time.time()-t0),flush=True)
a=f"{O}/{n}_anchor.wav";say(f"({c['desc']}){S(c['anchor'])}",a,c.get("seed",7))
for i,(k,t) in enumerate(c["lines"].items()):
    for q in range(c.get("takes",1)):say(S(t),f"{O}/{n}_{k}_{q}.wav",100+i+1000*q,prompt_wav_path=a,prompt_text=S(c["anchor"]),reference_wav_path=a)
