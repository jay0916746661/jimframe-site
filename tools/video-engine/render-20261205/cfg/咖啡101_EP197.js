/* 咖啡101 EP197｜Einspänner 維也納咖啡（音檔 78.48 秒；句首沿用 12/3 coffee_timing，子句 12/8 自跑對時；馬車夫典故照口白標「傳說」） */
var CFG={channel:'咖啡101',ep:'EP197',short:'維也納咖啡',theme:'coffee',tag:'COFFEE 101 · 咖啡小故事',mood:'cafe',timing:'咖啡101_EP197_timing.json',
sc:[
 {k:0,c:C2('維也納咖啡','黑咖啡＋鮮奶油'),a:{fx:'cup',fill:'#3b2316',foam:'#FFFFFF',label:'VIENNA'},s:[['pour',0.4]]},
 {k:3,c:C2('在維也納','有個超酷的名字'),a:{fx:'mappin',t:'維也納',sub:'WIEN · AUSTRIA'},s:[['pin2',0.4]]},
 {k:5,c:C2('Einspänner','單馬馬車'),a:{fx:'stamp',t:'EINSPÄNNER'},s:[['stamp','k7']]},
 {k:9,c:C2('咖啡','為什麼叫馬車？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:10,c:C2('傳說','19 世紀的冬天'),a:{fx:'cards',items:[{t:'傳說',at:0.3},{t:'一手握韁繩',at_k:11},{t:'一手拿咖啡',at_k:12}]},s:[['pop',0.4],['pop','k11'],['pop','k12']]},
 {k:13,c:C2('容易灑出來','一下就涼掉'),a:{fx:'list',items:[{t:'顛簸灑出來',at:0.3,mark:'✗'},{t:'寒風吹涼',at_k:14,mark:'✗'}]},s:[['buzz',0.4],['wind','k14']]},
 {k:15,c:C2('聰明的','維也納人'),a:{fx:'cup',fill:'#3b2316',adds:[{t:'Mokka',at_k:17,col:'#3b2316'},{t:'雙份濃縮',at_k:18,col:'#3b2316'}]},s:[['pour','k17'],['pour','k18']]},
 {k:19,c:C2('鋪上','超厚冷鮮奶油'),a:{fx:'cup',fill:'#3b2316',foam:'#FFFFFF',adds:[{t:'冷鮮奶油',at:0.4,col:'#FFFFFF'}]},s:[['pop',0.5]]},
 {k:20,c:C2('天然的','隔熱蓋子'),a:{fx:'list',items:[{t:'鎖住熱氣',at_k:21,mark:'✓'},{t:'放著慢慢喝',at_k:22,mark:'✓'},{t:'晃動不易濺出',at_k:24,mark:'✓'}]},s:[['ding','k21'],['ding','k22'],['ding','k24']]},
 {k:25,c:C2('千萬別攪散','冰火交融'),a:{fx:'cup',fill:'#3b2316',foam:'#FFFFFF',label:'冰 ⇣ 熱'},s:[['ding','k28']]},
 {k:29,c:C2('不攪拌派？','全攪勻派？'),a:{fx:'question'},s:[['pop',0.4]]}
],
en:[
 [0,'At Japanese kissaten or old-school Taiwanese cafés, you\'ve surely seen "Vienna coffee": black coffee topped with a big swirl of whipped cream.'],
 [3,'But if you order it in Vienna, Austria, it actually has a really cool original name!'],
 [5,'In Vienna, this way of topping hot black coffee with a thick layer of cold cream is called an Einspänner,'],
 [8,'which literally means "one-horse carriage."'],
 [9,'Why would coffee be named after a carriage?'],
 [10,'Legend has it that in 19th-century Viennese winters, coachmen had to grip the reins with one hand, leaving only one hand for coffee;'],
 [13,'on bumpy cobblestone roads it spilled easily, and in the cold wind it went cold in no time.'],
 [15,'So the clever Viennese came up with a solution: fill a heat-resistant glass with a handle with scalding strong black coffee,'],
 [17,'called Mokka in Vienna, now usually a double espresso,'],
 [19,'then top it with a super thick layer of cold cream!'],
 [20,'This cream acts like a natural "insulating lid," locking in the heat below, so the coachman could sip it slowly,'],
 [23,'and because the cream is so thick, the coffee doesn\'t splash out easily when the carriage sways.'],
 [25,'When drinking it, never stir! Sip the scalding, rich black coffee through the cold, slightly sweet cream,'],
 [28,'ice and fire together, pure bliss!'],
 [29,'When you drink Vienna coffee, are you a "no-stir" person or a "stir-it-all" person?']
]};
