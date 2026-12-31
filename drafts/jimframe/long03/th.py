import sys;sys.path.insert(0,'/tmp/h');import lf;from lf import *
F=np.zeros((H,W,4),np.uint8);a=cv2.imread('s/rice1.jpg');b=cover(a,1000,1080,.25);F[:,920:,:3]=b;F[:,:920,:3]=(22,18,16);F[:,:,3]=255
x=np.clip((np.arange(W)-920)/320,0,1)[None,:,None];F[:,:,:3]=(F[:,:,:3]*x+np.array([22,18,16])*(1-x)).astype(np.uint8)
g=CK(F);g.tx('以前拍照',80,330,215,CRM,BK);g.rect(66,410,900,300,A_[0],1,20);g.tx('很少人笑',100,632,200,INK,BK) ;g.tx('除了他',84,870,120,CRM,BK);g.tx('1901–1904 年',84,980,60,A_[0],BK)
cv2.imwrite('/tmp/h/thumb.jpg',cv2.resize(F[:,:,:3],(1280,720),interpolation=cv2.INTER_AREA),[1,92])
