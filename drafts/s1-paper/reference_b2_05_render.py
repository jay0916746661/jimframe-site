import math, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS=1080,1920,30
T=[0.0,2.8,6.3,8.3,10.7,12.7,14.9,17.3,19.9,21.9]; DUR=25.5
LINES=[('搖擺之王，在 Savoy 輸了。','The King of Swing lost at the Savoy.',['輸了']),
('1937年5月11日，紐約 Harlem。','May 11, 1937, Harlem, New York.',['1937年5月11日']),
('Benny Goodman 樂團來挑戰。',"Benny Goodman's band came to challenge.",['Benny Goodman']),
('對手是 Savoy 的當家樂團。',"The opponent: the Savoy's house band.",['當家樂團']),
('領隊是鼓手 Chick Webb。','Led by drummer Chick Webb.',['Chick Webb']),
('將近5000人擠進舞廳。','Nearly 5,000 people packed inside.',['5000人']),
('門外還有好幾千人進不去。','Thousands more were stuck outside.',['好幾千人']),
('沒有評審，只看觀眾的掌聲。',"No judges, just the crowd's applause.",['掌聲']),
('最後，Chick Webb 贏了。','In the end, Chick Webb won.',['贏了']),
('你覺得主場優勢有多大？','How big do you think home advantage was?',['主場優勢'])]
OR=(255,122,26);NV=(20,33,61);TL=(15,139,141);CO=(232,71,47);IK=(22,22,26);PU=(91,42,134);PA=(251,246,238);WH=(255,255,255);GD=(255,200,90)
BG=[OR,NV,TL,CO,IK,OR,PU,NV,OR,TL]; LIGHT=[True,False,False,False,False,True,False,False,True,False]
CIRC=[NV,TL,NV,IK,(60,60,70),NV,(60,30,90),(40,60,100),NV,NV]
SANS='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'; BLK='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
SER='/usr/share/fonts/opentype/noto/NotoSerifCJK-Black.ttc'
IT='/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf'
_f={}
def font(p,s):
    k=(p,s)
    if k not in _f:
        try: _f[k]=ImageFont.truetype(p,s,index=3) if p.endswith('.ttc') else ImageFont.truetype(p,s)
        except Exception: _f[k]=ImageFont.truetype(p,s)
    return _f[k]
def cl(x,a=0.,b=1.): return max(a,min(b,x))
def pr(t,a,b): return cl((t-a)/(b-a)) if b>a else float(t>=a)
def eo(x): return 1-(1-x)**3
def eio(x): return 4*x**3 if x<.5 else 1-(-2*x+2)**3/2
def back(x,s=1.7):
    x=x-1; return x*x*((s+1)*x+s)+1
def lerp(a,b,x): return a+(b-a)*x
def solid(c): return Image.new('RGBA',(W,H),c+(255,))
def tlayer(txt,f,fill,stroke=0,sf=(0,0,0)):
    b=f.getbbox(txt,stroke_width=stroke)
    im=Image.new('RGBA',(b[2]-b[0]+24,b[3]-b[1]+24),(0,0,0,0))
    ImageDraw.Draw(im).text((12-b[0],12-b[1]),txt,font=f,fill=fill,stroke_width=stroke,stroke_fill=sf); return im
_tc={}
def TL_(txt,p,s,fill,stroke=0,sf=(0,0,0)):
    k=(txt,p,s,fill,stroke,sf)
    if k not in _tc: _tc[k]=tlayer(txt,font(p,s),fill,stroke,sf)
    return _tc[k]
def place(base,im,cx,cy,sc=1.,rot=0.,al=1.):
    if sc<=.01 or al<=.01: return
    if abs(sc-1)>1e-3: im=im.resize((max(1,int(im.width*sc)),max(1,int(im.height*sc))),Image.BILINEAR)
    if abs(rot)>.05: im=im.rotate(rot,Image.BILINEAR,expand=True)
    if al<.999:
        a=im.getchannel('A').point(lambda v:int(v*al)); im=im.copy(); im.putalpha(a)
    base.alpha_composite(im,(int(cx-im.width/2),int(cy-im.height/2)))
