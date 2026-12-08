/* 咖啡101 EP187｜阿拉伯咖啡（音檔 71.36 秒；句首沿用 12/3 coffee_timing，子句 12/8 自跑對時；Gahwa／Qahwa 音檔有念） */
var CFG={channel:'咖啡101',ep:'EP187',short:'阿拉伯咖啡',theme:'coffee',tag:'COFFEE 101 · 咖啡小故事',mood:'cafe',timing:'咖啡101_EP187_timing.json',
sc:[
 {k:0,c:C2('淺黃綠色','這是咖啡？'),a:{fx:'cup',fill:'#C9B458',label:'？'},s:[['pour',0.4]]},
 {k:3,c:C2('不是網紅特調','世界無形文化遺產'),a:{fx:'stamp',t:'UNESCO'},s:[['stamp',1.0]]},
 {k:4,c:C2('阿拉伯咖啡','Gahwa · Qahwa'),a:{fx:'mappin',t:'阿拉伯咖啡',sub:'GAHWA · QAHWA'},s:[['pin2',0.4]]},
 {k:5,c:C2('生豆','烘得非常淺'),a:{fx:'beans'},s:[['pop',0.4]]},
 {k:7,c:C2('淡黃綠','或金黃色'),a:{fx:'cup',fill:'#C9B458',label:'GAHWA'},s:[['pour',0.4]]},
 {k:9,c:C2('大量','綠豆蔻'),a:{fx:'list',items:[{t:'壓碎的綠豆蔻',at_k:11},{t:'有的加番紅花',at_k:12},{t:'或丁香',at:2.8}]},s:[['grind','k11'],['pop','k12'],['pop',2.9]]},
 {k:13,c:C2('沒有焦苦味','香料與草本'),a:{fx:'truefalse',a:'焦苦',l1:'✗',b:'香料',l2:'✓'},s:[['stamp',0.5],['stamp',1.5]]},
 {k:15,c:C2('最高規格的','待客之道'),a:{fx:'cards',items:[{t:'待客',at:0.5}]},s:[['ding',0.5]]},
 {k:17,c:C2('站著','幫客人倒'),a:{fx:'cup',fill:'#C9B458',adds:[{t:'¼–⅓ 杯',at_k:19,col:'#C9B458'}]},s:[['pour','k19']]},
 {k:20,c:C2('隨時歡迎','續杯'),a:{fx:'cards',items:[{t:'續杯',at:0.3},{t:'椰棗',at_k:21}]},s:[['pop',0.4],['pop','k21']]},
 {k:22,c:C2('淺綠色咖啡','你敢試嗎？'),a:{fx:'question'},s:[['pop',0.4]]}
],
en:[
 [0,'If someone handed you a "pale yellow-green" drink that looks like herbal tea and told you it\'s coffee, would you believe them?'],
 [3,'This isn\'t some influencer special. It\'s "Arabic coffee," Gahwa or Qahwa, passed down for centuries and even listed by UNESCO as Intangible Cultural Heritage!'],
 [5,'Unlike the dark brown, even glossy black coffee we usually drink,'],
 [6,'Arabic coffee in many parts of the Middle East is roasted extremely light, so light it keeps nearly its original herbal color,'],
 [8,'so the brewed coffee is a pale yellow-green or golden color.'],
 [9,'Even more special, when they brew it, they usually add lots of crushed green cardamom,'],
 [12,'and some regions add saffron or cloves.'],
 [13,'It has almost no burnt bitterness, and is full of rich spice and fresh herbal notes.'],
 [15,'In the Arab world, this coffee is the highest form of hospitality.'],
 [17,'In traditional Gulf etiquette, the host or a younger family member usually stands to pour for guests,'],
 [19,'pouring only a quarter to a third of a cup each time, meaning you\'re always welcome to more;'],
 [21,'sweet dates are often served before or after to balance the flavor.'],
 [22,'Would you dare to try a sip of this spicy "pale green coffee"?']
]};
