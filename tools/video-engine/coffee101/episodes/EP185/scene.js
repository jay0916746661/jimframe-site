/* 咖啡101 EP185｜手沖壺為什麼做成鵝頸（11 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP185_鵝頸手沖壺秘密",
  title: "手沖壺為什麼做成鵝頸",
  mood: "cafe_acoustic",
  sc: [
    { c: "細長鵝頸壺嘴<br><span class=\"acc\">是智商稅嗎？</span>", a: {"fx": "pour", "t": "細長鵝頸壺嘴"}, s: [["pour", 0.3]] },
    { c: "家裡電熱水壺<br><span class=\"acc\">直接倒不行嗎？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "真的差很多！<br><span class=\"acc\">核心：控制水流</span>", a: {"fx": "stamp", "t": "控制水流"}, s: [["stamp", 0.45]] },
    { c: "寬口壺又粗又急<br><span class=\"acc\">像下豪雨</span>", a: {"fx": "compare", "l1": "寬口熱水壺", "a": "水流粗急", "l2": "鵝頸手沖壺", "b": "細穩垂直"}, s: [["pour", 0.3]] },
    { c: "粉層東倒西歪<br><span class=\"acc\">泡太久變苦澀</span>", a: {"fx": "beans", "t": "萃取不均變苦澀"}, s: [["buzz", 0.3]] },
    { c: "沒泡到就流走<br><span class=\"acc\">喝起來又雜又淡</span>", a: {"fx": "cup_steam", "t": "味道又雜又淡"}, s: [["cup", 0.3]] },
    { c: "細長彎曲管身<br><span class=\"acc\">減緩水勢</span>", a: {"fx": "pour", "bloom": true, "t": "穩定垂直水柱"}, s: [["pour", 0.3]] },
    { c: "精準控制每秒<br><span class=\"acc\">倒進多少水</span>", a: {"fx": "badge", "t": "精準給水", "sub": "決定輕撫或翻攪粉層"}, s: [["ding", 0.4]] },
    { c: "把甜感跟香氣<br><span class=\"acc\">穩穩帶出來</span>", a: {"fx": "cup_steam", "t": "甜感與香氣"}, s: [["cup", 0.3]] },
    { c: "不是為了好看<br><span class=\"acc\">精準給水超能力</span>", a: {"fx": "pour", "t": "手沖必備利器"}, s: [["pour", 0.3]] },
    { c: "你第一次手沖<br><span class=\"acc\">有倒太快過嗎？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Every pour-over beginner has wondered: is that slender gooseneck spout just a gimmick?",
  "Can't you just pour straight from a regular electric kettle at home?",
  "It truly makes a huge difference — that gooseneck's core job is flow control.",
  "Pouring from a wide-spout kettle sends water gushing out like a downpour,",
  "blasting the coffee bed unevenly so some grounds over-extract and turn bitter,",
  "while others barely get wet, leaving a muddled, watery cup.",
  "A gooseneck's narrow, curved neck uses fluid resistance to calm the flow into a steady vertical stream.",
  "That lets you control every drop per second — gently kissing the surface",
  "or stirring the grounds with a bit more force to bring out clean sweetness and aroma.",
  "So it isn't shaped that way just to look pretty — it gives your hands precision pouring power.",
  "On your first pour-over, did you ever pour too fast and flood the dripper?"
];
