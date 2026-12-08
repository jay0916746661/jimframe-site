/* 咖啡101 EP205｜細粉要不要篩（音檔 72.64 秒；句首沿用 12/3 coffee_timing，子句 12/8 自跑對時） */
var CFG={channel:'咖啡101',ep:'EP205',short:'篩細粉',theme:'coffee',tag:'COFFEE 101 · 咖啡小故事',mood:'cafe',timing:'咖啡101_EP205_timing.json',
sc:[
 {k:0,c:C2('手沖選手','瘋狂搖篩粉器'),a:{fx:'beans',ground:0.3,fly:1},s:[['grind',0.2]]},
 {k:3,c:C2('細粉篩光光','就會好喝？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:5,c:C2('再貴的磨豆機','都有細粉'),a:{fx:'beans',ground:0.6},s:[['grind',0.3]]},
 {k:8,c:C2('細粉','手沖老鼠屎？'),a:{fx:'list',items:[{t:'過度萃取 → 苦',at_k:11,mark:'✗'},{t:'咬舌的澀感',at_k:12,mark:'✗'}]},s:[['buzz','k11'],['buzz','k12']]},
 {k:13,c:C2('更討厭的是','堵住濾紙'),a:{fx:'pourover',pours:[0.5,2.4]},s:[['pour',0.5],['pour',2.4]]},
 {k:16,c:C2('越滴越慢','整杯泡太久'),a:{fx:'stamp',t:'泡太久'},s:[['stamp','k17']]},
 {k:18,c:C2('篩掉多餘細粉','乾淨又甜'),a:{fx:'cards',items:[{t:'更乾淨',at_k:19},{t:'甜感明顯',at:2.2}]},s:[['pop','k19'],['pop',2.3]]},
 {k:20,c:C2('但太完美主義','反而不好喝'),a:{fx:'truefalse',a:'篩光光',l1:'以為更好',b:'萃取不足',l2:'其實'},s:[['stamp',0.5],['stamp',1.5]]},
 {k:23,c:C2('水流太快','喝起來空空的'),a:{fx:'pourover',pours:[0.4,1.2,2.0]},s:[['pour',0.4],['pour',1.2],['pour',2.0]]},
 {k:25,c:C2('適量細粉','撐起厚度'),a:{fx:'cup',fill:'#4a2a18',label:'圓潤'},s:[['ding',0.5]]},
 {k:27,c:C2('像那一小撮鹽','多了毀、少了缺'),a:{fx:'bars',max:100,items:[{t:'太多',v:95,lab:'毀整鍋',at:0.4},{t:'適量',v:50,lab:'剛好',at:1.0},{t:'完全沒有',v:5,lab:'少一味',at_k:29}]},s:[['pop',0.5],['ding',1.1],['pop','k29']]},
 {k:30,c:C2('你手沖','會篩粉嗎？'),a:{fx:'question'},s:[['pop',0.4]]}
],
en:[
 [0,'Have you ever seen pour-over competitors who, instead of brewing right after grinding,'],
 [2,'shake a "sifter" like a flour sieve like crazy?'],
 [3,'Does sifting out all the fines really make coffee taste better?'],
 [5,'No matter how expensive your grinder is, grinding beans always produces a pile of "fines" finer than sand.'],
 [8,'In pour-over, these fines are often the bad apple:'],
 [9,'they\'re tiny, with a huge surface area touching the hot water, so they over-extract right away,'],
 [12,'releasing bitterness and a biting astringency;'],
 [13,'even worse, fines sink easily and clog the pores of the filter paper,'],
 [16,'so the flow stalls, drips slower and slower, and the whole cup steeps too long and is ruined!'],
 [18,'So many baristas use a sieve to remove the extra fines, making the cup cleaner with more noticeable sweetness.'],
 [20,'But here\'s the twist: if you\'re too much of a perfectionist,'],
 [22,'and sift the fines too thoroughly without grinding finer to match,'],
 [23,'the water runs too fast and under-extracts, tasting hollow with no depth!'],
 [25,'It turns out a moderate amount of fines helps give coffee a round mouthfeel and fuller aroma,'],
 [27,'just like a pinch of salt in cooking: too much ruins the pot, and none at all leaves something missing.'],
 [30,'Do you usually sift your grounds for pour-over, or just dump it all in and brew?']
]};