def reveal(base,im,cx,cy,p):
    if p<=0: return
    w=int(im.width*p)
    if w<=0: return
    part=im.crop((0,0,w,im.height))
    if p<1:
        a=np.array(part.getchannel('A'),dtype=np.float32); fe=min(50,w); a[:,w-fe:]*=np.linspace(1,0,fe)[None,:]
        part.putalpha(Image.fromarray(a.astype(np.uint8)))
    base.alpha_composite(part,(int(cx-im.width//2),int(cy-im.height//2)))
def disc(base,cx,cy,r,col,a=255):
    if r<=0: return
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(lay).ellipse((cx-r,cy-r,cx+r,cy+r),fill=col+(a,)); base.alpha_composite(lay)
_card={}
def paper(w,h,col=PA,rad=26):
    k=(w,h,col)
    if k not in _card:
        c=Image.new('RGBA',(w,h),(0,0,0,0)); ImageDraw.Draw(c).rounded_rectangle((0,0,w-1,h-1),rad,fill=col+(255,))
        sh=Image.new('RGBA',(w+120,h+120),(0,0,0,0))
        m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),rad,fill=120)
        sh.paste((0,0,0,255),(60,76),m); sh=sh.filter(ImageFilter.GaussianBlur(20)); sh.alpha_composite(c,(60,60)); _card[k]=sh
    return _card[k]
def vinyl(base,cx,cy,r,col,lab=None,rot=0):
    disc(base,cx,cy,r,col)
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    for k in range(1,9):
        rr=r*(.3+.085*k)
        if rr<r: d.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),outline=(255,255,255,28),width=2)
    base.alpha_composite(lay)
    if lab: disc(base,cx,cy,int(r*.28),lab)
    disc(base,cx,cy,int(r*.04),(0,0,0))
def stamp(base,cx,cy,txt,p,col=CO,size=210):
    if p<=0: return
    s=lerp(2.4,1,eo(p)); f=font(BLK,int(size*.5))
    b=f.getbbox(txt); w=b[2]-b[0]+80; h=b[3]-b[1]+60
    box=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(box)
    d.rounded_rectangle((0,0,w-1,h-1),18,fill=col+(240,)); d.text((w/2,h/2),txt,font=f,fill=WH,anchor='mm')
    place(base,box,cx,cy,s,-7,min(1,p*3))
def wrap(txt,f,mw,d):
    out,cur=[],''
    for ch in txt:
        if d.textlength(cur+ch,font=f)>mw and cur: out.append(cur);cur=ch
        else: cur+=ch
    if cur: out.append(cur)
    return out
def subtitle(base,i,t,light):
    zh,en,hl=LINES[i]; lt=t-T[i]; p=eo(pr(lt,0,.35))
    if p<=0: return
    f=font(SANS,56); lay=Image.new('RGBA',(W,330),(0,0,0,0)); d=ImageDraw.Draw(lay)
    main=IK if light else WH; hc=(150,30,10) if light else GD; st=0 if light else 3
    mark=[False]*len(zh)
    for h in hl:
        k=zh.find(h)
        if k>=0:
            for j in range(k,k+len(h)): mark[j]=True
    y=0;pos=0
    for L in wrap(zh,f,900,d):
        x=(W-d.textlength(L,font=f))/2
        for ch in L:
            c=hc if mark[pos] else main
            d.text((x,y),ch,font=f,fill=c,stroke_width=st,stroke_fill=(0,0,0,200)); x+=d.textlength(ch,font=f); pos+=1
        y+=76
    fe=font(IT,34); ec=(50,40,30) if light else (235,230,222)
    words=en.split(' ');cur='';ls=[]
    for w_ in words:
        n=(cur+' '+w_).strip()
        if d.textlength(n,font=fe)>920 and cur: ls.append(cur);cur=w_
        else: cur=n
    ls.append(cur)
    for L in ls:
        d.text(((W-d.textlength(L,font=fe))/2,y+8),L,font=fe,fill=ec,stroke_width=0 if light else 2,stroke_fill=(0,0,0,150)); y+=44
    a=lay.getchannel('A').point(lambda v:int(v*p)); lay.putalpha(a); base.alpha_composite(lay,(0,int(1405+22*(1-p))))
