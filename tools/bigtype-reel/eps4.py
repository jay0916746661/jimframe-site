from eps3 import *
G6='THE GUITAR STORY 101'
import json
LC=json.load(open('lic.json')) if os.path.exists('lic.json') else {}
def cr(k,s):return s+'｜'+LC.get(k,'?')
def P(k,big,s='',y='',cs='',full=False,**q):
    q.setdefault('tint',False);return (B if full else V)(k,big,s,y,credit=cr(k,cs),**q)
def note(big,s='',base='acc',mx=300,y=700):return N(lambda g,t,T,A:(lambda by:[g.tx(l,66,by+130+i*76,52,INK if base!='ink' else A,BK,a=ea((t-.5-i*.3)/.3),mw=940) for i,l in enumerate(s.split('\n'))])(title(g,t,big,64,y,950,mx,INK if base!='ink' else CRM)[0]),base)
def strs(g,y0,dy,ws,cols,amp,t,x0=64,x1=1016):
    for i,(w,c) in enumerate(zip(ws,cols)):
        if w<=0:continue
        y=y0+i*dy;n=60;a=amp[i] if isinstance(amp,(list,tuple)) else amp
        g.line([(x0+(x1-x0)*j/n,y+a*M.sin(M.pi*j/n)*M.sin(t*38+i)) for j in range(n+1)],c,w)
def slip(g,t,T,A):
    title(g,t,'弦會滑走',64,400,950,210);g.rect(300,620,60,640,CRM,1,8);k=M.sin(t*3.2)
    for i in range(6):y=690+i*100;g.line([(64,y),(1016,y)],CRM,12-i*1.5,.8);x=330+70*k*(1-i*.05);g.dot(x,y,17,A)
    g.tx('上弦枕',330,1330,50,CRM,BK,al=.5);g.tx('一壓一放，音就跑掉',1016,1420,50,A,BK,al=1,a=ea((t-2.6)/.3))
def lockn(g,t,T,A):
    title(g,t,'把弦夾住',64,400,950,210,INK)
    for i in range(6):y=690+i*100;g.line([(64,y),(1016,y)],INK,12-i*1.5)
    p=io((t-1)/.5)
    for i in range(3):y=700+i*200;d=130*(1-p);g.rect(380,y-26-d,240,150,CRM,1,14);g.dot(500,y+48-d,34,INK);g.rect(480,y+44-d,40,9,CRM)
    g.tx('黃銅上弦枕，1976',540,1390,60,INK,BK,al=.5,a=ea((t-1.6)/.3))
def feather(g,t,T,A):
    title(g,t,'先用羽毛管',64,400,950,190);p=ea((t-.1)/.5);a=(1-p)*.5
    q=g.c;q.save();q.translate(540,960);q.rotate(-.5+a);g.line([(-420,0),(420,0)],CRM,12)
    for i in range(34):x=-150+i*16;h=95*M.sin(M.pi*min(1,(i+4)/36));g.line([(x,0),(x+60,-h)],CRM,8,.85);g.line([(x,0),(x+60,h)],A,8,.85)
    q.restore();g.tx('後來才換成玳瑁殼',540,1400,64,A,BK,al=.5,a=ea((t-2.1)/.3))
def chip(g,t,T,A):
    title(g,t,'太脆了',64,400,950,260,INK);k=ea((t-.9)/.25);q=g.c;g.col(INK);q.new_path();q.move_to(280,700);q.curve_to(420,640,660,640,800,700);q.curve_to(840,900,660,1200,540,1330);q.curve_to(420,1200,240,900,280,700);q.fill()
    for i,(x,y,r) in enumerate(((800,760,60),(620,1230,46),(330,1010,40))):
        kk=ea((t-.8-i*.35)/.2);g.dot(x,y,r*kk,A)
    g.tx('邊緣要一直重新拋光',540,1430,54,INK,BK,al=.5,a=ea((t-2.6)/.3))
