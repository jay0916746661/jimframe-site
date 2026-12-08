/* 咖啡101 EP204｜過桶咖啡會酒駕嗎（音檔 78.32 秒；句首沿用 12/3 coffee_timing，子句 12/8 自跑對時） */
var CFG={channel:'咖啡101',ep:'EP204',short:'過桶咖啡',theme:'coffee',tag:'COFFEE 101 · 咖啡小故事',mood:'cafe',timing:'咖啡101_EP204_timing.json',
sc:[
 {k:0,c:C2('過桶熟成咖啡','滿滿酒香'),a:{fx:'cup',fill:'#4a2a18',label:'BARREL'},s:[['glass',0.4]]},
 {k:3,c:C2('喝完開車','會酒駕嗎？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:6,c:C2('先講結論','不會醉、不會酒駕'),a:{fx:'stamp',t:'不會醉'},s:[['stamp','k8']]},
 {k:9,c:C2('酒香','哪來的？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:10,c:C2('跟釀酒界','借來的創意'),a:{fx:'list',items:[{t:'威士忌桶',at_k:12},{t:'蘭姆酒桶',at:1.4},{t:'葡萄酒桶',at:2.2}]},s:[['pop','k12'],['pop',1.5],['pop',2.3]]},
 {k:13,c:C2('生豆進桶','密封 2 週到 3 個月'),a:{fx:'beans',lock:1},s:[['clunk',0.5],['tick','k14']]},
 {k:15,c:C2('生豆像海綿','吸飽酒香'),a:{fx:'cards',items:[{t:'酒香',at_k:17},{t:'香草',at:2.4},{t:'木質調',at:3.0}]},s:[['pop','k17'],['pop',2.5],['pop',3.1]]},
 {k:18,c:C2('關鍵','高溫烘焙'),a:{fx:'gauge',v:200,max:250,u:'°C',t:'烘豆（約）',mark:[{v:78,col:'#B86A2B'}]},s:[['sizzle','k20']]},
 {k:21,c:C2('酒精沸點','約 78°C'),a:{fx:'bars',max:200,items:[{t:'酒精沸點',v:78,lab:'約 78°C',at:0.4},{t:'烘豆溫度',v:200,lab:'約 200°C',at:1.2}]},s:[['ding',0.5],['sizzle',1.3]]},
 {k:22,c:C2('酒精蒸發','只留風味'),a:{fx:'list',items:[{t:'酒精幾乎蒸發光',at_k:23,mark:'✓'},{t:'留下酒香風味分子',at_k:24,mark:'✓'}]},s:[['whoosh','k23'],['ding','k24']]},
 {k:25,c:C2('一杯就臉紅','也能安心喝'),a:{fx:'cup',fill:'#4a2a18',label:'0% 微醺'},s:[['ding',0.4]]},
 {k:27,c:C2('哪款酒香','最誇張？'),a:{fx:'question'},s:[['pop',0.4]]}
],
en:[
 [0,'Barrel-aged coffee has been all the rage in cafés lately: one sip and it\'s full of whiskey or rum aroma,'],
 [2,'just like drinking a cocktail!'],
 [3,'But wait: if you drive after drinking it, is that really not drunk driving?'],
 [6,'The bottom line first: black coffee brewed purely from "barrel-aged beans" won\'t get you drunk, and it\'s not drunk driving!'],
 [9,'So where does that crazy-strong boozy aroma come from?'],
 [10,'It\'s an idea the coffee world borrowed from brewing and distilling.'],
 [11,'Processors get freshly emptied oak barrels still full of rich aroma, like whiskey, rum or wine barrels,'],
 [13,'pour unroasted "green coffee beans" inside, seal them up, and leave them for about two weeks to three months.'],
 [15,'Green coffee beans soak up smells like a sponge, so as they tumble and rest in the barrel,'],
 [17,'they absorb all the boozy aroma, vanilla and woody notes from the wood.'],
 [18,'Here\'s the key: after soaking up the aroma, the green beans still go into a roaster at around 200°C!'],
 [21,'Alcohol\'s boiling point is only about 78°C,'],
 [22,'so under that high heat, almost all the alcohol evaporates completely, leaving only the lovely boozy flavor molecules.'],
 [25,'So even if one beer turns you red, you can safely enjoy this "zero-alcohol tipsy coffee."'],
 [27,'Which barrel-aged coffee has had the wildest boozy aroma you\'ve tried?']
]};
