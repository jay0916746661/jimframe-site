"""第 4 段：差一點就不存在"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from film import *; import part,subs,json
from s3 import hero,A,C,D
CH=[('宇宙最初的百萬分之幾秒','The first few millionths of a second.'),('還沒有質子','No protons yet.'),('那時候，比太陽中心','Far hotter than the core of the Sun,'),('還要熱上幾十萬倍','by hundreds of thousands of times.'),
('夸克到處亂跑','Quarks fly everywhere.'),('剛要抱在一起，就被撞開','They try to join, and get knocked apart.'),('宇宙一邊變大，一邊變冷','The universe grows, and cools.'),('等到夠冷了','Cool enough at last,'),('三個夸克抱在一起，沒有再分開','three quarks hold on, and never let go.'),
('我們的主角，就在這時候誕生','Our hero is born.'),('可是，它差一點就不在了','But it almost did not survive.'),('那時候有物質，也有反物質','There was matter, and antimatter.'),('兩個碰在一起就會消失，變成光','When they meet, both vanish into light.'),
('大約每十幾億對碰完','For every billion-odd pairs,'),('才多出一個物質','one bit of matter was left over.'),('你、我、所有的星星','You, me, every star:'),('都是那多出來的一點點','we are that tiny leftover.'),('為什麼會多出來？','Why was there any extra?'),('到今天還不知道','Nobody knows yet.'),('主角活下來了','Our hero made it.'),('但是，它到底是什麼做的？','But what is it made of?')]
DUR=42.6
def build(mode):
    s=Film(mode); V=s.V; W,H=s.W,s.H; w=json.load(open(A+'/tts/w4.json')); s.subs=subs.align(w,CH,DUR); T0=[x[0] for x in s.subs]; at=lambda k:T0[k]
    soup=part.Soup(W,H,520,2)
    s.shot(0,s.fn(lambda s,t,T:soup.draw(t+1,.85,1.0+.12*t)),[('最初的','zh',120,'w'),('百萬分之幾秒','zh',150,'a')],'','示意動畫')
    s.shot(at(2),s.clip(D+'/s6_phoenix_prominence_video.mp4',50,1.5,(1.02,1.12),.5,.5),[('幾十萬倍熱','zh',180,'w')],'NASA / SDO','示意：用太陽代表高溫',delay=1.3)
    s.shot(at(4),s.fn(lambda s,t,T:soup.draw(t+20,1.5,1.9+.15*t,trail=6,dens=.55)),[('抱不住','zh',220,'w')],'','示意動畫',delay=1.9)
    s.shot(at(6),s.fn(lambda s,t,T:soup.draw(40+2.2*(1-math.exp(-t*.9)),1.0,1.5-.62*ease(t/T),cool=ease(t/T),trail=3,dens=1-.55*ease(t/T))),[('變大，變冷','zh',180,'w')],'','示意動畫')
    s.shot(at(7),s.fn(lambda s,t,T:part.trio(W,H,t+3,ease((t-.5)/1.5),1.0,2.4,.5 if V else .63,.40 if V else .44,1.0,.55)),[('抱住了','zh',240,'a')],'','示意動畫，顏色代表三種夸克',delay=1.7)
    s.shot(at(9),s.fn(hero),[('質子誕生','zh',210,'w')],'','示意動畫',scrim=False,delay=.4)
    s.shot(at(10),s.fn(lambda s,t,T:hero(s,t+1,T)*(1 if t<.55 else max(.0,.55+.45*math.sin(t*31)*math.sin(t*47))*(1 if t<1.5 else .16))),[('差一點','zh',260,'a')],'','',scrim=False,delay=.5)
    s.shot(at(11),s.still(C+'/bubble/5.jpg',(1.42,1.62) if V else (1.9,2.05),(.93,.5) if V else (.985,.36),(.93,.42) if V else (.985,.30),mono=1,gain=.95),[('物質','zh',150,'w'),('反物質','zh',150,'a')],'美國能源部，公有領域','真實照片：反質子撞上質子')
    s.shot(at(13),s.frames(A+('/bl/e4/*.jpg' if V else '/bl/e4h/*.jpg'),0,7.0/max(3,at(15)-at(13)+.2)*.98,gain=1.08),[('只多出一個','zh',190,'a')],'','3D 示意動畫，比例簡化',delay=at(14)-at(13)+.3)
    s.shot(at(15),s.still(D+'/s2_hubble_deep_field.jpg',(1.0,1.35),(.5,.5),(.42,.60),gain=1.12),[('你、我','zh',170,'w'),('所有的星星','zh',170,'w')],'NASA / ESA / Hubble','哈伯深空影像')
    s.shot(at(17),s.still(C+'/lhc/0.jpg',(1.02,1.16),(.35,.5) if V else (.5,.55),(.45,.5),mono=.25,gain=.9),[('為什麼？','zh',230,'a'),('到今天還不知道','zh',110,'w')],'Maximilien Brice / CERN，CC BY-SA 3.0','CERN 的對撞機隧道')
    s.shot(at(19),s.fn(lambda s,t,T:part.trio(W,H,t+9,1,.55+1.5*ease(t/T)**2,2.6,.5 if V else .60,.40 if V else .43,1.0,.8)),[('它是什麼做的？','zh',140,'w')],'','示意動畫',delay=at(20)-at(19)+.2)
    return s
if __name__=='__main__':
    m,what,dst=sys.argv[1:4]; s=build(m); st=[x['t'] for x in s.shots]+[DUR]
    if what=='sheet': s.sheet([st[i]+(st[i+1]-st[i])*.82 for i in range(len(st)-1)],DUR,dst,560 if m=='V' else 420)
    else: s.render(dst,DUR)
