/* 咖啡101 EP194｜Café Bombón（音檔 82.32 秒；句首沿用 12/3 coffee_timing，子句 12/8 自跑對時；字幕補回 Café Bombón 中間的空格） */
var CFG={channel:'咖啡101',ep:'EP194',short:'炸彈咖啡',theme:'coffee',tag:'COFFEE 101 · 咖啡小故事',mood:'cafe',timing:'咖啡101_EP194_timing.json',
fix:{5:'叫做 Café Bombón。'},
sc:[
 {k:0,c:C2('比越南煉乳咖啡','更邪惡'),a:{fx:'cup',fill:'#3b2316',adds:[{t:'煉乳',at:0.6,col:'#F3E6CF'}]},s:[['pour',0.6]]},
 {k:2,c:C2('一半','都是純煉乳？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:3,c:C2('西班牙','瓦倫西亞'),a:{fx:'mappin',t:'瓦倫西亞',sub:'VALENCIA · SPAIN'},s:[['pin2',0.4]]},
 {k:5,c:C2('Café','Bombón'),a:{fx:'stamp',t:'BOMBÓN'},s:[['stamp',0.6]]},
 {k:6,c:C2('Bombón','夾心巧克力、糖果'),a:{fx:'cards',items:[{t:'夾心巧克力',at_k:7},{t:'糖果',at:2.0}]},s:[['pop','k7'],['pop',2.1]]},
 {k:8,c:C2('像英文 bomb','熱量爆表'),a:{fx:'stamp',t:'炸彈？'},s:[['stamp','k10']]},
 {k:11,c:C2('配方','簡單粗暴'),a:{fx:'list',items:[{t:'小透明玻璃杯',at_k:12},{t:'一層濃稠煉乳',at_k:13},{t:'熱濃縮沿杯壁淋上',at_k:14}]},s:[['pop','k12'],['pour','k13'],['pour','k14']]},
 {k:16,c:C2('比例','大約 1 比 1'),a:{fx:'bars',max:10,items:[{t:'煉乳',v:5,lab:'1',at:0.3},{t:'濃縮',v:5,lab:'1',at:0.8}]},s:[['pop',0.4],['pop',0.9]]},
 {k:17,c:C2('煉乳密度高','黑白雙層'),a:{fx:'cup',fill:'#3b2316',foam:'#F3E6CF',label:'雙層'},s:[['ding','k19']]},
 {k:21,c:C2('攪勻再喝？','先苦後甜？'),a:{fx:'truefalse',a:'攪勻',l1:'？',b:'先苦後甜',l2:'？'},s:[['stamp','k22'],['stamp','k23']]},
 {k:24,c:C2('據說','紅遍西班牙'),a:{fx:'cards',items:[{t:'加奶泡',at_k:26},{t:'或加酒',at:2.4}]},s:[['pop','k26'],['pop',2.5]]},
 {k:28,c:C2('熱量爆表','瞬間補糖'),a:{fx:'stamp',t:'瞬間補糖'},s:[['stamp',0.5]]},
 {k:31,c:C2('你敢','點來挑戰嗎？'),a:{fx:'question'},s:[['pop',0.4]]}
],
en:[
 [0,'You\'ve surely heard of Vietnamese condensed-milk coffee,'],
 [1,'but did you know Spain has an even more sinful "bomb coffee," where half the glass is pure condensed milk?'],
 [3,'In Valencia, in eastern Spain, there\'s a classic drink locals love, called Café Bombón.'],
 [6,'In Spanish, bombón actually means "filled chocolate, candy,"'],
 [8,'but in Taiwan, because the spelling looks like the English "bomb," and the calories are off the charts, it\'s nicknamed "bomb coffee."'],
 [11,'The recipe is simple and brutal: take a small clear glass, pour in a thick layer of condensed milk,'],
 [14,'then slowly pour a freshly pulled hot espresso down the side of the glass, at roughly a one-to-one ratio.'],
 [17,'Because condensed milk is much denser than espresso, the two don\'t mix right away,'],
 [19,'forming striking black and white layers in the glass, like a work of art.'],
 [21,'You\'re usually given a small spoon, so you decide whether to stir it first, or take the bitter-then-sweet hit in one go.'],
 [24,'It\'s said that after this drink caught on in Valencia, it quickly spread across Spain;'],
 [26,'some places even add a little milk foam or liquor for a fancier version.'],
 [28,'The calories are off the charts, but for anyone who needs an instant sugar boost, it\'s a lifesaver.'],
 [31,'If a café menu had this "half espresso, half condensed milk" bomb coffee, would you dare to order it?']
]};
