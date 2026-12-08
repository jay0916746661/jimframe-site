/* 爵士101 EP205｜藍調音（音檔 68.16 秒；12/8 自跑 SenseVoice 對時；Blue Notes 音檔有念） */
var CFG={channel:'爵士101',ep:'EP205',short:'藍調音',theme:'jazz',tag:'JAZZ 101 · 爵士小故事',mood:'blues',timing:'爵士101_EP205_timing.json',
sc:[
 {k:0,c:C2('輕快的爵士','卻有點壞壞的？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:2,c:C2('爵士味的秘密','藍調音'),a:{fx:'stamp',t:'BLUE NOTES'},s:[['stamp','k4']]},
 {k:5,c:C2('西洋大調','乾淨又陽光'),a:'i:piano',s:[['ding',0.4]]},
 {k:7,c:C2('第三、五、七音','往下降一點點'),a:{fx:'cards',items:[{t:'3',at_k:8},{t:'5',at:1.4},{t:'7',at:2.0},{t:'↓',at_k:9}]},s:[['pop','k8'],['pop',1.5],['pop',2.1],['whoosh','k9']]},
 {k:10,c:C2('不一定剛好降半音','琴鍵之間的灰色地帶'),a:{fx:'bars',max:10,items:[{t:'大調',v:10,lab:'原音',at:0.4},{t:'藍調音',v:7,lab:'灰色地帶',at_k:12,col:'#4F8FBF'},{t:'降半音',v:5,lab:'',at_k:12}]},s:[['pop',0.5],['ding','k12']]},
 {k:13,c:C2('薩克斯風、小號','滑出嘆氣感'),a:'i:sax',s:[['chordthin','k15']]},
 {k:16,c:C2('鋼琴音高固定','怎麼辦？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:18,c:C2('相鄰兩鍵','一起擠壓'),a:{fx:'cards',items:[{t:'相鄰兩鍵',at_k:19},{t:'微酸摩擦',at_k:20}]},s:[['pop','k19'],['ding','k20']]},
 {k:21,c:C2('故意不準','靈魂跟溫度'),a:{fx:'stamp',t:'故意不準'},s:[['stamp',0.6]]},
 {k:23,c:C2('陽光正向？','微酸憂鬱？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:26,c:C2('留言','告訴我'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'Why does a light, upbeat jazz tune always sound a little sour, a little naughty?'],
 [2,'The secret that makes it feel "so jazzy" is hidden in a few special notes, called "Blue Notes."'],
 [5,'In the traditional Western major scale, every note is clean and sunny.'],
 [7,'But African American musicians took certain notes of the major scale, especially the third, fifth and seventh,'],
 [9,'and lowered them just a little.'],
 [10,'Here\'s the key: sometimes it\'s not exactly a half step lower, but lands in the "gray zone" between two piano keys.'],
 [13,'Instruments like the sax, trumpet, or the voice can bend the note down slightly with breath and mouth shape,'],
 [15,'sliding into a melancholy, like a sigh;'],
 [16,'but the piano\'s pitches are fixed. So what then?'],
 [18,'Jazz pianists invented a trick: pressing or quickly sliding across two neighboring keys a half step apart,'],
 [20,'creating that slightly sour, grinding sound.'],
 [21,'It\'s these slightly "deliberately out of tune" notes that give jazz its soul and warmth.'],
 [23,'When you listen to music, do you prefer sunny and upbeat, or a little bittersweet and melancholy?'],
 [26,'Tell me in the comments.']
]};
