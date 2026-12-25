/* 咖啡101 EP186｜法蘭絨濾布（音檔 71.68 秒；句首沿用 12/3 coffee_timing，子句 12/8 自跑對時；Nel Drip 已聽音檔確認） */
var CFG={channel:'咖啡101',ep:'EP186',short:'法蘭絨',theme:'coffee',tag:'COFFEE 101 · 咖啡小故事',mood:'cafe',timing:'咖啡101_EP186_timing.json',
sc:[
 {k:0,c:C2('日本喫茶店','用布沖咖啡'),a:{fx:'pourover',pours:[0.5,2.2],t:'不用濾紙'},s:[['pour',0.5],['pour',2.2]]},
 {k:3,c:C2('有什麼','魔力？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:4,c:C2('法蘭絨濾布','Nel Drip'),a:{fx:'mappin',t:'日本',sub:'NEL DRIP · ネルドリップ'},s:[['pin2',0.4]]},
 {k:7,c:C2('寧願麻煩','也要用布'),a:{fx:'cards',items:[{t:'油脂',at_k:9},{t:'細粉',at:2.6}]},s:[['pop','k9'],['pop',2.7]]},
 {k:10,c:C2('紙濾紙','攔下油脂'),a:{fx:'list',items:[{t:'纖維細密',at_k:11},{t:'攔下大部分油脂',at_k:12},{t:'乾淨、明亮',at_k:13,mark:'✓'}]},s:[['ding','k11'],['ding','k12'],['ding','k13']]},
 {k:14,c:C2('金屬濾網','杯底有渣'),a:{fx:'list',items:[{t:'孔洞太大',at:0.3},{t:'油脂細粉全掉進杯',at_k:15},{t:'濃郁但有渣',at_k:16,mark:'✗'}]},s:[['ding',0.4],['ding','k15'],['buzz','k16']]},
 {k:17,c:C2('法蘭絨','黃金交叉點'),a:{fx:'bars',max:10,items:[{t:'濾紙',v:3,lab:'油脂少',at:0.3},{t:'法蘭絨',v:6,lab:'剛剛好',at:0.9,col:'#B86A2B'},{t:'金屬濾網',v:10,lab:'油脂＋渣',at:1.5}]},s:[['pop',0.4],['ding',1.0],['pop',1.6]]},
 {k:18,c:C2('擋住細粉','放行油脂'),a:{fx:'cards',items:[{t:'擋細粉',at_k:19},{t:'放油脂',at_k:20}]},s:[['pop','k19'],['pop','k20']]},
 {k:21,c:C2('乾淨又滑順','奶油口感'),a:{fx:'cup',fill:'#3b2316',label:'絲滑'},s:[['pour',0.3]]},
 {k:24,c:C2('超麻煩的','缺點'),a:{fx:'list',items:[{t:'不能用洗碗精',at_k:25,mark:'✗'},{t:'泡水放冰箱',at_k:26},{t:'不然發霉、油耗味',at_k:27,mark:'✗'}]},s:[['buzz','k25'],['ding','k26'],['buzz','k27']]},
 {k:28,c:C2('你願意','天天伺候它嗎？'),a:{fx:'question'},s:[['pop',0.4]]}
],
en:[
 [0,'Have you been to an old-school Japanese kissaten? The veteran baristas there don\'t use paper filters,'],
 [2,'but brew coffee through a fuzzy piece of "cloth." What\'s the magic?'],
 [4,'This cloth is called a "flannel filter," often shortened in Japanese to Nel Drip, the classic icon of old-school Japanese pour-over.'],
 [7,'Why do the masters insist on cloth instead of paper, despite the hassle?'],
 [9,'It\'s all about balancing "oils" and "fines"!'],
 [10,'Regular paper filters have very dense fibers that trap most of the coffee oils, so the cup tastes clean and bright;'],
 [14,'metal filters have holes so big that oils and fines all fall into the cup, rich but with sludge at the bottom.'],
 [17,'The flannel filter sits right at the perfect sweet spot between the two!'],
 [18,'Its unique brushed cotton structure blocks the annoying fines while letting the precious oils through.'],
 [21,'So the coffee has the clarity of paper, plus a silky, smooth, full-bodied, buttery texture.'],
 [24,'But it has one big hassle: you can\'t wash it with dish soap,'],
 [26,'and you have to keep it soaked in water in the fridge, or it easily gets moldy or rancid.'],
 [28,'Would you be willing to pamper this filter every day for that smooth sip?']
]};
