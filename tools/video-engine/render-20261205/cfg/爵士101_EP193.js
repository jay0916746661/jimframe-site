/* 爵士101 EP193｜Comping 伴奏的藝術（音檔 59.84 秒；12/8 自跑 SenseVoice 對時，場景以子句序號 k 起算） */
var CFG={channel:'爵士101',ep:'EP193',short:'Comping',theme:'jazz',tag:'JAZZ 101 · 爵士小故事',mood:'club',timing:'爵士101_EP193_timing.json',
sc:[
 {k:0,c:C2('手懸半空','不照拍子彈'),a:'i:piano',s:[['ding',0.4]]},
 {k:3,c:C2('流行樂','穩穩踩每一拍'),a:{fx:'beatgrid',mode:'steady'},s:[['tick',0.3]]},
 {k:6,c:C2('搶拍、停住','空好幾拍'),a:{fx:'beatgrid',mode:'comp'},s:[['pop',0.5]]},
 {k:10,c:C2('不是彈錯','Comping'),a:{fx:'stamp',t:'COMPING'},s:[['stamp',0.5]]},
 {k:13,c:C2('穩拍交給','低音提琴和鼓'),a:{fx:'cards',items:[{t:'低音提琴',at:0.6},{t:'鼓',at:1.3}]},s:[['pop',0.7],['drumfill',1.4]]},
 {k:15,c:C2('鋼琴的任務','跟獨奏者對話'),a:{fx:'cards',items:[{t:'鋼琴',at:0.4},{t:'⇄',at:1.0},{t:'獨奏者',at:1.6}]},s:[['pop',0.5],['pop',1.7]]},
 {k:17,c:C2('薩克斯風吹得密','鋼琴就留白'),a:{fx:'beatgrid',mode:'comp'},s:[['pop',0.4]]},
 {k:19,c:C2('換氣的空檔','丟和弦回應'),a:{fx:'bubble',t:'和弦回應'},s:[['pop',0.5]]},
 {k:22,c:C2('耳朵分一半','給鋼琴的空隙'),a:{fx:'spot'},s:[['hush',0.3]]},
 {k:26,c:C2('你會注意','伴奏樂器嗎？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:28,c:C2('留言','告訴我'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'Watch a jazz pianist accompany a band, and their hands often hover in mid-air, refusing to play on the beat.'],
 [3,'If you\'re used to pop music, the piano usually lands firmly on every beat, laying a foundation for the singer.'],
 [6,'But in jazz, the pianist seems to break all the rules,'],
 [8,'jumping ahead, stopping short, even leaving several beats empty.'],
 [10,'They\'re not making mistakes. In jazz this is called "comping," the art of accompaniment.'],
 [13,'In a jazz band, keeping time is the job of the bass and the drums.'],
 [15,'Freed from that, the pianist\'s task becomes "talking with the soloist."'],
 [17,'When the sax plays dense lines, the piano leaves space;'],
 [19,'when the sax pauses for breath, the piano answers with a chord or two, like two people chatting.'],
 [22,'So at a live jazz show, don\'t just watch the lead player.'],
 [24,'Give half your ear to the gaps in the piano, and you\'ll hear a brilliant silent conversation.'],
 [26,'When you listen to music, do you pay attention to the accompanying instruments?'],
 [28,'Tell me in the comments.']
]};
