/* 爵士101 EP200｜AABA 三十二小節（音檔 69.76 秒；12/8 自跑 SenseVoice 對時） */
var CFG={channel:'爵士101',ep:'EP200',short:'AABA',theme:'jazz',tag:'JAZZ 101 · 爵士小故事',mood:'swing',timing:'爵士101_EP200_timing.json',
sc:[
 {k:0,c:C2('連譜架都沒有','怎麼記這麼多歌？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:2,c:C2('臨時點歌','點個頭就開演'),a:'i:sax',s:[['ding',0.5]]},
 {k:6,c:C2('不是記憶力好','是積木公式'),a:{fx:'stamp',t:'積木公式'},s:[['stamp','k7']]},
 {k:8,c:C2('AABA','三十二小節'),a:{fx:'cards',items:[{t:'A',at:0.4},{t:'A',at:0.8},{t:'B',at:1.2},{t:'A',at:1.6}]},s:[['pop',0.5],['pop',0.9],['pop',1.3],['pop',1.7]]},
 {k:9,c:C2('切成四段','每段八小節'),a:{fx:'count',to:8,u:'小節 × 4'},s:[['tick',0.4]]},
 {k:11,c:C2('A、A','再一次 A'),a:{fx:'cards',items:[{t:'A',at_k:11},{t:'A',at_k:12}]},s:[['pop','k11'],['pop','k12']]},
 {k:14,c:C2('換情緒的橋段','B'),a:{fx:'cards',items:[{t:'A',at:0},{t:'A',at:0},{t:'B',at:0.6},{t:'A',at_k:15}]},s:[['ding',0.7],['pop','k15']]},
 {k:16,c:C2('只要記住','A 跟 B'),a:{fx:'cards',items:[{t:'A',at:0.4},{t:'B',at:1.0}]},s:[['pop',0.5],['pop',1.1]]},
 {k:20,c:C2('不是死背音符','記住結構'),a:{fx:'list',items:[{t:'結構',at_k:22,mark:'✓'},{t:'關鍵和弦走向',at_k:23,mark:'✓'}]},s:[['ding','k22'],['ding','k23']]},
 {k:24,c:C2('結構對了','台上即興'),a:{fx:'notesflow'},s:[['whoosh',0.3]]},
 {k:27,c:C2('找出','突然轉彎的 B 段'),a:{fx:'cards',items:[{t:'A',at:0.2},{t:'A',at:0.4},{t:'B ?',at:1.0},{t:'A',at:1.4}]},s:[['ding',1.1]]},
 {k:30,c:C2('靠旋律？','靠歌詞？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:31,c:C2('留言','告訴我'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'Jazz musicians often go on stage without even a music stand. How do they fit hundreds, even thousands, of songs in their heads?'],
 [2,'At a live jazz show, you\'ve surely seen musicians call a tune on the spot, everyone nods, and they just start, without any sheet music.'],
 [6,'It\'s not that they have amazing memories, but that jazz standards hide an easy-to-remember "building block formula."'],
 [8,'The most common is called the "AABA 32-bar form."'],
 [9,'The song is cut into four equal parts, eight bars each.'],
 [11,'The first part is A; the second is almost identical, also A;'],
 [14,'the third changes the mood as the bridge, called B; the last part returns to the original A.'],
 [16,'In other words, for a 32-bar song, you only need to remember two short parts, "A and B," to piece together the whole tune.'],
 [20,'For jazz musicians, learning a song isn\'t memorizing hundreds of notes, but remembering this structure plus a few key chord progressions.'],
 [24,'As long as the structure is right, how the melody changes and how long a solo runs can all be improvised on stage.'],
 [27,'Next time you hear a jazz standard, try to find the "B section" where it suddenly turns, and you\'ll feel so accomplished.'],
 [30,'Do you remember songs by the melody or by the lyrics?'],
 [31,'Tell me in the comments.']
]};
