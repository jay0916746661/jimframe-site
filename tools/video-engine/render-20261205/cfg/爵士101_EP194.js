/* 爵士101 EP194｜Birdland 鳥園俱樂部（音檔 68.00 秒；12/8 自跑 SenseVoice 對時，場景以子句序號 k 起算） */
var CFG={channel:'爵士101',ep:'EP194',short:'鳥園',theme:'jazz',tag:'JAZZ 101 · 爵士小故事',mood:'bebop',timing:'爵士101_EP194_timing.json',
sc:[
 {k:0,c:C2('招牌七十多年','取自樂手外號'),a:{fx:'marquee',t:'BIRDLAND',sub:'NEW YORK'},s:[['crowd',0.3]]},
 {k:2,c:C2('紐約','Birdland 鳥園'),a:{fx:'mappin',t:'BIRDLAND',sub:'NEW YORK'},s:[['pop',0.4]]},
 {k:6,c:C2('1949 年','開幕'),a:{fx:'year',v:1949},s:[['stamp',0.6]]},
 {k:7,c:C2('Bird','查理帕克'),a:{fx:'cards',items:[{t:'Bird',at:0.4},{t:'查理帕克',at:1.6},{t:'外號「大鳥」',at_k:9}]},s:[['flap',0.5],['pop',1.7],['ding','k9']]},
 {k:10,c:C2('開幕當晚','本人主秀'),a:'i:sax',s:[['applause',0.4]]},
 {k:12,c:C2('1952 年','喬治席林'),a:{fx:'year',v:1952},s:[['stamp',0.6]]},
 {k:15,c:C2('十分鐘','寫出主題曲'),a:{fx:'count',to:10,u:'分鐘'},s:[['tick',0.3]]},
 {k:16,c:C2('Lullaby of','Birdland'),a:{fx:'vinyl',t:'LULLABY OF BIRDLAND',y:'1952'},s:[['needle',0.3]]},
 {k:17,c:C2('1965 年歇業','八零年代重開'),a:{fx:'year',v:1965},s:[['stamp',0.6]]},
 {k:19,c:C2('爵士樂的','轉角'),a:{fx:'marquee',t:'BIRDLAND',sub:'爵士樂的轉角'},s:[['crowd',0.3]]},
 {k:20,c:C2('邁爾士戴維斯','約翰柯川'),a:{fx:'cards',items:[{t:'邁爾士戴維斯',at:0.5},{t:'約翰柯川',at:1.5}]},s:[['pop',0.6],['pop',1.6]]},
 {k:22,c:C2('七十多年','查理帕克的分量'),a:{fx:'trophy'},s:[['ding',0.5]]},
 {k:24,c:C2('飛一趟紐約','去哪家朝聖？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:26,c:C2('留言','告訴我'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'There\'s a legendary New York jazz club whose sign has lasted over seventy years, named after a sax player\'s nickname.'],
 [2,'Many people who go to New York for jazz put "Birdland" on their itinerary.'],
 [6,'The club opened in 1949, and the "Bird" in its name refers to the founding father of bebop, Charlie Parker,'],
 [9,'because his nickname was "Bird."'],
 [10,'On opening night, Charlie Parker himself headlined the show.'],
 [12,'Even cooler: in 1952, blind pianist George Shearing was asked to write a theme song for the club.'],
 [15,'He took just ten minutes to write "Lullaby of Birdland," still sung today.'],
 [17,'The original club closed in 1965, and it was reopened by a new team in the 1980s, later moving to its current address,'],
 [19,'but its nickname, "the jazz corner of the world," has stayed to this day.'],
 [20,'From Miles Davis to John Coltrane, nearly every master of the golden age left their sweat here.'],
 [22,'A club that has carried one musician\'s name for over seventy years shows how much Charlie Parker matters in jazz.'],
 [24,'If you could fly to New York, which jazz bar would you most want to visit?'],
 [26,'Tell me in the comments.']
]};
