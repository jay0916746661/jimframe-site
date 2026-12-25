/* 咖啡101 EP195｜深焙淺焙的體積（音檔 72.08 秒；句首沿用 12/3 coffee_timing，子句 12/8 自跑對時） */
var CFG={channel:'咖啡101',ep:'EP195',short:'豆子膨脹',theme:'coffee',tag:'COFFEE 101 · 咖啡小故事',mood:'cafe',timing:'咖啡101_EP195_timing.json',
sc:[
 {k:0,c:C2('同樣 100 克','大小差這麼多？'),a:{fx:'bars',max:10,items:[{t:'深焙 100g',v:9,lab:'一大包',at:0.6},{t:'淺焙 100g',v:5,lab:'少得可憐',at_k:3}]},s:[['pop',0.7],['pop','k3']]},
 {k:5,c:C2('不是偷斤減兩','是物理變化'),a:{fx:'stamp',t:'物理變化'},s:[['stamp','k6']]},
 {k:7,c:C2('生豆','又硬又小'),a:{fx:'beans',lock:1},s:[['pop',0.4]]},
 {k:9,c:C2('高溫加熱','水蒸氣＋二氧化碳'),a:{fx:'list',items:[{t:'水分變水蒸氣',at_k:10},{t:'產生大量二氧化碳',at_k:11}]},s:[['sizzle','k10'],['sizzle','k11']]},
 {k:12,c:C2('撐開細胞壁','像吹氣球'),a:{fx:'beans'},s:[['whoosh','k14']]},
 {k:16,c:C2('深焙','膨脹得大顆'),a:{fx:'list',items:[{t:'像海綿充滿孔洞',at_k:18},{t:'密度低、質地脆',at_k:19},{t:'一捏就碎',at_k:20}]},s:[['pop','k18'],['pop','k19'],['crash','k20']]},
 {k:21,c:C2('淺焙','結構緊實'),a:{fx:'list',items:[{t:'膨脹幅度小',at_k:23},{t:'體積小、密度高',at_k:25},{t:'硬度超級硬',at:3.6}]},s:[['pop','k23'],['pop','k25'],['buzz',3.7]]},
 {k:26,c:C2('手搖磨淺焙','磨到懷疑人生'),a:{fx:'beans',ground:0.4,fly:1},s:[['grind',0.3],['grind',1.6]]},
 {k:28,c:C2('快練出','二頭肌'),a:{fx:'stamp',t:'二頭肌'},s:[['stamp',0.4]]},
 {k:29,c:C2('手感','差這麼多嗎？'),a:{fx:'question'},s:[['pop',0.4]]}
],
en:[
 [0,'If you\'ve bought coffee beans of different roasts, you\'ve surely noticed: it\'s the same 100 grams,'],
 [2,'so why does the dark roast look like a big bag, while the light roast looks pitifully small, and is especially hard to grind?'],
 [5,'The shop isn\'t shortchanging you; it\'s physics during roasting!'],
 [7,'Green coffee beans start out hard and small, locked with moisture and dense plant fibers.'],
 [9,'When green beans are heated in a hot roaster, the water inside turns to steam,'],
 [11,'while chemical reactions produce lots of carbon dioxide.'],
 [12,'As these gases build up inside the bean, the pressure gets so high it stretches the cell walls,'],
 [14,'like blowing up a balloon, and the beans start to swell.'],
 [16,'So the darker the roast and the higher the final temperature, the bigger the beans swell,'],
 [18,'with an internal structure full of holes like a sponge, lower density, and a brittle texture you can crush with your fingers;'],
 [21,'on the other hand, light roasts, roasted lighter with less heat development, swell less,'],
 [24,'keeping a tight structure, so they\'re small, dense, and super hard!'],
 [26,'That\'s why grinding light roasts in a hand grinder often makes you question your life choices,'],
 [28,'and feel like you\'re building biceps.'],
 [29,'When you grind beans, have you noticed such a difference between light and dark roasts?']
]};
