"""G03、G16 重做：拿掉所有 3D 人臉，改真照片"""
import sys;sys.path.insert(0,'/tmp/vv')
import jf8
from jf8 import *
RC='Robert Cornelius，1839｜公有領域'
sc=cv2.imread('/tmp/vv/s/sc.jpg');H0,W0=sc.shape[:2]
def crop(a,x0,y0,x1,y1):h,w=a.shape[:2];return a[int(y0*h):int(y1*h),int(x0*w):int(x1*w)]
face=crop(sc,.12,.12,.92,.8)
_h=930;_a=cv2.resize(face,(538,int(face.shape[0]*538/face.shape[1])),interpolation=cv2.INTER_AREA)[:_h]
if _a.shape[0]<_h:_a=cv2.resize(face,(int(face.shape[1]*_h/face.shape[0]),_h),interpolation=cv2.INTER_AREA);_m=(_a.shape[1]-538)//2;_a=_a[:,_m:_m+538]
cv2.imwrite('/tmp/vv/s/twof.jpg',np.hstack([_a[:,::-1],np.full((_h,4,3),(210,232,243),np.uint8),_a]))
def paste(F,im,x,y,a=1.):
    h,w=im.shape[:2];r=F[y:y+h,x:x+w,:3].astype(np.float32);F[y:y+h,x:x+w,:3]=(im*a+r*(1-a)).astype(np.uint8)
def pho(name,hd,box,pts,t0,lab,foot):
    im=crop(cv2.imread(f'/tmp/vv/s/{name}.jpg'),*box);z=755/im.shape[0];w=int(im.shape[1]*z)
    if w>952:z=952/im.shape[1];w=952
    h=int(im.shape[0]*z);im=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA);X=(1080-w)//2;Y=432
    # 平滑曲線
    P=np.array([(X+p[0]*w,Y+p[1]*h) for p in pts],float);Q=[]
    for i in range(len(P)-1):
        a,b,c,d=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
        for u in np.linspace(0,1,14,endpoint=False):Q.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
    Q.append(P[-1])
    def d(F,t,T,A):
        bgi(F,im,name);paste(F,im,X,Y,cl(t/.25));g=C(F);title(g,t+.1,hd,64,390,950,140);n=int(len(Q)*io((t-t0)/1.1))
        if n>1:
            L=[tuple(q) for q in Q[:n]];g.line(L,INK,20,.45);g.line(L,A,11)
        p=ea((t-t0-1.)/.3)
        if lab and p>0:
            tw_=g.tw(lab,BK,64);g.rect(540-tw_/2-26,Y+h-118,tw_+52,92,A,p,14);g.tx(lab,540,Y+h-50,64,INK,BK,al=.5,a=p)
        g.tx(foot,1016,1412,32,CRM,TM,al=1,a=.7,mw=950)
    d.n=1;return d
def pair(F,t,T,A):
    bgi(F,face,'face');p=io((t-3.3)/.4)*(1-io((t-5.9)/.4));q=io((t-6.0)/.4)
    im=cv2.resize(face,(440,int(face.shape[0]*440/face.shape[1])),interpolation=cv2.INTER_AREA)[:610];h=im.shape[0]
    g=C(F);title(g,t+.1,'同一張臉',64,390,950,140)
    for x,k,i in((64,p,im[:,::-1]),(576,q,im)):
        if k>0:g.rect(x-12,500-12,464,h+24,A,k,10)
    for x,i,w in((64,im[:,::-1],1.75),(576,im,.1)):
        a=cl((t-w)/.25)
        if a>0:paste(F,i,x,500,a)
    g=C(F);g.tx('反過來的',284,500+h+72,58,CRM,BK,al=.5,a=ea((t-1.8)/.3));g.tx('正的',796,500+h+72,58,CRM,BK,al=.5,a=ea((t-.2)/.3))
    g.tx('自己比較喜歡',284,470,54,A,BK,al=.5,a=p);g.tx('朋友比較喜歡',796,470,54,A,BK,al=.5,a=q);g.tx('示意：'+RC+'　實驗：Mita 等人，1977',1016,1412,32,CRM,TM,al=1,a=.7,mw=950)
