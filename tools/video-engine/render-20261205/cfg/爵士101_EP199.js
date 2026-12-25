/* 爵士101 EP199｜瑞德·邁爾斯的唱片封面（音檔 70.32 秒；12/8 自跑 SenseVoice 對時；Reid Miles 音檔有念） */
var CFG={channel:'爵士101',ep:'EP199',short:'唱片封面',theme:'jazz',tag:'JAZZ 101 · 爵士小故事',mood:'hardbop',timing:'爵士101_EP199_timing.json',
sc:[
 {k:0,c:C2('沒聽過他','卻看過他的封面'),a:{fx:'vinyl',t:'BLUE NOTE',y:'?'},s:[['needle',0.3]]},
 {k:2,c:C2('唱片行裡','藍調音符最顯眼'),a:{fx:'cards',items:[{t:'BLUE NOTE',at:0.5}]},s:[['pop',0.6]]},
 {k:4,c:C2('單色照片','俐落字體'),a:{fx:'cards',items:[{t:'單色照片',at:0.4},{t:'俐落字體',at:1.6}]},s:[['pop',0.5],['pop',1.7]]},
 {k:5,c:C2('藝術總監','瑞德·邁爾斯'),a:{fx:'stamp',t:'REID MILES'},s:[['stamp',0.6]]},
 {k:6,c:C2('其實不太聽爵士','聽古典樂'),a:{fx:'truefalse',a:'爵士',l1:'不太聽',b:'古典',l2:'常聽'},s:[['stamp','k7'],['stamp','k8']]},
 {k:9,c:C2('只給幾句形容','一堆側拍照'),a:{fx:'cards',items:[{t:'很熱血',at_k:10},{t:'很冷酷',at:1.8},{t:'黑白側拍照',at_k:11}]},s:[['pop','k10'],['pop',1.9],['pop','k11']]},
 {k:12,c:C2('裁切到極致','一隻眼睛'),a:{fx:'list',items:[{t:'只留一隻眼睛',at_k:14},{t:'半支薩克斯風',at:1.6}]},s:[['whoosh','k14'],['pop',1.7]]},
 {k:15,c:C2('藍、橘、綠','幾何字體'),a:{fx:'cards',items:[{t:'藍',at:0.3,col:'#2F6DB5'},{t:'橘',at:0.8,col:'#E07B2A'},{t:'綠',at:1.3,col:'#3E9B5B'}]},s:[['pop',0.4],['pop',0.9],['pop',1.4]]},
 {k:17,c:C2('1956–1967','十一年'),a:{fx:'year',v:1956},s:[['stamp',0.6]]},
 {k:18,c:C2('約 400–500 張','封面'),a:{fx:'count',to:500,u:'張（約 400–500）'},s:[['tick',0.4]]},
 {k:19,c:C2('定義了','爵士的樣子'),a:{fx:'stamp',t:'JAZZ LOOK'},s:[['stamp',0.6]]},
 {k:20,c:C2('不用放唱盤','就像藝術品'),a:{fx:'vinyl',t:'ART',y:'BLUE NOTE'},s:[['needle',0.3]]},
 {k:22,c:C2('你會被','封面吸引嗎？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:24,c:C2('留言','分享最愛封面'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'You may never have heard his name, but you\'ve surely seen the jazz album covers he designed.'],
 [2,'Walk into a record store, and Blue Note\'s vinyl always stands out the most.'],
 [4,'Those bold single-color photos and sharp typography from the mid-1950s to the 60s were mostly the work of art director Reid Miles.'],
 [6,'Funny thing is, Miles himself didn\'t really listen to jazz; he usually listened to classical music.'],
 [9,'The label\'s boss would give him just a few words, like "this one sounds fiery" or "this one\'s cool,"'],
 [11,'then hand him a pile of black-and-white session photos taken in the studio.'],
 [12,'Miles would crop the images to the extreme, leaving just one eye or half a saxophone,'],
 [15,'then tint the whole photo strong blue, orange or green, paired with bold geometric type.'],
 [17,'In the eleven years from 1956 to 1967, he designed about 400 to 500 covers for Blue Note,'],
 [19,'defining "what jazz should look like."'],
 [20,'Even without putting it on the turntable, it looks like art just sitting in your living room.'],
 [22,'When you buy a record or open a playlist, are you drawn in by the cover?'],
 [24,'Share your favorite cover in the comments.']
]};
