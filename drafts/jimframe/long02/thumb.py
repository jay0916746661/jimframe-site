from story import *
import cairocffi as cairo
F=np.zeros((H,W,4),np.uint8);im=ph('ur/0',1240,1080,1.0,.5,.62);F[:,680:]=move(im,1240,H,1/1.14,im.shape[1]/2,im.shape[0]/2)
g=C(F);q=cairo.LinearGradient(680,0,1200,0);q.add_color_stop_rgba(0,*INK,1);q.add_color_stop_rgba(1,*INK,0);g.rect(0,0,681,H,INK);g.c.rectangle(680,0,520,H);g.c.set_source(q);g.c.fill()
g.tx('相機太重',70,280,190,CRM,BK);g.tx('他乾脆',70,500,150,CRM,BK);g.rect(56,570,1000,310,GD,1,20);g.tx('自己做一台',90,790,176,INK,BK,mw=930);g.tx('約 1913 年',74,1000,70,GD,BK)
cv2.imwrite('thumb.jpg',cv2.resize(F[:,:,:3],(1280,720),interpolation=cv2.INTER_AREA),[1,92])
