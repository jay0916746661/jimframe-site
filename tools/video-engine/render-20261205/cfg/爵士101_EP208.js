/* 爵士101 EP208｜哈蒙弱音器（音檔 56.72 秒；12/8 自跑 SenseVoice 對時） */
var CFG={channel:'爵士101',ep:'EP208',short:'弱音器',theme:'jazz',tag:'JAZZ 101 · 爵士小故事',mood:'ballad',timing:'爵士101_EP208_timing.json',
sc:[
 {k:0,c:C2('像在耳邊','講悄悄話的小號'),a:'i:trumpet',s:[['hush',0.3]]},
 {k:2,c:C2('平常的小號','高亢響亮'),a:{fx:'bars',max:10,items:[{t:'平常小號',v:10,lab:'響亮',at:0.4},{t:'深夜唱片',v:4,lab:'尖細、乾',at_k:4}]},s:[['ding',0.5],['pop','k4']]},
 {k:6,c:C2('秘密是','哈蒙弱音器'),a:{fx:'stamp',t:'HARMON MUTE'},s:[['stamp',0.6]]},
 {k:7,c:C2('中間的小管子','做出哇哇聲'),a:{fx:'cards',items:[{t:'金屬塞子',at:0.4},{t:'中間小管子',at:1.4},{t:'哇哇聲',at_k:8}]},s:[['pop',0.5],['pop',1.5],['pop','k8']]},
 {k:9,c:C2('1950 年代','邁爾士戴維斯'),a:{fx:'cards',items:[{t:'1950 年代',at:0.4}]},s:[['pop',0.5]]},
 {k:10,c:C2('拔掉管子','只留外殼'),a:{fx:'list',items:[{t:'拔掉中間管子',at:0.6},{t:'只留外殼',at_k:11},{t:'嘴湊近麥克風',at_k:12}]},s:[['pop',0.7],['pop','k11'],['ding','k12']]},
 {k:13,c:C2('音量變小','極度親密'),a:{fx:'spot',dim:1},s:[['hush',0.3]]},
 {k:16,c:C2('酷派爵士的','聲音標籤'),a:{fx:'stamp',t:'COOL JAZZ'},s:[['stamp','k17']]},
 {k:18,c:C2('愛上深夜爵士','的起點'),a:{fx:'vinyl',t:'LATE NIGHT',y:'MUTE'},s:[['needle',0.3]]},
 {k:19,c:C2('聽到沙沙金屬音','就知道塞了什麼'),a:'i:trumpet',s:[['ding','k20']]},
 {k:21,c:C2('亮晶晶的小號？','耳語般的弱音？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:23,c:C2('留言','告訴我'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'Have you ever heard a trumpet that sounds like someone whispering in your ear?'],
 [2,'Normally the trumpet is high and loud, but on many late-night jazz records,'],
 [4,'the trumpet turns thin, dry, with a hint of metal.'],
 [6,'The secret is the "Harmon mute" stuck in the bell.'],
 [7,'This metal plug originally had a small tube in the middle to make a "wah-wah" sound.'],
 [9,'In the 1950s, trumpet master Miles Davis pulled that middle tube right out,'],
 [11,'leaving only the shell in the bell, and played with his mouth close to the microphone.'],
 [13,'The volume dropped, but the tone became incredibly intimate, like breathing out in cold air.'],
 [16,'This stripped-down plug became the signature sound of cool jazz,'],
 [18,'and the starting point for countless people falling in love with late-night jazz.'],
 [19,'Next time you hear that hissy, metallic tone in jazz, you\'ll know what the player put in the bell.'],
 [21,'Do you prefer a bright, shiny trumpet, or this whisper-like muted trumpet?'],
 [23,'Tell me in the comments.']
]};
