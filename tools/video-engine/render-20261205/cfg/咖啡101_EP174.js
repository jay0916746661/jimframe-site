/* 咖啡101 EP174｜分段注水（對時沿用 12/3 coffee_timing；場景以子句序號 k 起算） */
var CFG={channel:'咖啡101',ep:'EP174',short:'分段注水',theme:'coffee',tag:'COFFEE 101 · 咖啡小故事',mood:'cafe',timing:'咖啡101_EP174_timing.json',
sc:[
 {k:0,c:C2('倒一下','停一下？'),a:{fx:'pourover',pours:[0.5,2.0,3.5]},s:[['pour',0.5],['pour',2.0],['pour',3.5]]},
 {k:3,c:C2('分成','三到五段'),a:{fx:'pourover',pours:[0.6,2.4,4.2,6.0,7.6]},s:[['pour',0.6],['pour',2.4],['pour',4.2],['pour',6.0],['pour',7.6]]},
 {k:7,c:C2('分段注水','斷水'),a:{fx:'cards',items:[{t:'分段注水',at:0.3},{t:'斷水',at:1.8}]},s:[['pop',0.4],['pop',1.9]]},
 {k:8,c:C2('一口氣倒完','一刀流'),a:{fx:'pourover',mode:'one',pours:[0.3],t:'一刀流'},s:[['pour',0.3],['pour',1.5]]},
 {k:10,c:C2('味道清爽','容易太淡'),a:{fx:'list',items:[{t:'清爽、乾淨',at_k:11,mark:'✓'},{t:'容易沖太淡',at_k:12,mark:'✗'}]},s:[['ding','k11'],['buzz','k12']]},
 {k:13,c:C2('分幾次倒','延長接觸'),a:{fx:'pourover',pours:[0.6,2.4,4.2],t:'延長接觸時間'},s:[['pour',0.6],['pour',2.4],['pour',4.2]]},
 {k:18,c:C2('微調','酸甜苦'),a:{fx:'cards',items:[{t:'酸',at:0.4},{t:'甜',at:0.9},{t:'苦',at:1.4}]},s:[['pop',0.5],['pop',1.0],['pop',1.5]]},
 {k:20,c:C2('冠軍的','四六沖煮法'),a:{fx:'bars',max:60,items:[{t:'調酸甜',v:40,lab:'40%',at_k:21},{t:'定濃淡',v:60,lab:'60%',at_k:22}]},s:[['ding','k21'],['ding','k22']]},
 {k:24,c:C2('沒有','絕對對錯'),a:{fx:'truefalse',a:'分段注水',l1:'可以',b:'一刀流',l2:'也行'},s:[['stamp',0.5],['stamp',1.5]]},
 {k:27,c:C2('分段？','一刀流？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:29,c:C2('留言','分享沖法！'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'When making pour-over, why do baristas pour a little, stop, then pour again? Can\'t they pour it all at once?'],
 [3,'Watch a barista make pour-over: they rarely pour all the water in one go, but slowly in three, even five stages.'],
 [7,'In pour-over, this is called "pulse pouring" or "staged pouring."'],
 [8,'If you pour everything at once, the so-called "one-pour" method, the water runs quickly through the grounds.'],
 [11,'The result is usually light and clean, but it\'s easy to end up too weak.'],
 [13,'On the other hand, if you pour in several stages, the water level drops each time you pause,'],
 [17,'extending the contact time, and letting you fine-tune the balance of acidity, sweetness and bitterness.'],
 [20,'Like the famous "4:6 method" from a world brewing champion: the first 40% of the water tunes acidity and sweetness,'],
 [22,'and the last 60%, poured in stages, sets the strength and body of the cup.'],
 [24,'Of course, there\'s no absolute right or wrong. It depends on the taste you want.'],
 [27,'Do you usually pour in stages, or go for the quick "one-pour"?'],
 [29,'Share your method in the comments!']
]};
