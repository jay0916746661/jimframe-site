import importlib,sys
from kit2 import *
import ep6,ep7,ep8,ep5,ep4
def cov(n,l1,l2,cards,col=RED):
    f=BG.copy()
    for a in cards: put(f,*a)
    f[250:620]=f[250:620]*.0+BG[250:620]
    text(f,l1,W/2,360,T1(128 if len(l1)<=7 else 112),INK,1);text(f,l2,W/2,510,T1(128 if len(l2)<=7 else 112),col,1)
    cv2.imwrite(f'out/cover_{n}.jpg',np.clip(f,0,255).astype('u1')[...,::-1],[1,92])
CY2=1160
def fr(ep,k,q,y0=150,y1=1430):
    M=importlib.import_module(ep);im=np.clip(M.draw(k,M.SC[k][1]*q),0,255)[y0:y1,40:1040];return frame_png(im)
def frame_png(im):
    a=np.asarray(im,'f4');h,w=a.shape[:2];p=np.ones((h+28,w+28,3),'f4')*np.array(PAPER,'f4');p[14:-14,14:-14]=a;return p
D=e1.Fig if 0 else None
try:
    cov('ep4','倒吊人','被轉了過來',[(frame_card(man(0)),285,CY2,.50,-3),(R12,800,CY2,.56,2)])
    cov('ep5','兩張牌','換過位置',[(R8,285,CY2,.55,-3),(R11,795,CY2,.55,3)])
    cov('ep6','這是老虎','還是小狗？',[(frame_card(ep6.antique(0)),285,CY2,.52,-3),(rgba(ink('T00-Fool')),800,CY2,.56,3)])
    cov('ep7','這張塔羅牌','少了一號',[(frame_card(P9[176:1280,98:912]),540,CY2+20,.86,-2)])
    cov('ep8','皇帝牌裡','藏了四隻羊',[(ep8.R,540,CY2+30,.74,2)])
    cov('ep1','塔羅牌以前','不是算命用的',[(frame_card(P5[160:1290,170:880]) if 'P5' in globals() else frame_card(e1.P5[160:1290,170:880]),300,CY2,.56,-4),(frame_card(e1.P13[160:1290,170:880]),790,CY2,.56,4)])
    cov('ep3','畫了整副牌','名字卻被漏掉',[(rgba(ink('S03-3-of-Swords')),540,CY2+40,.70,-3)])
except Exception as x: import traceback;traceback.print_exc()
c=[cv2.resize(cv2.imread(f'out/cover_ep{i}.jpg'),(270,480)) for i in(1,3,4,5,6,7,8)];cv2.imwrite('covers.jpg',np.hstack(c))
