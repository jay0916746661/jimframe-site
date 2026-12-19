/* 咖啡101 EP189｜咖啡花（音檔 75.60 秒；句首沿用 12/3 coffee_timing，子句 12/8 自跑對時） */
var CFG={channel:'咖啡101',ep:'EP189',short:'咖啡花',theme:'coffee',tag:'COFFEE 101 · 咖啡小故事',mood:'cafe',timing:'咖啡101_EP189_timing.json',
sc:[
 {k:0,c:C2('咖啡樹','開花的樣子'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:2,c:C2('超像茉莉花','幾天就謝光'),a:{fx:'cards',items:[{t:'像茉莉',at:0.3},{t:'碰運氣',at_k:3},{t:'幾天就謝',at_k:4}]},s:[['pop',0.4],['pop','k3'],['pop','k4']]},
 {k:5,c:C2('咖啡豆','是果實的種子'),a:{fx:'beans'},s:[['pop',0.4]]},
 {k:7,c:C2('結果之前','先開白花'),a:{fx:'cards',items:[{t:'開花',at:0.3},{t:'結果',at:1.3},{t:'種子＝咖啡豆',at:2.3}]},s:[['pop',0.4],['pop',1.4],['ding',2.4]]},
 {k:9,c:C2('乾季之後','第一場大雨'),a:{fx:'list',items:[{t:'乾燥期',at:0.3},{t:'雨季第一場大雨',at:1.8},{t:'幾天內同時爆發',at_k:10}]},s:[['wind',0.3],['ding','k10']]},
 {k:11,c:C2('星形小白花','像積了白雪'),a:{fx:'bubble',t:'✿ ✿ ✿'},s:[['ding',0.4]]},
 {k:14,c:C2('茉莉花','柑橘花香'),a:{fx:'cards',items:[{t:'茉莉花',at_k:15},{t:'柑橘花',at:2.0}]},s:[['pop','k15'],['pop',2.1]]},
 {k:16,c:C2('咖啡豆裡','也有花香分子'),a:{fx:'cup',fill:'#8a5a34',label:'白花香'},s:[['pour',0.4]]},
 {k:20,c:C2('盛開到凋謝','只有 2–3 天'),a:{fx:'count',to:3,u:'天'},s:[['tick',0.4]]},
 {k:23,c:C2('凋落後','結出綠色小果實'),a:{fx:'beans'},s:[['pop',0.4]]},
 {k:24,c:C2('手工採花','咖啡花茶'),a:{fx:'cup',fill:'#E8C98A',label:'花茶'},s:[['pour',0.4]]},
 {k:27,c:C2('喝咖啡花茶？','看咖啡花海？'),a:{fx:'question'},s:[['pop',0.4]]}
],
en:[
 [0,'You drink coffee every day, but have you ever seen a coffee tree in bloom?'],
 [2,'It looks just like jasmine, and seeing it takes luck, because the flowers are gone in a few days!'],
 [5,'The coffee beans we drink are actually the seeds inside the coffee fruit;'],
 [7,'and before the fruit forms, the coffee tree blooms with a sea of snow-white little flowers.'],
 [9,'Whenever a growing region comes out of a dry spell and gets the first big rain of the wet season,'],
 [10,'the whole coffee farm bursts into bloom within a few days, covered in small white star-shaped flowers,'],
 [12,'like a layer of snow on the branches from afar. So dreamy!'],
 [14,'Even more captivating is the fragrance, rich with jasmine and citrus blossom.'],
 [16,'Coincidentally, coffee beans contain natural aromatic molecules similar to those in flowers,'],
 [18,'so with proper processing and a light roast, many specialty coffees also have a lovely "white floral" aroma.'],
 [20,'But this white sea of flowers is very short-lived: from full bloom to wilting often takes just two to three days,'],
 [23,'then the petals quickly fall and small green fruits begin to form.'],
 [24,'Some farms now even hand-pick coffee flowers about to wilt and dry them into "coffee flower tea," fragrant with almost no bitterness.'],
 [27,'If you had the chance, would you rather try coffee flower tea, or visit a farm to see the coffee blossoms?']
]};
