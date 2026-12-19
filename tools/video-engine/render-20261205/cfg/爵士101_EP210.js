/* 爵士101 EP210｜低音單簧管與多爾菲（音檔 54.32 秒；12/8 自跑 SenseVoice 對時） */
var CFG={channel:'爵士101',ep:'EP210',short:'低音單簧管',theme:'jazz',tag:'JAZZ 101 · 爵士小故事',mood:'modal',timing:'爵士101_EP210_timing.json',
sc:[
 {k:0,c:C2('像超大煙斗','的樂器'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:1,c:C2('交響樂團的','角落配角'),a:{fx:'hall',t:'ORCHESTRA'},s:[['chordthin',0.4]]},
 {k:3,c:C2('低音單簧管','低沉渾厚'),a:{fx:'stamp',t:'BASS CLARINET'},s:[['stamp',0.5]]},
 {k:6,c:C2('1960 年代','艾瑞克多爾菲'),a:{fx:'cards',items:[{t:'1960 年代',at:0.4},{t:'艾瑞克多爾菲',at_k:7}]},s:[['pop',0.5],['ding','k7']]},
 {k:9,c:C2('完全不走','溫柔路線'),a:{fx:'bars',max:10,items:[{t:'極低音',v:2,lab:'',at_k:11},{t:'超高音',v:10,lab:'一口氣跳上去',at:1.4}]},s:[['pop','k11'],['whoosh',1.5]]},
 {k:12,c:C2('像鳥叫、像大笑','像在吵架'),a:{fx:'cards',items:[{t:'鳥叫',at:0.4},{t:'大笑',at:1.0},{t:'吵架',at:1.8}]},s:[['flap',0.5],['laugh',1.1],['crash',1.9]]},
 {k:13,c:C2('樂評罵','是噪音'),a:{fx:'stamp',t:'噪音？'},s:[['stamp','k15']]},
 {k:16,c:C2('他完全','不在乎'),a:{fx:'notesflow'},s:[['whoosh',0.3]]},
 {k:18,c:C2('三十六歲','因病過世'),a:{fx:'spot',dim:1},s:[['hush',0.3]]},
 {k:19,c:C2('前衛樂手','都得回頭聽'),a:{fx:'vinyl',t:'DOLPHY',y:'1960s'},s:[['needle',0.3]]},
 {k:21,c:C2('像在吵架的爵士','你會點開嗎？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:23,c:C2('留言','告訴我'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'This instrument, shaped like a giant pipe, used to be a background player in the corner of the orchestra, until it met this man.'],
 [3,'It\'s the bass clarinet, with a deep, rich tone, usually laying the foundation for the orchestra.'],
 [6,'But in the 1960s, jazz maverick Eric Dolphy carried it onto the jazz stage, completely rewriting its fate.'],
 [9,'When Dolphy played the bass clarinet, he never went the gentle route.'],
 [11,'He would suddenly leap from the very lowest notes to the highest in one breath, sounding like birdsong, laughter, even two people in a heated argument.'],
 [13,'Many critics at the time couldn\'t get used to it, saying what he played wasn\'t music at all, but noise.'],
 [16,'But he didn\'t care, and kept making all kinds of incredible wide leaps on this clunky instrument.'],
 [18,'Sadly, he died of illness at just 36,'],
 [19,'but every avant-garde jazz musician after him had to go back and listen to his records.'],
 [21,'If jazz sounded like an argument, would you click to listen?'],
 [23,'Tell me in the comments.']
]};
