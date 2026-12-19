/* 咖啡101 EP175｜起司咖啡（對時沿用 12/3 coffee_timing；場景以子句序號 k 起算） */
var CFG={channel:'咖啡101',ep:'EP175',short:'起司咖啡',theme:'coffee',tag:'COFFEE 101 · 咖啡小故事',mood:'cafe',timing:'咖啡101_EP175_timing.json',
sc:[
 {k:0,c:C2('起司塊','泡進咖啡？'),a:{fx:'cup',adds:[{t:'起司',at_k:1,col:'#F2D06B'}]},s:[['pop','k1']]},
 {k:3,c:C2('北歐的','傳統喝法'),a:{fx:'mappin',t:'芬蘭 · 瑞典北部',sub:'FINLAND · NORTHERN SWEDEN'},s:[['pin2',0.4]]},
 {k:5,c:C2('起司咖啡','Kaffeost'),a:{fx:'cards',eq:'+',items:[{t:'起司',at:0.2},{t:'咖啡',at:0.8}]},s:[['pop',0.3],['pop',0.9]]},
 {k:6,c:C2('杯底先放','麵包起司'),a:{fx:'cup',adds:[{t:'起司',at_k:7,col:'#F2D06B'},{t:'',at_k:7,col:'#F2D06B'},{t:'',at_k:7,col:'#F2D06B'}]},s:[['pop','k7'],['pour','k8']]},
 {k:9,c:C2('先喝咖啡','再挖起司'),a:{fx:'list',items:[{t:'先喝咖啡',at_k:10,mark:'1'},{t:'再挖起司來吃',at_k:11,mark:'2'}]},s:[['ding','k10'],['ding','k11']]},
 {k:12,c:C2('烤過的起司','不會融化'),a:{fx:'truefalse',a:'牽絲起司湯',l1:'不會',b:'像海綿',l2:'吸飽'},s:[['stamp',0.5],['stamp',1.5]]},
 {k:17,c:C2('啾啾的','彈性口感'),a:{fx:'list',items:[{t:'彈性口感',at:0.3,mark:'✓'},{t:'鹹香、淡淡奶味',at_k:18,mark:'✓'},{t:'咖啡香',at:3.0,mark:'✓'}]},s:[['pop',0.4],['pop','k18']]},
 {k:19,c:C2('據說來自','薩米人'),a:{fx:'mappin',t:'據說：薩米人',sub:'SÁMI · 補熱量、補鹽分'},s:[['wind',0.2]]},
 {k:21,c:C2('你敢','試試看嗎？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:23,c:C2('留言','告訴我！'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'Coffee with cheesecake is normal. But dropping chunks of cheese straight into hot coffee? Can you imagine the taste?'],
 [3,'In Finland and northern Sweden, there\'s a long-standing tradition called "cheese coffee" (Kaffeost).'],
 [6,'It\'s simple: put a few pieces of Finnish "bread cheese" in the bottom of a cup, then pour in boiling black coffee!'],
 [9,'Once the cheese soaks up the coffee and turns soft and warm, drink the coffee first, then spoon out the cheese.'],
 [12,'The key: this cheese is baked, so it doesn\'t melt into a stringy soup. Like a sponge, it soaks up the coffee\'s aroma,'],
 [17,'with a squeaky, springy bite: savory, a little milky, with coffee notes.'],
 [19,'It\'s said the local Indigenous Sámi people developed it in the harsh cold to quickly replenish calories and salt.'],
 [21,'Would you dare drop cheese into your black coffee?'],
 [23,'Tell me in the comments!']
]};
