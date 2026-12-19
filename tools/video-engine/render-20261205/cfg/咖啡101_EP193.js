/* 咖啡101 EP193｜氮氣冷萃（音檔 81.92 秒；句首沿用 12/3 coffee_timing，子句 12/8 自跑對時） */
var CFG={channel:'咖啡101',ep:'EP193',short:'氮氣冷萃',theme:'coffee',tag:'COFFEE 101 · 咖啡小故事',mood:'cafe',timing:'咖啡101_EP193_timing.json',
sc:[
 {k:0,c:C2('像黑啤酒','往下流瀑布'),a:{fx:'cup',fill:'#2a1a10',foam:'#d9b98c',label:'NITRO'},s:[['pour',0.4]]},
 {k:1,c:C2('一滴牛奶都沒加','卻像鮮奶油'),a:{fx:'truefalse',a:'牛奶',l1:'沒加',b:'口感',l2:'像奶油'},s:[['stamp',0.5],['stamp','k2']]},
 {k:3,c:C2('氮氣冷萃','靈感來自黑啤酒'),a:{fx:'stamp',t:'NITRO COLD BREW'},s:[['stamp',0.6]]},
 {k:5,c:C2('冷萃＋氮氣','拉霸龍頭'),a:{fx:'list',items:[{t:'冰涼冷萃咖啡',at:0.4},{t:'高壓打入食用級氮氣',at_k:6},{t:'特製拉霸龍頭倒出',at_k:7}]},s:[['pour',0.5],['sizzle','k6'],['pour','k7']]},
 {k:8,c:C2('跟氣泡水','有什麼不同？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:10,c:C2('氣泡水','二氧化碳'),a:{fx:'list',items:[{t:'溶在水裡變碳酸',at_k:12},{t:'刺刺的、帶點酸',at_k:13,mark:'✗'}]},s:[['sizzle','k12'],['buzz','k13']]},
 {k:14,c:C2('氮氣','幾乎不溶於水'),a:{fx:'bars',max:10,items:[{t:'二氧化碳氣泡',v:9,lab:'大',at:0.4},{t:'氮氣泡',v:2,lab:'細小很多',at_k:15}]},s:[['pop',0.5],['ding','k15']]},
 {k:16,c:C2('上浮、下沉','瀑布效應'),a:{fx:'cup',fill:'#2a1a10',foam:'#d9b98c',label:'瀑布'},s:[['pour',0.4],['ding','k17']]},
 {k:19,c:C2('包覆舌頭','苦味降低'),a:{fx:'list',items:[{t:'降低苦味',at_k:20,mark:'✓'},{t:'不加糖不加奶',at_k:21},{t:'奶油般滑順甜感',at_k:22,mark:'✓'}]},s:[['ding','k20'],['pop','k21'],['ding','k22']]},
 {k:23,c:C2('不像黑啤酒','泡很快消'),a:{fx:'cards',items:[{t:'瀑布很快停',at_k:24},{t:'泡沫慢慢消',at_k:25}]},s:[['pop','k24'],['pop','k25']]},
 {k:26,c:C2('趁冰涼','趕快喝！'),a:{fx:'stamp',t:'趁冰喝'},s:[['stamp',0.5]]},
 {k:27,c:C2('像咖啡？','像無酒精黑啤？'),a:{fx:'question'},s:[['pop',0.4]]}
],
en:[
 [0,'Have you ever had coffee served in a beer glass, cascading down like a stout?'],
 [1,'There\'s not a drop of milk in it, yet it\'s as smooth as if it had cream!'],
 [3,'This drink, called "nitro cold brew," really was inspired by Irish stout.'],
 [5,'Chilled cold brew is infused with food-grade nitrogen under high pressure, then poured from a special tap.'],
 [8,'You might wonder: how is that different from just adding sparkling water?'],
 [10,'Huge difference! Sparkling water uses carbon dioxide,'],
 [12,'which dissolves in water to form carbonic acid, so it tastes prickly and a bit sour;'],
 [14,'but nitrogen barely dissolves in water, and its bubbles are much, much smaller than CO2 bubbles.'],
 [16,'As these tiny nitrogen bubbles slowly rise in the glass and sink along the edges, you get that soothing "cascade effect,"'],
 [18,'with a thick, creamy layer of foam gathering on top.'],
 [19,'This fine foam coats your tongue, greatly reducing cold brew\'s bitterness and sharpness,'],
 [21,'so even without sugar or milk, it tastes smooth and sweet, almost like cream.'],
 [23,'But unlike stout, whose foam is held up by malt proteins, the coffee\'s cascade settles quickly,'],
 [25,'and the creamy foam fades as it warms up or when ice is added, so drink it fast while it\'s cold and creamy!'],
 [27,'Have you tried nitro coffee? Does it feel more like coffee, or like a non-alcoholic stout?']
]};
