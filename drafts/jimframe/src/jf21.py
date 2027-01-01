"""M01 浮空貨輪（@jimframe）、M02 高鐵 20 年（觀光客沒說的事）。場景用句子編號對時"""
import sys,os,json;sys.path[:0]=['/tmp/vv','/tmp/w']
import jf19,rv,math
from jf19 import vid,top,render,A,Q
from jf15 import vidF
from rv import CK,CRM,INK,BK,TM,AN,ea,io,cl
from al import al
RED=(.91,.33,.22);TAG={'m01':('JIMFRAME',A),'m02':('觀光客沒說的事',RED)}
def T_(k,b,s,c,r=(0,0,1,1),h=1050,first=False):return top(k,b,s,c,r,h=h,first=first)
def ship(g,x,y,s,c,a=1):
    q=g.c;q.save();q.translate(x,y);q.scale(s,s);g.col(c,a)
    q.move_to(-120,0);q.line_to(-104,34);q.line_to(100,34);q.line_to(124,-6);q.close_path();q.fill()
    for X,Y,W_,H_ in((-100,-46,44,46),(-94,-62,30,18),(-46,-22,36,22),(-6,-26,36,26),(34,-22,36,22)):q.rectangle(X,Y,W_,H_);q.fill()
    q.restore()
def ray(bend,ghost,lab):
    """船在右邊的海面上，眼睛在左邊。光往下彎，眼睛往直線方向看"""
    def f(g,t,T,A_):
        y0=1165;ex,ey,sx,sy=150,1095,850,1130
        g.rect(0,y0-120,1080,120,(.25,.55,.95),.30,0);g.rect(0,y0-470,1080,350,(.98,.55,.2),.22,0);g.line([(0,y0),(1080,y0)],CRM,4,.5)
        if lab:g.tx('熱空氣',40,y0-420,54,CRM,BK,a=ea(t-1.9 if t<9 else 1));g.tx('冷空氣',390,y0-22,54,CRM,BK,a=ea(t-.5))
        ship(g,sx,sy,1.,CRM)
        g.dot(ex,ey,26,CRM);g.dot(ex+8,ey,12,INK)
        if bend:
            p=cl((t-.2)/1.1);P=[]
            for i in range(int(40*p)+1):
                u=i/40;x=sx-70+(ex+30-sx+70)*u;y=sy-30+(ey-sy+30)*u-4*84*u*(1-u);P.append((x,y))
            if len(P)>1:g.line(P,A_,12)
        if ghost:
            p=cl((t-.3)/1.0);gx,gy=sx,ey-345
            for i in range(int(16*p)):
                a,b=i/16,(i+.55)/16;g.line([(ex+30+(gx-70-ex-30)*a,ey+(gy-ey)*a),(ex+30+(gx-70-ex-30)*b,ey+(gy-ey)*b)],CRM,8,.9)
            if t>1.2:ship(g,gx,gy,1.,A_,ea((t-1.2)/.5))
        g.tx('示意圖，沒有照實際比例',66,1452,28,CRM,TM,a=.75,mw=940)
    return f
ST=['南港','台北','板橋','桃園','新竹','苗栗','台中','彰化','雲林','嘉義','台南','左營']
KM=[-9,0,7.3,42.3,72.2,105,165.7,194,218.5,251.6,313.9,345.2]
def line(mode):
    """由北到南的路線；照里程比例排，字避開"""
    O=[2,3,4,6,9,10,11];n=len(ST)
    Y=[330+i*78 for i in range(n)]
    def f(g,t,T,A_):
        x=300;g.rect(0,0,1080,1920,INK,.38,0)
        on={'open':O,'feb':O+[1],'mar':O+[1],'new3':O+[1],'all':O+[1]}[mode];new={'new3':[5,7,8],'all':[5,7,8,0]}.get(mode,[])
        t0=Y[min(on)];p=io(cl(t/1.1)) if mode=='open' else 1
        g.line([(x,Y[0]),(x,Y[-1])],CRM,8,.22);g.line([(x,t0),(x,t0+(Y[-1]-t0)*p)],A_,16)
        for i,s in enumerate(ST):
            a=1 if i in on else .0
            if mode=='open' and i in on:a=ea((t-.15-(Y[i]-t0)/(Y[-1]-t0)*1.)/.25)
            if i in new:a=ea((t-.25-(new.index(i) if i else 0)*.35)/.3)
            if mode=='open' and i==1:
                g.dot(x,Y[i],20,CRM,.5);g.dot(x,Y[i],12,INK);g.tx('台北',x+60,Y[i]+20,58,CRM,BK,a=.55);k=ea((t-1.2)/.3);g.line([(x+50,Y[i]),(x+50+150*k,Y[i])],A_,10,k);g.tx('還沒開',x+230,Y[i]+18,46,A_,BK,a=k);continue
            if a<=0:continue
            hot=i in new or (mode=='mar' and i==1) or (mode=='feb' and i==1)
            g.dot(x,Y[i],(26 if hot else 20),CRM,a);g.dot(x,Y[i],(15 if hot else 11),A_ if hot else INK,a)
            g.tx(s,x+60,Y[i]+20,66 if hot else 58,A_ if hot else CRM,BK,a=a)
            if mode=='feb' and i==1:g.tx('可以下車',x+230,Y[i]-4,40,CRM,BK,a=ea((t-.3)/.3));g.tx('不能上車',x+230,Y[i]+44,40,A_,BK,a=ea((t-2.1)/.3))
        if mode=='new3':g.tx('2015 年 12 月',x+290,Y[7]+18,46,CRM,BK,a=ea((t-1.3)/.3))
        if mode=='all':g.tx('2016 年 7 月',x+290,Y[0]+18,46,CRM,BK,a=ea((t-.5)/.3))
        g.tx('路線示意，站距沒有照比例',66,1452,28,CRM,TM,a=.75,mw=940)
    return f