def cites(g,t,T,A):
    g.rise('1973',540,760,460,t/.4,fam=AN,c=CRM,al=.5,mw=950);g.tx('國際公約 CITES',540,900,84,A,BK,al=.5,a=ea((t-.5)/.3),mw=940)
    g.tx('玳瑁殼的國際買賣',540,1130,70,CRM,BK,al=.5,a=ea((t-2.6)/.3));z=ea((t-5)/.3);g.rect(330,1200,420*z,150,A,1,12);g.tx('禁止',540,1312,110,INK,BK,al=.5,a=z)
W0=[30,24,19,15,10,6]
def fat(g,t,T,A):
    title(g,t,'弦很粗',64,400,950,260);strs(g,640,130,W0,[CRM]*2+[CRM,A,CRM,CRM],0,t);g.tx('連第三弦都是纏繞弦',540,1420,60,A,BK,al=.5,a=ea((t-2.6)/.3))
    for i in range(46):x=74+i*20.5;g.line([(x,1022),(x+8,1038)],INK,3,ea((t-2.6)/.3))
def bend(g,t,T,A):
    title(g,t,'推不動',64,400,950,260);p=[0]*6;k=abs(M.sin(t*2.2))*26
    for i,w in enumerate(W0):
        y=640+i*130;b=k if i==3 else 0;g.line([(64+952*j/40,y-b*max(0,1-abs(j-20)/20)) for j in range(41)],CRM if i!=3 else A,w)
    g.dot(540,1030-k+36,44,CRM);g.tx('唱片裡明明推得上去',540,1420,56,A,BK,al=.5,a=ea((t-.6)/.3))
def swap(g,t,T,A):
    title(g,t,'換一根弦',64,400,950,210);o=io((t-.4)/.8);n=io((t-2.4)/.8);sh=io((t-1.9)/.6)
    g.line([(64-1500*o,640),(1016-1500*o,640)],hx('#C8323A'),30)
    for i in range(1,6):y=640+i*130-130*sh;g.line([(64,y),(1016,y)],CRM,W0[i])
    g.line([(64+1500*(1-n),1290),(1016+1500*(1-n),1290)],A,4.5)
    g.tx('拿掉最粗的',64,600,44,CRM,BK,a=1-ea((t-1.4)/.3));g.tx('斑鳩琴的弦',1016,1370,60,A,BK,al=1,a=ea((t-3)/.3))
def swit(g,t,T,A):
    title(g,t,'只是想\n省零件錢',64,400,950,210,INK);p=ea((t-1)/.3);g.rect(64,820,440,420,INK,1,16);g.tx('中頻開關',284,940,64,CRM,BK,al=.5);g.tx('$$$',284,1140,150,A,AN,al=.5);g.tx('→',540,1060,80,INK,BK,al=.5,a=p);g.rect(576,820,440*p,420,CRM,1,16);g.tx('電晶體電路',796,940,64,INK,BK,al=.5,a=p,mw=380);g.tx('$',796,1140,150,INK,AN,al=.5,a=p)
def wah(g,t,T,A):
    title(g,t,'哇、哇',64,420,950,270);k=.5+.5*M.sin(t*5.2)
    pts=[(64+952*j/90,960-(70+300*M.exp(-((j/90-(.2+.6*k))/.11)**2))) for j in range(91)]
    for x,y in pts[::2]:g.rect(x-7,y,14,1180-y,A,1,7)
    g.line(pts,CRM,8);g.tx('轉一下，聲音就會「開口」',540,1330,56,CRM,BK,al=.5,a=ea((t-1)/.3),mw=940)
def ped(g,t,T,A):
    title(g,t,'塞進踏板',64,400,950,210,INK);k=.5+.5*M.sin(t*3.2);q=g.c;g.rect(170,1270,740,80,INK,1,14);q.save();q.translate(540,1190);q.rotate(-.24+.42*k);g.rect(-370,-46,740,70,CRM,1,18);[g.rect(-330+i*62,-34,34,46,INK,1,6) for i in range(11)];q.restore();g.dot(540,1230,44,INK);g.tx('變成用腳踩的效果器',540,1440,58,INK,BK,al=.5,a=ea((t-2.6)/.3))
