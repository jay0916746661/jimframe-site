import sys,os,json,time,numpy as np,torch,soundfile as sf,opencc
torch.set_grad_enabled(False);H=os.path.dirname(os.path.abspath(__file__));n=sys.argv[1];c=json.load(open(H+"/cast.json"))[n]
from voxcpm import VoxCPM
S=opencc.OpenCC("t2s").convert;m=VoxCPM.from_pretrained("openbmb/VoxCPM2",load_denoiser=False,optimize=False,device="cpu");sr=m.tts_model.sample_rate;os.makedirs("out",exist_ok=True);a=H+"/../free-tts/refL.wav"
for i,(k,t) in enumerate(c["lines"].items()):
    for q in range(c.get("takes",1)):
        t0=time.time();torch.manual_seed(100+i+1000*q);kw=dict(reference_wav_path=a);x=S(t)
        if c["mode"]!="ref":kw.update(prompt_wav_path=a,prompt_text=S(c["rt"]))
        elif c.get("style"):x=f"({c['style']}){x}"
        y=np.asarray(m.generate(text=x,cfg_value=2.0,inference_timesteps=16,**kw)).squeeze();o=f"out/{n}_{k}_{q}.wav";sf.write(o,y,sr,subtype="PCM_24");print(o,round(len(y)/sr,1),round(time.time()-t0),flush=True)
