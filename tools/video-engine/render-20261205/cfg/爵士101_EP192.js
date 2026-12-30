/* 爵士101 EP192｜美國流行金曲本（音檔 61.76 秒；12/8 自跑 SenseVoice 對時，場景以子句序號 k 起算） */
var CFG={channel:'爵士101',ep:'EP192',short:'金曲本',theme:'jazz',tag:'JAZZ 101 · 爵士小故事',mood:'ballad',timing:'爵士101_EP192_timing.json',
sc:[
 {k:0,c:C2('爵士經典名曲','原本不是爵士'),a:{fx:'vinyl',t:'STANDARDS',y:'?'},s:[['needle',0.3]]},
 {k:2,c:C2('都是大師','自己寫的？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:6,c:C2('三零到五零年代','改編流行歌'),a:{fx:'notesflow'},s:[['whoosh',0.3]]},
 {k:9,c:C2('百老匯','好萊塢'),a:{fx:'cards',items:[{t:'百老匯',at:0.6},{t:'好萊塢',at:1.6}]},s:[['pop',0.7],['pop',1.7]]},
 {k:10,c:C2('美國流行金曲本','Great American Songbook'),a:{fx:'stamp',t:'SONGBOOK'},s:[['stamp',0.5]]},
 {k:12,c:C2('Over the Rainbow','My Favorite Things'),a:{fx:'cards',items:[{t:'綠野仙蹤',at:0.4},{t:'真善美',at_k:13}]},s:[['pop',0.5],['pop','k13']]},
 {k:15,c:C2('好聽的旋律','漂亮的和弦'),a:{fx:'list',items:[{t:'好聽的旋律',at:0.5},{t:'漂亮的和弦進行',at:1.6},{t:'加快、改節奏、即興',at_k:16}]},s:[['ding',0.6],['ding',1.7],['ding','k16']]},
 {k:17,c:C2('流行歌','變爵士標準曲'),a:{fx:'stamp',t:'STANDARD'},s:[['stamp',0.5]]},
 {k:18,c:C2('那個年代的','Remix 高手'),a:{fx:'console'},s:[['switch',0.4]]},
 {k:21,c:C2('華語流行歌','改成爵士？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:23,c:C2('留言','告訴我'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'Many of the jazz classics you know weren\'t jazz at all to begin with.'],
 [2,'Many people new to jazz assume the classic tunes were all originals written by the jazz masters.'],
 [5,'But the truth may surprise you.'],
 [6,'From the 1930s to the 50s, the material jazz musicians reworked most was the pop music of the day:'],
 [9,'Broadway musical numbers and Hollywood movie themes.'],
 [10,'These songs later came to be known as the "Great American Songbook."'],
 [12,'Like "Over the Rainbow" from The Wizard of Oz, or "My Favorite Things" from The Sound of Music,'],
 [14,'they were originally sweet, tidy film and stage hits.'],
 [15,'But jazz musicians loved their melodies and beautiful chord progressions,'],
 [16,'so they sped them up, changed the rhythm, added lots of improvisation, and turned pop songs into jazz standards.'],
 [18,'In a way, early jazz musicians were the best remix artists of their time.'],
 [21,'If you could turn one Mandarin pop song into jazz, which one would you most want to hear?'],
 [23,'Tell me in the comments.']
]};