def buzz(g,t,T,A):
    title(g,t,'嗡嗡琴橋',64,400,950,210);strs(g,680,120,[12,11,10,8,6,5],[CRM]*6,24,t);g.rect(820,620,60,700,A,1,12);g.tx('弦一振動，就發出西塔琴的聲音',540,1420,54,A,BK,al=.5,a=ea((t-2.4)/.3),mw=940)
def symp(g,t,T,A):
    g.rise('13',64,600,430,t/.4,fam=AN,c=A);g.tx('根共鳴弦',480,590,110,CRM,BK,a=ea((t-.4)/.3));k=min(1,max(0,(t-2.4)/1.2));strs(g,740,50,[5]*13,[A]*13,[11*k*(.6+.4*M.sin(i*1.7+t*2)) for i in range(13)],t);g.tx('主弦一彈，它們跟著響',540,1440,56,CRM,BK,al=.5,a=ea((t-2.6)/.3))
def spike(g,t,T,A):
    title(g,t,'一根道釘？',64,400,950,210);g.tx('傳說',66,500,52,A,BK,a=ea((t-.2)/.3));strs(g,700,110,[14,12,10,8,6,5],[CRM]*6,9,t);x=540+330*M.sin(t*1.5);g.rect(x-34,640,68,680,A,1,16);g.rect(x-70,610,140,60,A,1,12)
def comb(g,t,T,A):
    title(g,t,'還是梳子？',64,400,950,210,INK);strs(g,700,110,[14,12,10,8,6,5],[INK]*6,9,t);x=540+330*M.sin(t*1.5);g.rect(x-30,630,60,680,CRM,1,14);[g.rect(x+30,650+i*40,60,16,CRM,1,6) for i in range(16)];g.tx('真相早就沒人知道',540,1430,64,INK,BK,al=.5,a=ea((t-2.7)/.3))
def fanh(g,t,T,A):
    title(g,t,'排成扇形',64,400,950,210,INK);q=g.c;g.rect(490,1090,100,330,INK,1,10)
    for i in range(12):
        p=ea((t-.4-i*.1)/.3);a=-M.pi/2+(i-5.5)*.17;r=440*p;x=540+r*M.cos(a);y=1130+r*M.sin(a);g.line([(540+(i-5.5)*6,1130),(x,y)],CRM if i%2 else INK,6);g.dot(x,y,24*p,CRM if i%2 else INK)
def key12(g,t,T,A):
    g.rise('12',64,640,470,t/.4,fam=AN,c=A);g.tx('根鋼弦',520,630,110,CRM,BK,a=ea((t-.3)/.3))
    for i in range(6):
        p=ea((t-1.2-i*.16)/.3)
        for d in(0,26):g.line([(64,800+i*100+d),(64+952*p,800+i*100+d)],CRM if i%2 else A,9-i)
    g.tx('兩根一組，共 6 組',1016,1450,56,CRM,BK,al=1,a=ea((t-2.6)/.3))
