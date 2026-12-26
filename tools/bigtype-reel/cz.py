"""輪播換大字版：爵士 76–82、六弦 58–65。python3 cz.py"""
from car import *
import eps2,eps4,eps5
LCR=eps5.LC if hasattr(eps5,'LC') else {};LCR={**json.load(open('lic.json')),**LCR}
CR={'carmen':'Carmen McRae，1960｜Associated Booking Corp.｜公有領域','bil':None,'monk':'Thelonious Monk，1947｜William P. Gottlieb｜公有領域','evans':'Bill Evans｜公有領域','kosma':'Joseph Kosma｜Fortepan／Szalay Zoltán｜CC BY-SA 3.0','mingus':'Charles Mingus，1976｜Tom Marcello｜CC BY-SA 2.0','faubus':'Orval Faubus｜公有領域','nine':'Little Rock Nine 與紐約市長 Wagner，1958｜LOC｜公有領域','ctd':eps2.__dict__.get('CC2') or eps5.__dict__.get('CC2'),'cte':eps2.__dict__.get('CC3') or eps5.__dict__.get('CC3'),'stock':'Karlheinz Stockhausen，1980｜Rob Croes／Anefo｜CC0','piano':'鋼琴示意｜FingerWiki｜CC BY-SA 4.0'}
NMK={'bbk':'B.B. King','magic':'示意：Magic Sam','pkeys':'鋼琴鍵','mull80':'Gerry Mulligan','chet':'Chet Baker','mull60':'Gerry Mulligan','sj11':'Sheila Jordan','sj85':'Sheila Jordan','sj10':'Sheila Jordan','bird':'Charlie Parker','slinky':'Ernie Ball 弦｜示意','evh77':'示意：Eddie Van Halen','cry':'Cry Baby 踏板','vwah':'King Vox-Wah，1968','mccoy':'Clyde McCoy，1942','sitar':'Star 電西塔琴','bell':'Vinnie Bell，1967 新聞片','quint':'Kekuku’s Hawaiian Quintet 報導','kek':'Joseph Kekuku，《洛杉磯時報》1912','steel':'Steel guitar','bop':'示意：《Bird of Paradise》廣告','chain':'António Chainho','eng':'English guitar','fado':'José Malhoa《O Fado》，1910','pg2':'葡萄牙吉他','factory':'Kalamazoo 老廠房','kzoo':'Kalamazoo 街景','h535':'Heritage H535','sweet':'Heritage Sweet 16','f4':'Gibson F-4 曼陀林','orv':'Orville Gibson','patent':'Orville Gibson 專利圖','l1':'Gibson L-1 與 A-4','a4':'Gibson A-4 曼陀林','seg62':'Andrés Segovia','segw':'Hilda Wiener 速寫','seg63':'Andrés Segovia','torres':'Torres 吉他','ramirez':'Segovia 的 Ramírez 吉他，1912'}
crd=lambda k:CR.get(k) or NMK[k]+'｜'+LCR[k]
def cv(k,big,sub,color=False,**q):
    if color:
        def d(F,A):
            paste(F,im(k,W,HH,color=True,**q),0,0,W,HH,0);g=C(F);g.grad(0,HH,0,HH*.3,.96,0);g.grad(0,0,0,260,.5,0)
            L=big.split('\n');y,sz=title(g,9,big,64,HH-300-(len(L)-1)*200,950,190);g.rect(66,y+44,150,12,A);g.tx(sub,66,y+126,48,CRM,TM,mw=760);g.tx('→',1016,y+130,80,A,BK,al=1);cred(g,crd(k),HH-36)
        return d
    return cover(k,big,sub,crd(k),**q)
pc=lambda k,y,big,l,**q:pic(k,y,big,l.split('\n'),crd(k),**q)
def dia(fn,l,base='ink'):
    def d(F,A):
        bg(F,{'ink':INK,'acc':A}[base]);g=C(F);q=g.c;q.save();q.translate(540,150);q.scale(.76,.76);q.translate(-540,-190);fn(g,9.,9.5,A);q.restore();c=INK if base=='acc' else CRM
        for i,s in enumerate(l.split('\n')):g.tx(s,66,1170+i*66,44,c,TM,mw=950)
    if base=='acc':d.__qualname__='num'
    return d
