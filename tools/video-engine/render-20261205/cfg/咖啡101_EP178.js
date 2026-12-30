/* 咖啡101 EP178｜星冰樂（對時沿用 12/3 coffee_timing；場景以子句序號 k 起算） */
/* 字幕照音檔：配音沒有念「（1995年）」，子句 17 改為「隔年夏天在北美開賣」；畫面不放商標圖 */
var CFG={channel:'咖啡101',ep:'EP178',short:'星冰樂',theme:'coffee',tag:'COFFEE 101 · 咖啡小故事',mood:'cafe',timing:'咖啡101_EP178_timing.json',
fix:{17:'隔年夏天在北美開賣，'},
sc:[
 {k:0,c:C2('星冰樂','星巴克發明？'),a:{fx:'cup',fill:'#c9a27a',foam:'#FFFFFF'},s:[['blend',0.3]]},
 {k:2,c:C2('原本是','別人的招牌'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:3,c:C2('冰沙咖啡','Frappuccino'),a:{fx:'cards',items:[{t:'冰沙咖啡',at:0.3}]},s:[['pop',0.4]]},
 {k:5,c:C2('不是','星巴克原創'),a:{fx:'stamp',t:'非原創'},s:[['stamp',0.6]]},
 {k:7,c:C2('1990年代初','波士頓'),a:{fx:'mappin',t:'波士頓',sub:'THE COFFEE CONNECTION'},s:[['pin2',0.4]]},
 {k:9,c:C2('Frappe','＋Cappuccino'),a:{fx:'cards',eq:'+',items:[{t:'Frappe',at:0.3},{t:'Cappuccino',at:1.4}]},s:[['pop',0.4],['pop',1.5]]},
 {k:10,c:C2('發明冷飲','註冊商標'),a:{fx:'stamp',t:'商標'},s:[['stamp','k11']]},
 {k:12,c:C2('高層','不太想賣'),a:{fx:'bubble',t:'不正統'},s:[['pop',0.6]]},
 {k:14,c:C2('1994','收購'),a:{fx:'year',v:1994},s:[['coins',0.3]]},
 {k:16,c:C2('重新研發','果汁機打'),a:{fx:'cup',fill:'#c9a27a',foam:'#FFFFFF',label:'隔年夏天'},s:[['blend',0.3]]},
 {k:18,c:C2('賣翻天','明星商品'),a:{fx:'list',items:[{t:'賣翻天',at:0.3,mark:'✓'},{t:'最賺錢的明星商品之一',at_k:19,mark:'✓'},{t:'改變年輕人喝咖啡',at_k:20,mark:'✓'}]},s:[['coins',0.3],['ding','k19'],['ding','k20']]},
 {k:21,c:C2('你最常點','哪一款？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:23,c:C2('留言','告訴我！'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'The Frappuccino, a summer must-order at Starbucks: do you think Starbucks invented it?'],
 [2,'It actually started as someone else\'s signature drink!'],
 [3,'When people think of blended coffee, Starbucks\' Frappuccino comes to mind first.'],
 [5,'But the name and the original version weren\'t created by Starbucks!'],
 [7,'In the early 1990s, a Boston coffee chain called "The Coffee Connection"'],
 [9,'combined the local milkshake "frappe" with "cappuccino," invented this cold drink, and registered the trademark.'],
 [12,'At first, Starbucks executives didn\'t really want to sell blended drinks; they felt it wasn\'t "real coffee."'],
 [14,'Then in 1994, Starbucks bought the company, and with it the Frappuccino trademark.'],
 [16,'They redeveloped it as a blender recipe and launched it in North America the next summer.'],
 [18,'It was a huge hit, quickly becoming one of Starbucks\' most profitable star products,'],
 [20,'and it changed how young people around the world drink coffee.'],
 [21,'Which Frappuccino do you order most at Starbucks, or do you stick to black coffee?'],
 [23,'Tell me in the comments!']
]};
