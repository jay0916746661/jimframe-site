/* 爵士101 EP212｜紐奧良保存廳（音檔 55.60 秒；12/8 自跑 SenseVoice 對時） */
var CFG={channel:'爵士101',ep:'EP212',short:'保存廳',theme:'jazz',tag:'JAZZ 101 · 爵士小故事',mood:'hot',timing:'爵士101_EP212_timing.json',
sc:[
 {k:0,c:C2('點杯酒','吹冷氣？'),a:{fx:'cards',items:[{t:'酒',at:0.4},{t:'冷氣',at:1.0}]},s:[['pop',0.5],['pop',1.1]]},
 {k:2,c:C2('這家傳奇場地','通通沒有'),a:{fx:'stamp',t:'都沒有'},s:[['stamp','k3']]},
 {k:4,c:C2('法國區老木屋','保存廳'),a:{fx:'mappin',t:'保存廳',sub:'NEW ORLEANS · FRENCH QUARTER'},s:[['pin2',0.4]]},
 {k:6,c:C2('1961 年','成立'),a:{fx:'year',v:1961},s:[['stamp',0.6]]},
 {k:7,c:C2('沒吧台、不賣飲料','連冷氣都沒有'),a:{fx:'list',items:[{t:'沒有吧台',at:0.3,mark:'✗'},{t:'不賣飲料',at:1.0,mark:'✗'},{t:'沒像樣的冷氣',at_k:9,mark:'✗'}]},s:[['buzz',0.4],['buzz',1.1],['buzz','k9']]},
 {k:10,c:C2('擠木頭長凳','席地而坐'),a:{fx:'concert'},s:[['crowd',0.3]]},
 {k:12,c:C2('幾乎不用','麥克風和音響'),a:{fx:'stamp',t:'純原音'},s:[['stamp','k13']]},
 {k:14,c:C2('樂手就在','你面前幾步'),a:{fx:'parade'},s:[['crowd',0.3]]},
 {k:15,c:C2('銅管、單簧管','低音提琴'),a:{fx:'cards',items:[{t:'銅管',at:0.4},{t:'單簧管',at:1.0},{t:'低音提琴',at:1.6}]},s:[['pop',0.5],['pop',1.1],['pop',1.7]]},
 {k:17,c:C2('保護','傳統爵士樂手'),a:'i:trumpet',s:[['ding',0.4]]},
 {k:19,c:C2('六十多年','依然大排長龍'),a:{fx:'marquee',t:'PRES. HALL',sub:'NEW ORLEANS · 1961'},s:[['crowd',0.3]]},
 {k:21,c:C2('沒酒沒冷氣','你願意排隊嗎？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:23,c:C2('留言','告訴我'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'When you go to hear jazz, you usually order a drink and enjoy the air conditioning,'],
 [2,'but this legendary New Orleans venue has neither.'],
 [4,'This old wooden house in the French Quarter is called "Preservation Hall."'],
 [6,'Since it opened in 1961, there\'s been no bar inside, no drinks for sale, peeling walls, and not even decent air conditioning.'],
 [10,'The audience squeezes onto hard wooden benches, or just sits on the floor.'],
 [12,'Even more unusual, it uses almost no microphones or sound system.'],
 [14,'The musicians stand just a few steps in front of you,'],
 [15,'filling the whole room with traditional New Orleans jazz on raw brass, clarinet and upright bass.'],
 [17,'The founders created this space just for listening to music, to protect traditional jazz musicians who were fading away.'],
 [19,'More than sixty years later, there\'s still a long line at the door every night.'],
 [21,'With no drinks and no air conditioning, would you wait in line for an all-acoustic jazz show?'],
 [23,'Tell me in the comments.']
]};
