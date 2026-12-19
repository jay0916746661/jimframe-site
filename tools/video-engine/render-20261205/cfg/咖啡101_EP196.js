/* 咖啡101 EP196｜深焙比較不傷胃？（音檔 74.00 秒；句首沿用 12/3 coffee_timing，子句 12/8 自跑對時；研究與年份照口白） */
var CFG={channel:'咖啡101',ep:'EP196',short:'深焙護胃',theme:'coffee',tag:'COFFEE 101 · 咖啡小故事',mood:'cafe',timing:'咖啡101_EP196_timing.json',
sc:[
 {k:0,c:C2('胃不舒服','挑淺焙？'),a:{fx:'cup',fill:'#8a5a34',label:'淺焙？'},s:[['glass',0.4]]},
 {k:2,c:C2('研究發現','可能完全相反'),a:{fx:'stamp',t:'相反？'},s:[['stamp','k3']]},
 {k:4,c:C2('刺激胃酸的','不只咖啡因'),a:{fx:'cards',items:[{t:'咖啡因',at_k:5},{t:'綠原酸',at_k:6}]},s:[['pop','k5'],['ding','k6']]},
 {k:8,c:C2('烘越久','綠原酸被分解'),a:{fx:'bars',max:10,items:[{t:'淺焙',v:9,lab:'綠原酸多',at:0.4},{t:'深焙',v:3,lab:'通常較低',at_k:11}]},s:[['pop',0.5],['ding','k11']]},
 {k:12,c:C2('維也納大學','慕尼黑工大'),a:{fx:'cards',items:[{t:'維也納大學',at_k:13},{t:'慕尼黑工業大學',at:2.4}]},s:[['pop','k13'],['pop',2.5]]},
 {k:14,c:C2('2010 細胞實驗','2014 人體測試'),a:{fx:'cards',items:[{t:'2010 細胞',at:0.4},{t:'2014 人體',at:1.8}]},s:[['ding',0.5],['ding',1.9]]},
 {k:15,c:C2('深焙產生','N-甲基吡啶離子'),a:{fx:'stamp',t:'N-甲基吡啶離子'},s:[['stamp','k16']]},
 {k:17,c:C2('抑制','胃酸過度分泌'),a:{fx:'stamp',t:'抑制胃酸'},s:[['stamp',0.5]]},
 {k:18,c:C2('又苦又濃','反而較溫和'),a:{fx:'truefalse',a:'淺焙',l1:'酸度高',b:'深焙',l2:'可能較溫和'},s:[['stamp',0.6],['stamp','k22']]},
 {k:23,c:C2('每個人體質不同','空腹別喝太濃'),a:{fx:'list',items:[{t:'體質不同',at_k:24,mark:'!'},{t:'空腹喝太濃易不適',at_k:25,mark:'!'}]},s:[['buzz','k24'],['buzz','k25']]},
 {k:26,c:C2('哪種烘焙度','讓你胃怪怪的？'),a:{fx:'question'},s:[['pop',0.4]]}
],
en:[
 [0,'Many people feel acid reflux and discomfort from black coffee, so they instinctively pick the lighter-tasting, seemingly gentler "light roast,"'],
 [2,'but scientific research has found the result may be the exact opposite of what you think!'],
 [4,'Coffee stimulates stomach acid. Besides the well-known caffeine,'],
 [6,'coffee contains a natural acidic compound called "chlorogenic acid," another common trigger for the stomach.'],
 [8,'During roasting, as the temperature rises and time goes on, much of the chlorogenic acid in the beans breaks down,'],
 [11,'so dark roasts usually contain less chlorogenic acid than light roasts.'],
 [12,'Even more interesting, research teams from the University of Vienna in Austria and the Technical University of Munich in Germany'],
 [14,'found in cell experiments in 2010 and human tests in 2014 that dark roasts, roasted fully at higher temperatures,'],
 [16,'produce more "N-methylpyridinium," which can inhibit stomach cells from overproducing acid.'],
 [18,'In other words, although dark roast tastes bitter and strong, as if it would be hard on your stomach,'],
 [21,'for some people prone to acid reflux or with sensitive stomachs, dark roasts may actually be gentler than high-acid light roasts!'],
 [23,'Of course, everyone\'s body is different, and very strong coffee on an empty stomach can easily cause discomfort.'],
 [26,'Which roast level is more likely to upset your stomach?']
]};
