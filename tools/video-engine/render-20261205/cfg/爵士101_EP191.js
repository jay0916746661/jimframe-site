/* 爵士101 EP191｜移調樂器（音檔 65.60 秒；12/8 自跑 SenseVoice 對時，場景以子句序號 k 起算） */
var CFG={channel:'爵士101',ep:'EP191',short:'移調樂器',theme:'jazz',tag:'JAZZ 101 · 爵士小故事',mood:'club',timing:'爵士101_EP191_timing.json',
sc:[
 {k:0,c:C2('同一首歌','不同的譜'),a:{fx:'cards',items:[{t:'鋼琴譜',at:0.5},{t:'薩克斯風譜',at:1.6}]},s:[['paper',0.6],['paper',1.7]]},
 {k:3,c:C2('C 大調的歌','譜上卻寫 D？'),a:{fx:'cards',items:[{t:'C',at:0.3},{t:'D',at_k:6},{t:'A',at_k:7}]},s:[['pop',0.4],['pop','k6'],['pop','k7']]},
 {k:8,c:C2('不是印錯','移調樂器'),a:{fx:'cards',items:[{t:'薩克斯風',at_k:9},{t:'小號',at:1.6}]},s:[['pop','k9'],['pop',1.7]]},
 {k:11,c:C2('譜上的 C','聽起來是降 B'),a:{fx:'cards',items:[{t:'譜上 C',at_k:12},{t:'實際 降B',at_k:14}]},s:[['ding','k12'],['ding','k14']]},
 {k:15,c:C2('換尺寸','不必重背指法'),a:'i:sax',s:[['ding',0.4]]},
 {k:18,c:C2('臨時改調','腦中瞬間換算'),a:{fx:'cards',items:[{t:'降E',at_k:19},{t:'換算！',at_k:20}]},s:[['pop','k19'],['ding','k20']]},
 {k:21,c:C2('十二個調','滾瓜爛熟'),a:{fx:'count',to:12,u:'個調'},s:[['tick',0.4]]},
 {k:23,c:C2('注意','比手勢換調'),a:{fx:'cards',items:[{t:'比手勢',at:0.5},{t:'換調！',at:1.5}]},s:[['pop',0.6],['ding',1.6]]},
 {k:25,c:C2('看譜？','記指法？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:27,c:C2('留言','告訴我'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'The same band plays the same song on stage, but the sax player\'s chart looks completely different from the pianist\'s.'],
 [3,'If you\'ve ever peeked at a jazz band\'s music stands, you might be confused:'],
 [5,'everyone is playing the same song in C major, so why does the sax part say D major, or A major?'],
 [8,'It\'s not a misprint. It\'s because saxophones and trumpets are "transposing instruments."'],
 [11,'Simply put, when a tenor sax player presses the C written on the page,'],
 [13,'the sound that actually comes out is a B-flat on the piano.'],
 [15,'So players don\'t have to learn new fingerings when switching between saxophones of different sizes,'],
 [17,'the music is "transposed in advance" to fit the instrument.'],
 [18,'So at every rehearsal, if the pianist suddenly says, "Let\'s play this one in E-flat,"'],
 [20,'the sax player has to instantly convert it to their own instrument\'s key.'],
 [21,'That\'s also why so many jazz musicians practice until they know all twelve keys inside out.'],
 [23,'Next time you see a live show, watch for the moment players signal a key change on stage.'],
 [25,'When you learned an instrument, what was harder: reading music or memorizing fingerings?'],
 [27,'Tell me in the comments.']
]};
