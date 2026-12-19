/* 咖啡101 EP190｜英文為什麼叫咖啡Cup of Joe（14 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP190_ACupOfJoe由來",
  title: "英文為什麼叫咖啡Cup of Joe",
  mood: "cafe_bossa",
  sc: [
    { c: "美劇常聽到的<br><span class=\"acc\">A Cup of Joe</span>", a: {"fx": "cup_steam", "t": "A Cup of Joe"}, s: [["cup", 0.3]] },
    { c: "這個「喬」<br><span class=\"acc\">到底是誰？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "最廣為流傳：<br><span class=\"acc\">美國海軍故事</span>", a: {"fx": "hanoi_pin", "t": "美國海軍傳說", "sub": "U.S. NAVY"}, s: [["pop", 0.3]] },
    { c: "<span class=\"acc\">1914 年</span>海軍部長<br>約瑟夫斯丹尼爾斯", a: {"fx": "year", "v": 1914}, s: [["ding", 1.0]] },
    { c: "下達嚴格禁令：<br><span class=\"acc\">軍艦全面禁酒！</span>", a: {"fx": "stamp", "t": "全面禁酒"}, s: [["stamp", 0.45]] },
    { c: "官兵沒酒喝<br><span class=\"acc\">只好狂喝咖啡</span>", a: {"fx": "cup_steam", "t": "狂喝艦上咖啡"}, s: [["pour", 0.3]] },
    { c: "諷刺叫作<br><span class=\"acc\">約瑟夫的杯子</span>", a: {"fx": "bubble", "t": "Cup of Joe！"}, s: [["pop", 0.4]] },
    { c: "聽起來是不是<br><span class=\"acc\">很有畫面感？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "語言學家有爭議<br><span class=\"acc\">出現時間晚十幾年</span>", a: {"fx": "compare", "l1": "禁酒令", "a": "1914 年", "l2": "文獻最早", "b": "1930 年"}, s: [["pop", 0.3]] },
    { c: "最早文獻可考<br><span class=\"acc\">要到 1930 年</span>", a: {"fx": "year", "v": 1930}, s: [["tick", 0.3]] },
    { c: "另說：Java＋Mocha<br><span class=\"acc\">演變自 Jamoke</span>", a: {"fx": "compare", "l1": "Java 爪哇", "a": "＋ Mocha 摩卡", "l2": "舊俚語", "b": "Jamoke"}, s: [["ding", 0.4]] },
    { c: "或單指平民飲料<br><span class=\"acc\">Average Joe</span>", a: {"fx": "badge", "t": "Average Joe", "sub": "普通人的平民飲料"}, s: [["pop", 0.3]] },
    { c: "不管真相為何<br><span class=\"acc\">已紅快一百年</span>", a: {"fx": "cup_steam", "t": "紅了快一百年"}, s: [["cup", 0.3]] },
    { c: "點咖啡你最常講<br><span class=\"acc\">哪個英文單字？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "In American shows, you often hear \"A Cup of Joe\" — meaning a cup of coffee.",
  "Ever wondered who this \"Joe\" actually is?",
  "The most famous story traces it back to the US Navy!",
  "In 1914, US Secretary of the Navy Josephus Daniels",
  "issued a strict ban outlawing alcoholic drinks aboard Navy ships.",
  "Frustrated sailors with no booze turned to strong coffee instead, sarcastically calling it",
  "\"Josephus's cup\" — eventually shortened to \"Cup of Joe.\"",
  "Sounds vivid and convincing, right?",
  "Still, linguists debate it, because \"Cup of Joe\" didn't appear in print",
  "until over a decade later — the earliest verified record dates to 1930.",
  "Others believe it evolved from \"Jamoke,\" an old blend of Java and Mocha,",
  "or simply meant the everyday drink of an \"Average Joe.\"",
  "Whichever theory is true, the slang has stayed popular for nearly a century.",
  "What English coffee word do you use most when ordering?"
];
