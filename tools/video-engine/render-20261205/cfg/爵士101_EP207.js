/* 爵士101 EP207｜爵士酒吧坐哪裡（音檔 58.72 秒；12/8 自跑 SenseVoice 對時；座位建議無單一文獻，畫面不寫「專家說」） */
var CFG={channel:'爵士101',ep:'EP207',short:'坐哪裡',theme:'jazz',tag:'JAZZ 101 · 爵士小故事',mood:'club',timing:'爵士101_EP207_timing.json',
sc:[
 {k:0,c:C2('第一次進爵士酒吧','別往前衝'),a:{fx:'marquee',t:'JAZZ BAR',sub:'LIVE TONIGHT'},s:[['crowd',0.3]]},
 {k:2,c:C2('越前面越賺？','第一排是雷區'),a:{fx:'truefalse',a:'第一排',l1:'雷區？',b:'中段',l2:'內行'},s:[['stamp',0.6],['stamp','k4']]},
 {k:5,c:C2('坐在鼓正前方','只聽到銅鈸'),a:{fx:'cymbal',rest:1},s:[['crash',0.3]]},
 {k:8,c:C2('細節全被蓋掉','耳朵嗡嗡叫'),a:{fx:'list',items:[{t:'鋼琴細節被蓋掉',at:0.3,mark:'✗'},{t:'低音提琴被蓋掉',at:1.0,mark:'✗'},{t:'耳朵嗡嗡叫',at_k:9,mark:'✗'}]},s:[['buzz',0.4],['buzz',1.1],['buzz','k9']]},
 {k:10,c:C2('那坐哪裡','最內行？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:11,c:C2('舞台中段','稍微偏中央'),a:{fx:'stamp',t:'中段偏中央'},s:[['stamp',0.6]]},
 {k:12,c:C2('原音＋擴音','平衡最好'),a:{fx:'bars',max:10,items:[{t:'原音',v:5,lab:'',at_k:13},{t:'擴音',v:5,lab:'',at:1.4},{t:'平衡',v:10,lab:'最好',at_k:14,col:'#E3A544'}]},s:[['pop','k13'],['pop',1.5],['ding','k14']]},
 {k:15,c:C2('聽見鼓刷','看見使眼色'),a:{fx:'cards',items:[{t:'鼓刷細節',at:0.4},{t:'樂手使眼色',at_k:16}]},s:[['pop',0.5],['pop','k16']]},
 {k:17,c:C2('想看鋼琴手','挑側面位子'),a:'i:piano',s:[['ding','k19']]},
 {k:20,c:C2('記得','離音箱遠一點'),a:{fx:'stamp',t:'離音箱遠一點'},s:[['stamp',0.5]]},
 {k:21,c:C2('選對位子','體驗直接升級'),a:{fx:'trophy'},s:[['ding',0.5]]},
 {k:23,c:C2('第一排？','後排慢慢聽？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:26,c:C2('留言','告訴我'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'The first time you buy a ticket to a jazz bar, don\'t rush straight to the front!'],
 [2,'Many people think the closer you sit, the better the deal, but in a jazz bar, the front row can actually be a trap.'],
 [5,'If the stage is small and you happen to sit right in front of the drums or sax,'],
 [7,'you might hear nothing but deafening cymbals all night, with every detail of the piano and bass buried,'],
 [9,'and your ears still ringing as you walk out.'],
 [10,'So where do insiders sit?'],
 [11,'The answer: around the middle distance from the stage, slightly toward the center.'],
 [12,'Here, the acoustic sound from the stage and the amplified sound blend just right, for the best balance.'],
 [15,'You can hear the detail of the brushes, and catch the moments when musicians exchange glances.'],
 [17,'If you especially want to watch a certain player\'s technique, like the pianist,'],
 [19,'pick a side seat where you can see their hands, but remember to keep some distance from the speakers.'],
 [21,'Pick the right seat, and the same ticket gives you an upgraded listening experience.'],
 [23,'At live shows, do you like sitting in the front row, or hiding in the back to listen?'],
 [26,'Tell me in the comments.']
]};
