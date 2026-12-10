/* 爵士101 EP203｜把爵士大樂團搬進大教堂的人（12 句，對應 align.json） */
window.EP_SCENE = {
  key: "爵士101_EP203_艾靈頓公爵神聖音樂會",
  title: "把爵士大樂團搬進大教堂的人",
  mood: "bigband",
  sc: [
    { c: "曾被罵魔鬼音樂<br><span class=\"acc\">卻搬進大教堂！</span>", a: {"fx": "hall", "t": "CATHEDRAL"}, s: [["crowd", 0.2]] },
    { c: "<span class=\"acc\">1965 年</span>九月<br>舊金山格雷斯教堂", a: {"fx": "year", "v": 1965}, s: [["ding", 1.0]] },
    { c: "祭壇前鋼琴領軍<br><span class=\"acc\">艾靈頓公爵</span>", a: "i:piano", s: [["chord", 0.4]] },
    { c: "晚年最重視作品<br><span class=\"acc\">神聖音樂會</span>", a: {"fx": "marquee_fit", "t": "SACRED CONCERTS", "sub": "神聖音樂會"}, s: [["shimmer", 0.4]] },
    { c: "大樂團、唱詩班<br><span class=\"acc\">還有踢踏舞者！</span>", a: "s:swing", s: [["drumfill", 0.4]] },
    { c: "保守年代搬教堂<br><span class=\"acc\">引來衛道抗議</span>", a: {"fx": "stamp", "t": "引來抗議"}, s: [["stamp", 0.45]] },
    { c: "起初慎重禱告<br><span class=\"acc\">思考夠不夠格</span>", a: {"fx": "spot", "dim": 1}, s: [["hush", 0.3]] },
    { c: "用自己的語言<br><span class=\"acc\">向上天祈禱</span>", a: {"fx": "jbadge", "t": "自己的語言", "sub": "向上天祈禱"}, s: [["shimmer", 0.4]] },
    { c: "爵士樂就是<br><span class=\"acc\">他的祈禱語言</span>", a: {"fx": "notesflow"}, s: [["chord", 0.3]] },
    { c: "一連寫了三套<br><span class=\"acc\">巡迴歐美大教堂</span>", a: {"fx": "count", "to": 3, "u": "套 · 歐美大教堂巡迴"}, s: [["applause", 0.4]] },
    { c: "他自己都說：<br><span class=\"acc\">這輩子最重要！</span>", a: {"fx": "spot"}, s: [["bigapplause", 0.4]] },
    { c: "會想在莊嚴教堂<br><span class=\"acc\">聽一場爵士嗎？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Back when many still called jazz \"the devil's music,\" one master brought a whole big band into a cathedral.",
  "In September 1965, San Francisco's Grace Cathedral hosted an unprecedented concert.",
  "Leading from a piano in front of the altar was legendary composer Duke Ellington.",
  "This was no ordinary gig — it was his most treasured late work, the \"Sacred Concerts.\"",
  "Alongside a full jazz big band and choir, he even invited tap dancers to stomp rhythms on the cathedral floor.",
  "In that conservative era, bringing jazz drums and trumpets into a solemn church sparked protests.",
  "Ellington himself prayed carefully at first, wondering if he was worthy, before saying yes.",
  "He believed everyone prays to heaven in their own language —",
  "a line he even used as a song title in his third concert — and jazz was his language.",
  "He went on to write three Sacred Concerts, touring major cathedrals across Europe and America,",
  "calling it the most important thing he had ever done in his life.",
  "Would you want to hear a jazz concert inside a grand cathedral? Tell me in the comments."
];
