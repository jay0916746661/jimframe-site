from rv import *
# ── 舞會卡
def c18(g,t,T,A):
    g.rise('18',540,1130,860,t/.4,c=INK,fam=AN,al=.5);g.tx('世紀，就有了',540,1330,110,INK,BK,al=.5,a=ea((t-.4)/.3))
def full(g,t,T,A):
    title(g,t,'MY DANCE\nCARD IS\nFULL',64,430,950,225,INK)
    for i in range(6):
        p=ea((t-.5-i*.22)/.25);y=1010+i*76;g.rect(64,y+56,952,4,INK,.5);g.tx(f'{i+1}',70,y+44,44,INK,AN);g.line([(160,y+36),(160+[420,300,520,360,470,390][i]*p,y+20+8*M.sin(i))],CRM,10,a=1 if p>0 else 0)
    g.tx('＝我沒空了',1016,960,64,CRM,BK,al=1,a=ea((t-1.9)/.3))
SD=[(0,B('ball','舞會要\n先預約','以前的規矩','',first=True,ty=760,fx=.5,fy=.6,credit='Wilhelm Gause《維也納市舞會》1904｜公有領域')),
(1.62,V('fan','預約表','1887 年的扇子款，寫滿名字','',tint=False,fx=.5,fy=.45,z=1,credit='1887 年舞會卡｜Wikimedia Commons｜公有領域')),
(3.1,V('card','DANCE CARD','舞會卡','',tint=True,fx=.5,fy=.4,credit='1912 年舞會卡｜Wikimedia Commons')),
(5.85,N(c18,'acc')),
(8.08,B('hof','VIENNA','舞會最流行的城市','19 世紀',tint=False,ty=880,fx=.42,fy=.6,credit='Wilhelm Gause《宮廷舞會》1900｜公有領域')),
(11.0,V('inside','印好\n每一支舞','','1884',tint=False,fx=.3,fy=.4,z=1.25,credit='1884 年舞會卡內頁｜Wikimedia Commons')),
(13.52,V('card','寫下\n跟誰跳','Jack、Billy、Robb……','',tint=False,fx=.62,fy=.33,z=1.55,credit='1912 年舞會卡｜Wikimedia Commons')),
(16.04,V('card','掛在\n手腕上','繩子還綁著小鉛筆','',tint=True,fx=.6,fy=.85,z=1.5,credit='1912 年舞會卡｜Wikimedia Commons')),
(18.32,N(full,'acc')),
(21.8,B('bou','你會\n寫下誰？','留言告訴我','',tint=False,ty=760,fx=.5,fy=.35,credit='Renoir《布吉瓦爾之舞》1883｜公有領域'))]
SDC=[(0,'以前的舞會，女生手上有張預約表','At old balls, women carried a booking card.'),(3.1,'它叫 dance card，舞會卡','It was called a dance card.'),(5.85,'大約18世紀就出現了','It seems to date back to the 18th century.'),(8.08,'19世紀的 Vienna 舞會最流行','It boomed at 19th-century Vienna balls.'),(11.0,'小冊子上，印著每一支舞曲','The booklet listed every dance.'),(13.52,'旁邊寫下，這支要跟誰跳',"Next to each, who she'd dance it with."),(16.04,'用一條繩子，掛在手腕上','It hung from her wrist on a cord.'),(18.32,'但英文還留著 my dance card is full','But English still says “my dance card is full”.'),(21.8,'你的舞會卡上，會寫下誰？','Whose name would be on your dance card?')]
# ── Sonny Clark
def eight(g,t,T,A):
    title(g,t,'八個孩子',64,470,950,230)
    for i in range(8):
        p=ea((t-.15-i*.11)/.25);x=170+(i%4)*247;y=800+(i//4)*290;g.dot(x,y,(112 if i<7 else 80)*p,A if i==7 else CRM,1 if i==7 else .28)
    g.tx('他最小',170+3*247,1300,64,A,BK,al=.5,a=ea((t-1.4)/.3))
def cool(g,t,T,A):
    g.rise('1958.1',64,370,110,t/.5,c=INK,fam=AN);title(g,t,'COOL\nSTRUTTIN\'',64,660,950,420,INK);r=170
    for i in range(6):g.ring(540,1210,40+i*34,INK,5,a=ea((t-.4)/.4));
    g.line([(540,1210),(540+210*M.cos(t*3.4),1210+210*M.sin(t*3.4))],CRM,8,a=ea((t-.4)/.4))
def japan(g,t,T,A):
    g.tx('據說',64,360,70,A,BK)
    for i,(n,h,c) in enumerate((('日本',760,A),('美國',380,CRM))):
        p=ea((t-.3-i*.35)/.8);x=140+i*430;g.rect(x,1330-h*p,360,h*p,c,1 if i==0 else .45);g.tx(n,x+180,1430,90,CRM,BK,al=.5)
    g.tx('示意，非實際銷量',1016,1480,26,CRM,TC,al=1,a=.6)
def age(g,t,T,A):
    g.rise('31',540,1110,900,t/.4,c=INK,fam=AN,al=.5);g.tx('歲就過世',540,1310,130,INK,BK,al=.5,a=ea((t-.35)/.3));g.tx('留下的錄音不多',540,1410,60,INK,TM,al=.5,a=ea((t-1.6)/.3))
def lis(g,t,T,A):
    title(g,t,'鋼琴\n怎麼接話',64,400,950,190)
    for i,(n,c) in enumerate((('小號',CRM),('鋼琴',A),('薩克斯',CRM))):
        y=880+i*200;g.tx(n,64,y+24,52,c,BK)
        for s in range(5):
            if (s%2==0)==(i!=1):
                for j in range(4):
                    p=ea((t-.5-s*.55-j*.1)/.12);g.rect(250+s*158+j*36,y-34+14*M.sin(j*2+i),30*p,46,c,1,10)
def jend(g,t,T,A):g.rise('爵士101',540,900,230,t/.4,c=INK,fam=BK,al=.5);g.tx('你最喜歡哪張唱片封面？',540,1040,64,INK,BK,al=.5,a=ea((t-.3)/.3))
JZ=[(0,B('coal','出生兩星期\n父親過世','賓州煤礦小鎮','',first=True,ty=800,fx=.5,fy=.5,credit='James St. John｜CC BY 2.0')),
(4.05,V('piano','SONNY CLARK','鋼琴手，1931 年生','1931',tint=False,fx=.5,fy=.5,credit='鋼琴示意｜FingerWiki｜CC BY-SA 4.0')),
(9.93,N(eight)),
(12.68,B('piano','留在加州\n彈琴','本來只是去找親戚','20 歲',ty=760,fx=.6,fy=.7,z=1.1,credit='鋼琴示意｜FingerWiki｜CC BY-SA 4.0')),
(17.1,V('dinah','DINAH\nWASHINGTON','他替她伴奏','1957',tint=False,fx=.5,fy=.4,credit='Associated Booking Corp.｜公有領域')),
(20.36,B('bridge','NEW YORK','跟著搬過來','',ty=900,fx=.42,fy=.5,credit='Praneeth Thalla｜CC BY-SA 4.0')),
(21.98,N(cool,'acc')),
(25.58,B('village','封面是\n一雙高跟鞋','走在紐約街頭','',tint=False,ty=760,fx=.45,fy=.6,credit='紐約街景，非唱片封面｜Alwin Tong｜CC BY-SA 4.0')),
(29.24,N(japan)),(33.62,N(age,'acc')),(36.92,N(lis)),(41.9,N(jend,'acc'))]
JZC=[(0,'他出生兩個星期','Two weeks after he was born,'),(1.7,'當礦工的父親就過世了','his coal-miner father died.'),(4.05,'他是鋼琴手 Sonny Clark','This is pianist Sonny Clark,'),(6.5,'一九三一年生在賓州一個煤礦小鎮','born in 1931 in a Pennsylvania coal town.'),(9.68,'家裡有八個孩子，他是最小的','He was the youngest of eight children.'),(12.68,'二十歲那年，他去加州找親戚','At twenty he visited family in California'),(15.2,'決定留下來彈琴','and decided to stay and play.'),(17.1,'一九五七年，他替歌手 Dinah Washington 伴奏','In 1957 he accompanied Dinah Washington'),(20.36,'跟著搬到紐約','and moved to New York.'),(21.98,'一九五八年一月，他錄下專輯 Cool Struttin’','In January 1958 he recorded Cool Struttin’.'),(25.58,'封面是一雙穿高跟鞋的腿','The cover shows a pair of legs in heels'),(27.6,'走在紐約街頭','walking a New York street.'),(29.24,'據說這張唱片在日本特別受歡迎','Reportedly it was especially loved in Japan,'),(32.0,'比在美國還紅','more than in the US.'),(33.62,'他三十一歲就過世','He died at thirty-one,'),(35.42,'留下的錄音不多','leaving only a small body of recordings.'),(36.92,'下次聽 Cool Struttin’','Next time you hear it,'),(38.6,'注意鋼琴怎麼在兩支管樂之間接話','notice how the piano answers between the two horns.'),(41.9,'','')]
# ── 富春山居圖（保留原色）
def torn(F,t,T,A):
    bg(F,INK);k=io((t-1.7)/.7);h=H;P=im('wuyong',W,h,color=True,fx=.55,fy=.5,z=1)
    X=np.zeros((h,W,4),np.uint8);paste(X,P,0,0,W,h,cl(t/T));R=np.random.default_rng(8);n1=np.interp(np.arange(h),np.arange(0,h+60,60),R.normal(0,42,len(np.arange(0,h+60,60))));n2=np.interp(np.arange(h),np.arange(0,h+9,9),R.normal(0,7,len(np.arange(0,h+9,9))));cut=(500+n1+n2).astype(int);y=0;dx=int(46*k)
    mask=np.arange(W)[None]<cut[:,None];L=np.roll(X,-dx,1);R=np.roll(X,dx,1);ml=np.roll(mask,-dx,1);ml[:,-dx or W:]=False;mr=np.roll(~mask,dx,1);mr[:,:dx]=False
    S=F[y:y+h];S[ml]=L[ml];S[mr]=R[mr];g=C(F);g.grad(0,H,0,H*.22,.92,0);g.grad(0,1120,0,480,.5,0);g.grad(0,0,0,300,.45,0);by,_=title(g,t+1,'名畫\n斷成兩截',64,930,950,150);cred(g,'黃公望《富春山居圖．無用師卷》局部｜國立故宮博物院｜公有領域',1412)
def burn(k,big,sub,year='',s0=.0,s1=.5,zfx=.5):
    def d(F,t,T,A):
        paste(F,im(k,W,H,color=True,fx=zfx,fy=.5,z=1),0,0,W,H,cl(t/T));p=s0+(s1-s0)*ea(t/T);xs=np.arange(W);e=H*(1-p)+38*np.sin(xs*.012+t*.6)+22*np.sin(xs*.037-t)+10*np.sin(xs*.11)
        yy=np.arange(H)[:,None];D=(yy-e[None]).astype(np.float32);ch=np.clip((D+150)/150,0,1);F[:,:,:3]=(F[:,:,:3]*(1-.85*ch[...,None])).astype(np.uint8)
        glow=np.exp(-(D/16)**2)+.35*np.exp(-(D/60)**2);fl=.8+.2*M.sin(t*9);G=(glow[...,None]*np.array([30,120,255])*fl);F[:,:,:3]=np.clip(F[:,:,:3]+G,0,255).astype(np.uint8);F[D>12]=[14,15,18,255];g=C(F);g.grad(0,H,0,H*.25,.85,0);g.grad(0,1120,0,480,.4,0);g.grad(0,0,0,400,.4,0)
        rng=np.random.default_rng(5)
        for i in range(26):
            a,b,v=rng.random(3);q=(t*(.25+.5*v)+b)%1;g.dot(a*W+30*M.sin(t*2+i),H*(1-p)-q*700,(1-q)*6+1,(1,.6,.2),(1-q)*.9)
        Y=1050-(190*1.16 if '\n' in big else 0)
        if year:g.rise(year,64,Y-205,200,t/.45,c=CRM,fam=AN)
        title(g,t,big,64,Y,950,190);g.tx(sub,66,1135,46,CRM,TM,a=ea((t-.4)/.4),mw=940)
    return d
def scale(g,t,T,A):
    title(g,t,'差了十倍多',64,420,950,180);p=ea((t-.2)/.5);q=ea((t-2.6)/1.3);X=64;S=950/636.9
    g.tx('《剩山圖》',X,640,56,A,BK);g.tx('51.4 公分',X,850,60,CRM,BK,a=p);g.rect(X,670,51.4*S*p,110,A);g.tx('杭州・浙江省博物館',X+330,850,42,CRM,TM,a=.8*p)
    g.tx('《無用師卷》',X,1080,56,CRM,BK,a=q);g.rect(X,1110,636.9*S*q,110,CRM);g.tx('636.9 公分',X,1290,60,CRM,BK,a=q);g.tx('台北故宮',X+380,1290,42,CRM,TM,a=.8*q);g.tx('長度按比例畫',1016,1400,30,CRM,TC,al=1,a=.6)
def join(F,t,T,A):
    bg(F,INK);k=io((t-.5)/1.3);h=H;w1=420;w2=660;a=im('remain',w1,h,color=True,fx=.55,fy=.5,z=1);b=im('wuyong',w2,h,color=True,fx=.5,fy=.5,z=1);y=0;d=int(150*(1-k))
    A1=np.zeros((h,w1,4),np.uint8);paste(A1,a,0,0,w1,h,0);B1=np.zeros((h,w2,4),np.uint8);paste(B1,b,0,0,w2,h,0);F[y:y+h,0:w1-d]=A1[:,d:];F[y:y+h,w1+d:W]=B1[:,:W-w1-d]
    g=C(F);g.grad(0,H,0,H*.22,.92,0);g.grad(0,1120,0,480,.5,0);g.grad(0,0,0,300,.45,0);g.rise('2011.6',64,955,180,t/.45,c=CRM,fam=AN);title(g,t,'兩段，並排了',64,1110,950,130);g.tx('台北故宮「山水合璧」特展',66,1185,44,CRM,TM,a=ea((t-.4)/.4));cred(g,'《剩山圖》＋《無用師卷》局部，合成示意｜公有領域',1412)
def y361(g,t,T,A):
    n=int(361*ea(t/1.3));g.tx(str(n),540,1060,620,CRM,AN,al=.5);g.tx('年，才第一次重逢',540,1230,92,CRM,BK,al=.5,a=ea((t-.5)/.4));g.tx('1650 斷開 → 2011 合璧',540,1330,48,CRM,TM,al=.5,a=.8*ea((t-.8)/.4))
def ask(g,t,T,A):
    p=ea((t-1.4)/.4);q=ea((t-2.6)/.4);g.rect(0,0,W,960*max(p,.02),A);g.tx('帶走',540,640,260,CRM,BK,al=.5,a=p);g.tx('留給後人',540,1290,200,INK,BK,al=.5,a=q);g.tx('留言說你的答案',540,1420,50,INK,TM,al=.5,a=ea((t-3)/.3))
CR='《無用師卷》局部｜國立故宮博物院｜公有領域'
AR=[(0,torn),(4.05,burn('wuyong','燒了\n陪葬','收藏家太愛它','',.05,.42)),
(7.28,B('wuyong','1347','元朝畫家黃公望動筆','',tint=False,color=True,ty=900,fx=.3,fy=.5,credit=CR)),
(12.44,V('wuyong','畫完已經\n八十多歲','斷斷續續，三、四年','',tint=False,color=True,fx=.78,fy=.5,z=1.05,credit=CR)),
(17.18,burn('wuyong','吳洪裕臨終','下令燒了陪葬','1650',.02,.36,.6)),(22.28,burn('wuyong','姪子\n從火裡搶出來','','',.40,.18,.45)),
(26.6,V('remain','剩山圖','前段，只剩 51.4 公分','',tint=False,color=True,fx=.6,fy=.5,credit='《剩山圖》｜浙江省博物館｜公有領域')),
(32.6,N(scale)),(38.06,join),(42.08,N(y361,'acc')),(46.16,N(ask,'crm'))]
ARC=[(0,'這幅元朝名畫斷成兩截','This Yuan masterpiece is in two pieces'),(2.78,'是因為收藏家太愛它','because its owner loved it so much'),(5.05,'臨死前要燒了陪葬','he wanted it burned with him.'),(7.28,'1347年，元朝畫家黃公望','In 1347, the Yuan painter Huang Gongwang'),(10.16,'開始畫富春江一帶的山水','began painting the Fuchun River landscape.'),(12.44,'他斷斷續續畫了三、四年','He worked on it on and off for years,'),(14.78,'完成時已經八十多歲','finishing in his eighties.'),(17.18,'1650年，收藏家吳洪裕臨終前','In 1650, the dying collector Wu Hongyu'),(20.36,'下令把它燒了陪葬','ordered it burned to go with him.'),(22.28,'畫已經燒起來','It was already burning'),(23.6,'是他的姪子從火裡把它搶了出來','when his nephew rescued it from the fire.'),(26.6,'但畫已經斷成兩段','But it had split in two.'),(28.7,'前段只剩51.4公分，叫《剩山圖》','The front piece, just 51.4 cm: The Remaining Mountain.'),(32.6,'前段在杭州的浙江省博物館','The front is in Hangzhou’s Zhejiang Museum;'),(35.24,'後段《無用師卷》在台北故宮','the back, the Master Wuyong Scroll, is in Taipei.'),(38.06,'2011年6月','In June 2011,'),(39.56,'兩段在台北故宮合璧展出','the two were shown together in Taipei.'),(42.08,'這是它們分開三百多年後','After more than three centuries,'),(44.24,'第一次並排在一起','their first time side by side.'),(46.16,'如果是你最愛的畫','If it were your favorite painting,'),(47.66,'你會想帶走，還是留給後人？','would you take it with you, or leave it behind?')]
E={'sd':(hx('#D9482B'),SD,SDC,'b2_07_dance-card.mp4','SOCIAL DANCE 101',25.4),'jz':(hx('#2E78B8'),JZ,JZC,'jazz_ep73.mp4','JAZZ 101',43.4667),'ar':(hx('#B5382A'),AR,ARC,'mh41.mp4','ART 101',51.2667)}
if __name__=='__main__':
    k=sys.argv[1];A,S,Cc,src,tag,du=E[k];render(k,A,S,Cc,src,f'out_{k}.mp4',tag,du,stills=f'st_{k}.jpg' if len(sys.argv)>2 else None)
