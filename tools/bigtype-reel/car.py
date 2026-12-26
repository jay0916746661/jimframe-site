"""輪播版（1080×1350）大字色塊：slides(name, 主色, 標籤, [畫面函式])"""
from eps3 import *
import rv
HH=1350;eng.H=HH;rv.H=HH
def body(g,lines,x,y,sz=44,c=CRM,lh=1.5,mw=950):
    for i,l in enumerate(lines):g.tx(l,x,y+i*sz*lh,sz,c,TM,mw=mw)
def foot(g,tag,i,n,c=CRM):
    w=g.tw(tag,AN,32);g.rect(48,48,w+48,58,INK,.72,30);g.tx(tag,72,89,32,CRM,AN)
    if c==CRM:g.rect(1002-n*34,54,n*34+30,42,INK,.55,21)
    for k in range(n):g.rect(1016-(n-k)*34,70,24,10,c,1 if k==i else .35,5)
def cover(k,big,sub,credit,**q):
    def d(F,A):
        paste(F,im(k,W,HH,tint=A,**q),0,0,W,HH,0);g=C(F);g.grad(0,HH,0,HH*.35,.95,0);g.grad(0,0,0,260,.5,0)
        L=big.split('\n');y,sz=title(g,9,big,64,HH-300-(len(L)-1)*200,950,190);g.rect(66,y+44,150,12,A);g.tx(sub,66,y+126,48,CRM,TM,mw=760);g.tx('→',1016,y+130,80,A,BK,al=1);cred(g,credit,HH-36)
    return d
def pic(k,year,big,lines,credit,tint=False,h=640,**q):
    def d(F,A):
        bg(F,INK);paste(F,im(k,W,h,tint=A if tint else None,**q),0,0,W,h,0);g=C(F);g.rect(0,h,W,14,A);y=h+110
        if year:g.tx(year,64,y,88 if lat(year) else 72,A,fam(year));y+=165
        else:y+=85
        y,sz=title(g,9,big,64,y,950,150);body(g,lines,66,y+88);cred(g,credit,h-14)
    return d
def num(n,s,lines):
    def d(F,A):
        bg(F,A);g=C(F);g.rise(n,540,640,470,9,fam=fam(n),c=INK,al=.5,mw=950);g.tx(s,540,780,72,INK,BK,al=.5,mw=950);g.rect(64,860,952,8,INK)
        for i,l in enumerate(lines):g.tx(l,540,960+i*74,48,INK,TM,al=.5,mw=950)
    return d
def last(big,draw,lines,cta):
    def d(F,A):
        bg(F,INK);g=C(F);title(g,9,big,64,280,950,150);draw(g,A);body(g,lines,66,1000,42);g.rect(64,1130,952,140,A,1,16);g.tx(cta,540,1220,54,INK,BK,al=.5,mw=890)
    return d
def slides(name,A,tag,S):
    for i,s in enumerate(S):
        F=np.zeros((HH,W,4),np.uint8);s(F,A);foot(C(F),tag,i,len(S),INK if s.__qualname__.startswith('num') else CRM);G=np.random.default_rng(3).normal(0,3.2,(HH,W,1));cv2.imwrite(f'{name}_{i+1}.jpg',(F[:,:,:3]+G).clip(0,255).astype(np.uint8),[1,93])
def steps(g,A):
    for i,s in enumerate(['Cm7','F7','B♭','E♭','Am7♭5','D7','Gm']):x=64+i*122;y=505+i*62;g.rect(x,y,220,60,[A,CRM][i%2],1,8);g.tx(s,x+14,y+46,44,INK,'DejaVu Sans',mw=190)
if __name__=='__main__':
    slides('car_ep77',hx('#D9772B'),'JAZZ 101',[cover('evans','人人會彈\n的法國歌','AUTUMN LEAVES 的身世','Bill Evans｜公有領域',fx=.45,fy=.3),
    pic('kosma','1946','原名「枯葉」',['旋律是 Joseph Kosma 寫的','法國電影《Les Portes de la nuit》用了它','後來 Johnny Mercer 替它寫英文歌詞'],'Joseph Kosma｜Fortepan／Szalay Zoltán｜CC BY-SA 3.0',h=700,fx=.5,fy=.3),
    num('NO.1','1955，美國排行榜',['Roger Williams 的鋼琴版','一首法國歌，變成美國冠軍曲']),
    last('爵士樂手\n為什麼愛它',steps,['和弦一圈一圈往下走，很好即興','1959 年 Bill Evans 三重奏的版本，至今是經典'],'你聽過哪個版本？留言告訴我')])