S={};C={}
C['m01']=[('這支影片，沒有修圖，也不是 AI','No editing. Not AI.'),('一艘貨輪，浮在半空中','A cargo ship, floating in the air.'),('去年十一月，有個攝影師在阿聯工作結束','Last November, a photographer finished a job in the UAE'),('順路去了海邊','and stopped by the beach.'),('他看到這個畫面，隨手拍了一段','He saw this and filmed it.'),('才二十個小時，就有三千一百萬次觀看','31 million views in 20 hours.'),('很多人說，這是 AI 吧？','Many said: this is AI, right?'),('其實那艘船，一直都在水面上','The ship never left the water.'),('是海面的空氣比較冷，上面的空氣比較熱','Cold air by the sea, warm air above.'),('光穿過去的時候，會彎一下','Light bends as it passes through.'),('可是我們的眼睛，以為光都是直直走的','But our eyes assume light travels straight.'),('所以船看起來，就被抬高了','So the ship looks lifted.'),('這個叫做上蜃景，是海市蜃樓的一種','It\'s called a superior mirage.'),('以前水手說的幽靈船，有人猜，就是這樣看到的','Some think old ghost ship tales began this way.'),('所以下次看到很奇怪的照片，先不要急著說是 AI','So next time, don\'t rush to call it AI.'),('你拍過最像假的真照片，是什麼？','What\'s your most fake-looking real photo?')]
C['m02']=[('二十年前的一月五號，台灣高鐵通車','20 years ago today, Taiwan\'s high-speed rail opened.'),('可是那一天，它到不了台北','But it couldn\'t reach Taipei.'),('第一天的車，北邊只開到板橋','Up north, it only went to Banqiao.'),('因為台北站的工程，還沒有趕上','Taipei Station wasn\'t ready.'),('到了過年，就更有趣了','Lunar New Year got stranger.'),('你可以坐到台北下車','You could get off in Taipei,'),('可是不能在台北上車','but you couldn\'t get on there.'),('要往南，還是得先去板橋','To go south, you went to Banqiao first.'),('一直到三月二號，台北站才正式開始營運','Taipei Station opened on March 2.'),('那時候全台灣，只有八個站','There were only eight stations.'),('苗栗、彰化、雲林，是八年後才有的','Three more came eight years later.'),('南港，又再晚半年','Nangang, another half year.'),('現在一共有十二個站','Now there are twelve.'),('二十年前，你第一次坐高鐵，是去哪裡？','Where did your first ride take you?')]
try:from jf21s import fill;fill(S,globals())
except ImportError:pass
EP={}
for k in C:
    m=f'/tmp/w/n{k}.mp3';j=f'/tmp/w/{k}.json'
    if not os.path.exists(j):json.dump(al(m,C[k]),open(j,'w'),ensure_ascii=False)
    R,D=json.load(open(j));q=lambda i:max(0,R[i[0]][0]+i[1]) if isinstance(i,tuple) else (max(0,R[i][0]-.07) if i else 0);EP[k]=([(q(i),f) for i,f in S.get(k,[])],[tuple(r) for r in R],D)
if __name__=='__main__':
    k=sys.argv[1];s,c,du=EP[k];tg,ac=TAG[k]
    if len(sys.argv)>2:render('jf',ac,s,c,sys.argv[2],sys.argv[3],tg,du)
    else:render('jf',ac,s,c,None,None,tg,du,stills=f'/tmp/st/{k}n.jpg');print(du,[r[0] for r in c])
