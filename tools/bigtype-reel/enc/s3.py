"""第 3 段：差點怪到鴿子頭上。python3 s3.py V|L sheet|render out"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from film import *
A=os.environ.get('ENC','/home/claude/enc'); C=A+'/dl/commons/commons-candidates'; D=A+'/real/dl'
SUB=[(0,2.75,'一九六四年，美國新澤西州','New Jersey, 1964.'),(2.75,5.45,'兩個人正在跟一個雜訊過不去','Two men are fighting a noise.'),
(5.45,8.1,'他們叫彭齊亞斯和威爾遜','Their names: Penzias and Wilson.'),(8.1,11.0,'手上有一支很大的號角型天線','Their tool: a giant horn antenna.'),
(11.0,13.1,'天線不管指向天空哪裡','Wherever they point it,'),(13.1,16.2,'都有一個沙沙聲，怎麼樣都消不掉','the same hiss. It will not go away.'),
(16.2,18.3,'他們懷疑過紐約市的干擾','They suspected New York City.'),(18.3,20.4,'也懷疑過天線裡的鴿子','They suspected the pigeons inside.'),
(20.4,22.2,'有一對鴿子住在裡面','A pair had moved in,'),(22.2,23.75,'留下不少糞便','and left plenty of droppings.'),
(23.75,24.85,'鴿子抓走了','Pigeons caught.'),(24.85,26.35,'天線刷乾淨了','Antenna scrubbed.'),(26.35,27.8,'聲音還在','The noise stayed.'),
(27.8,29.05,'後來他們才知道','Only later did they learn'),(29.05,31.6,'那是宇宙剛開始留下的餘溫','it was heat left over from the beginning.'),
(31.6,33.4,'它從四面八方來','It comes from every direction,'),(33.4,36.1,'因為整個宇宙，都曾經那麼熱','because the whole universe was once that hot.'),
(36.1,39.2,'一九七八年，兩個人拿到諾貝爾獎','1978: the two share a Nobel Prize.'),(39.2,40.5,'現在有證據了','Now there was evidence:'),(40.5,43.6,'宇宙真的有過又熱又密的時候','the universe really was once hot and dense.'),
(43.6,45.3,'那在那團火裡','So, somewhere in that fire,'),(45.3,48.4,'我們的主角在哪裡？','where is our hero?')]
rng=np.random.default_rng(1); NZ=rng.normal(0,1,40000)
def dial(s,t,T):
    """天線轉向不同方位，下方雜訊線永遠一樣高"""
    im=np.zeros((s.H,s.W,3),np.float32); im[:]=(20,15,12); L=Image.new('RGB',(s.W,s.H)); d=ImageDraw.Draw(L)
    cx,cy,R=(540,640,400) if s.V else (1370,470,330)
    for r in(R,R*.66,R*.33): d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=(74,70,64),width=2)
    for k in range(72):
        a=k*math.pi/36; r=R-(26 if k%6==0 else 12); d.line([cx+r*math.cos(a),cy+r*math.sin(a),cx+R*math.cos(a),cy+R*math.sin(a)],fill=(130,122,110),width=3 if k%6==0 else 2)
    for w,(x,y) in dict(N=(0,-1),E=(1,0),S=(0,1),W=(-1,0)).items(): ft=font((ANTON,0),46); d.text((cx+x*(R+44),cy+y*(R+44)),w,font=ft,fill=CRM,anchor='mm')
    st=[-90,20,140,250,365]; u=t/T*4; i=min(3,int(u)); a=math.radians(st[i]+(st[i+1]-st[i])*ease((u-i)/.55))
    for j in range(60): b=a+(j-30)/30*.17; q=1-abs(j-30)/30; d.line([cx,cy,cx+R*math.cos(b),cy+R*math.sin(b)],fill=(int(90*q+20),int(44*q+18),int(16*q+12)),width=9)
    d.line([cx,cy,cx+R*math.cos(a),cy+R*math.sin(a)],fill=ACC,width=7); d.ellipse([cx-15,cy-15,cx+15,cy+15],fill=CRM)
    x0,x1,y0=(64,1016,1230) if s.V else (96,900,400); n=(x1-x0)//3; z=NZ[int(t*30)*n%30000:][:n]
    d.line([x0,y0+(110 if s.V else 130),x1,y0+(110 if s.V else 130)],fill=(74,70,64),width=2)
    d.line([(x0+k*3,y0+float(v)*(34 if s.V else 46)) for k,v in enumerate(z)],fill=ACC,width=3)
    x=np.asarray(L).astype(np.float32)[...,::-1]; g=cv2.GaussianBlur(cv2.resize(x,None,fx=.25,fy=.25),(0,0),8); return im+x+cv2.resize(g,(s.W,s.H))*.9
def year(s,t,T):
    """米白紙卡 1978"""
    im=np.zeros((s.H,s.W,3),np.float32); im[:]=(214,232,240); r=(1-out(t/.5)); W,H=s.W,s.H; q=cv2.getTickCount()*0
    sz=560 if s.V else 470; ft=font((ANTON,0),sz); L=Image.new('L',(W,H)); d=ImageDraw.Draw(L); x=W/2; y=H*(.40 if s.V else .36)
    for i,c in enumerate('1978'):
        v=out((t-i*.09)/.45); d.text((x+(i-1.5)*sz*.425*(1+.035*t/T),y+(1-v)*220),c,font=ft,fill=int(255*v),anchor='mm')
    a=(np.asarray(L).astype(np.float32)/255)[...,None]; im=im*(1-a)+a*np.array([22,20,20],np.float32); w=int((W-(128 if s.V else 700))*out((t-.45)/.5)); X=64 if s.V else 350; Y=int(y+sz*.60); im[Y:Y+12,X:X+w]=ACC[::-1]; s.text(im,W/2,Y+(50 if s.V else 36),'諾貝爾物理學獎',BLK,96 if s.V else 74,(22,20,20),out((t-.7)/.4),'ma',False)
    return im
def hero(s,t,T):
    """黑暗裡只剩一顆暖光點"""
    W,H=s.W,s.H; k=4; y,x=np.mgrid[0:H//k,0:W//k].astype(np.float32); cx,cy=W/k*(.5 if s.V else .60),H/k*(.40 if s.V else .42); r=np.hypot(x-cx,y-cy)*k; b=1+.10*math.sin(t*5.2); g=ease(t/.9)
    c=np.exp(-(r/15)**2)*380+np.exp(-(r/52)**1.25)*150*b+90/(1+(r/70)**2)*b+22/(1+(r/330)**2)
    im=c[...,None]*np.array([.20,.52,1.0],np.float32)*g; core=np.exp(-(r/13)**2)[...,None]*np.array([190,230,255],np.float32)*g; return cv2.resize(im+core,(W,H),interpolation=cv2.INTER_CUBIC)
def build(mode):
    s=Film(mode); V=s.V; sky=Sky(D+'/s3_planck_cmb.jpg'); W,H=s.W,s.H
    s.shot(0,s.still(C+'/horn/0.jpg',(1.02,1.16),(.50,.35),(.62,.40),mono=1),[('1964','num',300,'w'),('一個消不掉的雜訊','zh',104,'a')],'NASA，Bammesk 修復，公有領域','')
    s.shot(5.45,s.still(C+'/horn/1.jpg',(1.10,1.02),(.30,.4),(.42,.4),mono=.55,gain=.92),[('彭齊亞斯','zh',150,'w'),('威爾遜','zh',150,'w')],'Fabioj，CC BY-SA 3.0','同一支天線，2007 年拍攝')
    s.shot(11.0,s.fn(dial),[] if V else [('哪裡都有','zh',150,'w')],'','示意動畫',scrim=False)
    s.shot(16.2,s.still(C+'/nyc/2.jpg',(1.05,1.14),(.36,.5),(.44,.5),mono=.35),[('是紐約？','zh',190,'w')],'Roger W，1964 年，CC BY-SA 2.0','')
    s.shot(18.3,s.frames(A+('/bl/e3/*.jpg' if V else '/bl/e3h/*.jpg'),.9,1.05,gain=1.12),[('還是鴿子？','zh',170,'a')],'','3D 示意動畫',pos=(300,250))
    s.shot(23.75,s.still(A+f'/out/empty_{"v" if V else "l"}.png',(1.0,1.22),(.5,.42),(.5,.36),gain=1.1),[('聲音還在','zh',210,'a')],'','3D 示意動畫',delay=2.55)
    s.shot(27.8,s.fn(lambda s,t,T:sky.ball(W,H,(430 if V else 400)*(1+.10*t/T),-.5+t*.16,.5 if V else .68,.38 if V else .44)),[('宇宙的餘溫','zh',180,'w')],'ESA / Planck Collaboration','全天微波背景圖',delay=1.3)
    s.shot(31.6,s.fn(lambda s,t,T:sky.inside(W,H,1.0+t*.10,-.15+.05*t,1.75-.16*t/T)*.80),[('四面八方','zh',220,'w')],'ESA / Planck Collaboration','站在裡面往外看')
    s.shot(36.1,s.fn(year),[],'','',scrim=False,grade=False,dark=True)
    s.shot(39.2,s.clip(D+'/s1_sun_flare_video.mp4',8,1.6,(1.0,1.12),.5,.5),[('又熱，又密','zh',200,'w')],'NASA / SDO','示意：用太陽代表高溫')
    s.shot(43.6,s.fn(hero),[('主角在哪裡？','zh',160,'w')],'','示意動畫',delay=1.6,scrim=False)
    s.subs=SUB; return s
DUR=48.6
if __name__=='__main__':
    m,what,dst=sys.argv[1:4]; s=build(m)
    if what=='sheet': s.sheet([0,4,7,12.5,15.5,17.5,20.5,23,24.6,27.3,30,33.5,37.8,41.5,47],DUR,dst,560 if m=='V' else 420)
    else: s.render(dst,DUR)
