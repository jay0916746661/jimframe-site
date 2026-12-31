import cv2,numpy as np,onnxruntime as o,sys,os
S=None
def cut(src,dst,crop=None):
    global S
    S=S or o.InferenceSession('/tmp/w/seg/isnet.onnx',providers=['CPUExecutionProvider'])
    g=cv2.imread(src)
    if crop:h,w=g.shape[:2];g=g[int(crop[1]*h):int(crop[3]*h),int(crop[0]*w):int(crop[2]*w)]
    k=min(1,2200/max(g.shape[:2]));g=cv2.resize(g,None,fx=k,fy=k,interpolation=3)
    x=cv2.resize(g,(1024,1024))[:,:,::-1].astype(np.float32)/255-.5
    m=S.run(None,{S.get_inputs()[0].name:x.transpose(2,0,1)[None]})[0][0,0];m=(m-m.min())/(m.max()-m.min())
    m=cv2.resize(m,(g.shape[1],g.shape[0]));m=np.clip((m-.3)/.4,0,1);cv2.imwrite(dst,np.dstack([g,(m*255).astype(np.uint8)]));return dst
if __name__=='__main__':
    import json
    M=json.load(open('/tmp/w/meta.json'));T=[]
    for k in sys.argv[1:]:
        k,_,c=k.partition('@');a,i=k.rsplit('/',1);f=[x for x in M[a] if x['file'].endswith(f'/{i}.jpg')][0]['file'];d='/tmp/w/seg/'+k.replace('/','_')+'.png'
        cut(f,d,tuple(map(float,c.split(','))) if c else None);z=cv2.imread(d,-1);a=z[:,:,3:]/255.;v=(z[:,:,:3]*a+np.array([60,155,217])*(1-a)).astype(np.uint8);s=420/v.shape[0];T.append(cv2.resize(v,None,fx=s,fy=s))
    cv2.imwrite('/tmp/w/seg/chk.jpg',np.hstack(T))
