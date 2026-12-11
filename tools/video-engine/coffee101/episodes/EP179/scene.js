/* 咖啡101 EP179｜印尼超狂的木炭咖啡（12 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP179_印尼木炭咖啡",
  title: "印尼超狂的木炭咖啡",
  mood: "cafe_arabic",
  sc: [
    { c: "燒紅的木炭<br><span class=\"acc\">丟進黑咖啡？</span>", a: {"fx": "charcoal", "t": "滋滋作響冒白煙"}, s: [["steam", 0.4]] },
    { c: "印尼日惹夜市<br><span class=\"acc\">木炭咖啡</span>", a: {"fx": "hanoi_pin", "t": "印尼 · 日惹", "sub": "KOPI JOSS"}, s: [["pop", 0.3]] },
    { c: "滾燙黑咖啡<br><span class=\"acc\">加上糖泡好</span>", a: {"fx": "pour", "t": "先泡好熱黑咖啡"}, s: [["pour", 0.3]] },
    { c: "火爐夾出紅炭<br><span class=\"acc\">撲通丟進杯！</span>", a: {"fx": "charcoal", "t": "燒得發紅的木炭"}, s: [["steam", 0.5]] },
    { c: "劇烈沸騰<br><span class=\"acc\">發出「滋——」</span>", a: {"fx": "bubble", "t": "Joss ＝ 滋——"}, s: [["steam", 0.3]] },
    { c: "稍微冷卻<br><span class=\"acc\">撈出直接喝</span>", a: {"fx": "cup_steam", "t": "撈出木炭就能喝"}, s: [["spoon", 0.4]] },
    { c: "據說源自<br><span class=\"acc\">1960 年代</span>", a: {"fx": "year", "v": 1960}, s: [["tick", 0.3]] },
    { c: "不會做東爪哇<br><span class=\"acc\">「煮咖啡」</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "丟木炭代替<br><span class=\"acc\">另一種說法</span>", a: {"fx": "compare", "l1": "說法一", "a": "攤販靈機一動", "l2": "另一種說法", "b": "流傳與胃痛有關"}, s: [["pop", 0.3]] },
    { c: "焦糖煙燻香<br><span class=\"acc\">喝起來較溫和</span>", a: {"fx": "charcoal", "t": "淡淡焦糖煙燻香"}, s: [["steam", 0.3]] },
    { c: "沒有醫學實證<br><span class=\"acc\">僅傳統說法</span>", a: {"fx": "stamp", "t": "無醫學實證"}, s: [["stamp", 0.5]] },
    { c: "提醒注意安全<br><span class=\"acc\">偶爾嘗鮮就好</span>", a: {"fx": "badge", "t": "偶爾嘗鮮", "sub": "留意燃燒木炭殘留"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Dropping a glowing red piece of charcoal right into your black coffee — would you dare drink it?",
  "At night markets in Yogyakarta, Indonesia, there is a famous local specialty: Kopi Joss.",
  "The vendor brews piping hot black coffee with sugar, then straight from the stove,",
  "picks up a glowing red charcoal ember and drops it right into the cup!",
  "The coffee boils instantly with a loud \"joss!\" hiss — that's where the name comes from.",
  "Once the charcoal cools slightly and is scooped out, it's ready to drink.",
  "It sounds wild, and legend says a local vendor in the 1960s",
  "didn't know how to make the East Javanese \"boiled coffee\" a customer asked for,",
  "so he improvised with hot charcoal; another story links it to soothing stomach aches.",
  "Locals believe the hot charcoal makes coffee smoother and adds a light smoky caramel note.",
  "Still, that's only local tradition — there is no medical proof it's gentler on the stomach,",
  "and researchers warn of possible residues, so try it occasionally! Would you order one in Indonesia?"
];
