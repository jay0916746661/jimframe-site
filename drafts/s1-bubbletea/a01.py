import sys, math, random, os, json
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,'..','s1-paper'))
import reference_b2_05_render as R
from reference_b2_05_render import *
from PIL import Image, ImageDraw, ImageFilter
D=HERE+'/'
GV=D+'fonts/GreatVibes.ttf'; CI=D+'fonts/CormorantIt.ttf'
ep=json.load(open(os.path.join(HERE,'..','..','tools/reel-render/episodes/bubbletea/bt_a01_tech.json'),encoding='utf-8'))
T=[0.0,3.1,10.1,17.0,19.9,22.8,27.4,30.9]; DUR=34.8
R.T=T; R.LINES=[(l['zh'],l['en'],l['hl']) for l in ep['lines']]
BR=(74,46,31); CR=(239,228,204); TEA=(200,120,58); IND=(27,37,86); RED=(168,40,30); INK=(18,18,20); GOLD=(240,179,90); PEARL=(38,24,16)
LIGHT=[False,True,False,False,False,True,False,False]
CRED={'hl_store':'阿道｜翰林茶館傳藝店｜CC BY-SA 4.0','market':'Pbdragonwang｜鴨母寮市場｜CC BY-SA 4.0','pearls':'Sophie｜Tapioca balls｜CC BY 2.0',
'hl_tea':'-Zest｜翰林茶館珍珠奶茶｜CC BY-SA 4.0','csd_store':'Ralff Nestor Nacor｜春水堂創始店（台中）｜CC BY-SA 4.0','csd_tea':'Battlesnake1｜春水堂珍珠奶茶｜CC0','classic':'Oqmilteashop｜Classic bubble tea｜CC BY-SA 3.0'}
_pc={}
def pcard(name,h,m=18,circle=False):
    k=(name,h,circle)
    if k not in _pc:
        im=Image.open(D+'ph/'+name+'.jpg').convert('RGB')
        if circle:
            s=min(im.size); im=im.crop(((im.width-s)//2,(im.height-s)//2,(im.width+s)//2,(im.height+s)//2)).resize((h,h),Image.LANCZOS)
            c=Image.new('RGBA',(h+2*m,h+2*m),(0,0,0,0)); ImageDraw.Draw(c).ellipse((0,0,h+2*m-1,h+2*m-1),fill=PA+(255,))
            mk=Image.new('L',(h,h),0); ImageDraw.Draw(mk).ellipse((0,0,h-1,h-1),fill=255); c.paste(im,(m,m),mk)
        else:
            w=int(im.width*h/im.height); im=im.resize((w,h),Image.LANCZOS)
            c=Image.new('RGBA',(w+2*m,h+2*m),PA+(255,)); c.paste(im,(m,m))
        sh=Image.new('RGBA',(c.width+120,c.height+120),(0,0,0,0)); sh.paste((0,0,0,130),(60,76),c.getchannel('A'))
        sh=sh.filter(ImageFilter.GaussianBlur(22)); sh.alpha_composite(c,(60,60)); _pc[k]=sh
    return _pc[k]
def pill(txt,bg=INK,fg=WH,size=40):
    f=font(SANS,size); b=f.getbbox(txt); w=b[2]-b[0]+70; h=size+44
    im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,w-1,h-1),h//2,fill=bg+(255,)); d.text((w/2,h/2),txt,font=f,fill=fg,anchor='mm'); return im
def script(txt,col,size=110): return TL_(txt,GV,size,col)
def pearls_bg(b,t,col=PEARL,n=26,seed=4):
    r=random.Random(seed); lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    for k in range(n):
        x=r.random()*W; sp=20+r.random()*40; y=(r.random()*H*1.2 - t*sp)%(H+100)-50; s=8+r.random()*16
        d.ellipse((x-s,y-s,x+s,y+s),fill=col+(70,)); d.ellipse((x-s*.45,y-s*.6,x-s*.05,y-s*.2),fill=(255,255,255,40))
    b.alpha_composite(lay)
def bg(col,t,pc=PEARL):
    b=solid(col); pearls_bg(b,t,pc); return b
def circle_draw(b,cx,cy,rx,ry,p,col=RED,w=10):
    if p<=0: return
    d=ImageDraw.Draw(b); n=int(80*p)
    pts=[(cx+rx*math.cos(-1.9+6.6*k/80)*(1+.04*math.sin(k*.4)),cy+ry*math.sin(-1.9+6.6*k/80)) for k in range(n+1)]
    if len(pts)>1: d.line(pts,fill=col,width=w,joint='curve')
def strike(b,x0,y0,x1,y1,p,col=RED,w=22):
    if p<=0: return
    ImageDraw.Draw(b).line((x0,y0,x0+(x1-x0)*p,y0+(y1-y0)*p),fill=col,width=w)
def cup(scale=1.0,fill=0.8,npearl=14,seed=1):
    w,h=int(260*scale),int(420*scale); im=Image.new('RGBA',(w+60,h+160),(0,0,0,0)); d=ImageDraw.Draw(im)
    ox,oy=30,140
    d.line((ox+w*.62,oy-130,ox+w*.5,oy+h*.85),fill=(232,80,60,255),width=int(22*scale))  # straw
    top=[(ox,oy),(ox+w,oy),(ox+w*.86,oy+h),(ox+w*.14,oy+h)]
    d.polygon(top,fill=(255,255,255,90))
    ty=oy+h*(1-fill); d.polygon([(ox+(ty-oy)/h*w*.14,ty),(ox+w-(ty-oy)/h*w*.14,ty),(ox+w*.86,oy+h),(ox+w*.14,oy+h)],fill=(214,170,120,255))
    r=random.Random(seed)
    for k in range(npearl):
        x=ox+w*.2+r.random()*w*.6; y=oy+h*.78+r.random()*h*.17; s=14*scale
        d.ellipse((x-s,y-s,x+s,y+s),fill=PEARL+(255,))
    d.polygon(top,outline=(255,255,255,230),width=int(8*scale)); d.rounded_rectangle((ox-12,oy-14,ox+w+12,oy+6),8,fill=(255,255,255,235))
    return im
# Taiwan outline (approx) lon,lat
TW=[(121.51,25.30),(121.93,25.13),(122.0,24.95),(121.83,24.6),(121.82,24.3),(121.6,23.9),(121.5,23.42),(121.3,22.95),(121.0,22.6),(120.87,21.9),(120.72,22.3),(120.45,22.45),(120.27,22.62),(120.15,22.96),(120.08,23.15),(120.15,23.55),(120.25,23.85),(120.42,24.15),(120.6,24.45),(120.88,24.85),(121.05,25.05),(121.3,25.18)]
def twmap(cx,cy,hgt,col=TEA,outline=BR):
    sc=hgt/3.5
    def P(lo,la): return (cx+(lo-121.0)*sc*0.91,cy-(la-23.6)*sc)
    return [P(*p) for p in TW],P
def draw_tw(b,cx,cy,hgt,col,al=1.0,outline=None):
    pts,P=twmap(cx,cy,hgt); lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    d.polygon(pts,fill=col+(int(255*al),)); 
    if outline: d.line(pts+[pts[0]],fill=outline+(int(255*al),),width=6,joint='curve')
    b.alpha_composite(lay); return P
def credit(b,keys,light):
    if not keys: return
    txt='照片：'+CRED[keys[-1]]+'｜Wikimedia Commons'
    ImageDraw.Draw(b).text((56,166),txt,font=font(SANS,22),fill=(40,30,22,210) if light else (235,225,205,210))
# ---------------- scenes ----------------
def s0(t):
    lt=t; b=bg(BR,t); disc(b,540,760,int(470*back(pr(lt,0,.5))),(98,64,44))
    x1=lerp(-500,300,back(pr(lt,.9,1.4))); x2=lerp(1580,780,back(pr(lt,1.2,1.7)))
    if lt>.9: place(b,pcard('hl_tea',430),x1,820,1,-8)
    if lt>1.2: place(b,pcard('csd_tea',430),x2,820,1,7)
    sh=math.sin(lt*70)*14*max(0,1-pr(lt,.55,.9))
    q=eo(pr(lt,.25,.55)); place(b,TL_('？',BLK,330,GOLD,6,INK),540+sh,lerp(200,560,q) if lt<.9 else lerp(560,420,eo(pr(lt,.9,1.3))),1,0,q)
    place(b,TL_('VS',BLK,110,WH,5,INK),540,860,1+.08*math.sin(lt*9),0,eo(pr(lt,1.7,1.95)))
    reveal(b,script('Who invented it?',CR,104),540,1250,eio(pr(lt,1.2,2.6)))
    return b,[]
def s1(t):
    lt=t-T[1]; b=bg(CR,t,(150,110,80)); disc(b,540,820,int(lerp(0,520,eo(pr(lt,0,.5)))),(226,205,170))
    yr=int(lerp(1950,1986,eo(pr(lt,.2,1.4)))); place(b,TL_(str(yr),SER,190,BR),540,330,1,0,eo(pr(lt,.1,.3)))
    place(b,TL_('台南・翰林茶館的說法',SANS,40,TEA),540,450,1,0,eo(pr(lt,.6,.9)))
    keys=[]
    # store
    if lt<4.8:
        a=pr(lt,2.0,2.6); x=lerp(540,290,eio(a)); y=lerp(lerp(-400,760,back(pr(lt,0,.6))),640,eio(a)); s=lerp(1,.62,eio(a))
        place(b,pcard('hl_store',470),x,y,s,lerp(-3,-8,a)); keys.append('hl_store')
        if lt>2.0:
            x2=lerp(1500,770,back(pr(lt,2.0,2.6))); place(b,pcard('market',330),x2,800,1,6)
            place(b,pill('鴨母寮市場',BR),x2,1000,1,6,eo(pr(lt,2.4,2.8))); keys.append('market')
        if lt>3.4:
            p=back(pr(lt,3.4,3.9)); place(b,pcard('pearls',280,14,True),540,1080,p,0); keys.append('pearls')
            circle_draw(b,540,1080,190,190,eio(pr(lt,3.9,4.6)))
            reveal(b,script('white tapioca',RED,70),820,1210,eio(pr(lt,4.0,4.7)))
    if lt>=4.6:
        p=back(pr(lt,4.6,5.2)); place(b,pcard('hl_tea',640),540,lerp(-500,830,p),1,-3); keys=['hl_tea']
        P=draw_tw(Image.new('RGBA',(1,1)),0,0,1,CR) if False else None
        if lt>5.4:
            mp=back(pr(lt,5.4,5.9)); card=Image.new('RGBA',(260,320),(0,0,0,0)); ImageDraw.Draw(card).rounded_rectangle((0,0,259,319),22,fill=PA+(255,))
            pts,Pf=twmap(130,160,260); d=ImageDraw.Draw(card); d.polygon(pts,fill=TEA+(255,)); x,y=Pf(120.21,22.99); d.ellipse((x-14,y-14,x+14,y+14),fill=RED+(255,),outline=WH+(255,),width=4)
            place(b,card,880,520,mp,6); place(b,pill('台南',RED,WH,34),880,710,mp,6)
    return b,keys
def s2(t):
    lt=t-T[2]; b=bg(IND,t,(10,14,40)); disc(b,540,820,int(lerp(0,520,eo(pr(lt,0,.5)))),(48,58,112))
    yr=int(lerp(1950,1987,eo(pr(lt,.2,1.4)))); place(b,TL_(str(yr),SER,190,GOLD),540,330,1,0,eo(pr(lt,.1,.3)))
    place(b,TL_('台中・春水堂的說法',SANS,40,CR),540,450,1,0,eo(pr(lt,.6,.9)))
    keys=[]
    a=pr(lt,3.2,3.8); x=lerp(lerp(-600,540,back(pr(lt,0,.6))),270,eio(a)); s=lerp(1,.6,eio(a))
    place(b,pcard('csd_store',440),x,lerp(780,600,eio(a)),s,lerp(4,-7,a)); keys.append('csd_store')
    if lt>1.6 and lt<3.4:
        p=back(pr(lt,1.6,2.1)); c=paper(460,300); place(b,c,760,1120,p,5)
        place(b,TL_('20 歲員工',SERIF if False else SER,64,BR),760,1080,p,5); place(b,TL_('林秀慧',BLK,84,RED),760,1170,p,5)
    if lt>3.2:
        p=back(pr(lt,3.2,3.8)); place(b,pcard('csd_tea',600),640,lerp(-500,860,p),1,4); keys.append('csd_tea')
        circle_draw(b,640,1060,170,110,eio(pr(lt,4.2,4.9)),GOLD)
        reveal(b,script('into iced milk tea',GOLD,66),540,1255,eio(pr(lt,4.4,5.4)))
    if lt>5.5:
        mp=back(pr(lt,5.5,6.0)); card=Image.new('RGBA',(260,320),(0,0,0,0)); ImageDraw.Draw(card).rounded_rectangle((0,0,259,319),22,fill=PA+(255,))
        pts,Pf=twmap(130,160,260); d=ImageDraw.Draw(card); d.polygon(pts,fill=TEA+(255,)); x,y=Pf(120.68,24.15); d.ellipse((x-14,y-14,x+14,y+14),fill=RED+(255,),outline=WH+(255,),width=4)
        place(b,card,200,560,mp,-6); place(b,pill('台中',RED,WH,34),200,750,mp,-6)
    return b,keys
def s3(t):
    lt=t-T[3]; b=bg(RED,t,(90,10,8)); disc(b,540,820,int(lerp(0,520,eo(pr(lt,0,.4)))),(130,26,18))
    for k,(nm,yr,x0,x1,rt) in enumerate([('翰林','1986',-400,300,-8),('春水堂','1987',1500,780,7)]):
        x=lerp(x0,x1,back(pr(lt,k*.3,k*.3+.5))); c=paper(400,360); place(b,c,x,760,1,rt)
        place(b,TL_(nm,BLK,96,BR),x,710,1,rt); place(b,TL_(yr,SER,90,TEA),x,830,1,rt)
    sh=math.sin(lt*80)*16*max(0,1-pr(lt,1.2,1.6)) if lt>1.2 else 0
    stamp(b,540+sh,1080,'打官司',pr(lt,.9,1.25),INK,220)
    reveal(b,script('to court',CR,100),540,1270,eio(pr(lt,1.5,2.5)))
    return b,[]
def s4(t):
    lt=t-T[4]; b=bg(INK,t,(60,40,30)); disc(b,540,800,int(lerp(0,500,eo(pr(lt,0,.4)))),(40,40,48))
    for k,(nm,en,x,rt) in enumerate([('專利','patent',320,-6),('商標','trademark',760,5)]):
        y=lerp(-400,800,back(pr(lt,k*.3,k*.3+.5))); place(b,paper(400,330),x,y,1,rt)
        place(b,TL_(nm,SER,120,BR),x,y-20,1,rt); place(b,TL_(en,CI,52,TEA),x,y+90,1,rt)
        strike(b,x-170,y-120,x+170,y+120,eio(pr(lt,.9+k*.35,1.2+k*.35)))
        strike(b,x+170,y-120,x-170,y+120,eio(pr(lt,1.05+k*.35,1.35+k*.35)))
    reveal(b,script('No patent, no trademark',GOLD,80),540,1180,eio(pr(lt,1.6,2.7)))
    return b,[]
def s5(t):
    lt=t-T[5]; b=bg(CR,t,(150,110,80))
    p=eo(pr(lt,0,.6)); P=draw_tw(b,540,830,lerp(300,980,p),TEA,1.0,BR)
    place(b,TL_('1990s',SER,150,BR),540,300,1,0,eo(pr(lt,.2,.5)))
    r=random.Random(11); pts,_=twmap(540,830,980)
    from matplotlib.path import Path as MP
    path=MP(pts); d=ImageDraw.Draw(b); n=0
    for k in range(900):
        x=330+r.random()*420; y=320+r.random()*1020
        if not path.contains_point((x,y)): continue
        n+=1; st=.6+ (n/220)*3.0
        q=pr(lt,st,st+.25)
        if q<=0: continue
        s=12*back(q); d.ellipse((x-s,y-s,x+s,y+s),fill=[PEARL,WH,RED][n%3])
        if n>=220: break
    for nm,lo,la in [('台南',120.21,22.99),('台中',120.68,24.15)]:
        x,y=P(lo,la); d.ellipse((x-20,y-20,x+20,y+20),fill=RED,outline=WH,width=5)
        place(b,pill(nm,INK,WH,30),x-110,y,1,0,eo(pr(lt,.4,.7)))
    place(b,pill('全台灣的茶店',BR,WH,44),540,1270,back(pr(lt,3.4,3.9)))
    return b,[]
def s6(t):
    lt=t-T[6]; b=bg(BR,t); R_=int(lerp(0,430,back(pr(lt,0,.5))))
    disc(b,540,800,R_,(56,96,140))
    if R_>0:
        lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
        for k in range(-3,4): ww=abs(R_*math.cos(k/4*math.pi/2+lt*.6)); d.ellipse((540-ww,800-R_,540+ww,800+R_),outline=(255,255,255,50),width=3)
        for k in range(-2,3): yy=800+k*R_*.38; hw=math.sqrt(max(0,R_**2-(yy-800)**2)); d.line((540-hw,yy,540+hw,yy),fill=(255,255,255,50),width=3)
        b.alpha_composite(lay)
    place(b,pcard('classic',520),540,lerp(-500,800,back(pr(lt,.3,.8))),1,-4)
    for k in range(8):
        ang=k/8*2*math.pi+lt*.8; q=eo(pr(lt,.8+k*.12,1.3+k*.12)); rr=lerp(1200,520,q)
        place(b,cup(.42,seed=k),540+rr*math.cos(ang),800+rr*math.sin(ang)*.9,1,math.degrees(math.sin(ang))*10,q)
    reveal(b,script('went global',GOLD,110),540,1290,eio(pr(lt,1.8,2.9)))
    return b,['classic']
def s7(t):
    lt=t-T[7]; b=bg((120,70,36),t)
    sw=math.sin(lt*2.2)*5
    place(b,pcard('hl_tea',470),300,lerp(-500,700,back(pr(lt,0,.5))),1,-8+sw)
    place(b,pcard('csd_tea',470),780,lerp(-500,700,back(pr(lt,.2,.7))),1,8-sw)
    place(b,TL_('VS',BLK,120,WH,6,INK),540,730,1+.1*math.sin(lt*8),0,eo(pr(lt,.6,.9)))
    for k,(tx,x) in enumerate([('翰林',330),('春水堂',750)]):
        p=back(pr(lt,1.0+k*.3,1.4+k*.3)); place(b,pill(tx,INK,WH,52),x,1130,p)
    place(b,TL_('@bubbletea.origins',SANS,46,WH),540,1260,1,0,eo(pr(lt,2.0,2.4)))
    return b,['hl_tea','csd_tea']
SC=[s0,s1,s2,s3,s4,s5,s6,s7]
def chrome(base,light):
    col=(40,30,22,220) if light else (255,255,255,215); d=ImageDraw.Draw(base); f=font(SANS,28)
    d.text((56,104),'● 珍奶｜誰發明的',font=f,fill=col)
    d.text((W-56-d.textlength('手搖飲的身世',font=f),104),'手搖飲的身世',font=f,fill=col)
    d.line((56,150,W-56,150),fill=col[:3]+(90,),width=2)
def render(t):
    t=min(t,DUR-.001); i=max(k for k in range(len(T)) if T[k]<=t)
    base,keys=SC[i](t); lt=t-T[i]
    if i>0 and lt<.4:
        prev,_=SC[i-1](T[i]-.001); p=eio(lt/.4); r=int(lerp(0,1400,p)); m=Image.new('L',(W,H),0); ImageDraw.Draw(m).ellipse((540-r,960-r,540+r,960+r),fill=255)
        prev.paste(base,(0,0),m); base=prev
    chrome(base,LIGHT[i]); R.subtitle(base,i,t,LIGHT[i]); credit(base,keys,LIGHT[i])
    return base.convert('RGB')
if __name__=='__main__':
    if sys.argv[1]=='thumbs':
        ts=[float(x) for x in sys.argv[2].split(',')]; ims=[render(x).resize((270,480)) for x in ts]
        sheet=Image.new('RGB',(270*8,480*((len(ims)+7)//8))); [sheet.paste(im,((k%8)*270,(k//8)*480)) for k,im in enumerate(ims)]; sheet.save(sys.argv[3])
    else:
        a,b_,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
        with open(out,'wb') as f:
            for n in range(a,b_): f.write(render(n/FPS).tobytes())
