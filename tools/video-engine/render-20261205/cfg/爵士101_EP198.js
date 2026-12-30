/* 爵士101 EP198｜十二小節藍調（音檔 61.92 秒；12/8 自跑 SenseVoice 對時，場景以子句序號 k 起算） */
var CFG={channel:'爵士101',ep:'EP198',short:'十二小節',theme:'jazz',tag:'JAZZ 101 · 爵士小故事',mood:'blues',timing:'爵士101_EP198_timing.json',
sc:[
 {k:0,c:C2('數得出一到十二','就有地圖'),a:{fx:'beatgrid',mode:'bars12'},s:[['tick',0.3]]},
 {k:2,c:C2('看起來','都在亂彈？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:4,c:C2('心裡的地圖','十二小節藍調'),a:{fx:'beatgrid',mode:'bars12'},s:[['ding','k5']]},
 {k:6,c:C2('十二個小節','不斷循環'),a:{fx:'beatgrid',mode:'bars12',loop:1},s:[['tick',0.3]]},
 {k:8,c:C2('講笑話的','三段結構'),a:{fx:'beatgrid',mode:'bars12',rows_k:[9,10,11],labels:['主題','換角度','反轉']},s:[['ding','k9'],['ding','k10'],['ding','k11']]},
 {k:13,c:C2('喊一聲','降 B 調藍調'),a:{fx:'cards',items:[{t:'從沒見過面',at_k:14},{t:'不用看譜',at_k:16},{t:'合奏半小時',at_k:17}]},s:[['pop','k14'],['pop','k16'],['ding','k17']]},
 {k:18,c:C2('搖擺到咆勃','大師都寫過'),a:{fx:'cards',items:[{t:'搖擺樂',at:0.5},{t:'咆勃爵士',at:1.5}]},s:[['pop',0.6],['pop',1.6]]},
 {k:20,c:C2('心裡默數','一到十二'),a:{fx:'beatgrid',mode:'bars12',loop:1,solo:1},s:[['tick',0.3]]},
 {k:25,c:C2('你會','點頭數拍子嗎？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:27,c:C2('留言','告訴我'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'If you can count from one to twelve, you already hold one of jazz\'s most essential maps.'],
 [2,'Many people find jazz hard to follow, as if the musicians are just playing randomly.'],
 [4,'But they all carry a fixed map in their heads; the most common is called the "12-bar blues."'],
 [6,'However they improvise, the music is just twelve bars repeating over and over.'],
 [8,'Think of it like the three-part structure of a joke:'],
 [9,'the first four bars set up a theme, the middle four repeat it from another angle,'],
 [11,'the last four deliver the twist, and then it\'s back to the top for another round.'],
 [13,'How simple is this formula? Even three musicians who\'ve never met'],
 [15,'can just call out "blues in B-flat," and without any sheet music,'],
 [17,'go on stage and play together for half an hour without a dull moment.'],
 [18,'From early swing to later bebop, nearly every master wrote a 12-bar blues.'],
 [20,'Next time you listen to jazz, try silently counting one to twelve,'],
 [22,'and you\'ll suddenly realize those solos that seem out of control are all landing precisely in the grid.'],
 [25,'When you listen to jazz, do you nod along and count the beats?'],
 [27,'Tell me in the comments.']
]};
