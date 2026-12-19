/* 爵士101 EP204｜四顆鼓的 Bop Kit（音檔 71.04 秒；12/8 自跑 SenseVoice 對時；Bop Kit 音檔有念） */
var CFG={channel:'爵士101',ep:'EP204',short:'四顆鼓',theme:'jazz',tag:'JAZZ 101 · 爵士小故事',mood:'bebop',timing:'爵士101_EP204_timing.json',
sc:[
 {k:0,c:C2('搖滾鼓組像牆','爵士只帶四顆？'),a:'i:drums',s:[['drumfill',0.4]]},
 {k:2,c:C2('爵士鼓組','小巧得像玩具'),a:{fx:'list',items:[{t:'一顆大鼓',at_k:4},{t:'一顆小鼓',at:1.6},{t:'兩顆中音鼓',at_k:5}]},s:[['pop','k4'],['pop',1.7],['pop','k5']]},
 {k:6,c:C2('四顆','Bop Kit'),a:{fx:'count',to:4,u:'顆鼓'},s:[['drumfill',0.4]]},
 {k:8,c:C2('不是偷懶','現實逼出來'),a:{fx:'stamp',t:'不是偷懶'},s:[['stamp',0.5]]},
 {k:10,c:C2('1940 年代末','紐約俱樂部好小'),a:{fx:'mappin',t:'紐約',sub:'NEW YORK · 1940s'},s:[['pin2',0.4]]},
 {k:13,c:C2('大鼓','一路縮水'),a:{fx:'bars',max:26,items:[{t:'大樂團',v:26,lab:'26 吋',at:0.4},{t:'40 年代末',v:20,lab:'20 吋',at_k:14},{t:'50 年代末',v:18,lab:'18 吋',at_k:15}]},s:[['drumfill',0.5],['pop','k14'],['pop','k15']]},
 {k:16,c:C2('塞進計程車','一個人扛著走'),a:{fx:'cards',items:[{t:'拆一拆',at:0.4},{t:'計程車',at:1.4},{t:'一個人扛',at:2.4}]},s:[['pop',0.5],['pop',1.5],['pop',2.5]]},
 {k:17,c:C2('省空間的妥協','意外的經典音色'),a:{fx:'stamp',t:'經典音色'},s:[['stamp','k18']]},
 {k:19,c:C2('清脆、明亮','不蓋過低音提琴'),a:{fx:'cards',items:[{t:'清脆',at:0.4},{t:'明亮',at:1.0},{t:'不蓋過貝斯',at_k:21}]},s:[['pop',0.5],['pop',1.1],['ding','k21']]},
 {k:22,c:C2('更有','對話感'),a:{fx:'bubble',t:'對話'},s:[['pop',0.4]]},
 {k:23,c:C2('感謝','紐約的小舞台'),a:{fx:'marquee',t:'JAZZ CLUB',sub:'NEW YORK'},s:[['crowd',0.3]]},
 {k:25,c:C2('大鼓組？','四顆鼓？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:27,c:C2('留言','告訴我'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'Ever seen a rock band\'s wall of drums? So why do jazz drummers often head out with just four drums?'],
 [2,'Watch a live jazz show, and the drummer\'s kit is usually tiny, like a toy:'],
 [4,'one bass drum, one snare, and two toms, just four in total, known in the scene as the "Bop Kit."'],
 [8,'It\'s not because jazz drummers are lazy, but because real life forced it.'],
 [10,'In the late 1940s, New York jazz clubs were cramped, and drummers had to rush between gigs.'],
 [13,'The giant 26-inch bass drums used by big bands were impossible to haul,'],
 [14,'so drummers first shrank the bass drum to 20 inches in the late 40s, then to 18 inches by the late 50s and early 60s,'],
 [16,'so the whole kit could be taken apart and stuffed in a cab, or carried by one person.'],
 [17,'Unexpectedly, this space-saving compromise created a classic sound.'],
 [19,'Smaller drums sound crisper and brighter, and don\'t drown out the unamplified upright bass,'],
 [22,'making jazz drums sound more conversational.'],
 [23,'So the jazz drum sound we know today partly owes thanks to New York\'s cramped streets and stages.'],
 [25,'Do you think a big drum kit looks cooler, or does this minimal four-piece have more character?'],
 [27,'Tell me in the comments.']
]};
