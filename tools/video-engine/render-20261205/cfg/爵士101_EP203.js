/* 爵士101 EP203｜艾靈頓公爵《神聖音樂會》（音檔 74.24 秒；12/8 自跑 SenseVoice 對時；括號英文音檔都有念） */
var CFG={channel:'爵士101',ep:'EP203',short:'神聖音樂會',theme:'jazz',tag:'JAZZ 101 · 爵士小故事',mood:'bigband',timing:'爵士101_EP203_timing.json',
sc:[
 {k:0,c:C2('魔鬼的音樂','搬進大教堂'),a:{fx:'stamp',t:'魔鬼的音樂？'},s:[['stamp','k1']]},
 {k:3,c:C2('1965 年 9 月','舊金山'),a:{fx:'year',v:1965},s:[['stamp',0.6]]},
 {k:4,c:C2('格雷斯大教堂','Grace Cathedral'),a:{fx:'mappin',t:'格雷斯大教堂',sub:'SAN FRANCISCO'},s:[['pin2',0.4]]},
 {k:5,c:C2('祭壇前的鋼琴','艾靈頓公爵'),a:'i:piano',s:[['chordthin',0.4]]},
 {k:7,c:C2('晚年最重視的作品','神聖音樂會'),a:{fx:'vinyl',t:'SACRED CONCERTS',y:'1965'},s:[['needle',0.4]]},
 {k:10,c:C2('大樂團、唱詩班','踢踏舞'),a:{fx:'cards',items:[{t:'大樂團',at:0.4},{t:'唱詩班',at:1.4},{t:'踢踏舞',at_k:11}]},s:[['pop',0.5],['pop',1.5],['drumfill','k11']]},
 {k:12,c:C2('保守的年代','引來抗議'),a:{fx:'stamp',t:'抗議'},s:[['stamp','k14']]},
 {k:15,c:C2('先慎重禱告','才答應演出'),a:{fx:'spot'},s:[['hush',0.3]]},
 {k:17,c:C2('用自己的語言','向上天祈禱'),a:{fx:'bubble',t:'爵士＝我的語言'},s:[['pop',0.5]]},
 {k:20,c:C2('一連三套','歐美教堂巡迴'),a:{fx:'count',to:3,u:'套'},s:[['tick',0.4]]},
 {k:22,c:C2('這輩子','最重要的事'),a:{fx:'trophy'},s:[['ding',0.5]]},
 {k:24,c:C2('在大教堂','聽一場爵士？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:26,c:C2('留言','告訴我'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'Back then, many people still called jazz "the devil\'s music," yet one master moved an entire big band into a cathedral.'],
 [3,'In September 1965, Grace Cathedral in San Francisco hosted a performance like no other.'],
 [5,'Leading from the piano before the altar was legendary jazz composer Duke Ellington.'],
 [7,'This wasn\'t an ordinary concert, but the work he valued most in his later years, called the "Sacred Concerts."'],
 [10,'On stage, besides a full jazz big band and a choir, he even brought in a tap dancer to beat out rhythms on the cathedral floor.'],
 [12,'In that conservative era, bringing bar-room jazz drums and trumpets into a solemn church drew protests from moral guardians.'],
 [15,'In fact, Ellington first prayed carefully and wondered whether he was worthy before agreeing to perform.'],
 [17,'He believed everyone prays to heaven in their own language, and later used that line as a song title in his third concert;'],
 [19,'jazz was his language.'],
 [20,'He went on to write three Sacred Concerts, touring cathedrals across Europe and America,'],
 [22,'and he himself said it was the most important thing he had ever done.'],
 [24,'If you had the chance, would you want to hear jazz in a grand cathedral?'],
 [26,'Tell me in the comments.']
]};