def lk(k,big,l,cta,color=False,**q):
    def d(F,A):
        bg(F,INK);paste(F,im(k,W,660,tint=None if color else A,color=color,**q),0,0,W,660,0);g=C(F);g.rect(0,660,W,14,A);y,_=title(g,9,big,64,830,950,140);body(g,l.split('\n'),66,y+84,42);g.rect(64,1190,952,110,A,1,16);g.tx(cta,540,1264,48,INK,BK,al=.5,mw=890);cred(g,crd(k),646)
    return d
f=lambda n:next(m.__dict__[n] for m in(eps5,eps4,eps2) if n in m.__dict__)
JZ,GT='JAZZ 101','THE GUITAR STORY 101';SV='收藏起來，下次就認得它'
D={
'jazz_ep76':('#3A7FC4',JZ,[cv('carmen','合寫的歌\n被偶像錄了','CARMEN McRAE',fx=.5,fy=.3),pc('carmen','1939','BILLIE HOLIDAY\n錄了它','她十七歲認識 Billie Holiday\n後來 Billie 錄下她參與創作的 Dream of Life',h=600,fx=.5,fy=.25),pc('monk','','CARMEN\nSINGS MONK','1980 年代末，她錄了一整張 Thelonious Monk 的歌\n她唱歌咬字清楚，常常故意唱在拍子後面一點',h=640,fx=.5,fy=.3),lk('carmen','想想那首歌','下次聽她唱歌，想想那首\n被前輩錄下的早年作品','你有沒有一直在學的偶像？',fx=.5,fy=.25)]),
'jazz_ep77':('#D9772B',JZ,[cv('evans','人人會彈\n的法國歌','AUTUMN LEAVES 的身世',fx=.45,fy=.55),pc('kosma','1946','原名「枯葉」','旋律是 Joseph Kosma 寫的\n法國電影《Les Portes de la nuit》用了它\n後來 Johnny Mercer 替它寫英文歌詞',h=640,fx=.5,fy=.3),num('NO.1','1955，美國排行榜',['Roger Williams 的鋼琴版','一首法國歌，變成美國冠軍曲']),last('爵士樂手\n為什麼愛它',steps,['和弦一圈一圈往下走，很好即興','1959 年 Bill Evans 三重奏的版本，至今是經典'],'你聽過哪個版本？留言告訴我')]),
'jazz_ep78':('#C8323A',JZ,[cv('mingus','歌詞\n被拿掉了','FABLES OF FAUBUS',fx=.5,fy=.5),pc('nine','1957','九個黑人學生','阿肯色州州長 Orval Faubus\n派國民兵擋著，不讓他們進學校\nMingus 很生氣，寫了一首曲子罵他',h=600,fx=.5,fy=.4),pc('faubus','1959','不准唱歌詞','唱片公司只讓他錄樂器的版本\n隔年他換一家小公司，把歌詞全部唱出來',h=620,fx=.5,fy=.42),lk('mingus','那些被拿掉的話','下次聽到沒有歌詞的版本\n就想想那些話','你覺得音樂該不該談政治？',fx=.5,fy=.6)]),
'jazz_ep79':('#3E93B8',JZ,[cv('ctd','先不要\n找旋律','CECIL TAYLOR 的鋼琴',fx=.42,fy=.5),pc('cte','1929','生在紐約','六歲學鋼琴，後來進了波士頓的音樂學院\n1956 年發了第一張專輯 Jazz Advance',h=640,fx=.4,fy=.35),pc('stock','','BARTÓK\nSTOCKHAUSEN','除了爵士，他也聽這些現代作曲家\n彈琴像在打鼓，手掌和前臂都壓在琴鍵上',h=600,fx=.55,fy=.3),lk('ctd','先聽力氣和速度','下次聽自由爵士\n不要急著找歌','你聽得下去自由爵士嗎？',fx=.42,fy=.5)]),
'jazz_ep80':('#3A7FC4',JZ,[cv('bbk','爵士為什麼\n有點憂鬱','BLUE NOTE',fx=.3,fy=.4),dia(f('bluen'),'早期美國南方的黑人歌手\n會把其中幾個音唱低一點'),dia(f('push'),'吉他手把弦往上推，把音拉高一點點\n鋼琴手把相鄰的兩個鍵一起按'),lk('pkeys','找找那幾個音','藍調、爵士和搖滾\n都多了一點苦味','你覺得哪一種音樂最「藍」？',fx=.5,fy=.6)]),
'jazz_ep81':('#E2A33B',JZ,[cv('mull80','台上\n沒有鋼琴','1952 年，洛杉磯',fx=.5,fy=.3,crop=(.1,.1,.9,.85)),pc('chet','','CHET BAKER','吹小號的，是當時還沒什麼名氣的他\n據說俱樂部很小，台上根本沒有鋼琴',h=720,fx=.5,fy=.25),dia(f('lines2'),'沒有鋼琴按和弦\n兩支管樂就自己對話、互相補位','acc'),lk('mull80','反而更清楚','下次聽爵士，想想少了一樣樂器\n有時聽得更清楚','你最喜歡什麼樣的編制？',fx=.5,fy=.25,crop=(.1,.1,.9,.85))]),
'jazz_ep82':('#C2527A',JZ,[cv('sj10','白天打字\n晚上唱歌','當了大約二十年的祕書',fx=.45,fy=.5),pc('bird','','百萬美元的耳朵','她年輕時迷上 Charlie Parker 的音樂\nParker 說，她有一對值一百萬美元的耳朵',h=680,fx=.5,fy=.3,crop=(.08,.08,.92,.92)),pc('sj85','1962','PORTRAIT\nOF SHEILA','她錄了這張專輯，還是繼續上班\n快六十歲才全心做音樂',h=600,fx=.5,fy=.15),lk('sj11','想起那位祕書','下次聽到人聲和貝斯對話\n就想起她','你白天做什麼，晚上做什麼？',fx=.45,fy=.2)]),
'gs_ep58':('#C3CF3A',GT,[cv('slinky','你的細弦\n是他改的','一個樂器行老闆',color=True,fx=.42,fy=.5),dia(f('bend'),'很多年輕人想學唱片裡的推弦\n卻怎麼推都推不動'),dia(f('swap'),'Fender 和 Gibson 都拒絕出細弦\n他乾脆自己換掉','ink'),lk('evh77','推得很順，謝謝他','1962 年推出細弦套組，後來叫 Slinky\n大廠最後也跟著出一樣的粗細','你用 09 還是 10？',fx=.5,fy=.35)]),
'gs_ep59':('#E08A2C',GT,[cv('cry','哇哇效果器\n是意外','工程師原本在改音箱開關',fx=.5,fy=.5),dia(f('wah'),'把很貴的中頻開關換成便宜的電路\n一轉，就發出哇、哇的聲音'),pc('mccoy','1967','用了他的名字','老闆想賣給管樂手\n上市時用了小號手 Clyde McCoy 的名字',h=640,fx=.5,fy=.2),lk('vwah','它本來學小號','吉他手 Del Casher 試彈之後\n認為它最適合吉他','你第一次聽到哇哇是哪首歌？',fx=.5,fy=.3)]),
'gs_ep60':('#D65A8A',GT,[cv('sitar','吉他彈出\n西塔琴','電西塔琴',fx=.5,fy=.85),pc('bell','','VINNIE BELL','西塔琴太難學，錄音室的吉他手沒空從頭練\n他和 Danelectro 一起動腦筋',h=640,fx=.6,fy=.35),dia(f('symp'),'琴身上多了 13 根共鳴弦\n會跟著主弦一起響'),lk('bell','可能是吉他','The Box Tops〈Cry Like a Baby〉\n裡面那段西塔琴聲就是它',SV,fx=.75,fy=.7)]),
'gs_ep61':('#3E9BC0',GT,[cv('quint','把吉他\n平放在腿上','夏威夷少年的新聲音',fx=.5,fy=.35),pc('kek','1880s','JOSEPH KEKUKU','傳說他在鐵軌邊撿到一根道釘\n拿回宿舍往琴弦上滑\n也有一說是用梳子，真相沒人知道',h=600,fx=.5,fy=.25),pc('steel','','STEEL GUITAR','把弦架高，用光滑的鋼棒在弦上滑\n這就是 steel guitar',h=680,fx=.5,fy=.5),lk('bop','從夏威夷滑過來的','有學者認為，藍調的滑音彈法\n也受到夏威夷吉他影響',SV,fx=.5,fy=.45)]),
'gs_ep62':('#E2A33B',GT,[cv('chain','琴頭像\n一把扇子','葡萄牙吉他',fx=.72,fy=.6),pc('eng','18 世紀','從英國傳來的','祖先之一是英國吉他\n弦鈕要拿一把小鑰匙來轉',h=620,fx=.5,fy=.75),dia(f('key12'),'12 根鋼弦，兩根一組，共 6 組\n今天分成里斯本和科英布拉兩種'),lk('fado','法朵裡那串琴聲','它在歌手的唱句之間回應旋律\nCarlos Paredes 把它彈到了全世界','你聽過法朵嗎？',color=True,fx=.5,fy=.35)]),
'gs_ep63':('#D9482B',GT,[cv('factory','GIBSON\n搬走了','老員工留在原廠',color=True,fx=.75,fy=.5),pc('kzoo','1917','KALAMAZOO','從這年起在 Parsons 街做琴\n1974 年納許維爾蓋了新廠，生產慢慢南移\n1984 年，老工廠關門',h=560,fx=.5,fy=.5),pc('h535','1985','五個老員工','隔年春天，在老廠房裡\n創立了 Heritage Guitars',h=660,fx=.5,fy=.75),lk('sweet','在老家做的琴','他們沿用 Gibson 留下的老工具\n還有老師傅的做法','公司要搬走，你會跟嗎？',fx=.5,fy=.7)]),
'gs_ep64':('#4F9E8F',GT,[cv('f4','GIBSON\n從曼陀林開始','創辦人最早做的不是吉他',fx=.5,fy=.8),pc('orv','1856','ORVILLE GIBSON','生在紐約州的農場\n到 Kalamazoo 的鞋店當了十幾年店員\n空閒時間，自己動手做曼陀林',h=600,fx=.5,fy=.1),pc('patent','1898','曼陀林專利','面板和背板都雕成拱形\n琴身裡面完全不放支撐木條',h=660,fx=.5,fy=.4),lk('l1','拱形從這裡來','1902 年，幾位本地商人出資成立公司\n下次看到拱形面板，就想到曼陀林',SV,fx=.35,fy=.4)]),
'gs_ep65':('#C8553D',GT,[cv('seg62','古典吉他\n靠一個人','才站上音樂廳',fx=.45,fy=.35),pc('segw','1893','ANDRÉS SEGOVIA','生在西班牙的 Linares\n幾乎沒有老師，技巧大多靠自己摸索',h=640,fx=.5,fy=.12),pc('seg63','150+','改編巴哈','他把巴哈等作曲家的作品改成吉他版\n超過 150 首\n1924 年巴黎登台，名聲傳遍國際',h=580,fx=.5,fy=.45),lk('ramirez','要先謝謝他','1940 年代，他和 Albert Augustine\n一起改良了尼龍弦','你在音樂廳聽過吉他獨奏嗎？',color=True,fx=.5,fy=.65)])}
if __name__=='__main__':
    os.makedirs('/tmp/cv/n',exist_ok=True);rows=[];ks=sys.argv[1:] or list(D)
    for k in ks:
        A,t,S=D[k];slides('/tmp/cv/n/'+k,hx(A),t,S);rows.append(np.hstack([cv2.resize(cv2.imread(f'/tmp/cv/n/{k}_{i}.jpg'),(400,500),interpolation=3) for i in(1,2,3,4)]))
    for j in range(0,len(rows),4):cv2.imwrite(f'/tmp/cv/n_{j//4}.jpg',np.vstack(rows[j:j+4]))