pair.n=1
def dist(g,t,T,A):
    title(g,t+.1,'手機離太近',64,390,950,140);k=io((t-1.2)/2.2);cm=150+(30-150)*k;x0,x1=110,970;x=x0+(cm/150)*(x1-x0);y=640
    g.line([(x0,y),(x1,y)],CRM,6,.35)
    for c in(0,30,60,90,120,150):
        xx=x0+c/150*(x1-x0);g.line([(xx,y-14),(xx,y+14)],CRM,5,.5)
    g.line([(x0,y),(x,y)],A,12);g.dot(x0,y,30,CRM);g.tx('臉',x0,y+82,52,CRM,BK,al=.5)
    g.rect(x-30,y-120,60,112,INK,1,12);g.rect(x-30,y-120,60,112,CRM,1,12);g.rect(x-22,y-108,44,82,INK,.9,5);g.tx(f'{int(round(cm))} 公分',min(max(x,190),880),y-150,72,A,BK,al=.5)
    p=ea((t-4.0)/.3);q=io((t-5.0)/.9);w0=440;g.tx('鼻子看起來的寬度',540,850,50,CRM,BK,al=.5,a=p)
    g.rect(64,890,w0,100,CRM,p,10);g.tx('150 公分拍',84,960,50,INK,BK,a=p);r=ea((t-4.5)/.3);g.rect(64,1015,w0*(1+.3*q),100,A,r,10);g.tx('30 公分拍',84,1085,50,INK,BK,a=r);g.tx('寬 3 成',64+w0*1.3+24,1090,84,A,BK,a=ea((t-6.2)/.3))
    g.tx('Rutgers 與 Stanford，2018，模型估算',1016,1412,32,CRM,TM,al=1,a=.7,mw=950)
G3=[(0,top('sc','自拍怪怪的\n不是你的錯','',RC,(0,.02,1,.72),first=True)),(3.0,top('mir1_1','鏡子裡的你\n左右相反','','Dmartin.photo｜CC BY-SA 4.0',(.27,0,1,1))),(7.05,note('看了幾十年\n早就習慣','',mx=200,y=800)),(10.05,N(big('1977','有人做過實驗',''),'acc')),(12.05,pair),(20.85,note('朋友看到的\n就是那樣','',mx=200,y=800)),(24.15,N(dist)),(32.45,note('手伸遠一點','相信你的朋友',mx=200,y=800)),(37.2,top('twof','鏡子裡的你\n還是照片的你','比較喜歡哪個','左圖為左右翻轉｜'+RC,(0,0,1,1)))]
S1=[(.03,.56),(.13,.3),(.25,.09),(.36,.0),(.54,.0),(.62,.13),(.68,.29),(.745,.47),(.73,.64)]
B1=(.02,.01,.955,.82)
S2=[(.04,.66),(.07,.45),(.15,.22),(.25,.03),(.45,.0),(.66,.02),(.74,.2),(.83,.41),(.88,.53),(.85,.75)]
B2=(.055,.035,.965,.96)
S3=[(.17,.62),(.21,.4),(.24,.24),(.31,.14),(.43,.1),(.58,.11),(.68,.17),(.73,.28),(.77,.45),(.8,.62)]
B3=(.02,.02,.97,.93)
O='十九世紀嬰兒照｜作者不詳｜公有領域'
G16=[(0,top('hid1_0','這張照片裡\n有兩個人','','Rijksmuseum 館藏｜CC0',(.02,.02,.95,.7),first=True)),(3.8,pho('hid1_0','另一個人在這裡',B1,S1,.35,'','Rijksmuseum 館藏｜CC0')),(6.3,note('不是\n靈異照片','',mx=290,y=800)),(8.55,N(big('好幾秒','有時候更久','拍一張照片要等',mx=700),'acc')),(13.2,top('hid1_1','寶寶\n坐不住','大人可以忍住不動','Rijksmuseum 館藏｜CC0',(.08,.1,.92,.68))),(16.25,pho('hid2_1','照相館的辦法',B2,S2,1.2,'大人坐後面',O)),(20.4,pho('hid2_0','用布蓋起來',B3,S3,.4,'偷偷扶著他',O)),(25.05,top('hid2_1','被藏起來的\n媽媽','也可能是爸爸，或保母',O,(.07,.04,.95,.62))),(28.35,pho('hid1_0','看不到她',B1,S1,1.3,'沒有她，就沒有這張',"Rijksmuseum 館藏｜CC0")),(32.45,note('你小時候\n誰幫你拍的？','留言告訴我',mx=230,y=720))]
EP={'g03':(G3,KG3,41.5),'g16':(G16,KG16,36.0)}
if __name__=='__main__':
    k=sys.argv[1];S,Cp,du=EP[k]
    if len(sys.argv)>2:render('jf',A,S,Cp,sys.argv[2],sys.argv[3],'JIMFRAME',du)
    else:render('jf',A,S,Cp,None,None,'JIMFRAME',du,stills=f'st{k}.jpg')
