/* 咖啡101 EP192｜康寶藍（音檔 73.36 秒；句首沿用 12/3 coffee_timing，子句 12/8 自跑對時；「不攪拌」照口白用建議語氣） */
var CFG={channel:'咖啡101',ep:'EP192',short:'康寶藍',theme:'coffee',tag:'COFFEE 101 · 咖啡小故事',mood:'cafe',timing:'咖啡101_EP192_timing.json',
sc:[
 {k:0,c:C2('拿鐵、美式','喝膩了？'),a:{fx:'cards',items:[{t:'拿鐵',at:0.3},{t:'美式',at:0.9}]},s:[['pop',0.4],['pop',1.0]]},
 {k:2,c:C2('歐洲老派咖啡館','隱藏版經典'),a:{fx:'mappin',t:'歐洲老派咖啡館',sub:'CON PANNA'},s:[['pin2',0.4]]},
 {k:3,c:C2('就是它','康寶藍！'),a:{fx:'cup',fill:'#3b2316',foam:'#FFFFFF',label:'CON PANNA'},s:[['ding',0.3]]},
 {k:4,c:C2('Espresso','Con Panna'),a:{fx:'cards',items:[{t:'Con＝搭配',at_k:5},{t:'Panna＝鮮奶油',at_k:6}]},s:[['pop','k5'],['pop','k6']]},
 {k:7,c:C2('濃縮咖啡','加鮮奶油'),a:{fx:'cup',fill:'#3b2316',adds:[{t:'鮮奶油',at_k:8,col:'#FFFFFF'}]},s:[['ding','k8']]},
 {k:9,c:C2('一份濃縮','擠上鮮奶油'),a:{fx:'cup',fill:'#3b2316',foam:'#FFFFFF',adds:[{t:'濃縮',at_k:10,col:'#3b2316'},{t:'打發鮮奶油',at_k:11,col:'#FFFFFF'}]},s:[['pour','k10'],['pop','k11']]},
 {k:12,c:C2('小秘訣','先別急著攪散'),a:{fx:'list',items:[{t:'建議先不要攪散',at_k:13},{t:'直接對嘴喝',at_k:14}]},s:[['ding','k13'],['ding','k14']]},
 {k:15,c:C2('熱濃縮','穿過冰奶油'),a:{fx:'cup',fill:'#3b2316',foam:'#FFFFFF',label:'熱 ⇣ 冰'},s:[['pour',0.4]]},
 {k:17,c:C2('苦味變圓潤','液體提拉米蘇'),a:{fx:'cards',items:[{t:'柔化',at:0.3},{t:'圓潤滑順',at_k:18},{t:'液體提拉米蘇',at_k:19}]},s:[['pop',0.4],['pop','k18'],['ding','k19']]},
 {k:20,c:C2('不像拿鐵飽足','比濃縮溫柔'),a:{fx:'bars',max:10,items:[{t:'拿鐵',v:9,lab:'飽足',at:0.3},{t:'康寶藍',v:5,lab:'剛好',at:0.9,col:'#B86A2B'},{t:'濃縮',v:2,lab:'最衝',at_k:21}]},s:[['pop',0.4],['ding',1.0],['pop','k21']]},
 {k:22,c:C2('怕濃縮太苦','又不想喝牛奶'),a:{fx:'stamp',t:'完美解方'},s:[['stamp','k24']]},
 {k:25,c:C2('下次','點一杯試試？'),a:{fx:'question'},s:[['pop',0.4]]}
],
en:[
 [0,'Tired of always ordering lattes and Americanos at cafés?'],
 [2,'Next time, try this cool-named hidden classic from old-school European coffee houses: the "Con Panna"!'],
 [4,'In Italian it\'s Espresso Con Panna: "con" means "with," "panna" means "cream,"'],
 [7,'so in plain words, it\'s "espresso with cream."'],
 [9,'There\'s nothing fancy about it: a freshly pulled shot of rich espresso,'],
 [11,'topped with a big dollop of fluffy, cold whipped cream.'],
 [12,'There\'s a little trick to drinking it: the recommended way is not to stir it right away,'],
 [14,'but sip it straight from the cup,'],
 [15,'letting the hot, intensely bitter espresso pass through the cold cream on top into your mouth.'],
 [17,'The milk fat and protein in the cream instantly soften the mouthfeel,'],
 [18,'rounding off the espresso\'s sharp bitterness until it\'s super smooth, like eating a liquid tiramisu.'],
 [20,'It\'s not as filling as a latte, but much gentler than espresso alone.'],
 [22,'If you usually find espresso too bitter but don\'t want a big glass of milk, this is your perfect solution.'],
 [25,'Would you dare to order a Con Panna next time you\'re at a café?']
]};
