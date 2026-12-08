/* 咖啡101 EP180｜九個大氣壓（對時沿用 12/3 coffee_timing；場景以子句序號 k 起算） */
var CFG={channel:'咖啡101',ep:'EP180',short:'九個大氣壓',theme:'coffee',tag:'COFFEE 101 · 咖啡小故事',mood:'cafe',timing:'咖啡101_EP180_timing.json',
sc:[
 {k:0,c:C2('濃縮咖啡','9個大氣壓'),a:{fx:'gauge',v:9,max:16,u:'bar'},s:[['tick',0.3]]},
 {k:2,c:C2('相當於','潛水90公尺'),a:{fx:'count',to:90,u:'公尺 · 海面下'},s:[['whoosh',0.3],['ding',2.3]]},
 {k:3,c:C2('壓力越大','越好喝？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:4,c:C2('黃金標準','9 bar'),a:{fx:'gauge',v:9,max:16,u:'bar',t:'黃金標準'},s:[['ding','k5']]},
 {k:7,c:C2('25到30秒','穿過咖啡粉'),a:{fx:'count',to:30,u:'秒 · 25～30 秒內'},s:[['tick',0.3]]},
 {k:10,c:C2('乳化油脂','濃郁口感'),a:{fx:'cup',fill:'#3b2316',foam:'#C68A4A'},s:[['glass',0.4]]},
 {k:12,c:C2('開到15','更好喝？'),a:{fx:'gauge',v:15,max:16,u:'bar'},s:[['tick',0.3]]},
 {k:15,c:C2('答案是','更難喝！'),a:{fx:'stamp',t:'更難喝'},s:[['stamp','k16']]},
 {k:17,c:C2('壓太死','又苦又酸'),a:{fx:'list',items:[{t:'熱水流不過去',at:0.3,mark:'✗'},{t:'沖出破口',at_k:19,mark:'✗'},{t:'有的苦、有的酸',at_k:20,mark:'✗'}]},s:[['buzz',0.4],['buzz','k19'],['buzz','k20']]},
 {k:21,c:C2('精品咖啡師','降到6 bar'),a:{fx:'gauge',v:6,max:16,u:'bar',mark:[{v:9,col:'#9C8267'}]},s:[['ding','k22']]},
 {k:25,c:C2('傳統派？','新派？'),a:{fx:'cards',eq:'vs',items:[{t:'厚重濃烈',at_k:26},{t:'乾淨明亮',at_k:27}]},s:[['pop','k26'],['pop','k27']]},
 {k:28,c:C2('留言','告訴我！'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'To make one espresso, the machine applies a whopping 9 atmospheres of pressure, about like diving 90 meters below the sea!'],
 [3,'But does more pressure really taste better?'],
 [4,'If you hang out in cafés, you may have heard the gold standard for espresso machines is "9 bar," or 9 atmospheres.'],
 [7,'This strong pressure forces hot water through tightly packed, very fine grounds in just 25 to 30 seconds,'],
 [10,'emulsifying the oils and aromatics to create espresso\'s rich body and the crema on top.'],
 [12,'So if pressure matters this much, would 15 atmospheres taste even better?'],
 [15,'The answer: it tastes worse!'],
 [17,'Too much pressure packs the grounds too tight, so water can\'t flow through, or it punches channels,'],
 [20,'leaving some coffee over-extracted and bitter, and some under-extracted and sour.'],
 [21,'That\'s why many specialty baristas have lately started lowering the pressure to around 6 bar,'],
 [23,'for a gentler, more even flow and a cleaner, sweeter cup.'],
 [25,'Next time you order espresso: do you prefer the bold, traditional style, or the clean, bright new style?'],
 [28,'Tell me in the comments!']
]};
