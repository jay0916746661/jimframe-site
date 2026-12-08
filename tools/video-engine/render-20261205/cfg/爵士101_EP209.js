/* 爵士101 EP209｜班尼古德曼三重奏（音檔 54.08 秒；12/8 自跑 SenseVoice 對時；首演日期兩說，照口白只寫「1936 年 4 月的復活節」，畫面不放具體日期） */
var CFG={channel:'爵士101',ep:'EP209',short:'三重奏',theme:'jazz',tag:'JAZZ 101 · 爵士小故事',mood:'swing',timing:'爵士101_EP209_timing.json',
sc:[
 {k:0,c:C2('種族隔離','還合法的年代'),a:{fx:'stamp',t:'隔離'},s:[['stamp',0.6]]},
 {k:1,c:C2('黑白同台','會出事'),a:{fx:'truefalse',a:'白人樂手',l1:'',b:'黑人樂手',l2:''},s:[['stamp',0.5],['stamp',1.4]]},
 {k:3,c:C2('1930 年代中期','舞台黑白分明'),a:{fx:'cards',items:[{t:'1930 年代中期',at:0.4}]},s:[['pop',0.5]]},
 {k:5,c:C2('單簧管手','班尼古德曼'),a:'i:sax',s:[['ding',0.4]]},
 {k:6,c:C2('派對上聽見','泰迪威爾森'),a:'i:piano',s:[['chordthin',0.4],['ding','k8']]},
 {k:9,c:C2('再加上','鼓手金克魯帕'),a:{fx:'cards',items:[{t:'古德曼',at:0.4},{t:'威爾森',at:1.0},{t:'克魯帕',at_k:10}]},s:[['pop',0.5],['pop',1.1],['drumfill','k10']]},
 {k:11,c:C2('班尼古德曼','三重奏'),a:{fx:'duo'},s:[['applause',0.6]]},
 {k:12,c:C2('1936 年 4 月','復活節'),a:{fx:'year',v:1936},s:[['stamp',0.6]]},
 {k:13,c:C2('芝加哥','Congress Hotel'),a:{fx:'mappin',t:'芝加哥',sub:'CONGRESS HOTEL'},s:[['pin2',0.4]]},
 {k:14,c:C2('極大膽','會流失觀眾？'),a:{fx:'stamp',t:'警告'},s:[['stamp','k15']]},
 {k:16,c:C2('音樂一響','只剩掌聲'),a:{fx:'claps',big:1},s:[['applause',0.4]]},
 {k:18,c:C2('能不能','一起搖擺'),a:{fx:'beatgrid',mode:'swing'},s:[['ding',0.5]]},
 {k:21,c:C2('音樂能打破','隔閡嗎？'),a:{fx:'question'},s:[['pop',0.4]]},
 {k:22,c:C2('留言','聊聊看法'),a:BYE,s:[['pop',0.4]]}
],
en:[
 [0,'In an era when segregation was still legal, white and Black musicians performing together on stage could get you in trouble.'],
 [3,'In the mid-1930s, most stages and dance halls in America were still strictly divided by race.'],
 [5,'But the hugely popular white clarinetist Benny Goodman, at a party, heard Black pianist Teddy Wilson play,'],
 [8,'and was blown away on the spot.'],
 [9,'He decided to bring in Teddy Wilson, add drummer Gene Krupa, and form the "Benny Goodman Trio."'],
 [12,'At Easter in April 1936, they performed together on a public stage at the Congress Hotel in Chicago.'],
 [14,'It was an extremely bold decision at the time; some venue owners even warned him he would lose his audience.'],
 [16,'But once the music started, all that was left was applause.'],
 [18,'The trio not only left countless swing classics, but also proved that in jazz,'],
 [20,'the only thing that matters is whether you can swing together.'],
 [21,'Do you think music can really break down barriers in the real world?'],
 [22,'Share your thoughts in the comments.']
]};
