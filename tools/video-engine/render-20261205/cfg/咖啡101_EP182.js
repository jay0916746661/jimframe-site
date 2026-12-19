/* 咖啡101 EP182｜防彈咖啡（對時沿用 12/3 coffee_timing；場景以子句序號 k 起算） */
var CFG={channel:'咖啡101',ep:'EP182',short:'防彈咖啡',theme:'coffee',tag:'COFFEE 101 · 咖啡小故事',mood:'cafe',timing:'咖啡101_EP182_timing.json',
sc:[
 {k:0,c:C2('不加糖奶','加奶油？'),a:{fx:'cup',adds:[{t:'奶油',at_k:1,col:'#F7E3A0'},{t:'MCT油',at:3.6,col:'#FFF3C4'}]},s:[['pop','k1'],['pop',4.0]]},
 {k:2,c:C2('防彈咖啡','來自西藏？'),a:{fx:'mappin',t:'西藏',sub:'TIBET'},s:[['pin2',0.4]]},
 {k:4,c:C2('防彈咖啡','Bulletproof'),a:{fx:'cup',fill:'#B58459',adds:[{t:'黑咖啡',at_k:5,col:'#3b2316'},{t:'奶油',at:3.6,col:'#F7E3A0'},{t:'MCT油',at_k:6,col:'#FFF3C4'}]},s:[['pop','k5'],['pop',4.0],['pop','k6']]},
 {k:7,c:C2('果汁機打勻','像拿鐵'),a:{fx:'cup',fill:'#B58459',foam:'#E9D3B0',label:'像拿鐵'},s:[['blend',0.2]]},
 {k:9,c:C2('不是','實驗室發明'),a:{fx:'stamp',t:'非實驗室'},s:[['stamp',0.6]]},
 {k:10,c:C2('戴夫·亞斯普雷','爬西藏的山'),a:{fx:'mappin',t:'西藏',sub:'DAVE ASPREY'},s:[['wind',0.2]]},
 {k:12,c:C2('犛牛','酥油茶'),a:{fx:'cup',fill:'#D9B98C',label:'酥油茶'},s:[['glass',0.4]]},
 {k:14,c:C2('茶換咖啡','防彈咖啡'),a:{fx:'cards',eq:'→',items:[{t:'酥油茶',at:0.2},{t:'防彈咖啡',at_k:15}]},s:[['whoosh','k15']]},
 {k:16,c:C2('熱量','其實不低'),a:{fx:'list',items:[{t:'熱量不低',at_k:17,mark:'✗'},{t:'配生酮、低碳飲食',at_k:18,mark:'✓'},{t:'用來取代早餐',at_k:19,mark:'✓'}]},s:[['buzz','k17'],['ding','k18'],['ding','k19']]},
 {k:20,c:C2('配蛋餅','越喝越胖'),a:{fx:'cup',fill:'#B58459',adds:[{t:'蛋餅',at:0.6,col:'#F2D06B'},{t:'鐵板麵',at:1.6,col:'#C68A4A'}],x_k:21},s:[['pop',1.0],['pop',2.0],['buzz','k21']]},
 {k:22,c:C2('好喝？','太油？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:24,c:C2('留言','告訴我！'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'No sugar, no milk in your black coffee. Instead, a big spoonful of butter and MCT oil, blended into a latte?'],
 [2,'This "bulletproof coffee," a hit in the fitness world, was actually inspired by Tibet!'],
 [4,'Bulletproof Coffee, hugely popular a few years ago, is made by blending black coffee, unsalted grass-fed butter'],
 [6,'and MCT oil extracted from coconut oil. Surprisingly, it tastes a bit like a rich latte.'],
 [9,'Many people think a nutritionist invented it in a lab. In fact, its founder, Dave Asprey,'],
 [11,'was hiking in Tibet when he tried the yak butter tea locals drink to fight the cold and restore energy.'],
 [13,'Impressed by how energizing and filling it was, he went home to the US, swapped the tea for coffee, and created bulletproof coffee.'],
 [16,'A reminder though: it\'s quite high in calories, usually part of a keto or low-carb diet, as a breakfast replacement.'],
 [20,'If you have it after an egg crepe and teppanyaki noodles, you might just gain weight!'],
 [22,'Have you tried bulletproof coffee? Tasty, or too oily?'],
 [24,'Tell me in the comments!']
]};
