/* 爵士101 EP217｜鋼琴三重奏入門（音檔 51.12 秒；12/8 自跑 SenseVoice 對時） */
var CFG={channel:'爵士101',ep:'EP217',short:'鋼琴三重奏',theme:'jazz',tag:'JAZZ 101 · 爵士小故事',mood:'club',timing:'爵士101_EP217_timing.json',
sc:[
 {k:0,c:C2('想入門爵士','卻頭暈？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:2,c:C2('先從','鋼琴三重奏'),a:{fx:'stamp',t:'PIANO TRIO'},s:[['stamp',0.6]]},
 {k:3,c:C2('只有','三樣樂器'),a:{fx:'cards',items:[{t:'鋼琴',at_k:4},{t:'低音提琴',at:1.6},{t:'爵士鼓',at:2.4}]},s:[['pop','k4'],['pop',1.7],['pop',2.5]]},
 {k:5,c:C2('沒有銅管轟炸','聲音乾淨'),a:{fx:'spot'},s:[['hush',0.3]]},
 {k:8,c:C2('鋼琴','故事的主角'),a:'i:piano',s:[['ding',0.4]]},
 {k:10,c:C2('低音提琴','打地基'),a:'i:bass',s:[['ding',0.4]]},
 {k:12,c:C2('鼓','讓音樂呼吸'),a:'i:drums',s:[['drumfill',0.4]]},
 {k:14,c:C2('空間夠大','對話清楚'),a:{fx:'bubble',t:'對話'},s:[['pop',0.4]]},
 {k:17,c:C2('讀書、工作、放空','最不踩雷'),a:{fx:'list',items:[{t:'讀書',at:0.3,mark:'✓'},{t:'工作',at:0.8,mark:'✓'},{t:'晚上放空',at:1.3,mark:'✓'}]},s:[['ding',0.4],['ding',0.9],['ding',1.4]]},
 {k:19,c:C2('鋼琴？貝斯？','還是鼓？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:21,c:C2('留言','告訴我'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'Want to get into jazz but dizzy from all the terms and band lineups?'],
 [2,'Start with the "piano trio," and you can\'t go wrong.'],
 [3,'It has only three instruments: piano, upright bass, and drums.'],
 [5,'No dozen horns blasting at once, the sound is clean,'],
 [7,'and your ears can instantly hear what each person is doing.'],
 [8,'The piano plays the lovely melodies and chords, like the story\'s main character;'],
 [10,'the bass walks steadily along the bass line, laying the foundation for the whole song;'],
 [12,'the drums gently push the rhythm with cymbals and snare, letting the music breathe.'],
 [14,'More importantly, with just three people there\'s plenty of space, and their conversation comes through crystal clear.'],
 [17,'Whether you\'re studying, working, or zoning out at night, the piano trio is the safest place to start.'],
 [19,'If you could pick just one instrument as your gateway into jazz, would you choose piano, bass or drums?'],
 [21,'Tell me in the comments.']
]};
