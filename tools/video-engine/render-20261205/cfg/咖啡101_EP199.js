/* 咖啡101 EP199｜咖啡帶與台灣（音檔 82.72 秒；句首沿用 12/3 coffee_timing，子句 12/8 自跑對時） */
var CFG={channel:'咖啡101',ep:'EP199',short:'咖啡帶',theme:'coffee',tag:'COFFEE 101 · 咖啡小故事',mood:'cafe',timing:'咖啡101_EP199_timing.json',
sc:[
 {k:0,c:C2('能種咖啡的地方','只有一條帶狀區'),a:{fx:'mappin',t:'咖啡帶',sub:'COFFEE BELT'},s:[['pin2',0.4]]},
 {k:2,c:C2('台灣卡在邊緣','種出得獎咖啡'),a:{fx:'trophy'},s:[['ding','k4']]},
 {k:5,c:C2('南北回歸線之間','咖啡帶'),a:{fx:'stamp',t:'COFFEE BELT'},s:[['stamp','k6']]},
 {k:7,c:C2('咖啡樹','非常挑剔'),a:{fx:'list',items:[{t:'溫暖',at_k:8,mark:'✓'},{t:'雨量充沛',at:1.6,mark:'✓'},{t:'不能結霜',at_k:9,mark:'✗'}]},s:[['ding','k8'],['ding',1.7],['buzz','k9']]},
 {k:10,c:C2('巴西、哥倫比亞','衣索比亞'),a:{fx:'cards',items:[{t:'巴西',at:0.4},{t:'哥倫比亞',at:1.0},{t:'衣索比亞',at:1.6}]},s:[['pop',0.5],['pop',1.1],['pop',1.7]]},
 {k:12,c:C2('北回歸線','橫切台灣中南部'),a:{fx:'mappin',t:'台灣',sub:'北回歸線 · 嘉義、花蓮'},s:[['pin2',0.4]]},
 {k:15,c:C2('壓線擠進','咖啡帶北緣'),a:{fx:'stamp',t:'壓線'},s:[['stamp',0.5]]},
 {k:16,c:C2('緯度偏高','但有外掛'),a:{fx:'cards',items:[{t:'高山地形',at_k:18},{t:'海洋微氣候',at:2.6}]},s:[['pop','k18'],['pop',2.7]]},
 {k:19,c:C2('阿里山、霧台','古坑草嶺、石壁'),a:{fx:'list',items:[{t:'嘉義阿里山',at:0.3},{t:'屏東霧台',at:1.0},{t:'雲林古坑草嶺、石壁',at_k:20}]},s:[['pop',0.4],['pop',1.1],['pop','k20']]},
 {k:21,c:C2('海拔一千公尺以上','雲霧繚繞'),a:{fx:'gauge',v:1000,max:2000,u:'m',t:'海拔'},s:[['wind',0.3]]},
 {k:22,c:C2('日夜溫差','非常大'),a:{fx:'cards',items:[{t:'白天：光合作用',at_k:23},{t:'晚上：降溫',at_k:24}]},s:[['ding','k23'],['pop','k24']]},
 {k:25,c:C2('慢慢成熟','糖分和花果香'),a:{fx:'beans'},s:[['ding',0.4]]},
 {k:26,c:C2('台灣精品咖啡','大放異彩'),a:{fx:'trophy'},s:[['applause',0.4]]},
 {k:27,c:C2('你喝過','台灣咖啡嗎？'),a:{fx:'question'},s:[['pop',0.4]]}
],
en:[
 [0,'Did you know that everywhere coffee can grow is limited to a narrow band around the middle of the Earth?'],
 [2,'Even more amazing, Taiwan sits right on the edge, yet grows top coffees that win international competitions!'],
 [5,'This region circling the equator, between the Tropic of Cancer and the Tropic of Capricorn, is called the "coffee belt."'],
 [7,'Coffee trees are very picky: they like warmth, plenty of rain, and absolutely no frost,'],
 [10,'so major producers like Brazil, Colombia and Ethiopia all sit within this coffee belt.'],
 [12,'Look at a map, and you\'ll see the Tropic of Cancer cuts right across central-southern Taiwan,'],
 [14,'near the well-known landmarks in Chiayi and Hualien; Taiwan just squeezes into the northern edge of the coffee belt!'],
 [16,'At that latitude it should be hard to grow, but Taiwan has a super cheat code: "high mountains" and an "oceanic microclimate."'],
 [19,'High mountain areas like Alishan in Chiayi, Wutai in Pingtung, and Caoling and Shibi in Gukeng, Yunlin,'],
 [21,'reach over 1,000 meters, wrapped in clouds and mist, with huge differences between day and night temperatures.'],
 [23,'Sunlight drives photosynthesis by day, and temperatures drop at night,'],
 [25,'letting coffee cherries ripen slowly and build up rich sugars and floral, fruity aromas,'],
 [26,'which is how Taiwanese specialty coffee shines on the international stage.'],
 [27,'Have you tried coffee grown in Taiwan? Which region impressed you the most?']
]};
