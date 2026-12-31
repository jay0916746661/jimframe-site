"""百科全書新版型（2026-12-31 Jim 選定）：產品攝影棚質感。無橘色、無左下大字；每鏡版面不同，顏色只來自物件。"""
from film import *
from film import _fc
BD=(F+'noto/NotoSansCJK-Bold.ttc',3); MD=(F+'noto/NotoSansCJK-Medium.ttc',3); IS=(F+'inter/InterDisplay-SemiBold.otf',0); IM=(F+'inter/Inter-Medium.otf',0)
INK=((92,95,100),(22,23,25)); SIL=((255,255,255),(142,149,158)); GR=(109,113,119); PALE=(170,178,188)
class Film2(Film):
    def __init__(s,mode):
        super().__init__(mode); W,H=s.W,s.H; y,x=np.mgrid[0:H,0:W].astype(np.float32); s.low=(1-.55*np.clip((y-H*.70)/(H*.20),0,1))[...,None]
    def shot(s,t0,f,light=False,over=None,credit='',low=False): s.shots.append(dict(t=t0,f=f,light=light,over=over,credit=credit,low=low))
    def grad(s,im,txt,f,size,cols,x,y,al=1,anchor='mm',track=0):
        """字：上下漸層。anchor 只用 l/m/r + m"""
        if al<=0: return
        k=('G',txt,f,int(size),cols)
        if k not in _fc:
            ft=font(f,size); b=ft.getbbox(txt); w,h=b[2]-b[0]+8,b[3]-b[1]+8; m=Image.new('L',(w,h)); ImageDraw.Draw(m).text((4-b[0],4-b[1]),txt,font=ft,fill=255); a=np.asarray(m).astype(np.float32)/255; u=np.linspace(0,1,h)[:,None,None]; c=(np.array(cols[0])*(1-u)+np.array(cols[1])*u)[...,::-1].astype(np.float32); _fc[k]=(a,np.broadcast_to(c,(h,w,3)))
        a,c=_fc[k]; h,w=a.shape; X=int(x-(w/2 if anchor[0]=='m' else w if anchor[0]=='r' else 0)); Y=int(y-h/2); x0,y0,x1,y1=max(0,X),max(0,Y),min(s.W,X+w),min(s.H,Y+h)
        if x1<=x0 or y1<=y0: return
        A=a[y0-Y:y1-Y,x0-X:x1-X,None]*al; r=im[y0:y1,x0:x1]; r*=1-A; r+=A*c[y0-Y:y1-Y,x0-X:x1-X]
    def title(s,im,q,big,small,light,y=None,size=None,x=None,anchor='mm'):
        V=s.V; u=out(q/.7); v=out((q-.18)/.7); sz=size or (128 if V else 124); y=y or (330 if V else 330); x=x if x is not None else s.W/2; c=INK if light else SIL
        s.grad(im,big,BD,sz,c,x,y+(1-u)*34,min(1,u*1.05),anchor)
        if small: s.grad(im,small,MD,sz*.39,((GR,GR) if light else (PALE,PALE)),x,y+sz*1.02+(1-v)*24,v,anchor)
    def frame(s,t,dur,k):
        i=max(j for j,x in enumerate(s.shots) if x['t']<=t+1e-6); sh=s.shots[i]; e=s.shots[i+1]['t'] if i+1<len(s.shots) else dur; q=t-sh['t']; T=e-sh['t']; im=sh['f'](q,T).copy()
        if sh['low']: im*=s.low
        if i and q<.10: im=im*(1-.30*(1-q/.10)) if not sh['light'] else im
        im+=s.gr[k%6]*.30
        if sh['over']: sh['over'](s,im,q,T)
        ink=(29,29,31) if sh['light'] else (255,255,255); m=64 if s.V else 96
        if sh['credit']: s.text(im,m,(150 if s.V else 56),sh['credit'],MD,26 if s.V else 21,ink,.62*out(q/.4),sh=not sh['light'])
        for a,b,zh,en in s.subs:
            if a<=t<b:
                u=min(1,(t-a)/.12); zs,es=(48,29) if s.V else (44,27); zy,ey=(1544,1620) if s.V else (926,992)
                while font(BD,zs).getlength(zh)>s.W-120: zs-=2
                while font(IM,es).getlength(en)>s.W-120: es-=1
                s.text(im,(s.W-font(BD,zs).getlength(zh))/2,zy,zh,BD,zs,ink,u,sh=not sh['light']); s.text(im,(s.W-font(IM,es).getlength(en))/2,ey,en,IM,es,ink,u*.66,sh=not sh['light'])
        if t>dur-.5: im*=max(0,(dur-t)/.5) if not sh['light'] else 1
        return np.clip(im,0,255).astype(np.uint8)
_masks={}
def tile(s,im,src,x,y,w,h,al=1,z=1,fx=.5,fy=.5,r=44,dy=0):
    """圓角卡片；src＝影像陣列（BGR）或 ((上色),(下色))"""
    if al<=0: return
    y=int(y+dy); k=(w,h,r)
    if k not in _masks: M=Image.new('L',(w*2,h*2)); ImageDraw.Draw(M).rounded_rectangle([0,0,w*2-1,h*2-1],r*2,fill=255); _masks[k]=np.asarray(M.resize((w,h),Image.LANCZOS)).astype(np.float32)[...,None]/255
    if isinstance(src,tuple): u=np.linspace(0,1,h)[:,None,None]; c=np.broadcast_to((np.array(src[0])*(1-u)+np.array(src[1])*u)[...,::-1],(h,w,3))
    else:
        ih,iw=src.shape[:2]; q=max(w/iw,h/ih)*z; vw,vh=w/q,h/q; x0,y0=(iw-vw)*fx,(ih-vh)*fy; c=cv2.warpAffine(src,np.array([[q,0,-x0*q],[0,q,-y0*q]],np.float32),(w,h),flags=cv2.INTER_AREA if q<.8 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    y0,y1=max(0,y),min(s.H,y+h); A=_masks[k][y0-y:y1-y]*al; R=im[y0:y1,x:x+w]; R*=1-A; R+=A*c[y0-y:y1-y]
