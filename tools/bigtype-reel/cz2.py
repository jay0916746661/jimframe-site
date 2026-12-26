"""輪播換大字版第二批：爵士 83、84、86–89、六弦 66–68、71"""
import cz;from cz import *
import eps7,csv
cz.LCR.update({k:v for k,v in eps4.LC.items() if isinstance(v,str)})
R={r['id']:r for r in csv.DictReader(open('/tmp/cv/q.csv',encoding='utf-8-sig'))}
def crop(i,n,k):
    p=R[i]['media'].split()[n-1].split('/')[-1];x=cv2.imread('/tmp/cv/o/'+p);assert x is not None,p;cv2.imwrite(f's/{k}.jpg',x[172:786,94:986],[1,96])
for a in[('jazz-ep83-c',1,'c_louis'),('jazz-ep87-c',1,'c_bird'),('jazz-ep87-c',2,'c_basie'),('jazz-ep87-c',4,'c_jaco'),('jazz-ep88-c',1,'c_wyn'),('jazz-ep88-c',2,'c_haydn'),('jazz-ep88-c',3,'c_nola'),('jazz-ep89-c',1,'c_ron')]:crop(*a)
for s,d in(('dbass/1','c_db'),('dbass/3','c_db2')):cv2.imwrite(f's/{d}.jpg',cv2.imread(f'/tmp/cv/cc/{s}.jpg'))
cz.CR.update({'c_louis':'Louis Armstrong｜Associated Booking Corp.｜公有領域','c_bird':'紐約 Birdland｜Ajay Suresh｜CC BY 4.0','c_basie':'Count Basie｜William P. Gottlieb｜公有領域','c_jaco':'Jaco Pastorius｜Chris Hakkens｜CC BY 2.0','c_wyn':'Wynton Marsalis｜Eric Delmar｜公有領域','c_haydn':'Haydn 畫像｜Thomas Hardy｜公有領域','c_nola':'紐奧良 Bourbon Street｜Diego Delso｜CC BY-SA 3.0','c_ron':'Ron Carter｜Marek Lazarski｜CC BY-SA 4.0','c_db':'示意：低音提琴，1733｜Didier Descouens｜CC BY-SA 4.0','c_db2':'示意：低音提琴｜大都會博物館｜CC0','blakey':'Art Blakey，1963｜Fotopersbureau De Boer｜CC0','rollins':'Sonny Rollins，2008｜RI-jim｜CC BY-SA 3.0','evans':'Bill Evans｜公有領域','ella3':'Ella Fitzgerald，1940｜Carl Van Vechten｜公有領域','miles':'Miles Davis｜Tom Palumbo｜CC BY-SA 2.0','md84':'Miles Davis，1984｜Rob Bogaerts／Anefo｜CC0','md24':'Miles Davis，1989｜Oliver Nurock｜CC BY 2.0','cc':'Chick Corea，2018｜Tore Sætre｜CC BY-SA 4.0','jr':'Joaquín Rodrigo 紀念像｜Mrexcel｜CC BY-SA 4.0','ramirez':'示意：古典吉他，1912｜大都會博物館｜公有領域','dragon':'Jimmy Page 的龍琴｜Eden, Janine and Jim｜CC BY 2.0','beck':'Jeff Beck，1972｜Klaus Hiltscher｜CC BY-SA 2.0','page77':'Jimmy Page（右），1977｜Jim Summaria｜CC BY-SA 3.0','rocky':'Rocky 展覽複製品｜Patrick Grace｜CC BY 2.0','pg':'Paul McCartney 與 George Harrison（右），1963｜Mikael J. Nordström｜公有領域','jg':'Jerry Garcia｜Carl Lender｜CC BY 2.0','wolf':'Wolf，Doug Irwin 製作｜Eden, Janine and Jim｜CC BY 2.0','harp':'示意：豎琴吉他，1917｜bobistraveling｜CC BY 2.0','mello':'示意：同類樂器，1922｜CC BY-SA 4.0'})
f=lambda n:next(m.__dict__[n] for m in(eps7,eps5,eps4) if n in m.__dict__)
def top(k,big,sub,h=800,color=False,**q):
    """上圖下字封面：照片解析度不夠滿版時用"""
    def d(F,A):
        bg(F,INK);paste(F,im(k,W,h,tint=None if color else A,color=color,**q),0,0,W,h,0);g=C(F);g.rect(0,h,W,14,A);L=big.split('\n');y,sz=title(g,9,big,64,h+175,950,165);g.rect(66,HH-128,150,12,A);g.tx(sub,66,HH-62,48,CRM,TM,mw=780);g.tx('→',1016,HH-60,80,A,BK,al=1);cred(g,crd(k),h-14)
    return d
