/* 爵士101 EP206｜吉爾·艾文斯（音檔 67.76 秒；12/8 自跑 SenseVoice 對時；「（Miles Davis）」音檔沒念，中文字幕拿掉；Gil Evans、Sketches of Spain 有念；RIAA 年份口白沒提，畫面也不放） */
var CFG={channel:'爵士101',ep:'EP206',short:'吉爾艾文斯',theme:'jazz',tag:'JAZZ 101 · 爵士小故事',mood:'ballad',timing:'爵士101_EP206_timing.json',
fix:{16:'他跟邁爾士・戴維斯合作的《西班牙素描》（Sketches of Spain）等經典專輯，'},
sc:[
 {k:0,c:C2('從不搶獨奏的','編曲大師'),a:{fx:'spot'},s:[['hush',0.3]]},
 {k:2,c:C2('邁爾士·戴維斯','把樂團交給他'),a:'i:trumpet',s:[['ding',0.4]]},
 {k:3,c:C2('吉爾·艾文斯','Gil Evans'),a:{fx:'stamp',t:'GIL EVANS'},s:[['stamp',0.5]]},
 {k:5,c:C2('以前跟管弦合作','小提琴當背景'),a:{fx:'cards',items:[{t:'小提琴',at_k:6},{t:'餐廳背景音樂？',at_k:7}]},s:[['pop','k6'],['buzz','k7']]},
 {k:8,c:C2('他完全','不這麼幹'),a:{fx:'stamp',t:'不這麼幹'},s:[['stamp',0.4]]},
 {k:9,c:C2('拿掉小提琴','加進少見樂器'),a:{fx:'list',items:[{t:'法國號',at_k:10},{t:'低音號',at:1.4},{t:'長笛',at:2.0},{t:'豎琴',at:2.6}]},s:[['pop','k10'],['pop',1.5],['pop',2.1],['pop',2.7]]},
 {k:11,c:C2('像畫家調色','混出音色'),a:{fx:'cards',items:[{t:'法國號',at:0.4},{t:'＋',at:1.0},{t:'長笛',at:1.6},{t:'＝新顏色',at_k:12}]},s:[['pop',0.5],['pop',1.7],['ding','k12']]},
 {k:13,c:C2('大編制','一起呼吸、搖擺'),a:{fx:'notesflow'},s:[['whoosh',0.3]]},
 {k:16,c:C2('西班牙素描','Sketches of Spain'),a:{fx:'vinyl',t:'SKETCHES OF SPAIN',y:'MILES · GIL'},s:[['needle',0.3]]},
 {k:17,c:C2('像電影配樂','一樣壯闊'),a:{fx:'hall',t:'CINEMATIC'},s:[['chordthin',0.4]]},
 {k:18,c:C2('沒有狂飆獨奏','也起雞皮疙瘩'),a:{fx:'list',items:[{t:'編曲',at_k:20},{t:'和聲',at:1.6},{t:'起雞皮疙瘩',at_k:21}]},s:[['ding','k20'],['ding',1.7],['ding','k21']]},
 {k:22,c:C2('三重奏？','大編制？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:24,c:C2('留言','告訴我'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'There was a master arranger who never fought for a solo on stage, yet even trumpeter Miles Davis handed him the whole band to lead.'],
 [3,'His name was Gil Evans, the most colorful arranger in jazz history.'],
 [5,'In the past, when jazz worked with orchestras, it often just meant a bunch of violins playing background accompaniment,'],
 [7,'sounding a lot like restaurant background music.'],
 [8,'But Gil Evans didn\'t do that at all.'],
 [9,'He simply dropped the usual violin strings and brought rarely heard instruments like French horn, tuba, flute and harp into a large wind ensemble,'],
 [11,'then, like a painter mixing colors, blended the sounds of different instruments together.'],
 [13,'In his scores, the big ensemble was no longer a backing act,'],
 [15,'but a giant instrument breathing and swinging along with the soloist.'],
 [16,'His classic albums with Miles Davis, like Sketches of Spain, pushed jazz to a new, cinematic, soundtrack-like scale.'],
 [18,'Gil Evans proved that even without blazing solos, arrangement and harmony alone can give you goosebumps.'],
 [22,'Do you prefer a lean trio, or a grand big-ensemble jazz sound?'],
 [24,'Tell me in the comments.']
]};
