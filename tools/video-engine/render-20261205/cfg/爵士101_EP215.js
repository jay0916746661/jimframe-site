/* 爵士101 EP215｜邊拉邊哼的低音提琴（音檔 55.04 秒；12/8 自跑 SenseVoice 對時） */
var CFG={channel:'爵士101',ep:'EP215',short:'邊拉邊哼',theme:'jazz',tag:'JAZZ 101 · 爵士小故事',mood:'swing',timing:'爵士101_EP215_timing.json',
sc:[
 {k:0,c:C2('低音提琴','通常用手指撥'),a:'i:bass',s:[['ding',0.4]]},
 {k:1,c:C2('他偏用弓拉','還邊拉邊哼'),a:{fx:'stamp',t:'邊拉邊哼'},s:[['stamp','k2']]},
 {k:3,c:C2('史萊姆史都華','1930 年代末'),a:{fx:'cards',items:[{t:'史萊姆史都華',at:0.4},{t:'1930 年代末',at_k:4}]},s:[['pop',0.5],['pop','k4']]},
 {k:5,c:C2('原本拉小提琴','對琴弓拿手'),a:{fx:'cards',items:[{t:'小提琴',at:0.4},{t:'→ 低音提琴',at_k:6}]},s:[['pop',0.5],['pop','k6']]},
 {k:8,c:C2('同時哼出','高八度旋律'),a:{fx:'bars',max:10,items:[{t:'哼唱',v:9,lab:'高八度',at_k:10},{t:'低音提琴',v:4,lab:'同一旋律',at_k:10}]},s:[['ding','k10']]},
 {k:12,c:C2('一試','成主顧'),a:{fx:'stamp',t:'成功'},s:[['stamp',0.4]]},
 {k:13,c:C2('擦弦聲＋鼻音哼唱','超級洗腦'),a:{fx:'notesflow'},s:[['whoosh',0.3]]},
 {k:16,c:C2('跟史林蓋拉德','組成二人組'),a:{fx:'vinyl',t:'FLAT FOOT FLOOGIE',y:'HIT'},s:[['needle',0.4]]},
 {k:18,c:C2('查理帕克','迪吉葛拉斯彼'),a:{fx:'cards',items:[{t:'查理帕克',at:0.4},{t:'迪吉葛拉斯彼',at:1.4}]},s:[['pop',0.5],['pop',1.5]]},
 {k:19,c:C2('很酷？','很分心？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:21,c:C2('留言','告訴我'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'In jazz, the upright bass is usually plucked with the fingers,'],
 [1,'but this man insisted on bowing it, and humming along as he played.'],
 [3,'His name was Slam Stewart, and in the late 1930s this signature trick made him famous across the jazz world.'],
 [5,'He actually started out on violin before switching to bass, so he was especially good with the bow.'],
 [8,'One day he had a brainwave: what would it sound like if, while bowing,'],
 [10,'he hummed the same melody an octave higher at the same time?'],
 [12,'It worked like a charm.'],
 [13,'The thick, scraping sound of the bass, layered with his nasal, slightly humorous humming, sounded both strange and super catchy.'],
 [16,'Later he formed a duo with guitarist Slim Gaillard, scoring a hit with "Flat Foot Floogie" using this trick,'],
 [18,'and often played with masters like Charlie Parker and Dizzy Gillespie.'],
 [19,'Have you heard someone hum while bowing? Do you think it\'s cool, or distracting?'],
 [21,'Tell me in the comments.']
]};
