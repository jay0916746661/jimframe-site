/* 咖啡101 EP201｜看粉床（音檔 75.04 秒；句首沿用 12/3 coffee_timing，子句 12/8 自跑對時） */
var CFG={channel:'咖啡101',ep:'EP201',short:'粉床',theme:'coffee',tag:'COFFEE 101 · 咖啡小故事',mood:'cafe',timing:'咖啡101_EP201_timing.json',
sc:[
 {k:0,c:C2('沖完','直接丟濾紙？'),a:{fx:'pourover',pours:[0.5],t:'先等等'},s:[['pop',0.5]]},
 {k:2,c:C2('咖啡粉床','是體檢報告'),a:{fx:'stamp',t:'體檢報告'},s:[['stamp','k4']]},
 {k:5,c:C2('咖啡師','都會看一眼'),a:{fx:'cards',items:[{t:'看粉床',at_k:7}]},s:[['ding','k7']]},
 {k:8,c:C2('理想粉床','平坦的沙灘'),a:{fx:'list',items:[{t:'平坦如沙灘',at_k:9,mark:'✓'},{t:'粉均勻鋪在底部',at_k:10,mark:'✓'},{t:'杯壁不高掛粉',at_k:11,mark:'✓'}]},s:[['ding','k9'],['ding','k10'],['ding','k11']]},
 {k:12,c:C2('水流穩','萃取最平衡'),a:{fx:'stamp',t:'萃取平衡'},s:[['stamp',0.5]]},
 {k:15,c:C2('中間凹洞','像火山口'),a:{fx:'list',items:[{t:'中間凹陷大洞',at_k:16,mark:'✗'},{t:'像火山口',at_k:17,mark:'✗'},{t:'周圍高高粉牆',at_k:18,mark:'✗'}]},s:[['buzz','k16'],['buzz','k17'],['buzz','k18']]},
 {k:19,c:C2('水柱太猛','繞圈太小'),a:{fx:'pourover',mode:'one',pours:[0.3],t:'太猛'},s:[['pour',0.3]]},
 {k:22,c:C2('中間過萃','邊邊不足'),a:{fx:'bars',max:10,items:[{t:'中間',v:10,lab:'過度沖刷→苦',at:0.4,col:'#7a4a2a'},{t:'邊邊',v:3,lab:'萃取不足',at_k:23}]},s:[['buzz',0.5],['buzz','k23']]},
 {k:24,c:C2('喝起來','又雜又水'),a:{fx:'cup',fill:'#8a5a34',label:'雜、水'},s:[['buzz',0.4]]},
 {k:25,c:C2('花三秒','看一眼粉床'),a:{fx:'count',to:3,u:'秒'},s:[['tick',0.4]]},
 {k:27,c:C2('變成火山口？','下次這樣調'),a:{fx:'list',items:[{t:'注水輕柔一點',at_k:28},{t:'繞圈稍微擴大',at:2.4},{t:'尾段輕搖整平',at_k:29}]},s:[['pour','k28'],['pour',2.5],['ding','k29']]},
 {k:30,c:C2('平地？','火山口？'),a:{fx:'question'},s:[['pop',0.4]]}
],
en:[
 [0,'After brewing pour-over, do you just grab the filter and toss it in the trash?'],
 [2,'Wait! The "coffee bed" left in the dripper is actually a health report on the cup you just made!'],
 [5,'After brewing, professional baristas almost always glance at the grounds in the dripper; in the trade, it\'s called "reading the bed."'],
 [8,'The ideal coffee bed should look like a flat beach,'],
 [10,'with grounds spread evenly across the bottom, and no thick layer of grounds stuck high on the filter walls.'],
 [12,'That means your pour was steady, the hot water passed evenly through every particle, and extraction was balanced.'],
 [15,'On the other hand, if you see a big hole sunk in the middle of the bed, like a volcano crater,'],
 [18,'and high walls of grounds stuck around the filter,'],
 [19,'it means your stream was too strong or your circles too small, pushing all the grounds to the edges.'],
 [22,'The result: the grounds in the middle get over-washed and turn bitter, while those on the edges never soak and are under-extracted,'],
 [24,'so the whole cup tastes muddled and watery.'],
 [25,'Next time you brew, take three seconds to look at the bed.'],
 [27,'If you find a crater, pour more gently next time and widen your circles a little,'],
 [29,'or gently swirl the dripper for a second or two at the end to level the bed.'],
 [30,'After you brew, does your coffee bed look like "flat ground" or a "volcano crater"?']
]};
