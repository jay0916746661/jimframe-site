/* 咖啡101 EP177｜現磨現沖（對時沿用 12/3 coffee_timing；場景以子句序號 k 起算） */
var CFG={channel:'咖啡101',ep:'EP177',short:'現磨現沖',theme:'coffee',tag:'COFFEE 101 · 咖啡小故事',mood:'cafe',timing:'咖啡101_EP177_timing.json',
sc:[
 {k:0,c:C2('咖啡豆','先磨好？'),a:{fx:'beans'},s:[['pop',0.4]]},
 {k:3,c:C2('可能浪費','一半香氣'),a:{fx:'beans',ground:0.3,fly:1},s:[['grind',0.2]]},
 {k:5,c:C2('磨好15分鐘','就死掉？'),a:{fx:'count',to:15,u:'分鐘 · 手沖圈口訣'},s:[['tick',0.3],['ding',2.3]]},
 {k:7,c:C2('是口訣','也有道理'),a:{fx:'truefalse',a:'15分鐘',l1:'口訣',b:'香氣流失',l2:'真的'},s:[['stamp',0.5],['stamp',1.5]]},
 {k:10,c:C2('咖啡豆','香氣保險箱'),a:{fx:'beans',lock:1},s:[['clunk',0.6]]},
 {k:13,c:C2('磨成粉','表面積暴增'),a:{fx:'bars',max:30,items:[{t:'整顆豆',v:1,lab:'',at:0.2},{t:'咖啡粉',v:30,lab:'十幾到數十倍',at_k:14}]},s:[['grind',0.2],['whoosh','k14']]},
 {k:15,c:C2('氣孔','全被打開'),a:{fx:'beans',ground:0.3,fly:1},s:[['whoosh',0.4]]},
 {k:16,c:C2('第一','香氣飄走'),a:{fx:'list',items:[{t:'花香、果香',at_k:17,mark:''},{t:'極易揮發',at_k:18,mark:'✗'},{t:'一天可能流失大半',at_k:20,mark:'✗'}]},s:[['pop','k17'],['buzz','k18'],['buzz','k20']]},
 {k:21,c:C2('第二','油脂氧化'),a:{fx:'list',items:[{t:'氧氣入侵',at:0.3,mark:'✗'},{t:'油脂氧化',at_k:22,mark:'✗'},{t:'油耗味、紙板味',at_k:23,mark:'✗'}]},s:[['buzz',0.4],['buzz','k22'],['buzz','k23']]},
 {k:24,c:C2('預磨粉','不是不能喝'),a:{fx:'cup'},s:[['glass',0.4]]},
 {k:27,c:C2('咖啡豆？','咖啡粉？'),a:{fx:'cards',eq:'vs',items:[{t:'整包豆',at:0.3},{t:'咖啡粉',at_k:28}]},s:[['pop',0.4],['pop','k28']]},
 {k:29,c:C2('留言','告訴我！'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'When you buy coffee beans and the staff ask if you want them ground, do you always say yes?'],
 [3,'Careful, that could waste half the aroma!'],
 [5,'Pour-over fans have surely heard: "Ground coffee dies after 15 minutes!"'],
 [7,'It sounds exaggerated, more of a rule of thumb, but there\'s real science behind it.'],
 [10,'A whole coffee bean is like a tiny aroma safe, locking in hundreds of aromatic compounds.'],
 [13,'Once you grind it, the surface area exposed to air jumps by ten to several dozen times,'],
 [15,'and the tiny pores holding the aroma are all opened up!'],
 [16,'Two things happen. First, the lovely floral and fruity notes are highly volatile;'],
 [19,'once ground, they escape into the air faster, and after a day much of them may be gone.'],
 [21,'Second, oxygen rushes in and oxidizes the coffee oils, creating stale, rancid or cardboard-like smells.'],
 [24,'So pre-ground coffee is still drinkable, but much of its best aroma is gone before you even open the bag.'],
 [27,'Do you buy whole beans and grind them yourself, or go for convenient pre-ground coffee?'],
 [29,'Tell me in the comments!']
]};
