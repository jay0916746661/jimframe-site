/* 爵士101 EP211｜Head-Solo-Head 三明治（音檔 54.16 秒；12/8 自跑 SenseVoice 對時） */
var CFG={channel:'爵士101',ep:'EP211',short:'三明治',theme:'jazz',tag:'JAZZ 101 · 爵士小故事',mood:'swing',timing:'爵士101_EP211_timing.json',
sc:[
 {k:0,c:C2('聽到一半','迷路了？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:1,c:C2('記得一個','三明治'),a:{fx:'list',items:[{t:'Head',at:0.6},{t:'Solo',at:1.2},{t:'Head',at:1.8}]},s:[['pop',0.7],['pop',1.3],['pop',1.9]]},
 {k:2,c:C2('現代爵士','同一套結構'),a:{fx:'cards',items:[{t:'Head',at_k:4},{t:'Solo',at:2.6},{t:'Head',at:3.0}]},s:[['pop','k4'],['pop',2.7],['pop',3.1]]},
 {k:5,c:C2('第一片吐司','Head 主旋律'),a:{fx:'list',items:[{t:'Head ◀ 主旋律',at:0.4},{t:'Solo',at:99},{t:'Head',at:99}]},s:[['ding',0.5]]},
 {k:7,c:C2('先一起吹','記住主題'),a:'i:sax',s:[['ding',0.4]]},
 {k:9,c:C2('最厚的內餡','Solo'),a:{fx:'list',items:[{t:'Head',at:0},{t:'Solo ◀ 即興',at:0.6},{t:'Head',at:99}]},s:[['ding',0.7]]},
 {k:11,c:C2('照著和弦','輪流即興'),a:{fx:'notesflow'},s:[['whoosh',0.3]]},
 {k:14,c:C2('聽薩克斯風','聽鋼琴變花樣'),a:{fx:'cards',items:[{t:'薩克斯風',at:0.4},{t:'鋼琴',at_k:15}]},s:[['pop',0.5],['pop','k15']]},
 {k:16,c:C2('回到主旋律','蓋上吐司'),a:{fx:'list',items:[{t:'Head',at:0},{t:'Solo',at:0},{t:'Head ◀ 收尾',at_k:18}]},s:[['ding','k18']]},
 {k:20,c:C2('找找看','第一片在哪結束'),a:{fx:'spot'},s:[['hush',0.3]]},
 {k:22,c:C2('你會等','主旋律回來嗎？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:24,c:C2('留言','告訴我'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'Many beginners get lost halfway through a jazz tune, but you only need to remember one "sandwich."'],
 [2,'Most modern jazz tunes follow the same structure from start to finish, called "Head, Solo, Head."'],
 [5,'The first slice of bread is the Head, the song\'s original main melody.'],
 [7,'The band first plays the catchy theme all the way through together, so you remember what the song sounds like.'],
 [9,'Then comes the thickest layer in the middle, the filling, called the Solo.'],
 [11,'The main melody steps aside, and the players take turns improvising over the original chord progression.'],
 [14,'This is when you can focus on how the sax plays with rhythm, or how the pianist mixes things up.'],
 [16,'Once everyone\'s had their fill, they all return to the opening melody together,'],
 [18,'putting on the last slice of bread for a clean finish.'],
 [20,'Next time you listen to jazz, try to find where the first slice of bread ends.'],
 [22,'When you listen to songs, do you wait for the main melody to come back?'],
 [24,'Tell me in the comments.']
]};
