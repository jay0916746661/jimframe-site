/* 爵士101 EP206｜把管弦大編制變成爵士樂器的人（12 句，對應 align.json） */
window.EP_SCENE = {
  key: "爵士101_EP206_編曲大師吉爾艾文斯",
  title: "把管弦大編制變成爵士樂器的人",
  mood: "ballad",
  sc: [
    { c: "不在台上搶獨奏<br><span class=\"acc\">戴維斯交給他！</span>", a: {"fx": "spot"}, s: [["chord", 0.3]] },
    { c: "最會玩色彩編曲：<br><span class=\"acc\">吉爾・艾文斯</span>", a: {"fx": "jbadge", "t": "Gil Evans", "sub": "爵士編曲色彩大師"}, s: [["shimmer", 0.4]] },
    { c: "以前管弦合作<br><span class=\"acc\">像餐廳背景樂</span>", a: {"fx": "stamp", "t": "只是伴奏背景"}, s: [["stamp", 0.45]] },
    { c: "但吉爾・艾文斯<br><span class=\"acc\">完全不這麼幹</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "乾脆拿掉常見的<br><span class=\"acc\">小提琴弦樂群</span>", a: {"fx": "xs", "n": 4}, s: [["whoosh", 0.3]] },
    { c: "法國號、低音號<br><span class=\"acc\">長笛、豎琴加入</span>", a: {"fx": "jbadge", "t": "罕見管樂編制", "sub": "法國號・低音號・長笛・豎琴"}, s: [["chord", 0.4]] },
    { c: "像畫家調色一樣<br><span class=\"acc\">混合不同音色</span>", a: {"fx": "notesflow"}, s: [["shimmer", 0.4]] },
    { c: "整組管弦不再配角<br><span class=\"acc\">一起呼吸搖擺</span>", a: {"fx": "breath"}, s: [["chord", 0.3]] },
    { c: "攜手邁爾士戴維斯<br><span class=\"acc\">《西班牙素描》</span>", a: {"fx": "vinyl", "t": "SKETCHES", "y": "GIL EVANS"}, s: [["needle", 0.3]] },
    { c: "推向像電影配樂<br><span class=\"acc\">壯闊的新高度</span>", a: {"fx": "hall", "t": "ORCHESTRAL JAZZ"}, s: [["applause", 0.4]] },
    { c: "光靠編曲與和聲<br><span class=\"acc\">就讓人起雞皮疙瘩</span>", a: {"fx": "spot"}, s: [["shimmer", 0.4]] },
    { c: "你愛精簡三重奏<br><span class=\"acc\">還是磅礴大編制？</span>", a: {"fx": "contrast", "l1": "派別一", "a": "精簡三重奏", "l2": "派別二", "b": "磅礴大編制"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "One master arranger never stole a solo onstage, yet even Miles Davis handed him the whole band.",
  "His name was Gil Evans — the greatest colorist of jazz arranging.",
  "Before him, jazz with an orchestra often meant violins playing sweet background music like a restaurant.",
  "Gil Evans refused to do anything of the sort.",
  "He dropped the usual violin string section altogether,",
  "pulling French horns, tubas, flutes, and harps into a lush wind-heavy ensemble,",
  "blending their tones together like a painter mixing colors on a palette.",
  "In his scores, the entire ensemble wasn't background — it breathed and swung as one giant instrument.",
  "Classic albums with Miles Davis like \"Sketches of Spain\"",
  "lifted jazz to sweeping, cinematic new heights.",
  "Gil Evans proved you don't need blistering solos — pure arrangement and harmony can give you chills.",
  "Do you prefer intimate trios or sweeping large-ensemble jazz? Tell me in the comments."
];
