/* 爵士101 EP210｜把低音單簧管吹到像在吵架的人（10 句，對應 align.json） */
window.EP_SCENE = {
  key: "爵士101_EP210_低音單簧管艾瑞克多爾菲",
  title: "把低音單簧管吹到像在吵架的人",
  mood: "bebop",
  sc: [
    { c: "長得像超大煙斗<br><span class=\"acc\">原本只當配角</span>", a: {"fx": "hall", "t": "ORCHESTRA"}, s: [["pop", 0.3]] },
    { c: "低音單簧管<br><span class=\"acc\">音色低沉渾厚</span>", a: {"fx": "jbadge", "t": "低音單簧管", "sub": "原本負責管弦樂鋪底"}, s: [["chord", 0.3]] },
    { c: "<span class=\"acc\">1960 年代</span>怪才<br>艾瑞克多爾菲", a: {"fx": "jbadge", "t": "1960 年代", "sub": "艾瑞克多爾菲改寫命運"}, s: [["ding", 0.4]] },
    { c: "吹低音單簧管<br><span class=\"acc\">不走溫柔路線！</span>", a: {"fx": "stamp", "t": "絕不溫柔"}, s: [["stamp", 0.45]] },
    { c: "極低音一口氣<br><span class=\"acc\">跳到超高音！</span>", a: {"fx": "steps"}, s: [["whoosh", 0.3]] },
    { c: "像鳥叫、像大笑<br><span class=\"acc\">像兩人在吵架！</span>", a: {"fx": "bird"}, s: [["laugh", 0.3]] },
    { c: "樂評聽不習慣<br><span class=\"acc\">罵他是噪音</span>", a: {"fx": "noise", "t": "這是噪音！"}, s: [["buzz", 0.3]] },
    { c: "他完全不在乎<br><span class=\"acc\">繼續大跳音程</span>", a: "s:free", s: [["drumfill", 0.4]] },
    { c: "<span class=\"acc\">三十六歲</span>過世<br>前衛爵士必聽", a: {"fx": "spot", "dim": 1}, s: [["hush", 0.3]] },
    { c: "聽起來像吵架<br><span class=\"acc\">你會點來聽嗎？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "This instrument shaped like a giant pipe sat in the back of symphony orchestras — until one man came along.",
  "It's the bass clarinet: deep, rich, and usually stuck playing support in orchestral sections.",
  "In the 1960s, jazz maverick Eric Dolphy hauled it onto the jazz stage and changed its destiny forever.",
  "Dolphy refused to play the bass clarinet gently.",
  "He would leap suddenly from rumbling lows all the way up to piercing highs,",
  "making sounds like chirping birds, wild laughter, or even two heated people arguing.",
  "Many critics couldn't handle it, dismissing his playing as noise rather than music.",
  "Unbothered, he kept pushing this bulky horn through jaw-dropping interval leaps.",
  "Tragically he passed away at 36, yet every avant-garde jazz musician since still studies his records.",
  "If jazz sounds like an argument, would you still hit play? Tell me in the comments."
];
