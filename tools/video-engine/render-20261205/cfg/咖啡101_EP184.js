/* 咖啡101 EP184｜阿法奇朵（音檔 74.00 秒；句首沿用 12/3 coffee_timing，子句 12/8 自跑對時） */
var CFG={channel:'咖啡101',ep:'EP184',short:'阿法奇朵',theme:'coffee',tag:'COFFEE 101 · 咖啡小故事',mood:'cafe',timing:'咖啡101_EP184_timing.json',
sc:[
 {k:0,c:C2('阿法奇朵','原意是「淹死」'),a:{fx:'cup',fill:'#F7EEDC',foam:'#5a3520',label:'AFFOGATO'},s:[['pour',0.4]]},
 {k:4,c:C2('Affogato','溺水、被淹沒'),a:{fx:'stamp',t:'溺水'},s:[['stamp',0.5]]},
 {k:6,c:C2('Affogato al Caffè','淹死在咖啡裡'),a:{fx:'cards',items:[{t:'Affogato',at:0.4},{t:'al Caffè',at:1.4}]},s:[['pop',0.5],['pop',1.5]]},
 {k:8,c:C2('做法超簡單','甜點控最愛'),a:{fx:'list',items:[{t:'一球香草冰淇淋',at_k:10},{t:'或義式 Gelato',at_k:11},{t:'淋上熱濃縮',at_k:12}]},s:[['pop','k10'],['pop','k11'],['pour','k12']]},
 {k:13,c:C2('冰與火','正式交鋒'),a:{fx:'cup',fill:'#F7EEDC',adds:[{t:'熱濃縮',at:0.4,col:'#3b2316'}]},s:[['pour',0.4],['sizzle',1.0]]},
 {k:15,c:C2('外層融化','變咖啡奶昔'),a:{fx:'cup',fill:'#c9a27a',foam:'#F3E6CF',label:'奶昔'},s:[['blend',0.4]]},
 {k:18,c:C2('挖到最裡面','還是冰淇淋'),a:{fx:'cup',fill:'#F7EEDC',label:'GELATO'},s:[['pop',0.4]]},
 {k:20,c:C2('熱、冰、苦、甜','層次拉滿'),a:{fx:'cards',items:[{t:'熱',at:0.3},{t:'冰',at:0.8},{t:'苦',at:1.3},{t:'甜',at:1.8}]},s:[['pop',0.4],['pop',0.9],['pop',1.4],['pop',1.9]]},
 {k:22,c:C2('在義大利','歸在甜點菜單'),a:{fx:'mappin',t:'義大利',sub:'DOLCE · 甜點'},s:[['pin2',0.4]]},
 {k:25,c:C2('紅到國外','放進飲料單'),a:{fx:'truefalse',a:'甜點',l1:'？',b:'飲料',l2:'？'},s:[['stamp',0.5],['stamp',1.5]]},
 {k:28,c:C2('趁熱吃冰？','等它融化喝？'),a:{fx:'question'},s:[['pop',0.4]]}
],
en:[
 [0,'Have you ever ordered an "affogato" at a café? The name sounds elegant,'],
 [2,'but its original meaning in Italian is "drowned"!'],
 [4,'That\'s right. In Italian, affogato means "drowned" or "submerged."'],
 [6,'Its full name is usually Affogato al Caffè, literally "drowned in coffee."'],
 [8,'It\'s super simple to make, and a dessert lover\'s favorite:'],
 [10,'put a scoop of vanilla ice cream, or Italian gelato, in a chilled glass,'],
 [12,'then pour a freshly pulled, piping-hot shot of espresso right over it.'],
 [13,'The moment the hot espresso hits, ice meets fire!'],
 [15,'The bitter, caramel notes of the espresso instantly melt the outer layer of ice cream into a rich, cold coffee shake;'],
 [18,'but dig to the center, and you still get solid, cold ice cream.'],
 [20,'Hot, cold, bitter and sweet in one glass: layers at full blast.'],
 [22,'In Italy, the affogato is usually listed on the dessert menu, eaten with a spoon after a meal;'],
 [25,'it was only after it became popular in cafés outside Italy, often placed on the drinks menu,'],
 [27,'that people began debating whether it\'s a dessert or a drink.'],
 [28,'When you have an affogato, do you dig into the ice cream while it\'s hot, or wait for it to melt and drink it?']
]};
