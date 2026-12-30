/* 爵士101 EP195｜開場數拍子（音檔 66.96 秒；12/8 自跑 SenseVoice 對時，場景以子句序號 k 起算） */
var CFG={channel:'爵士101',ep:'EP195',short:'數拍子',theme:'jazz',tag:'JAZZ 101 · 爵士小故事',mood:'swing',timing:'爵士101_EP195_timing.json',
sc:[
 {k:0,c:C2('一、二','一二三四'),a:{fx:'beatgrid',mode:'count',at_k:1},s:[['tick','k1']]},
 {k:3,c:C2('One, two,','one two three four'),a:{fx:'beatgrid',mode:'count',at_k:6},s:[['tick','k6']]},
 {k:7,c:C2('只是提醒','準備開始？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:9,c:C2('短短兩小節','三個關鍵訊息'),a:{fx:'count',to:3,u:'個訊息'},s:[['ding',0.5]]},
 {k:12,c:C2('第一','速度'),a:{fx:'tempo',at_k:14},s:[['drumfill','k14']]},
 {k:15,c:C2('第二','音量'),a:{fx:'cards',items:[{t:'輕輕數 → 收斂',at_k:16},{t:'大聲喊 → 炸場',at_k:18}]},s:[['hush','k16'],['crash','k19']]},
 {k:20,c:C2('第三','搖擺感'),a:{fx:'beatgrid',mode:'swing'},s:[['ding',0.4]]},
 {k:25,c:C2('兩小節數對','整個對味'),a:{fx:'onetwo'},s:[['ding',0.9]]},
 {k:27,c:C2('別急著','跳過前奏'),a:'i:mic',s:[['pop',0.4]]},
 {k:30,c:C2('數拍子？','直接進歌？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:32,c:C2('留言','告訴我'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'Before a jazz tune starts, the bandleader often counts "one, two, one two three four," and that count decides the soul of the whole song.'],
 [3,'If you listen to live jazz or old records, you\'ve surely heard someone snapping their fingers and counting under their breath:'],
 [6,'"One, two, one two three four."'],
 [7,'Many people think it\'s just a reminder: "Get ready, here we go."'],
 [9,'But for jazz musicians, those two short bars carry at least three key messages.'],
 [12,'First, tempo. Counting fast or slow sets whether the song will race or sway.'],
 [15,'Second, volume. If the leader counts softly, everyone knows to start gently;'],
 [18,'if they shout it, the band usually explodes right after.'],
 [20,'The most important is the third: swing.'],
 [22,'Jazz rhythm isn\'t a rigid machine beat. The tone and accents of the count'],
 [24,'"lock in" the groove of the song in the air before it even begins.'],
 [25,'Get those two bars right, and the band comes in perfectly in sync.'],
 [27,'Next time you listen to jazz, don\'t skip the intro. Listen for that count.'],
 [30,'What\'s the coolest way to start: a count-off, or straight into the song?'],
 [32,'Tell me in the comments.']
]};
