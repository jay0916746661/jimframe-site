/* 咖啡101 EP181｜站著喝（對時沿用 12/3 coffee_timing；場景以子句序號 k 起算） */
/* 字幕照音檔：Al banco 辨識得到；Al tavolo 聽不清楚（待查），字幕不放，子句 14 改為「但如果你選擇坐到座位區，」 */
var CFG={channel:'咖啡101',ep:'EP181',short:'站著喝',theme:'coffee',tag:'COFFEE 101 · 咖啡小故事',mood:'cafe',timing:'咖啡101_EP181_timing.json',
fix:{14:'但如果你選擇坐到座位區，'},
sc:[
 {k:0,c:C2('在義大利','別急著坐！'),a:{fx:'stamp',t:'先別坐'},s:[['stamp',0.6]]},
 {k:2,c:C2('坐著喝？','站著喝？'),a:{fx:'cards',eq:'vs',items:[{t:'坐下來喝',at:0.3},{t:'站著喝',at:1.1}]},s:[['pop',0.4],['pop',1.2]]},
 {k:4,c:C2('擠在','吧台前'),a:{fx:'list',items:[{t:'先結帳拿小票',at_k:7,mark:'1'},{t:'三口喝完',at_k:8,mark:'2'},{t:'不到三分鐘',at_k:9,mark:'3'}]},s:[['crowd',0.2],['ding','k7'],['ding','k8'],['ding','k9']]},
 {k:10,c:C2('兩種','價目表'),a:{fx:'truefalse',a:'站著喝',l1:'便宜',b:'坐著喝',l2:'較貴'},s:[['stamp',0.5],['stamp',1.5]]},
 {k:12,c:C2('站在吧台','Al banco'),a:{fx:'bars',max:4,items:[{t:'站吧台',v:1,lab:'1歐元多',at_k:13}]},s:[['coins','k13']]},
 {k:14,c:C2('坐座位區','多付桌費'),a:{fx:'bars',max:4,items:[{t:'站吧台',v:1,lab:'1歐元多',at:0},{t:'坐座位',v:2,lab:'翻倍',at_k:17},{t:'觀光區',v:4,lab:'3～4倍',at_k:18}]},s:[['coins','k17'],['coins','k18']]},
 {k:19,c:C2('站著喝','日常補給'),a:{fx:'list',items:[{t:'站著：快狠準、省錢',at_k:20,mark:'✓'},{t:'坐下：買空間與悠閒',at_k:22,mark:'✓'}]},s:[['ding','k20'],['ding','k22']]},
 {k:23,c:C2('站著省錢？','坐下拍照？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:26,c:C2('留言','告訴我！'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'Traveling in Italy? Don\'t rush to find a seat when you walk into a café!'],
 [2,'Because "sitting down" and "standing up" can differ in price several times over!'],
 [4,'Walk into a traditional Italian café and you\'ll see an interesting scene: everyone is crowded at the bar.'],
 [7,'Pay first, get a receipt, order an espresso, drink it in three sips and leave, all in under three minutes.'],
 [10,'They\'re not in a rush. Italian cafés simply have "two price lists"!'],
 [12,'Standing at the bar (al banco), an espresso may cost just over one euro;'],
 [14,'but if you sit in the seating area and have a waiter bring it over, a table or service charge is added to the bill.'],
 [17,'The price doubles instantly, and in tourist areas it can even be three or four times as much!'],
 [19,'For Italians, standing for coffee is a daily refuel, like drinking water: quick, efficient and cheap.'],
 [22,'Sitting down means paying for space and leisurely service.'],
 [23,'If you went to Italy, would you stand and save money like the locals, or pay to sit and take nice photos?'],
 [26,'Tell me in the comments!']
]};
