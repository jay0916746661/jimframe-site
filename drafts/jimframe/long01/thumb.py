from story import *
import cairocffi as cairo
F=np.zeros((H,W,4),np.uint8);im=ph('s2_a/1',1080,1080,1.12,.5,.36);F[:,840:]=move(im,1080,H,1/1.14,im.shape[1]/2,im.shape[0]/2)
g=C(F);q=cairo.LinearGradient(840,0,1300,0);q.add_color_stop_rgba(0,*INK,1);q.add_color_stop_rgba(1,*INK,0);g.c.set_source(q)
g.rect(0,0,841,H,INK);g.c.rectangle(840,0,470,H);g.c.set_source(q);g.c.fill()
g.tx('拍這張自拍',70,270,128,CRM,BK);g.tx('他站了',70,480,170,CRM,BK);g.rect(56,560,960,330,GD,1,20);g.tx('10～15 分鐘',90,795,200,INK,BK,mw=890);g.tx('1839 年',74,1000,70,GD,BK)
cv2.imwrite('thumb.jpg',cv2.resize(F[:,:,:3],(1280,720),interpolation=cv2.INTER_AREA),[1,92])
