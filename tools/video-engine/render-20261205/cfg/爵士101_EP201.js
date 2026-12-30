/* 爵士101 EP201｜爵士長笛（音檔 58.80 秒；12/8 自跑 SenseVoice 對時；聽音檔確認：只念中文名「赫比曼恩」「艾瑞克多爾菲」，括號英文沒念，中文字幕拿掉括號） */
var CFG={channel:'爵士101',ep:'EP201',short:'爵士長笛',theme:'jazz',tag:'JAZZ 101 · 爵士小故事',mood:'modal',timing:'爵士101_EP201_timing.json',
fix:{8:'像赫比・曼恩把長笛帶進拉丁與靈魂爵士，',10:'而鬼才樂手艾瑞克・多爾菲更猛，'},
sc:[
 {k:0,c:C2('長笛只能','待在交響樂團？'),a:{fx:'hall',t:'ORCHESTRA'},s:[['chordthin',0.4]]},
 {k:2,c:C2('音色太溫柔','被鼓聲淹沒'),a:{fx:'bars',max:10,items:[{t:'鼓',v:10,lab:'很大聲',at:0.4},{t:'長笛',v:3,lab:'太小聲',at:1.4}]},s:[['drumfill',0.5],['pop',1.5]]},
 {k:4,c:C2('早期','確實是這樣'),a:{fx:'stamp',t:'沒錯'},s:[['stamp',0.4]]},
 {k:5,c:C2('麥克風進步','1950 年代'),a:'i:mic',s:[['switch',0.4]]},
 {k:7,c:C2('把長笛','徹底玩壞'),a:{fx:'notesflow'},s:[['whoosh',0.3]]},
 {k:8,c:C2('赫比·曼恩','拉丁、靈魂爵士'),a:{fx:'cards',items:[{t:'拉丁',at:0.8},{t:'靈魂爵士',at:1.6},{t:'舞曲律動',at_k:9}]},s:[['pop',0.9],['pop',1.7],['ding','k9']]},
 {k:10,c:C2('艾瑞克·多爾菲','像鳥叫、像尖叫'),a:{fx:'cards',items:[{t:'像鳥叫',at_k:11},{t:'像尖叫',at:3.6},{t:'野性嘶吼',at_k:12}]},s:[['flap','k11'],['pop',3.7],['crash','k12']]},
 {k:13,c:C2('超酷技巧','邊唱邊吹'),a:{fx:'stamp',t:'邊唱邊吹'},s:[['stamp','k14']]},
 {k:15,c:C2('吹氣的同時','喉嚨發聲'),a:{fx:'list',items:[{t:'吹氣',at:0.3},{t:'＋喉嚨發聲',at_k:16},{t:'沙啞、粗獷的顆粒感',at_k:17}]},s:[['pop',0.4],['pop','k16'],['ding','k17']]},
 {k:19,c:C2('優雅樂器','變節奏武器'),a:{fx:'truefalse',a:'古典',l1:'優雅',b:'爵士',l2:'武器'},s:[['stamp',0.5],['stamp','k20']]},
 {k:21,c:C2('最反差的','長笛演出？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:22,c:C2('留言','跟我分享'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'In your mind, is the flute only played in formal wear in a symphony orchestra?'],
 [2,'Many people think the flute is too gentle and too quiet, and would be drowned out by the drums in a noisy jazz bar.'],
 [4,'In the early days, that was true.'],
 [5,'But after microphone technology improved, starting in the 1950s, a group of jazz musicians completely reinvented the flute.'],
 [8,'Herbie Mann brought the flute into Latin and soul jazz, playing with a super groovy dance feel;'],
 [10,'and the genius Eric Dolphy went even further, making the flute sound like birdsong, like screaming, even a wild roar.'],
 [13,'Jazz flutists also developed a really cool technique called "singing while playing."'],
 [15,'As the player blows, their throat also makes a sound,'],
 [17,'adding a raspy, rough grain to the normally clear flute tone, sounding nothing like classical music.'],
 [19,'An elegant classical instrument instantly became a powerful rhythmic weapon in jazz.'],
 [21,'What\'s the most surprising, coolest flute performance you\'ve ever heard?'],
 [22,'Share it with me in the comments.']
]};
