/* 咖啡101 EP191｜濾杯肋骨（音檔 71.12 秒；句首沿用 12/3 coffee_timing，子句 12/8 自跑對時；Ribs 音檔有念） */
var CFG={channel:'咖啡101',ep:'EP191',short:'濾杯肋骨',theme:'coffee',tag:'COFFEE 101 · 咖啡小故事',mood:'cafe',timing:'咖啡101_EP191_timing.json',
sc:[
 {k:0,c:C2('濾杯裡','一條條紋路'),a:{fx:'pourover',pours:[0.6],t:'濾杯'},s:[['pour',0.6]]},
 {k:2,c:C2('不是好看','是關鍵機關'),a:{fx:'truefalse',a:'好看',l1:'✗',b:'控流速',l2:'✓'},s:[['stamp',0.5],['stamp','k3']]},
 {k:4,c:C2('肋骨','Ribs'),a:{fx:'stamp',t:'RIBS'},s:[['stamp','k5']]},
 {k:6,c:C2('內壁光滑','濾紙貼死'),a:{fx:'list',items:[{t:'濾紙貼住杯壁',at_k:8,mark:'✗'},{t:'空氣排不出',at_k:9,mark:'✗'},{t:'水流變慢、泡出苦澀',at_k:10,mark:'✗'}]},s:[['buzz','k8'],['buzz','k9'],['buzz','k10']]},
 {k:12,c:C2('撐出縫隙','排氣排水通道'),a:{fx:'pourover',pours:[0.4,2.4],t:'排氣與排水通道'},s:[['pour',0.4],['pour',2.4]]},
 {k:15,c:C2('空氣排出','咖啡穩定流下'),a:{fx:'cup',fill:'#3b2316',adds:[{t:'穩定',at:0.6,col:'#3b2316'}]},s:[['pour',0.5]]},
 {k:17,c:C2('肋骨設計','影響風味'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:19,c:C2('長又深','排水快、清爽'),a:{fx:'bars',max:10,items:[{t:'長、深',v:9,lab:'排水快 · 清爽',at:0.3},{t:'短、淺',v:4,lab:'慢 · 厚實',at_k:22}]},s:[['pour',0.4],['pour','k22']]},
 {k:22,c:C2('短又淺','厚實濃郁'),a:{fx:'bars',max:10,items:[{t:'長、深',v:9,lab:'排水快 · 清爽',at:0},{t:'短、淺',v:4,lab:'慢 · 厚實',at:0.3}]},s:[['pop',0.4]]},
 {k:25,c:C2('買濾杯前','摸摸看肋骨'),a:{fx:'pourover',pours:[0.5],t:'摸摸看'},s:[['pop',0.4]]},
 {k:27,c:C2('你家濾杯','哪一種紋路？'),a:{fx:'question'},s:[['pop',0.4]]}
],
en:[
 [0,'Have you ever looked closely at a pour-over dripper? Inside, there are usually raised lines, one after another.'],
 [2,'Many people think they\'re decorative, but they\'re actually the key mechanism controlling flow and flavor!'],
 [4,'In the coffee world, these raised lines are called "ribs."'],
 [6,'Think about it: if the dripper\'s inner wall were completely smooth with no space at the bottom,'],
 [8,'the wet paper filter would cling tightly to the walls and the outlet,'],
 [9,'making it harder for air to escape, slowing the flow noticeably and stretching the extraction time,'],
 [11,'and it\'s easy to end up with a bitter, astringent cup.'],
 [12,'These "ribs" create tiny gaps between the filter and the dripper,'],
 [14,'building a dedicated "air and drainage channel."'],
 [15,'With air escaping smoothly, the coffee can flow down steadily!'],
 [17,'Even more interesting, different rib designs directly affect flavor:'],
 [19,'the longer and deeper the ribs, the faster the drainage, and the coffee usually tastes lighter and brighter;'],
 [22,'the shorter and shallower the ribs, the slower the flow and longer the steeping, for a fuller, richer body.'],
 [25,'Next time you buy a dripper, feel the ribs inside first!'],
 [27,'What kind of rib design does the dripper you use at home have?']
]};