def two(a,b,h=''):return words([(a,.2),(b,1.3)],h)
def Q(s,big,c='留言告訴我'):return s
C=lambda L:L
S56=[(0,P('frt','一壓搖桿\n就走音','珠寶工乾脆把弦鎖死','','同型號',first=True,tint=True,fx=.45,fy=.5)),(5.7,note('FLOYD\nROSE','1963 年，15 歲開始彈吉他\n後來當過珠寶工',mx=360,y=620)),(13.2,P('evh04','狂壓搖桿','他迷 Deep Purple，最受不了走音','','示意：Edward Van Halen，2004',tint=True,fx=.5,fy=.4)),(18.85,N(slip)),(24.4,N(lockn,'acc')),(30.0,P('fro','琴橋\n也鎖住','拿到美國專利','1979','Floyd Rose Original',fx=.5,fy=.5)),(34.8,P('evh','EDDIE\nVAN HALEN','用上之後，成了金屬吉他標配','80 年代','Eddie Van Halen',fx=.5,fy=.3)),(41.2,P('frp','少了\n微調螺絲','他早期拿到的那一版','冷知識','同型號零件',tint=True,fx=.5,fy=.5)),(46.4,P('frt','三塊\n小鐵片','珠寶師傅的發明','','同型號',fx=.3,fy=.6,z=1.25))]
C56=[(0,'搖桿一壓吉他就走音','Whammy bars knocked guitars out of tune,'),(2.7,'一個做珠寶的人，乾脆把弦鎖死','so a jewelry maker just locked the strings.'),(5.7,'他叫佛洛伊德．羅斯，Floyd Rose','His name is Floyd Rose.'),(8.95,'1963 年 15 歲開始彈吉他，後來當過珠寶工','He took up guitar in 1963 at 15, and later made jewelry.'),(13.2,'他迷深紫色樂團，Deep Purple','He loved Deep Purple,'),(15.8,'愛狂壓搖桿，卻最受不了走音','loved the whammy bar, and hated going out of tune.'),(18.85,'他發現問題出在弦會在上弦枕上滑動','The strings, he found, slid across the nut:'),(22.4,'一壓一放音就跑掉','one dive and the pitch was gone.'),(24.4,'1976 年，他用切寶石的模具','In 1976, using gem-cutting tools,'),(27.0,'做出一個能夾住弦的黃銅上弦枕','he made a brass nut that clamps the strings.'),(30.0,'之後他再把琴橋那端也鎖住','Then he locked the bridge end too,'),(32.5,'1979 年拿到美國專利','and got a US patent in 1979.'),(34.8,'艾迪．范海倫，Eddie Van Halen，用上之後','Once Eddie Van Halen used it,'),(38.0,'它成了 80 年代金屬吉他的標配','it became standard on 80s metal guitars.'),(41.2,'冷知識：范海倫早期拿到的那一版','Fun fact: his early version'),(44.1,'還沒有後來那排微調螺絲','didn’t have the fine tuners yet.'),(46.4,'收藏起來，下次看到琴頭上有三塊小鐵片夾住弦','Save this. See three clamps on a headstock?'),(50.3,'你就知道那是珠寶師傅的發明了','You’ll know a jeweler invented them.')]
S57=[(0,P('turtle','撥片以前\n是龜殼','最高級的，用玳瑁磨出來','','紅海，埃及，2022',True,first=True,color=True,ty=820,fx=.45,fy=.45)),(5.6,P('turtle','玳瑁\n是海龜','殼又硬，又帶一點彈性','','紅海，埃及，2022',tint=True,fx=.3,fy=.3,z=1.5)),(10.4,N(feather)),(15.4,N(chip,'acc')),(20.3,big('1922','紐約，Luigi D’Andrea',560,INK,'改用賽璐珞做撥片')),(26.7,P('p26','便宜\n又好切','賽璐珞：早期的塑膠','','各式撥片',tint=True,fx=.5,fy=.5)),(30.0,P('cel','仿出\n玳瑁花紋','','','塑膠撥片',fx=.8,fy=.75,z=1.7,tint=False)),(32.65,N(cites)),(39.3,P('pshop','棕色斑紋\n是塑膠','現在常見的撥片','','吉他店的撥片牆',tint=True,fx=.5,fy=.5)),(44.4,P('turtle','你就知道\n它在模仿誰','收藏起來','','紅海，埃及，2022',True,color=True,ty=800,fx=.55,fy=.45,z=1.0))]
C57=[(0,'以前最高級的吉他撥片，是用玳瑁的殼一片片磨出來的','The finest picks were once carved from tortoiseshell.'),(5.6,'玳瑁是一種海龜','It comes from the hawksbill sea turtle:'),(7.4,'牠的殼又硬，又帶一點彈性','hard, with a little flex.'),(10.4,'早年有人用羽毛管撥弦','Early players used feather quills,'),(12.7,'後來玳瑁殼成了撥片的主流','then tortoiseshell took over.'),(15.4,'但玳瑁很脆，容易缺角','But it was brittle and chipped easily,'),(18.0,'邊緣還得一直重新拋光','and the edges needed constant polishing.'),(20.3,'1922 年，紐約的路易吉．丹德烈亞','In 1922, New York’s Luigi D’Andrea'),(24.7,'改用賽璐珞做撥片','switched to celluloid.'),(26.7,'賽璐珞是早期的塑膠，便宜好切','An early plastic: cheap, easy to cut,'),(30.0,'後來還做出了仿玳瑁的花紋','and later made to look like tortoiseshell.'),(32.65,'1973 年，國際公約 CITES 簽訂','In 1973 the CITES treaty was signed;'),(36.4,'玳瑁殼的國際買賣從此被禁止','international trade in the shell was later banned.'),(39.3,'現在常見的棕色斑紋撥片','That brown mottled pattern on today’s picks'),(41.6,'那花紋其實是塑膠仿出來的','is plastic imitating shell.'),(44.4,'收藏起來，下次看到棕色斑紋的撥片','Save this. Next time you see one,'),(47.4,'你就知道它在模仿誰了','you’ll know what it’s copying.')]
S58=[(0,P('slinky','你的細弦\n是他改的','一個樂器行老闆','','Ernie Ball 弦｜示意',True,first=True,tint=False,color=True,ty=820,fx=.42,fy=.5)),(6.2,note('ERNIE\nBALL','1957 年，加州 Tarzana\n開了一間吉他店',mx=360,y=620)),(11.8,N(fat)),(16.75,N(bend)),(20.75,two('FENDER','GIBSON','兩家都拒絕')),(25.1,N(swap)),(30.4,big('1962','推出自己的細弦套組',560)),(33.4,P('slinky','螢光色\n包裝','','','Ernie Ball 弦｜示意',color=True,fx=.42,fy=.45,z=1.1)),(35.1,note('SLINKY','Fender 和 Gibson\n最後也跟著出一樣的粗細',mx=300,y=760)),(40.7,P('evh77','推得很順\n就謝謝他','你用 09 還是 10？','','示意：Eddie Van Halen',True,tint=True,ty=780,fx=.5,fy=.45))]
C58=[(0,'你彈的細弦，是一個樂器行老闆','Your light strings exist because a shop owner'),(3.1,'看客人推不動弦，才做出來的','saw customers who couldn’t bend theirs.'),(6.2,'1957 年，厄尼．包爾，Ernie Ball','In 1957, Ernie Ball'),(9.1,'在加州 Tarzana 開了一間吉他店','opened a guitar shop in Tarzana, California.'),(11.8,'當時電吉他出廠配的弦很粗','Electric guitars came with heavy strings;'),(14.5,'連第三弦都是纏繞弦','even the third was wound.'),(16.75,'很多年輕人想學唱片裡的推弦，卻怎麼推都推不動','Kids tried to copy the bends on records, and couldn’t.'),(20.75,'他建議 Fender 和 Gibson 出細一點的弦','He asked Fender and Gibson for lighter strings.'),(23.75,'兩家都拒絕了','Both said no.'),(25.1,'他乾脆拿掉最粗的那根','So he dropped the thickest string'),(27.05,'再拿一根斑鳩琴的弦，當新的第一弦','and added a banjo string on top.'),(30.4,'1962 年，他推出自己的細弦套組','In 1962 he launched his own light set,'),(33.4,'包裝還用了螢光色','in neon packaging.'),(35.1,'這套弦後來叫做 Slinky','They became Slinky,'),(37.4,'Fender 和 Gibson 最後也跟著出一樣的粗細','and Fender and Gibson ended up copying the gauges.'),(40.7,'收藏起來，下次推弦推得很順','Save this. Next time a bend feels easy,'),(43.1,'你就知道該謝謝誰了','you’ll know who to thank.')]
S59=[(0,P('cry','哇哇效果器\n是意外','工程師原本在改音箱開關','','Cry Baby 踏板',first=True,tint=True,fx=.5,fy=.55)),(5.9,big('1966','THOMAS ORGAN 公司',560,INK,'負責在美國生產 Vox 音箱')),(11.4,note('BRAD\nPLUNKETT','年輕工程師，被派去改\nSuper Beatle 音箱','ink',mx=320,y=620)),(17.2,N(swit,'acc')),(22.2,N(wah)),(32.4,N(ped,'acc')),(37.5,note('DEL\nCASHER','吉他手試彈之後說：\n它最適合吉他','ink',mx=360,y=620)),(42.6,P('mccoy','CLYDE\nMcCOY','老闆想賣給管樂手，用了他的名字','1967','本人，1942',tint=False,fx=.5,fy=.25)),(48.8,P('vwah','它本來是\n學小號的','收藏起來','','King Vox-Wah，1968',tint=True,fx=.5,fy=.1,z=1.0))]
C59=[(0,'哇哇效果器，是工程師在改音箱的開關時','The wah pedal was invented by accident'),(4.5,'意外做出來的','while fixing an amp switch.'),(5.9,'1966 年，美國的 Thomas Organ 公司','In 1966, Thomas Organ'),(9.0,'負責在美國生產 Vox 音箱','built Vox amps for the US market.'),(11.4,'年輕工程師布萊德．普倫基特','Young engineer Brad Plunkett'),(14.95,'被派去改 Super Beatle 音箱','was told to rework the Super Beatle amp.'),(17.2,'他的任務，是把一個很貴的中頻開關','His job: replace a pricey mid-range switch'),(20.05,'換成便宜的電晶體電路','with a cheap transistor circuit.'),(22.2,'測試時，大家發現這個電路一轉','In testing, turning the circuit'),(24.8,'會發出哇、哇的聲音','made a “wah-wah” sound.'),(27.4,'聽聽看：哇哇效果','Listen: the wah effect'),(32.4,'他們把電路塞進 Vox 風琴的音量踏板','They put it in a Vox organ volume pedal,'),(35.45,'變成用腳踩的效果器','so you could work it with your foot.'),(37.5,'吉他手德爾．卡舍，Del Casher','Guitarist Del Casher'),(40.1,'試彈之後，認為它最適合吉他','tried it and said it belonged on guitar.'),(42.6,'但老闆想賣給管樂手','But the boss wanted horn players.'),(44.75,'1967 年上市時，還用了小號手 Clyde McCoy 的名字','In 1967 it launched under trumpeter Clyde McCoy’s name.'),(48.8,'收藏起來，下次聽到吉他在哇哇叫','Save this. When a guitar goes wah-wah,'),(51.6,'你就知道它本來是學小號的了','you’ll know it was copying a trumpet.')]
CB='Vinnie Bell，1967 新聞片'
S60=[(0,P('sitar','吉他彈出\n西塔琴','電西塔琴','','Star 電西塔琴',True,first=True,tint=True,ty=820,fx=.5,fy=.85,z=1.0)),(4.9,big('1960s','很多西方樂團想加西塔琴',430)),(9.7,note('太難學','錄音室的吉他手\n根本沒空從頭練','ink',mx=310,y=760)),(14.9,P('bell','VINNIE\nBELL','錄音室吉他手，和 Danelectro 動腦筋','',CB,fx=.6,fy=.4)),(20.1,N(buzz)),(26.2,N(symp)),(36.6,P('bell','CORAL','會彈吉他，就會彈西塔琴','1967',CB,tint=True,fx=.75,fy=.75,z=1.5)),(43.0,note('CRY LIKE\nA BABY','The Box Tops\n裡面那段西塔琴聲就是它',mx=330,y=620)),(47.85,P('bell','可能\n是吉他','下次聽到 60 年代老歌的西塔琴','',CB,True,tint=True,ty=780,fx=.62,fy=.5))]
C60=[(0,'有一把電吉他，彈起來的聲音','There’s an electric guitar'),(2.8,'像印度的西塔琴','that sounds like an Indian sitar.'),(4.9,'1960 年代，很多西方樂團都想在歌裡加進西塔琴','In the 1960s, Western bands all wanted sitar.'),(9.7,'但西塔琴很難學','But it’s hard to learn,'),(11.95,'錄音室的吉他手根本沒空從頭練','and session players had no time.'),(14.9,'錄音室吉他手文尼．貝爾，Vinnie Bell','Session player Vinnie Bell'),(17.85,'和 Danelectro 一起動腦筋','worked out a fix with Danelectro:'),(20.1,'他們做了一種特殊琴橋','a special bridge'),(22.4,'讓弦一振動，就發出西塔琴那種嗡嗡聲','that makes the strings buzz like a sitar.'),(26.2,'琴身上還多了 13 根共鳴弦','The body also had 13 sympathetic strings'),(28.9,'會跟著主弦一起響','that ring along.'),(31.0,'聽聽看：電西塔琴','Listen: the electric sitar'),(36.6,'1967 年，它用 Coral 品牌上市','In 1967 it launched as the Coral,'),(39.65,'賣點是會彈吉他，就會彈西塔琴','pitched as: play guitar, play sitar.'),(43.0,'The Box Tops 的〈Cry Like a Baby〉','On The Box Tops’ “Cry Like a Baby,”'),(45.3,'裡面那段西塔琴聲就是它','that sitar sound is this guitar.'),(47.85,'收藏起來，下次聽到 60 年代老歌裡的西塔琴','Save this. That sitar in a 60s song'),(51.6,'你就知道，那可能是吉他了','might just be a guitar.')]
CK='Joseph Kekuku，《洛杉磯時報》1912'
S61=[(0,P('quint','把吉他\n平放在腿上','夏威夷少年發明的新聲音','','Kekuku’s Hawaiian Quintet 報導',False,first=True,tint=True,fx=.5,fy=.38,z=1.25)),(5.85,P('kek','JOSEPH\nKEKUKU','來自歐胡島的 Laie','',CK,fx=.5,fy=.3)),(11.2,big('1880s','在檀香山的男校念書',430,INK,'Kamehameha')),(15.4,N(spike)),(20.45,N(comb,'acc')),(25.4,P('steel','STEEL\nGUITAR','弦架高，用鋼棒在弦上滑','','Steel guitar',tint=False,fx=.5,fy=.5)),(30.95,P('bop','巡迴\n美國本土','《Bird of Paradise》有夏威夷樂手演出','1904','示意：《Bird of Paradise》廣告',tint=True,fx=.5,fy=.5)),(34.95,note('藍調滑音','有學者認為\n也受到夏威夷吉他影響','ink',mx=240,y=760)),(39.8,P('steel','從夏威夷\n滑過來的','收藏起來','','Steel guitar',True,tint=True,ty=780,fx=.55,fy=.6))]
C61=[(0,'夏威夷有個少年，把吉他平放在腿上彈','A Hawaiian teenager laid his guitar on his lap'),(4.1,'發明了一種新聲音','and found a new sound.'),(5.85,'他叫約瑟夫．凱庫庫，Joseph Kekuku','His name was Joseph Kekuku,'),(9.3,'來自歐胡島的 Laie','from Laie on Oahu.'),(11.2,'1880 年代，他在檀香山的 Kamehameha 男校念書','In the 1880s he studied at Kamehameha in Honolulu.'),(15.4,'傳說他在鐵軌邊撿到一根道釘','Legend says he found a railroad spike'),(18.15,'拿回宿舍，往琴弦上滑','and slid it along the strings.'),(20.45,'也有一說，是他用梳子背面滑過琴弦','Others say it was the back of a comb.'),(23.55,'真相早就沒人知道','Nobody really knows.'),(25.4,'他後來把弦架高，用光滑的鋼棒在弦上滑','He raised the strings and slid a smooth steel bar:'),(29.15,'這就是 steel guitar','the steel guitar.'),(30.95,'1904 年，他離開夏威夷，到美國本土巡迴演出','In 1904 he left Hawaii to tour the mainland.'),(34.95,'有學者認為，後來藍調的滑音彈法','Some historians say blues slide'),(37.7,'也受到夏威夷吉他的影響','was shaped by Hawaiian guitar.'),(39.8,'收藏起來，下次聽到吉他滑來滑去的聲音','Save this. When you hear a guitar slide,'),(43.0,'你就知道，它是從夏威夷來的了','you’ll know it came from Hawaii.')]
S62=[(0,P('chain','琴頭像\n一把扇子','葡萄牙吉他','','António Chainho',True,first=True,tint=True,ty=820,fx=.72,fy=.4)),(4.95,P('pg2','葡萄牙\n吉他','','','葡萄牙吉他',color=True,fx=.5,fy=.55)),(7.0,N(key12)),(10.45,P('eng','祖先是\n英國吉他','從英國傳進葡萄牙','18 世紀','English guitar',tint=True,fx=.5,fy=.75)),(15.5,note('要用\n鑰匙轉','Preston 弦鈕',mx=330,y=620)),(20.3,N(fanh,'acc')),(25.6,two('里斯本','科英布拉','分成兩種')),(28.75,note('更亮','里斯本款的聲音','acc',mx=420,y=860)),(30.75,P('fado','法朵','在歌手的唱句之間回應旋律','','José Malhoa《O Fado》，1910',color=True,fx=.5,fy=.4)),(36.3,note('CARLOS\nPAREDES','把它彈到了全世界','ink',mx=330,y=640)),(41.4,P('chain','那串閃亮\n的琴聲','下次聽到法朵，就認得它','','António Chainho',True,tint=False,ty=780,fx=.6,fy=.5,z=1.05))]
C62=[(0,'葡萄牙有一種吉他','Portugal has a guitar'),(2.4,'琴頭長得像一把打開的小扇子','whose headstock looks like an open fan.'),(4.95,'它就叫葡萄牙吉他','It’s simply called the Portuguese guitar:'),(7.0,'有 12 根鋼弦，兩根一組，共 6 組','twelve steel strings in six pairs.'),(10.45,'它的祖先之一，是 18 世紀從英國傳進來的英國吉他','One ancestor is the English guitar, which arrived in the 1700s.'),(15.5,'英國吉他的弦鈕，要拿一把小鑰匙來轉','Its tuners were turned with a little key,'),(18.35,'叫做 Preston 弦鈕','called Preston tuners.'),(20.3,'19 世紀，葡萄牙師傅把弦鈕排成扇形','In the 1800s, Portuguese makers fanned them out'),(23.7,'才塞得下更多弦','to fit more strings.'),(25.6,'今天它分成里斯本和科英布拉兩種','Today there’s a Lisbon type and a Coimbra type.'),(28.75,'里斯本款聲音更亮','Lisbon sounds brighter.'),(30.75,'在里斯本的 Alfama 老城區','In Lisbon’s old Alfama quarter,'),(32.85,'它在法朵歌手的唱句之間回應旋律','it answers fado singers between their lines.'),(36.3,'名家卡洛斯．帕雷德斯，Carlos Paredes','Master player Carlos Paredes'),(39.3,'把它彈到了全世界','took it around the world.'),(41.4,'收藏起來，下次聽到法朵','Save this. Next time you hear fado,'),(43.4,'你就知道，那串閃亮的琴聲是扇子琴頭彈的了','you’ll know that sparkle comes from the fan.')]
E4={'g56':('#D9482B',S56,C56),'g57':('#3FA08F',S57,C57),'g58':('#C3CF3A',S58,C58),'g59':('#E08A2C',S59,C59),'g60':('#D65A8A',S60,C60),'g61':('#3E9BC0',S61,C61),'g62':('#E2A33B',S62,C62)}
if __name__=='__main__':
    k=sys.argv[1];A,S,Cc=E4[k];src='gs'+k[1:]+'.mp4';du=float(subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration','-of','csv=p=0',src]).decode().strip().strip(','));render(k,hx(A),S,Cc,src,f'out_{k}.mp4',G6,du,stills=f'st_{k}.jpg' if len(sys.argv)>2 else None)
