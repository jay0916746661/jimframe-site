/* 爵士101 EP213｜Bitches Brew 剪出來的名盤（音檔 56.00 秒；12/8 自跑 SenseVoice 對時） */
var CFG={channel:'爵士101',ep:'EP213',short:'剪刀名盤',theme:'jazz',tag:'JAZZ 101 · 爵士小故事',mood:'modal',timing:'爵士101_EP213_timing.json',
sc:[
 {k:0,c:C2('一氣呵成？','靠剪刀剪出來'),a:{fx:'stamp',t:'剪出來的'},s:[['stamp','k2']]},
 {k:3,c:C2('1969 年','十幾位樂手'),a:{fx:'year',v:1969},s:[['stamp',0.6]]},
 {k:5,c:C2('電吉他、電鋼琴','兩套鼓'),a:{fx:'list',items:[{t:'小號、薩克斯風',at:0.3},{t:'電吉他、好幾台電鋼琴',at_k:6},{t:'兩套鼓一起打',at_k:7}]},s:[['pop',0.4],['switch','k6'],['drumfill','k7']]},
 {k:8,c:C2('沒有完整樂譜','三天狂飆即興'),a:{fx:'count',to:3,u:'天'},s:[['tick',0.4]]},
 {k:11,c:C2('好幾小時盤帶','交給製作人'),a:{fx:'cards',items:[{t:'盤帶',at:0.4},{t:'提歐馬塞羅',at_k:13}]},s:[['pop',0.5],['ding','k13']]},
 {k:14,c:C2('像電影剪接師','剪開、拼貼'),a:{fx:'list',items:[{t:'刀片剪開',at_k:15},{t:'重新拼貼',at:1.6},{t:'加回音',at:2.6},{t:'重複貼上節奏',at_k:16}]},s:[['pop','k15'],['pop',1.7],['whoosh',2.7],['pop','k16']]},
 {k:17,c:C2('1970 年','Bitches Brew'),a:{fx:'vinyl',t:'BITCHES BREW',y:'1970'},s:[['needle',0.4]]},
 {k:19,c:C2('爵士＋搖滾＋迷幻','融合爵士開山作'),a:{fx:'cards',items:[{t:'爵士',at:0.3},{t:'搖滾',at:0.8},{t:'迷幻電子',at:1.3}]},s:[['pop',0.4],['pop',0.9],['pop',1.4]]},
 {k:21,c:C2('後製剪貼','算作弊嗎？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:23,c:C2('留言','告訴我'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'Many people assume jazz albums were all recorded in one take, but this legendary album was actually made with scissors.'],
 [3,'In 1969, Miles Davis packed more than a dozen musicians into the studio:'],
 [5,'not just trumpet and sax, but electric guitar, several electric pianos, even two drum kits playing at once.'],
 [8,'They had no full score, just a few simple chord sketches, and improvised wildly in the studio for three days straight.'],
 [11,'Afterward, hours of tape were all handed to producer Teo Macero.'],
 [14,'Like a film editor, Macero cut sections apart with a razor blade, spliced them back together, added echo effects,'],
 [16,'and even pasted the same rhythm section in again and again.'],
 [17,'The result was "Bitches Brew," released in 1970.'],
 [19,'It mixed jazz, rock and psychedelic electronics together, becoming the founding work of jazz fusion.'],
 [21,'Do you think jazz pieced together in post-production counts as cheating?'],
 [23,'Tell me in the comments.']
]};
