"""第 1、2、6、7、8 段。python3 rest.py <段> V|L sheet|render out"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from film import *; import part,subs,json
from s3 import hero,A,C,D
C2=A+'/dl/c2/commons-candidates'
CH={1:[('你身體裡，有一些東西','Something inside your body'),('已經一百三十八億歲了','is 13.8 billion years old.'),('你喝的水、流的汗，裡面都有氫','The water you drink, your sweat: hydrogen.'),('氫的中心，是一顆質子','At the heart of hydrogen: one proton.'),('宇宙誕生沒多久','Soon after the universe began,'),('這些質子就在了','those protons were already here.'),('那時候沒有星星，沒有地球','No stars. No Earth.'),('也沒有任何人','No one at all.'),('後來，有的質子一直是氫','Some stayed hydrogen.'),('有的被拉進恆星','Some fell into stars'),('擠成了碳，擠成了氧','and were pressed into carbon, into oxygen.'),('恆星死了，它們散進太空','Stars died and scattered them in space.'),('又聚成石頭、海水、葉子','They became stone, sea, leaves.'),('現在，它們聚在你身上','Now they are gathered in you,'),('正在聽這句話','listening to this sentence.'),('所以這部片，只問一個問題','So this film asks one question.'),('一團火，是怎麼一步一步','How did a ball of fire, step by step,'),('變成一個會問問題的人？','become someone who asks questions?'),('我們就跟著一顆質子，從頭走一次','Let us follow one proton, from the start.')],
2:[('一九二七年，比利時有一位神父','Belgium, 1927. A priest'),('叫喬治・勒梅特','named Georges Lemaître.'),('他同時也是物理學家','He was also a physicist.'),('當時很多人相信，宇宙一直都是這個樣子','Many believed the universe never changed,'),('不會變大，也不會變小','never grew, never shrank.'),('勒梅特拿愛因斯坦的方程式來算','Lemaître worked through Einstein’s equations.'),('算出來的宇宙，卻在變大','His universe was growing.'),('兩年後，哈伯公布觀測結果','Two years later, Hubble published:'),('越遠的星系，看起來離開我們越快','the farther the galaxy, the faster it recedes.'),('那就把影片倒著放','So play the film backwards.'),('現在越來越遠，代表以前越來越近','Farther now means closer before.'),('一直倒回去，所有東西都會擠在一起','Rewind far enough, and everything meets.'),('一九三一年，勒梅特把這個想法寫出來','In 1931 he wrote the idea down:'),('宇宙，可能有一個開頭','the universe may have had a beginning.'),('但是，光用算的還不夠','But math alone was not enough.'),('如果真的有過那麼熱的開頭','If it truly began that hot,'),('應該會留下一點餘溫吧？','shouldn’t some warmth remain?')],
6:[('宇宙三分鐘大的時候','When the universe was three minutes old,'),('開始煮第一道菜','it cooked its first dish.'),('質子和中子先兩兩黏住','Protons and neutrons paired up,'),('再一步一步，黏成了氦','then, step by step, made helium.'),('可是宇宙冷得太快','But the universe cooled too fast.'),('大約二十分鐘，火就不夠大了','In about twenty minutes, the fire was too weak.'),('煮出來的東西，用重量算','By weight, the result:'),('大約四分之三是氫','about three quarters hydrogen,'),('四分之一是氦，還有一點點鋰','one quarter helium, a trace of lithium.'),('沒有碳，沒有氧，也沒有鐵','No carbon. No oxygen. No iron.'),('也就是說，做出你的材料，那時候還缺一大半','Most ingredients for you were still missing.'),('我們的主角沒有被選上','Our hero was not picked.'),('它還是孤單一顆','Still alone.'),('旁邊有很多電子飛過，它一個也留不住','Electrons flew by. It could not hold one.'),('因為還是太熱了','Still too hot.'),('這一等，就是三十八萬年','The wait: 380,000 years.'),('等待的時候，先問一個奇怪的問題','While we wait, a strange question.'),('電子，到底長什麼樣子？','What does an electron look like?')],
7:[('一九八九年，日本日立的研究室','Hitachi, Japan, 1989.'),('外村彰的團隊，把電子一顆一顆打出去','Akira Tonomura’s team fired electrons one by one.'),('每一顆打到螢幕上，都只留下一個點','Each one left a single dot.'),('一開始，點的位置看起來很亂','At first the dots looked random.'),('但是累積到幾萬顆','But after tens of thousands,'),('螢幕上出現了一條一條的條紋','stripes appeared.'),('條紋，是波才會有的圖案','Stripes are what waves make.'),('可是電子一次只來一顆','Yet electrons came one at a time.'),('它是跟誰排出來的？','So who were they lining up with?'),('量子力學的回答是：落下來之前','Quantum mechanics says: before it lands,'),('我們只能算出它在每個地方出現的機率','we can only compute the odds of each place.'),('那個機率，會像波一樣散開','Those odds spread like a wave.'),('所以原子不是小小的太陽系','So an atom is not a tiny solar system.'),('電子也沒有固定的軌道','Electrons have no fixed orbits.'),('它比較像一團雲','It is more like a cloud:'),('哪裡濃，哪裡就比較容易找到它','the denser the spot, the likelier you find it.'),('至於機率背後到底發生了什麼事','What really happens behind the odds?'),('物理學家吵了快一百年，還沒有結論','Physicists have argued for nearly a century.'),('現在，宇宙終於夠冷了','Now the universe is cool enough.'),('電子可以留下來了','The electron can stay.')],
8:[('宇宙三十八萬歲','At 380,000 years old,'),('主角抓住了一顆電子','our hero caught an electron.'),('它第一次，變成一個完整的原子','For the first time, a complete atom.'),('在這之前，宇宙像一團濃霧','Before this, the universe was thick fog.'),('光走沒多遠，就被電子彈開','Light barely moved before electrons knocked it away.'),('電子被抓住，霧散了','Electrons caught. The fog cleared.'),('光終於可以一直走','Light could finally travel on.'),('那道光走了一百三十八億年','That light traveled 13.8 billion years'),('走進新澤西的那支天線','into an antenna in New Jersey.'),('就是那個，差點怪到鴿子頭上的雜訊','The very noise they nearly blamed on pigeons.'),('可是宇宙一直變大','But the universe kept growing,'),('那道光也一直被拉長','stretching that light,'),('最後，眼睛再也看不見','until no eye could see it.'),('還沒有星星。到處都是氫和氦','No stars yet. Hydrogen and helium everywhere.'),('又冷，又黑','Cold. Dark.'),('可是有些地方的氣體，比旁邊多了一點點','But some places held slightly more gas.'),('就多那麼一點點，重力就開始動手了','That was all gravity needed.'),('我們的主角，正在慢慢往下掉','Our hero is slowly falling.'),('下一集，誰來點燈？','Next: who turns on the light?')]}
DUR={1:43.4,2:45.2,6:42.0,7:50.6,8:46.4}
SH='示意動畫'; B=lambda k,V:A+f'/bl/{k}{"" if V else "h"}/*.jpg'
def tri(s,t):   # 圓餅：四分之三氫、四分之一氦
    pass
def pie(s,t,T,a2):
    W,H=s.W,s.H;V=s.V;im=np.zeros((H,W,3),np.float32);im[:]=(20,15,12);cx,cy,R=(W//2,600,330) if V else (1390,460,300);L=np.zeros((H,W,3),np.uint8);u=out(t/.9);q=out((t-a2)/.7)
    cv2.ellipse(L,(cx,cy),(R,R),-90,0,int(270*u),(40,122,255),-1,cv2.LINE_AA)
    if q>0: cv2.ellipse(L,(cx,cy),(R,R),180,0,int(90*q),(205,160,110),-1,cv2.LINE_AA)
    cv2.circle(L,(cx,cy),int(R*.56),(12,15,20),-1,cv2.LINE_AA);x=L.astype(np.float32);im=np.where(x>0,x,im);G=cv2.GaussianBlur(cv2.resize(x,None,fx=.25,fy=.25),(0,0),12);im+=cv2.resize(G,(W,H))*.45
    m=64 if V else 96; s.text(im,m if not V else 150,1080 if V else 300,'氫',BLK,170 if V else 180,ACC,u); s.text(im,(m+230) if not V else 370,1110 if V else 330,'約 3/4',BLK,96,CRM,u)
    s.text(im,m if not V else 150,1270 if V else 530,'氦',BLK,170 if V else 180,(150,190,235),q); s.text(im,(m+230) if not V else 370,1300 if V else 560,'約 1/4',BLK,96,CRM,q); return im
def years(n0,n1,unit):
    def g(s,t,T):
        im=hero(s,t,T)*.55; v=n0+(n1-n0)*out((t-.1)/(T*.75)); x=f'{int(v):,}'; W,H=s.W,s.H; z=250 if s.V else 330; ft=font((ANTON,0),z); s.text(im,64 if s.V else 96,1050 if s.V else 400,x,(ANTON,0),z,CRM,1); s.text(im,64 if s.V else 96,1340 if s.V else 770,unit,BLK,90 if s.V else 78,ACC,1); return im
    return g
def flick(s,t,T):
    """電子飛過，留不住"""
    W,H=s.W,s.H;im=hero(s,t+2,T);k=2;b=np.zeros((H//k,W//k,3),np.float32);r=np.random.default_rng(3)
    for i in range(26):
        y0=r.uniform(.05,.80)*H/k;sp=r.uniform(1.1,2.3)*r.choice([-1,1]);ph=r.uniform(0,1);w=W/k*1.3
        for j in range(16): u=((ph+(t-j*.006)*sp*.62)%1);x=u*w-.15*W/k;cx,cy=W/k*(.5 if s.V else .60),H/k*(.40 if s.V else .42);dy=(cy-y0)*.25*math.exp(-((x-cx)/(90))**2);part.splat(b,[x],[y0+dy],[np.array([255,190,110.])*(.9 if j==0 else .20*(1-j/16))],[4.2*(1-.04*j)])
    return im+part.glow(b,W,H,k)
def stretch(s,t,T):
    """光被拉長：波長越來越大，顏色從橘變暗紅到看不見"""
    W,H=s.W,s.H;im=np.zeros((H,W,3),np.float32);im[:]=(14,11,10);u=ease(t/(T*.93));x=np.arange(0,W,2);lam=70*(9**u);y=H*(.40 if s.V else .40)+(170 if s.V else 150)*np.sin(2*np.pi*(x-W*.5)/lam-t*5);P=(np.stack([x,y],1)*16).astype(np.int32);c=np.array([70,165,255.])*(1-u)+np.array([22,14,120.])*u;c=c*(1-.80*max(0,u-.6)/.4);L=np.zeros((H,W,3),np.uint8);cv2.polylines(L,[P],False,tuple(int(v) for v in c),12,cv2.LINE_AA,4);q=L.astype(np.float32);G=cv2.GaussianBlur(cv2.resize(q,None,fx=.25,fy=.25),(0,0),10);return im+q+cv2.resize(G,(W,H))*1.5
def atom(s,t,T):
    """質子抓住電子：電子雲慢慢成形（1s 分布取樣）"""
    W,H=s.W,s.H;k=2;h,w=H//k,W//k;im=hero(s,t+2,T)*.9
    if not hasattr(s,'_at'): r=np.random.default_rng(2);n=60000;R=r.gamma(3,.5,n);v=r.normal(0,1,(n,3));v/=np.linalg.norm(v,axis=1,keepdims=True);s._at=(v*R[:,None],r.uniform(0,1,n)**7)
    p,br=s._at;u=ease((t-.8)/2.2);a=t*.35;x=p[:,0]*math.cos(a)-p[:,2]*math.sin(a);y=p[:,1];S=min(w,h)*.115*(1+1.8*(1-u));cx,cy=w*(.5 if s.V else .60),h*(.40 if s.V else .42);xi=(cx+x*S).astype(int);yi=(cy+y*S).astype(int);m=(xi>=0)&(xi<w)&(yi>=0)&(yi<h);b=np.zeros((h,w,3),np.float32);np.add.at(b,(yi[m],xi[m]),(np.array([255,150,60],np.float32)*(.035+1.5*br[m][:,None])*u).astype(np.float32));b=b+cv2.GaussianBlur(b,(0,0),3)*1.5+cv2.GaussianBlur(b,(0,0),14)*1.2;return im+cv2.resize(b,(W,H),interpolation=cv2.INTER_CUBIC)
def build(n,mode):
    s=Film(mode);V=s.V;W,H=s.W,s.H;s.subs=subs.align(json.load(open(A+f'/tts/w{n}.json')),CH[n],DUR[n]);T0=[x[0] for x in s.subs]+[DUR[n]];at=lambda k:T0[k];F=s.fn;hub=C2+'/hubble';d=lambda a,b,x=.2:at(b)-at(a)+x
    if n==1:
        s.shot(0,s.still(C2+'/water/1.jpg',(1.0,1.18),(.5,.35),(.5,.45),mono=.25,gain=.82),[('138 億歲','zh',230,'w')],'Andreas Levers，CC BY 2.0','')
        s.shot(at(2),s.still(C2+'/water/3.jpg',(1.0,1.55),(.52,.62),(.505,.62),gain=1.05),[('水裡有氫','zh',200,'w')],'Jules Verne Times Two，CC BY-SA 4.0','')
        s.shot(at(3),F(hero),[('一顆質子','zh',210,'a')],'',SH,scrim=False)
        G=part.Soup(W,H,420,9); s.shot(at(4),F(lambda s,t,T:G.draw(t+2,.8,1.1+.1*t)),[('剛開始就在了','zh',170,'w')],'',SH,delay=d(4,5))
        s.shot(at(6),F(lambda s,t,T:hero(s,2,9)*np.float32(max(0,.55-.5*t/T))),[('沒有星星','zh',180,'w'),('沒有人','zh',180,'w')],'','',scrim=False)
        s.shot(at(8),s.clip(D+'/s1_sun_flare_video.mp4',26,1.3,(1.0,1.10)),[('被拉進恆星','zh',180,'w')],'NASA / SDO','真實影像：太陽',delay=d(8,9))
        s.shot(at(11),s.still(D+'/s1_kepler_remnant.jpg',(1.0,1.18),(.5,.5),(.5,.5),gain=1.05),[('恆星死了','zh',220,'a')],KEP,'真實影像：超新星殘骸')
        t=at(12);e=at(13);g=(e-t);
        s.shot(t,s.still(C2+'/stone/3.jpg',(1.05,1.12),mono=.2),[('石頭','zh',240,'w')],'Z3lvs，CC0','',delay=.3); s.shot(t+g*.45,s.still(C2+'/stone/4.jpg',(1.12,1.05),mono=.15),[('海水','zh',240,'w')],'LBM1948，CC BY-SA 4.0','',delay=0); s.shot(t+g*.72,s.still(C2+'/water/6.jpg',(1.05,1.12)),[('葉子','zh',240,'w')],CR6,'',delay=0)
        s.shot(at(13),s.still(C2+'/hand/7.jpg',(1.0,1.12),(.6,.5),(.55,.5),mono=.5),[('然後是你','zh',220,'a')],'Bhaskaranaidu，CC BY-SA 3.0','')
        s.shot(at(15),s.still(C2+'/person/1.jpg',(1.0,1.14),(.6,.5),(.55,.4),gain=1.15),[('一團火','zh',170,'a'),('怎麼變成你？','zh',170,'w')],'NPS / Jacob W. Frank，公有領域','',delay=d(15,16))
        s.shot(at(18),F(hero),[('跟著它走一次','zh',170,'w')],'',SH,scrim=False,delay=.5)
    if n==2:
        s.shot(0,s.portrait(C+'/lemaitre/0.jpg'),[('1927','num',300,'w'),('神父勒梅特','zh',130,'a')],'攝影者不詳，1930 年，公有領域','')
        s.shot(at(3),s.still(C2+'/person/7.jpg',(1.0,1.08),gain=1.15),[('宇宙不會變？','zh',180,'w')],'Rami Ammoun，CC BY 3.0','')
        s.shot(at(5),s.still(C+'/lemaitre/2.jpg',(1.0,1.18),(.5,.2),(.62,.12) if V else (.5,.1),mono=1),[('他算出來','zh',170,'w'),('在變大','zh',200,'a')],'1933 年，加州理工學院，公有領域','勒梅特，右邊是愛因斯坦' if V else '左起：密立根、勒梅特、愛因斯坦',delay=d(5,6))
        s.shot(at(7),s.still(hub+'/2.jpg',(1.0,1.12),(.5,.12),(.5,.10),mono=1),[('哈伯','zh',230,'w')],'Johan Hagemeyer，1931 年，公有領域','')
        G=part.Field(W,H,D+'/s2_hubble_deep_field.jpg'); t8=at(8); s.shot(t8,F(lambda s,t,T:G.draw(.55+.75*(t/T)**1.3,.8)),[('越遠，越快','zh',190,'w')],'星系影像：NASA / ESA / Hubble',SH)
        s.shot(at(9),F(lambda s,t,T:G.draw(1.30*(1-ease(t/T))**1.25+.035,1.0*(t/T>.05),max(0,t/T-.55)*2.1)),[('倒著放','zh',240,'a')],'星系影像：NASA / ESA / Hubble',SH,delay=.1)
        s.shot(at(12),F(lambda s,t,T:np.clip(hero(s,t+2,T)*1.0+(255*math.exp(-t*5)),0,255)),[('1931','num',280,'w'),('有一個開頭','zh',180,'a')],'',SH,scrim=False,delay=.3)
        s.shot(at(14),s.still(hub+'/7.jpg',(1.0,1.12),(.5,.5),(.45,.45),mono=.3,gain=.9),[('還不夠','zh',230,'w')],'Tracie Hall，CC BY-SA 2.0','威爾遜山天文台的虎克望遠鏡',delay=.4)
        s.shot(at(15),s.clip(D+'/s6_phoenix_prominence_video.mp4',88,1.2,(1.0,1.1),gain=.9),[('餘溫在哪裡？','zh',170,'a')],'NASA / SDO','示意：用太陽代表高溫',delay=d(15,16))
    if n==6:
        s.shot(0,s.clip(D+'/s6_phoenix_prominence_video.mp4',14,1.2,(1.0,1.12)),[('3 分鐘','zh',240,'w'),('宇宙的第一道菜','zh',130,'a')],'NASA / SDO','示意：用太陽代表高溫')
        s.shot(at(2),s.frames(B('e6',V),0,7.9/d(2,4,0)),[('黏成了氦','zh',210,'a')],'','3D 示意動畫，橘＝質子，藍＝中子',delay=d(2,3,1.2))
        S=part.Soup(W,H,420,12); s.shot(at(4),F(lambda s,t,T:S.draw(30+2*(1-math.exp(-t*.8)),1,1.4-.4*ease(t/T),cool=ease(t/T),trail=3)),[('20 分鐘','zh',220,'w'),('就冷掉了','zh',150,'a')],'',SH,delay=d(4,5))
        a2=d(6,8,0); s.shot(at(6),F(lambda s,t,T:pie(s,max(0,t-.6),T,a2-.6)),[],'','比例用重量算',scrim=False)
        s.shot(at(9),s.still(D+'/s1_pillars.jpg',(1.05,1.18),(.5,.4),(.5,.35),mono=1,gain=.42),[('沒有碳','zh',170,'w'),('沒有氧','zh',170,'w'),('沒有鐵','zh',170,'w')],'NASA / ESA / Hubble','')
        s.shot(at(11),F(hero),[('孤單一顆','zh',210,'w')],'',SH,scrim=False,delay=d(11,12))
        s.shot(at(13),F(flick),[('留不住','zh',240,'a')],'',SH,scrim=False,delay=.8)
        s.shot(at(15),F(years(0,380000,'年')),[],'','',scrim=False)
        s.shot(at(16),s.still(C2+'/tonomura/4.jpg',(1.05,1.22),(.6,.5),(.5,.5),mono=.7,gain=.72),[('電子','zh',240,'a'),('長什麼樣子？','zh',150,'w')],'PaulT (Gunther Tschuch)，CC BY-SA 4.0','示意：電子顯微鏡內部',delay=.5)
    if n==7:
        L=B('e7',V); a=at(2); s.shot(0,s.still(C2+'/tonomura/0.jpg',(1.05,1.18),(.45,.5),(.45,.4),mono=.8,gain=.85),[('1989','num',300,'w'),('一次只打一顆','zh',150,'a')],'Oak tree road 1，CC BY-SA 4.0','示意：日立電子顯微鏡')
        s.shot(a,s.frames(L,0,8.95/d(2,6,0)),[('條紋出現了','zh',190,'a')],'','3D 示意動畫',delay=d(2,5,.3))
        s.shot(at(6),F(lambda s,t,T:part.ripple(W,H,t)),[('波才會這樣','zh',180,'w')],'','示意動畫：兩個開口的波')
        s.shot(at(7),F(lambda s,t,T:flick1(s,t,T)),[('跟誰排的？','zh',200,'a')],'',SH,scrim=False,delay=d(7,8))
        s.shot(at(9),F(lambda s,t,T:part.ripple(W,H,t*.6)*np.float32(.35+.55*ease(t/T))),[('只能算機率','zh',190,'w')],'',SH,delay=d(9,10))
        cl=B('e9',V); s.shot(at(12),s.frames(cl,0,7.9/d(12,18,0)*.98,glow=.5),[('不是軌道','zh',170,'w'),('是一團雲','zh',200,'a')],'','3D 示意動畫，按氫原子公式取樣',delay=d(12,14))
        s.shot(at(16),s.still(C2+'/fog/2.jpg',(1.05,1.18),(.5,.3),(.5,.25),mono=1,gain=.85),[('還沒有結論','zh',190,'w')],'Jules Verne Times Two，CC BY-SA 4.0','',delay=d(16,17))
        s.shots[-2]['f']=s.frames(cl,0,7.9/d(12,16,0)*.98,glow=.5)
        s.shot(at(18),F(atom),[('留下來了','zh',210,'a')],'',SH,scrim=False,delay=d(18,19))
    if n==8:
        s.shot(0,F(atom),[('抓住了','zh',240,'a')],'',SH,scrim=False)
        s.shot(at(3),s.still(C2+'/fog/6.jpg',(1.0,1.14),(.5,.4),(.5,.45),mono=.7),[('一團濃霧','zh',210,'w')],'Pierre Selim Huard，CC BY 3.0','示意照片')
        s.shot(at(5),s.frames(B('e8',V),2.2,6.7/d(5,7,0)),[('霧散了','zh',250,'a')],'','3D 示意動畫')
        s.shot(at(7),s.still(C2+'/person/5.jpg',(1.0,1.12),(.5,.5),(.5,.35),gain=1.25),[('走了 138 億年','zh',170,'w')],'W.carter，CC0','')
        s.shot(at(8),s.still(C2+'/penzias/4.jpg',(1.0,1.14),(.45,.5),(.5,.5),mono=.6),[('就是那個雜訊','zh',170,'a')],'Erik Dunham，CC BY-SA 3.0','同一支天線',delay=d(8,9))
        s.shot(at(10),F(stretch),[('看不見了','zh',210,'w')],'',SH,delay=d(10,12))
        G=part.Gas(W,H); s.shot(at(13),F(lambda s,t,T:G.draw(t,.05)*np.float32(.75)),[('又冷，又黑','zh',200,'w')],'',SH,delay=d(13,14))
        t0=at(15);TT=at(18)-t0; s.shot(t0,F(lambda s,t,T:G.draw(t+3,.05+.75*ease(t/T),1+.22*ease(t/T),.35*ease(t/T))),[('多了一點點','zh',190,'w')],'',SH)
        s.shot(at(17),F(lambda s,t,T:G.draw(t+7,.80+.2*ease(t/T),1.22+.75*ease(t/T),.35+.65*ease(t/T))),[('誰來點燈？','zh',210,'a')],'',SH,delay=d(17,18))
    return s
def flick1(s,t,T):
    """一顆電子慢慢飛過"""
    W,H=s.W,s.H;k=2;b=np.zeros((H//k,W//k,3),np.float32)
    for j in range(40): u=(t-j*.02)/T;x=(-.05+1.05*u)*W/k;y=H/k*(.42-.05*math.sin(u*3));part.splat(b,[x],[y],[np.array([255,170,90.])*(1.3 if j==0 else .30*(1-j/40))],[13*(1-.018*j)])
    return part.glow(b,W,H,k)
import json as _j; _m=_j.load(open(C2+'/meta.json')); CR6=f"{_m['water'][6]['artist'].strip()[:28]}，{_m['water'][6]['license']}"; CRT=(_m['tonomura'][1]['artist'].strip()[:28] or 'Wikimedia Commons')+f"，{_m['tonomura'][1]['license']}"; KEP='NASA / ESA / Sankrit、Blair (JHU)'
if __name__=='__main__':
    n=int(sys.argv[1]);m,what,dst=sys.argv[2:5];s=build(n,m);st=[x['t'] for x in s.shots]+[DUR[n]]
    if what=='sheet': s.sheet([st[i]+(st[i+1]-st[i])*.80 for i in range(len(st)-1)],DUR[n],dst,400 if m=='V' else 300)
    else: s.render(dst,DUR[n])