def chrome(base,light):
    col=(30,26,22,220) if light else (255,255,255,215); d=ImageDraw.Draw(base); f=font(SANS,28)
    d.text((56,104),'● 1937 Savoy Ballroom｜樂團大戰',font=f,fill=col)
    d.text((W-56-d.textlength('Social Dance 101',font=f),104),'Social Dance 101',font=f,fill=col)
    d.line((56,150,W-56,150),fill=col[:3]+(90,),width=2)
rng=random.Random(5)
import os; PH=os.path.join(os.path.dirname(os.path.abspath(__file__)),'ref_photos')+'/'
_pc={}
def photo_card(name,h,m=18):
    k=(name,h)
    if k not in _pc:
        im=Image.open(PH+name+'.jpg').convert('RGB'); w=int(im.width*h/im.height); im=im.resize((w,h),Image.LANCZOS)
        c=Image.new('RGBA',(w+2*m,h+2*m),PA+(255,)); c.paste(im,(m,m))
        sh=Image.new('RGBA',(c.width+120,c.height+120),(0,0,0,0)); mk=Image.new('L',c.size,130); sh.paste((0,0,0,255),(60,76),mk)
        sh=sh.filter(ImageFilter.GaussianBlur(22)); sh.alpha_composite(c,(60,60)); _pc[k]=sh
    return _pc[k]
CREDITS={2:'照片：James J. Kriegsmann｜Benny Goodman, 1942｜公有領域',5:'照片：佚名｜Savoy Ballroom 舞池, 1936, 刊於 Life｜公有領域'}
# ---------- scenes ----------
def s0(t):
    b=solid(OR); lt=t
    p=back(pr(lt,0,.55)); vinyl(b,540,760,int(430*p),NV,OR)
    sh=math.sin(lt*70)*14*max(0,1-pr(lt,.7,1.0)) if lt>.7 else 0
    st=eo(pr(lt,.55,.85)); 
    if st>0: place(b,TL_('輸了',BLK,300,WH,0),540+sh,760,lerp(2.0,1,st),0,min(1,st*2))
    reveal(b,TL_('The King of Swing',IT,76,NV),540,1290,eio(pr(lt,1.1,2.3)))
    return b
def s1(t):
    b=solid(NV); lt=t-T[1]; disc(b,540,820,int(lerp(0,520,eo(pr(lt,0,.5)))),TL)
    y=lerp(-500,760,back(pr(lt,.1,.6))); c=paper(700,820)
    place(b,c,540,y,1,-4)
    if lt>.5:
        yr=int(lerp(1900,1937,eo(pr(lt,.6,1.6)))); 
        place(b,TL_(str(yr),SER,170,NV),540,y-190,1,-4)
        d=int(lerp(1,11,eo(pr(lt,1.0,1.9))))
        place(b,TL_('5月',SANS,60,CO),540-160,y+10,1,-4)
        place(b,TL_(str(d),BLK,260,CO),540+60,y+20,1,-4)
        reveal(b,TL_('Harlem, New York',IT,48,NV),540,y+240,eio(pr(lt,1.8,3.1)))
    return b
def s2(t):
    b=solid(TL); lt=t-T[2]; vinyl(b,540,800,430,NV,TL)
    x=lerp(-700,540,back(pr(lt,0,.5)))
    place(b,photo_card('bg',720),x,740,1,-5)
    place(b,TL_('BENNY GOODMAN',BLK,92,WH,3,NV),540,1160,1,0,eo(pr(lt,.5,.9)))
    reveal(b,TL_('King of Swing',IT,56,GD),540,1262,eio(pr(lt,.9,1.7)))
    return b
def s3(t):
    b=solid(CO); lt=t-T[3]; disc(b,540,820,int(lerp(0,520,eo(pr(lt,0,.4)))),IK)
    xl=lerp(540,250,eio(pr(lt,0,.45))); c=paper(560,420)
    place(b,c,xl,820,.8,-8)
    place(b,TL_('BENNY',BLK,80,NV),xl,780,.8,-8); place(b,TL_('GOODMAN',BLK,80,NV),xl,870,.8,-8)
    xr=lerp(1500,700,back(pr(lt,.3,.85))); c2=paper(620,560)
    place(b,c2,xr,830,1,6)
    place(b,TL_('SAVOY',BLK,120,CO),xr,740,1,6); place(b,TL_('當家樂團',SER,84,NV),xr,860,1,6)
    place(b,TL_('house band',IT,46,NV),xr,950,1,6,eo(pr(lt,.9,1.3)))
    place(b,TL_('VS',BLK,100,WH,4,IK),540,1180,1+.1*math.sin(lt*8),0,eo(pr(lt,.7,1.0)))
    return b
