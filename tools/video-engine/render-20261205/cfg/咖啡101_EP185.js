/* 咖啡101 EP185｜鵝頸壺（音檔 65.60 秒；句首沿用 12/3 coffee_timing，子句 12/8 自跑對時） */
var CFG={channel:'咖啡101',ep:'EP185',short:'鵝頸壺',theme:'coffee',tag:'COFFEE 101 · 咖啡小故事',mood:'cafe',timing:'咖啡101_EP185_timing.json',
sc:[
 {k:0,c:C2('鵝頸壺嘴','是智商稅？'),a:{fx:'pourover',mode:'one',pours:[0.4],t:'鵝頸壺'},s:[['pour',0.4]]},
 {k:3,c:C2('電熱水壺','直接倒不行？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:4,c:C2('真的差很多','控制水流'),a:{fx:'stamp',t:'控制水流'},s:[['stamp','k7']]},
 {k:8,c:C2('寬口壺','水又粗又急'),a:{fx:'pourover',mode:'one',pours:[0.3],t:'像下豪雨'},s:[['pour',0.3],['pour',1.2]]},
 {k:11,c:C2('粉層東倒西歪','又雜又淡'),a:{fx:'list',items:[{t:'有的泡太久變苦澀',at_k:12,mark:'✗'},{t:'有的沒泡到就流走',at_k:13,mark:'✗'},{t:'又雜又淡',at_k:14,mark:'✗'}]},s:[['buzz','k12'],['buzz','k13'],['buzz','k14']]},
 {k:15,c:C2('細長彎曲','減緩水勢'),a:{fx:'pourover',pours:[0.5,2.2],t:'細小、穩定、垂直'},s:[['pour',0.5],['pour',2.2]]},
 {k:18,c:C2('每秒倒多少水','精準控制'),a:{fx:'gauge',v:6,max:10,u:'g/s',t:'流速（示意）'},s:[['tick',0.4]]},
 {k:19,c:C2('輕撫粉層','或加大力道'),a:{fx:'cards',items:[{t:'輕撫',at:0.3},{t:'翻攪',at_k:20},{t:'甜感、香氣',at_k:21}]},s:[['pop',0.4],['pop','k20'],['ding','k21']]},
 {k:22,c:C2('不是為了好看','精準給水'),a:{fx:'truefalse',a:'好看',l1:'✗',b:'精準給水',l2:'✓'},s:[['stamp',0.5],['stamp',1.5]]},
 {k:25,c:C2('第一次練手沖','淹滿濾杯過？'),a:{fx:'question'},s:[['pop',0.4]]}
],
en:[
 [0,'Everyone new to pour-over has asked: is that long, thin "gooseneck" spout on the kettle just a scam?'],
 [3,'Can\'t I just pour with my electric kettle at home?'],
 [4,'The answer: it makes a huge difference. That slender gooseneck\'s core job is to help you "control the flow."'],
 [8,'If you pour with a regular wide-mouth kettle, the water gushes out thick and fast,'],
 [10,'hitting the grounds like a rainstorm and knocking the coffee bed all over the place.'],
 [12,'Some spots steep too long and turn bitter, while others drain away before they\'ve steeped, so it tastes muddled and weak.'],
 [15,'But the gooseneck\'s long, curved spout uses fluid resistance to slow the water down,'],
 [17,'letting you pour a steady, thin stream that falls straight down.'],
 [18,'That means you can precisely control how much water goes in each second,'],
 [19,'deciding whether to gently brush over the coffee bed or pour harder to stir the grounds,'],
 [21,'drawing out all the sweetness and aroma that should be extracted.'],
 [22,'So the pour-over kettle isn\'t shaped like this to look good on the table, but to give your hands the superpower of "precise pouring."'],
 [25,'When you first practiced pour-over, did you ever pour too fast and flood the dripper?']
]};
