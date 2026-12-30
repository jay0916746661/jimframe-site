/* 咖啡101 EP176｜咖啡口臭（對時沿用 12/3 coffee_timing；場景以子句序號 k 起算） */
var CFG={channel:'咖啡101',ep:'EP176',short:'咖啡口臭',theme:'coffee',tag:'COFFEE 101 · 咖啡小故事',mood:'cafe',timing:'咖啡101_EP176_timing.json',
sc:[
 {k:0,c:C2('喝完咖啡','嘴巴怪味？'),a:{fx:'bubble',t:'口氣？'},s:[['pop',0.6]]},
 {k:2,c:C2('罪魁禍首','不只咖啡'),a:{fx:'cards',items:[{t:'咖啡',at:0.3},{t:'還有…',at_k:3}]},s:[['pop',0.4],['pop','k3']]},
 {k:4,c:C2('咖啡','口臭'),a:{fx:'cup',fill:'#c9a27a',foam:'#F3E6CF',label:'LATTE'},s:[['glass',0.4]]},
 {k:7,c:C2('為什麼','特別容易？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:8,c:C2('原因一','硫磺味成分'),a:{fx:'list',items:[{t:'含硫芳香化合物',at_k:9,mark:'1'},{t:'殘留在舌苔上',at_k:10,mark:''}]},s:[['ding','k9']]},
 {k:11,c:C2('原因二','嘴巴變乾'),a:{fx:'stamp',t:'太乾'},s:[['stamp',0.6]]},
 {k:12,c:C2('口水','天然清潔劑'),a:{fx:'list',items:[{t:'苦澀讓口腔變乾',at:0.3,mark:'✗'},{t:'咖啡取代喝水',at_k:13,mark:'✗'},{t:'口水沖走細菌',at_k:14,mark:'✓'}]},s:[['buzz',0.4],['buzz','k13'],['ding','k14']]},
 {k:15,c:C2('細菌','開始狂歡'),a:{fx:'bars',max:100,items:[{t:'口水',v:30,lab:'↓',col:'#5F7FA8',at:0.2},{t:'細菌',v:100,lab:'↑',col:'#e34948',at_k:16}]},s:[['laugh','k16']]},
 {k:18,c:C2('加奶加糖','更慘'),a:{fx:'cup',fill:'#c9a27a',adds:[{t:'牛奶',at:0.5,col:'#FFFFFF'},{t:'糖',at:1.2,col:'#FFFFFF'}]},s:[['pop',0.9],['pop',1.6]]},
 {k:21,c:C2('喝完','喝白開水'),a:{fx:'list',items:[{t:'白開水漱口',at_k:22,mark:'✓'},{t:'無糖口香糖',at_k:23,mark:'✓'}]},s:[['ding','k22'],['ding','k23']]},
 {k:25,c:C2('你會','馬上喝水嗎？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:26,c:C2('留言','跟我說！'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'After drinking coffee, do you always notice a weird taste in your mouth?'],
 [2,'The real culprit isn\'t just the coffee itself!'],
 [4,'Many people drink a latte in the morning and soon notice their breath is off. That\'s the so-called "coffee breath."'],
 [7,'But why does coffee make bad breath so likely?'],
 [8,'Reason one: coffee naturally contains sulfur-smelling aromatic compounds that tend to linger on your tongue.'],
 [11,'Reason two, and the bigger one: your mouth dries out!'],
 [12,'Coffee\'s bitter compounds leave your mouth feeling dry,'],
 [13,'and many people drink coffee instead of water in the morning, without eating anything to chew.'],
 [14,'Saliva is a natural cleanser that washes away bacteria.'],
 [15,'When it can\'t rinse as well, the bacteria in your mouth start partying, and the smell follows.'],
 [18,'If your latte has milk and sugar, it\'s even worse: dairy and sugar are a buffet for bacteria!'],
 [21,'Avoiding it is easy: right after your coffee, rinse with a few sips of water, or chew sugar-free gum to boost saliva.'],
 [25,'Do you drink water right after your coffee?'],
 [26,'Let me know in the comments!']
]};