def lst(big,L):
    def d(F,A):
        bg(F,INK);g=C(F);title(g,9,big,64,270,950,150)
        for i,(a,b) in enumerate(L):
            y=400+i*178;g.rect(64,y,952,160,A if i%2==0 else CRM,1,14);g.tx(str(i+1),104,y+118,110,INK,AN);g.tx(a,200,y+72,50,INK,BK,mw=790);g.tx(b,200,y+128,38,INK,TM,mw=790)
    return d
D2={
'jazz_ep83':('#D9472B',JZ,[cv('miles','不知道\n先聽哪一張','先聽這五張',fx=.42,fy=.4),lst('先聽這五張',[('Miles Davis〈Workin’〉','小號，輕鬆好入耳'),('Bill Evans Trio','Sunday at the Village Vanguard，適合晚上聽'),('Art Blakey〈Moanin’〉','鼓聲很大、很有勁'),('Sonny Rollins〈Saxophone Colossus〉','薩克斯風一路即興'),('Ella and Louis','一個清亮，一個沙啞')]),pc('blakey','','鼓聲很有勁','第三張，Art Blakey 的 Moanin’',h=740,fx=.55,fy=.4),lk('rollins','從這五張開始','小號、鋼琴、鼓、薩克斯風和人聲\n剛好都有','你第一張爵士唱片是哪張？',fx=.5,fy=.22)]),
'jazz_ep84':('#E0662B',JZ,[cv('md84','讓樂迷\n吵翻天','MILES DAVIS，1970 年',fx=.36,fy=.45),dia(f('gear'),'唱片叫 Bitches Brew\n插電的樂器比原聲的還多'),pc('md24','','只給一點和弦','他常常只給一點和弦和節奏，就叫大家開始\n製作人 Teo Macero 再把錄音剪開、重組',h=660,fx=.5,fy=.4),lk('md84','放給他聽','老樂迷說他背叛爵士，搖滾樂迷很喜歡\n它後來成為他第一張金唱片','插了電，還算爵士嗎？',fx=.36,fy=.45)]),
'jazz_ep86':('#C8A02B',JZ,[cv('cc','前奏\n借自古典','CHICK COREA 的〈Spain〉',fx=.44,fy=.42),pc('jr','1939','RODRIGO','前奏那段慢慢的旋律\n來自他寫的阿蘭輝茲協奏曲',h=640,fx=.5,fy=.2),pc('miles','1960','MILES 先錄過','唱片 Sketches of Spain 裡\n他就錄過阿蘭輝茲',h=640,fx=.5,fy=.3),lk('cc','先聽那段前奏','1972 年他和 Return to Forever 錄下 Spain\n前奏一結束，馬上變成拉丁節奏','你聽過阿蘭輝茲協奏曲嗎？',fx=.42,fy=.3)]),
'jazz_ep87':('#3A7FC4',JZ,[top('c_bird','寫給俱樂部\n的曲子','BIRDLAND，1977 年',h=760,fx=.5,fy=.5),pc('c_basie','','他常去聽他','作曲的 Joe Zawinul 剛到紐約時\n常在 Birdland 聽 Count Basie 的樂團',h=640,fx=.5,fy=0),num('1979','被唱成了葛萊美',['人聲團體 Manhattan Transfer 替它填詞','後來 Quincy Jones 翻唱，又拿了葛萊美']),lk('c_jaco','那是貝斯','開頭像口哨的旋律\n是 Jaco Pastorius 彈出的泛音','你聽過哪個版本？',fx=.5,fy=.3)]),
'jazz_ep88':('#B8862B',JZ,[top('c_wyn','同一年\n兩座葛萊美','WYNTON MARSALIS',h=780,fx=.5,fy=.4),pc('c_nola','1961','生在紐奧良','爸爸是鋼琴手\n十幾歲時，白天練古典，晚上吹爵士',h=640,fx=.5,fy=.5),pc('c_haydn','1984','爵士＋古典','同一個晚上拿下爵士獨奏獎\n和海頓小號協奏曲的古典獎',h=640,fx=.5,fy=.25),lk('c_wyn','兩個都選','隔年他又做了一次\n1997 年，還拿到普立茲音樂獎','古典和爵士，哪個更難？',fx=.5,fy=.4)]),
'jazz_ep89':('#4F9E6E',JZ,[top('c_ron','貝斯大師\n走進嘻哈','RON CARTER，1991 年',h=780,fx=.5,fy=.25),pc('c_db','','LOW END\nTHEORY','A Tribe Called Quest 的第二張專輯\nLow End 就是低音，重心都放在貝斯上',h=600,fx=.5,fy=.72),pc('c_db2','','不能有髒話','據說這是他答應的條件\n他在其中一首歌，彈了真正的原聲大貝斯',h=660,fx=.5,fy=.6),lk('c_ron','聽聽背後的貝斯','金氏世界紀錄列他為\n錄音最多的爵士貝斯手','你最喜歡哪首爵士嘻哈？',fx=.5,fy=.25)]),
'gs_ep66':('#C8553D',GT,[cv('dragon','自己畫了\n一條龍','搖滾巨星拿起顏料',color=True,fx=.42,fy=.8,z=1.15),pc('beck','1966','JEFF BECK 送的','這把 1959 年的 Telecaster 原本是他的\n他送給 Jimmy Page，當作謝禮',h=640,color=True,fx=.45,fy=.25),pc('page77','1967','先貼鏡子再畫龍','他先黏了 8 片圓鏡子，後來全部拆掉\n磨掉舊漆，親手畫上一條龍',h=640,color=True,fx=.75,fy=.35),lk('dragon','最後只剩琴頸','朋友想給他驚喜，把琴重新漆了一遍\n新漆毀了音色和線路','你會想在吉他上畫什麼？',color=True,fx=.42,fy=.75)]),
'gs_ep67':('#D65A8A',GT,[cv('rocky','熬夜漆的\n螢光琴','披頭四的一把 Strat',color=True,fx=.49,fy=.5),pc('pg','1965','GEORGE HARRISON','他派助理去買兩把 Strat\n同年用它彈了〈Nowhere Man〉的獨奏',h=640,fx=.75,fy=.3),dia(f('psy'),'1967 年，他拿螢光漆把琴塗滿\n琴頭還用了 Pattie Boyd 的指甲油'),lk('rocky','它叫 ROCKY','1969 年底，他才在琴頭\n寫上這把琴的名字','你會選什麼顏色？',color=True,fx=.49,fy=.5)]),
'gs_ep68':('#3E9B8F',GT,[cv('jg','一把叫狼\n一把叫老虎','死之華的吉他手',color=True,fx=.45,fy=.4),pc('wolf','1973','WOLF','Jerry Garcia 在琴上貼了狼貼紙\n製琴師 Doug Irwin 乾脆做成鑲嵌',h=700,color=True,fx=.5,fy=.72),num('2,000','小時，做一把 Tiger',['Irwin 花了 6 年，1979 年才交琴','2026 年在佳士得賣出超過 1100 萬美元']),lk('wolf','它可能有名字','下次看到吉他上有動物圖案\n就想起狼和老虎','你的吉他會叫什麼？',fx=.5,fy=.72)]),
}
if __name__=='__main__':
    rows=[]
    for k,(A,t,S) in D2.items():
        slides('/tmp/cv/n/'+k,hx(A),t,S);rows.append(np.hstack([cv2.resize(cv2.imread(f'/tmp/cv/n/{k}_{i}.jpg'),(400,500),interpolation=3) for i in(1,2,3,4)]))
    cv2.imwrite('/tmp/cv/p0.jpg',np.vstack(rows[:5]));cv2.imwrite('/tmp/cv/p1.jpg',np.vstack(rows[5:]))