def drum(b,cx,cy,sq=0,col=PA):
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    w=340; hgt=230*(1-.08*sq)
    d.rectangle((cx-w,cy,cx+w,cy+hgt),fill=CO+(255,))
    for k in range(-5,6): d.line((cx+k*60,cy,cx+k*60+ (30 if k%2 else -30),cy+hgt),fill=PA+(180,),width=5)
    d.ellipse((cx-w,cy+hgt-60,cx+w,cy+hgt+60),fill=CO+(255,))
    d.ellipse((cx-w,cy-70,cx+w,cy+70),fill=col+(255,),outline=(200,190,170,255),width=10)
    b.alpha_composite(lay)
def s4(t):
    b=solid(IK); lt=t-T[4]; vinyl(b,540,800,440,(46,46,56),CO)
    p=back(pr(lt,0,.5)); beat=lt%0.5; sq=max(0,1-beat/.12) if lt>.5 else 0
    place(b,Image.new('RGBA',(1,1),(0,0,0,0)),0,0)
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); drum(lay,540,800+int((1-p)*-500),sq); b.alpha_composite(lay)
    # sticks
    if lt>.5:
        d=ImageDraw.Draw(b); a=sq
        for sgn in(-1,1):
            ang=(-28-30*(1-a))*sgn; x0=540+sgn*250; y0=640
            x1=x0+sgn*200*math.cos(math.radians(ang+60))*.5; 
            d.line((x0+sgn*40,y0-170+60*a,x0-sgn*80,y0+10),fill=PA,width=16)
    reveal(b,TL_('CHICK WEBB',BLK,118,WH),540,1180,eio(pr(lt,.5,1.3)))
    place(b,TL_('鼓手',SER,74,GD),540,1290,1,0,eo(pr(lt,1.1,1.5)))
    return b
def dots(b,n,cx,cy,w,h,col,size=11,seed=1):
    r=random.Random(seed); d=ImageDraw.Draw(b)
    for k in range(n):
        x=cx-w/2+r.random()*w; y=cy-h/2+r.random()*h; d.ellipse((x-size,y-size,x+size,y+size),fill=col)
def s5(t):
    b=solid(OR); lt=t-T[5]; vinyl(b,540,800,470,NV,OR) 
    # hall box
    yy=lerp(-500,740,back(pr(lt,0,.5)))
    place(b,photo_card('sv',560),540,yy,1,3)
    n=int(5000*eo(pr(lt,.2,1.7)))
    place(b,TL_(f'{n:,}',BLK,170,WH),540,1190,1,0,eo(pr(lt,.1,.3)))
    place(b,TL_('將近',SANS,56,GD),300,1090,1,0,eo(pr(lt,.2,.5)))
    return b
def s6(t):
    b=solid(PU); lt=t-T[6]; vinyl(b,540,800,470,(70,32,108),GD)
    place(b,paper(520,380,PA),540,800,1)
    d=ImageDraw.Draw(b); r=random.Random(9)
    for k in range(360):
        x=540-340+r.random()*680; y=800-240+r.random()*480
        if abs(x-540)<260 and abs(y-800)<190: continue
        pp=pr(lt,k/360*1.6,k/360*1.6+.4)
        if pp<=0: continue
        sx=x+(-1)*math.copysign(500,x-540)*(1-eo(pp)); 
        d.ellipse((sx-10,y-10,sx+10,y+10),fill=[GD,CO,TL,WH][k%4])
    # inside dots
    r2=random.Random(2)
    for k in range(180):
        x=540-230+r2.random()*460; y=800-170+r2.random()*340; d.ellipse((x-8,y-8,x+8,y+8),fill=[CO,NV,TL][k%3])
    place(b,TL_('SAVOY',BLK,64,NV),540,800,1,0,.9)
    place(b,TL_('門外',SER,130,GD),540,1180,1,0,eo(pr(lt,.5,.9)))
    place(b,TL_('+ 好幾千人',SANS,64,WH),540,1300,1,0,eo(pr(lt,.9,1.3)))
    return b
