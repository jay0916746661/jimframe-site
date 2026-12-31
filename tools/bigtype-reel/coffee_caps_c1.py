"""咖啡101 換大字新版 第一批字幕（秒數由 faster-whisper 對原片旁白）"""
def K(s):
    o=[]
    for l in s.strip().split('\n'):
        t,z,e=l.split('|');o.append((float(t),z,e))
    return o
CAP=dict(
tp13=K('''0|你每天買的超商咖啡|The convenience-store coffee you buy daily
1.54|其實失敗過兩次|actually failed twice.
4|1985 年，統一超商|In 1985, President Chain Store,
5.8|參考美國經驗|borrowing an idea from the US,
7.02|在門市放現煮咖啡|put brewed coffee in its stores
8.9|讓客人自己倒|for customers to pour themselves.
10.44|前總經理徐重仁笑說|Former president Hsu Chung-jen joked:
12.3|倒掉的咖啡|more coffee was poured away
13.46|比賣出去的還多|than was ever sold.
15.44|2001 年再推街角咖啡館|In 2001 came a “street corner café”.
17.64|市場反應還是不好|The response was still poor,
19.28|很快收掉|and it soon closed.
20.88|2004 年第三次出手|In 2004, the third try:
22.74|品牌叫 CITY CAFE|a brand called CITY CAFE.
24.6|2007 年，找桂綸鎂代言|In 2007, Gwei Lun-mei became its face.
27.45|2015 年，營收第一次|In 2015, sales topped
29.31|突破 100 億元|NT$10 billion for the first time.
30.45|2019 年的報導說|A 2019 report said
32.37|一年賣出 3.2 億杯|320 million cups sold in a year,
34.37|平均每秒 10 杯|about ten every second.
36.69|2023 年|In 2023,
37.35|營收超過 170 億元|sales passed NT$17 billion.
40.01|專業點|Pro tip.
40.67|超商用的是全自動咖啡機|Stores use fully automatic machines.
43.15|從磨豆到萃取|From grinding to extraction,
44.71|按一個鍵就完成|one button does it all.
46.63|咖啡豆磨成粉之後|Once beans are ground,
48.07|香氣分子容易揮發|aroma escapes easily
49.77|也氧化得更快|and oxidation speeds up.
50.93|所以專家說|So experts say
52.15|買一台磨豆機|buying a grinder
53.41|勝過買一包高級咖啡粉|beats buying premium ground coffee.
55.39|下次經過超商，點一杯咖啡|Next time, order a cup
58.01|聽聽磨豆的聲音|and listen to the beans grind.
59.57|這杯咖啡是失敗兩次|This cup failed twice
61.73|才走到你手上的|before it reached your hand.'''),
ep76=K('''0|台灣咖啡不是從古坑開始的|Taiwan coffee didn’t begin in Gukeng,
2.32|但讓它出名的是古坑|but Gukeng made it famous.
5.06|1884 年|In 1884,
6.06|英國商人把咖啡苗帶進台灣|British traders brought coffee seedlings in.
8.36|最早種在三峽|The first were planted in Sanxia.
10.48|日本統治後|Under Japanese rule,
11.4|把咖啡當高級經濟作物|coffee became a premium cash crop.
13.36|1930 年代，日本公司|In the 1930s, a Japanese company
15.6|從國外引進苗木|imported seedlings
17.2|在古坑荷苞山大規模種咖啡|and planted Gukeng’s Hebao Hill at scale.
20.9|1941 年產量到頂|Output peaked in 1941,
22.66|接著被二戰打垮|then the war crushed it.
24.74|戰後，荷苞山改成經濟農場|After the war it became a state farm.
27.04|1958 年靠美援|In 1958, with US aid,
28.74|在斗六蓋了咖啡加工廠|a coffee factory rose in Douliu.
31.4|後來古坑改種竹筍、茶|Later Gukeng turned to bamboo, tea,
33.88|檳榔、柳丁|betel nut and oranges.
34.82|咖啡幾乎荒廢|Coffee was nearly abandoned.
37.0|1999 年 921 大地震後|After the 1999 earthquake,
39.08|鄉公所拿咖啡|the township used coffee
40.54|幫災區重新站起來|to help the area recover.
42.5|2003 年第一屆台灣咖啡節|At the first Taiwan Coffee Festival in 2003,
45.06|古坑咖啡一夕爆紅|Gukeng coffee took off overnight.
47.4|專業點|Pro tip.
48.4|咖啡帶大約在|The coffee belt runs roughly
49.6|北緯 25 度到南緯 30 度之間|from 25° north to 30° south.
52.46|台灣橫跨北回歸線|Taiwan sits on the Tropic of Cancer,
54.34|剛好落在咖啡帶最北的邊緣|right at the belt’s northern edge.
56.9|所以喝台灣豆|So a cup of Taiwan beans
58.18|就像喝一杯從咖啡帶邊界|is like drinking a flavour
60.4|長出來的味道|grown at the belt’s border.'''),
ep66=K('''0|被稱為世界第一包的|What’s called the world’s first
1.68|三合一咖啡|3-in-1 coffee mix
2.64|誕生在韓國|was born in Korea.
4.38|韓戰期間|During the Korean War,
5.32|美軍把即溶咖啡帶進韓國|US troops brought in instant coffee.
8.1|1970 年|In 1970,
9.3|東西食品跟通用食品合資|Dongsuh Foods partnered with General Foods
11.64|引進麥斯威爾的技術|and brought in Maxwell House know-how.
13.92|1976 年 12 月|In December 1976,
15.38|他們把咖啡、奶精和糖|they put coffee, creamer and sugar
17.68|混進同一包|into one packet.
19.22|當時叫|It was then called
19.92|麥斯威爾咖啡混合包|Maxwell House Coffee Mix.
22.22|麥馨是 80 年代才用的名字|The name Maxim came in the 1980s.
25.12|97 年金融危機|In the 1997 financial crisis,
26.42|公司砍開銷|companies cut costs
27.7|員工改在辦公室自己泡|and staff made their own at work.
29.76|一包不到 100 韓元|At under 100 won a packet,
31.7|成了上班族的休息時間|it became the office break.
33.9|2022 年|In 2022,
35.1|兩名礦工受困 9 天|two miners trapped for nine days
37.04|靠 30 包咖啡混合包|lived on 30 packets of coffee mix
39.1|撐到獲救|until they were rescued.
40.4|現在的麥馨摩卡金|Today Maxim Mocha Gold
42.04|平均每秒賣出約 170 條|sells about 170 sticks a second.
44.72|專業點|Pro tip.
46.14|奶精和糖的任務|The job of creamer and sugar
47.7|是把即溶咖啡的苦味壓下去|is to mask instant coffee’s bitterness.
50.4|一條 12 克|One 12 g stick
51.54|大約 50 大卡|has about 50 kcal,
52.8|其中糖就占 6 克|and 6 g of it is sugar.
54.9|一包三合一|One little 3-in-1
56.22|就是韓國快快快文化|is Korea’s “hurry, hurry” culture
58.12|最小的單位|in its smallest unit.'''),
tp14=K('''0|一杯咖啡 35 元|“Coffee for NT$35.”
1.52|這句口號，最早不是超商喊的|Convenience stores didn’t say it first.
4.86|1993 年|In 1993,
5.84|台北南京東路和光復南路口|at Nanjing E. and Guangfu S. Roads, Taipei,
8.22|開了一家丹堤咖啡|a Dante Coffee opened,
10.42|店名取自寫《神曲》的|named after the author of The Divine Comedy,
12.14|義大利詩人但丁|the Italian poet Dante.
14.04|創辦人方淑宜|Founder Fang Shu-yi
15.22|拿出 600 萬元的嫁妝|used her NT$6 million dowry
16.86|開第一家店|to open the first shop.
17.95|招牌咖啡一杯 35 元|House coffee cost NT$35.
20.48|她喊出平價咖啡的口號|She coined the budget-coffee slogan
22.5|卻沒有去註冊|but never registered it.
24.2|後來壹咖啡也用了這句話|Later, eCoffee used the line too.
26.24|平價咖啡遍地開花|Budget coffee was everywhere.
28.6|全盛時期，丹堤在海內外|At its peak, Dante had
31.02|有 152 家店|152 shops at home and abroad
32.48|年營收 11 億元|and NT$1.1 billion a year.
34.7|之後超商咖啡和新連鎖崛起|Then stores and new chains rose,
37.22|店數減少|and its shops dwindled.
38.26|2020 年，八方雲集入股|In 2020, Bafang Yunji bought in.
40.74|專業點|Pro tip.
41.96|很多店的招牌咖啡|Many house coffees
43.5|用配方豆|use a blend:
44.38|把不同產地的豆子混在一起|beans from different origins, mixed.
46.9|目的是截長補短|The aim is balance,
48.48|修飾單一豆子的缺點|hiding any one bean’s flaws.
50.5|就算每批生豆不同|Even as green beans vary,
51.98|也能調整比例|the ratio can be adjusted
53.24|讓每次喝到同樣的香氣|so it smells the same every time.
55.86|下次經過南京東路|Next time you pass Nanjing E. Road
57.42|和光復南路口|and Guangfu S. Road,
58.55|想想 30 多年前|think of 30-odd years ago:
60.45|丹堤一杯 35 元的咖啡|Dante’s NT$35 coffee
62.4|就是在這裡開賣的|first went on sale here.'''),
ep83=K('''0|第一屆世界咖啡師大賽|At the first World Barista Championship,
1.78|冠軍不是義大利人|the winner wasn’t Italian.
3.6|是挪威人|He was Norwegian.
5.48|2000 年|In 2000,
6.28|摩納哥蒙地卡羅|in Monte Carlo, Monaco,
7.84|一個會展中心的小角落|in a corner of a convention centre,
10.16|大約 17 位咖啡師上台|some 17 baristas took the stage
12.06|面對三位評審|before three judges.
13.4|每人要做濃縮、卡布奇諾|Each made espresso, cappuccino
15.78|和一杯自創飲品|and a signature drink.
17.8|冠軍是在奧斯陸開店的|The winner ran a shop in Oslo:
19.62|羅伯特．托雷森|Robert Thoresen.
21.14|他後來開烘豆廠|He later opened a roastery
22.46|帶動北歐淺焙|and drove Nordic light roasting.
24.3|今天的規則是 15 分鐘|Today’s rules: 15 minutes,
26.06|做 12 杯給 4 位感官評審|12 drinks for 4 sensory judges.
28.62|4 杯濃縮|Four espressos,
29.76|4 杯奶咖|four milk drinks,
30.68|4 杯創意飲品|four signature drinks.
32.74|專業點|Pro tip.
33.4|義大利濃縮協會的標準|The Italian espresso standard:
35.3|7 克粉、9 巴、25 秒|7 g, 9 bar, 25 seconds.
38.28|表面的克立瑪|The crema on top
39.22|是高壓把二氧化碳|is CO₂ forced into the coffee
41.06|壓進咖啡，和油脂乳化|and emulsified with its oils.
42.78|所以豆子太舊|So when beans are old,
44.3|二氧化碳跑光|the CO₂ is gone
45.46|克立瑪就薄|and the crema is thin.
47.12|從會場一角開始|From one corner of a hall,
48.5|做咖啡變成一門|making coffee became
50.06|要上台打分數的手藝|a craft scored on stage.'''))
