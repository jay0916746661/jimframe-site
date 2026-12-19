/* 爵士101 EP196｜第一座爵士普立茲（音檔 62.08 秒；12/8 自跑 SenseVoice 對時，場景以子句序號 k 起算） */
var CFG={channel:'爵士101',ep:'EP196',short:'普立茲',theme:'jazz',tag:'JAZZ 101 · 爵士小故事',mood:'bigband',timing:'爵士101_EP196_timing.json',
sc:[
 {k:0,c:C2('普立茲音樂獎','頒了五十多年'),a:{fx:'trophy'},s:[['ding',0.5]]},
 {k:1,c:C2('1997 年','第一次頒給爵士'),a:{fx:'year',v:1997},s:[['stamp',0.6]]},
 {k:3,c:C2('新聞、文學','也有音樂獎'),a:{fx:'cards',items:[{t:'新聞',at:0.5},{t:'文學',at:1.1},{t:'音樂',at_k:5}]},s:[['pop',0.6],['pop',1.2],['ding','k5']]},
 {k:6,c:C2('半個世紀','古典樂的天下'),a:{fx:'hall',t:'CLASSICAL'},s:[['chordthin',0.4]]},
 {k:8,c:C2('1997 年','溫頓馬沙利斯'),a:'i:trumpet',s:[['ding',0.4]]},
 {k:10,c:C2('Blood on','the Fields'),a:{fx:'vinyl',t:'BLOOD ON THE FIELDS',y:'1997'},s:[['needle',0.3]]},
 {k:12,c:C2('史上第一位','獲獎爵士樂手'),a:{fx:'stamp',t:'第一位'},s:[['stamp',0.5]]},
 {k:13,c:C2('追尋自由','大樂團＋人聲'),a:{fx:'notesflow'},s:[['whoosh',0.3]]},
 {k:15,c:C2('酒吧娛樂？','提名曾被駁回'),a:{fx:'stamp',t:'駁回'},s:[['stamp','k17']]},
 {k:18,c:C2('不只個人榮耀','主流正式承認'),a:{fx:'trophy'},s:[['applause',0.5]]},
 {k:21,c:C2('爵士','站上最高殿堂'),a:{fx:'hall',t:'JAZZ'},s:[['applause',0.4]]},
 {k:23,c:C2('音樂廳？','小酒吧？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:25,c:C2('留言','告訴我'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'The Pulitzer Prize for Music had been awarded for over fifty years,'],
 [1,'but it wasn\'t until 1997 that it went to jazz for the first time.'],
 [3,'When people think of the Pulitzer, they usually think of journalism or literature, but it has a music prize too,'],
 [6,'and for half a century it was almost entirely the domain of classical composers.'],
 [8,'That record was broken in 1997 by trumpeter Wynton Marsalis.'],
 [10,'With "Blood on the Fields," a nearly three-hour jazz oratorio, he won the Pulitzer Prize for Music,'],
 [12,'becoming the first jazz musician ever to win.'],
 [13,'The work tells the story of enslaved Black Americans seeking freedom, combining big band jazz with vocal narration.'],
 [15,'Before that, many still saw jazz as bar entertainment;'],
 [17,'even Duke Ellington\'s nomination had once been rejected.'],
 [18,'Wynton Marsalis\'s prize wasn\'t just a personal honor;'],
 [20,'it was like mainstream culture officially admitting that jazz, like classical music, is an art worthy of the highest stage.'],
 [23,'Do you think jazz is best heard in a grand concert hall, or in a cozy little bar?'],
 [25,'Tell me in the comments.']
]};