def s7(t):
    b=solid(NV); lt=t-T[7]
    c=paper(560,300); place(b,c,540,520,1,-3)
    place(b,TL_('評審',SER,150,NV),540,520,1,-3)
    p=eio(pr(lt,.5,.9)); d=ImageDraw.Draw(b)
    if p>0:
        x0,y0,x1,y1=300,620,780,420; d.line((x0,y0,x0+(x1-x0)*p,y0+(y1-y0)*p),fill=CO,width=26)
    # applause rings
    q=pr(lt,1.0,2.6)
    for k in range(5):
        ph=(lt*1.4-k*.25)%1.0
        if lt>1.0: 
            rr=120+ph*420; al=int(190*(1-ph)); lay=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(lay).ellipse((540-rr,1000-rr,540+rr,1000+rr),outline=GD+(al,),width=10); b.alpha_composite(lay)
    disc(b,540,1000,120,GD)
    place(b,TL_('掌聲',BLK,96,NV),540,1000,1+.06*math.sin(lt*14),0,eo(pr(lt,.9,1.2)))
    return b
def s8(t):
    b=solid(OR); lt=t-T[8]; vinyl(b,540,800,470,NV,OR)
    place(b,TL_('CHICK WEBB',BLK,120,WH),540,520,1,0,eo(pr(lt,0,.3)))
    st=pr(lt,.35,.7); sh=math.sin(lt*80)*16*max(0,1-pr(lt,.7,1.1)) if lt>.7 else 0
    stamp(b,540+sh,820,'勝',st,CO,300)
    r=random.Random(6)
    for k in range(60):
        p=pr(lt,.7,2.0); x=r.random()*W; y=-50+ (r.random()*800+900*p)*1.0; 
        if p>0: ImageDraw.Draw(b).ellipse((x-9,y-9,x+9,y+9),fill=[CO,TL,GD,WH][k%4])
    return b
def s9(t):
    b=solid(TL); lt=t-T[9]; vinyl(b,540,760,450,NV,TL)
    place(b,TL_('？',BLK,420,WH),540,740,1+.04*math.sin(lt*6),0,eo(pr(lt,0,.4)))
    for k,(tx,x,y) in enumerate([('主場優勢很大',330,1130),('其實沒差',750,1130)]):
        p=back(pr(lt,.6+k*.3,1.0+k*.3))
        cap=Image.new('RGBA',(400,110),(0,0,0,0)); ImageDraw.Draw(cap).rounded_rectangle((0,0,399,109),55,fill=IK+(255,))
        place(b,cap,x,y,p); place(b,TL_(tx,SANS,44,WH),x,y,p)
    place(b,TL_('@socialdance101',SANS,46,WH),540,1260,1,0,eo(pr(lt,1.8,2.2)))
    return b
SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9]
def render(t):
    t=min(t,DUR-.001)
    i=max(k for k in range(len(T)) if T[k]<=t)
    base=SC[i](t)
    lt=t-T[i]
    if i>0 and lt<.4:
        prev=SC[i-1](T[i]-.001)
        p=eio(lt/.4); r=int(lerp(0,1400,p)); m=Image.new('L',(W,H),0); ImageDraw.Draw(m).ellipse((540-r,960-r,540+r,960+r),fill=255)
        prev.paste(base,(0,0),m); base=prev
    chrome(base,LIGHT[i]); subtitle(base,i,t,LIGHT[i])
    if i in CREDITS:
        ImageDraw.Draw(base).text((56,166),CREDITS[i],font=font(SANS,24),fill=(30,26,22,200) if LIGHT[i] else (235,225,205,200))
    return base.convert('RGB')
if __name__=='__main__':
    a,b_,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
    with open(out,'wb') as f:
        for n in range(a,b_): f.write(render(n/FPS).tobytes())
