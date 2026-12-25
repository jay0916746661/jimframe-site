/* 爵士101 EP190｜三分鐘的唱片（音檔 61.28 秒；12/8 自跑 SenseVoice 對時，場景以子句序號 k 起算） */
var CFG={channel:'爵士101',ep:'EP190',short:'三分鐘唱片',theme:'jazz',tag:'JAZZ 101 · 爵士小故事',mood:'swing',timing:'爵士101_EP190_timing.json',
sc:[
 {k:0,c:C2('每一首','只有三分鐘'),a:{fx:'count',to:3,u:'分鐘'},s:[['tick',0.3]]},
 {k:1,c:C2('不是不想吹','是唱片裝不下'),a:{fx:'vinyl',t:'78 RPM',y:'3 MIN'},s:[['needle',0.3]]},
 {k:3,c:C2('三、四零年代','短短一首'),a:{fx:'cards',items:[{t:'三零年代',at:0.6},{t:'四零年代',at:1.2}]},s:[['pop',0.4]]},
 {k:7,c:C2('78 轉','蟲膠唱片'),a:{fx:'vinyl',t:'78 RPM',y:'3–4 MIN'},s:[['needle',0.3]]},
 {k:9,c:C2('現場吹十分鐘','錄音砍一半'),a:{fx:'bars',max:10,items:[{t:'俱樂部現場',v:10,lab:'10 分鐘',at:0.3},{t:'錄音室',v:3,lab:'3 分鐘',at_k:11}]},s:[['ding',0.4],['buzz','k11']]},
 {k:12,c:C2('1948 年','長播黑膠'),a:{fx:'year',v:1948},s:[['stamp',0.6]]},
 {k:13,c:C2('33⅓ 轉','LP'),a:{fx:'vinyl',t:'LP',y:'33⅓'},s:[['needle',0.3]]},
 {k:15,c:C2('一面','二十幾分鐘'),a:{fx:'bars',max:40,items:[{t:'78 轉',v:4,lab:'3–4 分',at:0.3},{t:'LP 單面',v:22,lab:'二十幾分',at:1.0},{t:'整張專輯',v:40,lab:'40 分以上',at_k:16}]},s:[['ding',0.4],['ding',1.1],['ding','k16']]},
 {k:17,c:C2('科技革命','解放爵士'),a:{fx:'stamp',t:'解放'},s:[['stamp',0.5]]},
 {k:19,c:C2('不用趕時間','長篇即興'),a:{fx:'notesflow'},s:[['whoosh',0.3]]},
 {k:21,c:C2('五零年代','傳世名盤'),a:{fx:'vinyl',t:'LP',y:'1950s'},s:[['needle',0.3]]},
 {k:23,c:C2('三分鐘小品？','十分鐘長篇？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:26,c:C2('留言','告訴我'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'Every track on early jazz records was only about three minutes long.'],
 [1,'Not because musicians didn\'t want to play longer, but because the record couldn\'t hold more.'],
 [3,'Have you noticed that jazz recordings from the 1930s and 40s are almost all short, ending in about three minutes?'],
 [7,'That\'s because they used 78 rpm shellac records, and one side held only three to four minutes.'],
 [9,'In a club, musicians could improvise for ten minutes,'],
 [10,'but in the studio, they had to watch the stopwatch and cut their solos in half.'],
 [12,'Then in 1948, Columbia Records launched the 33⅓ rpm long-playing record,'],
 [14,'what we now know as the LP.'],
 [15,'Recording time per side jumped to over twenty minutes, and a whole album could hold more than forty.'],
 [17,'This technological revolution set jazz free.'],
 [19,'Musicians no longer had to rush, and could build emotion and stretch out long improvisations in the studio.'],
 [21,'Many of the legendary jazz albums of the 1950s were products of this vinyl revolution.'],
 [23,'When you listen to jazz, do you prefer a neat three-minute piece, or a ten-minute-plus improvisation?'],
 [26,'Tell me in the comments.']
]};
