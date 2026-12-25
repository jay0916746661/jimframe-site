/* 爵士101 EP211｜聽爵士不迷路的三明治結構（10 句，對應 align.json） */
window.EP_SCENE = {
  key: "爵士101_EP211_聽爵士三明治結構",
  title: "聽爵士不迷路的三明治結構",
  mood: "club",
  sc: [
    { c: "聽爵士怕迷路？<br><span class=\"acc\">記得「三明治」！</span>", a: {"fx": "jbadge", "t": "三明治結構", "sub": "聽爵士不迷路口訣"}, s: [["ding", 0.4]] },
    { c: "現代爵士結構：<br><span class=\"acc\">Head·Solo·Head</span>", a: {"fx": "jbadge", "t": "Head · Solo · Head", "sub": "從頭到尾同一套公式"}, s: [["pop", 0.3]] },
    { c: "第一片吐司 Head<br><span class=\"acc\">原本的主旋律</span>", a: {"fx": "notesflow"}, s: [["chord", 0.3]] },
    { c: "樂團一起完整吹<br><span class=\"acc\">讓你記住這首歌</span>", a: "s:swing", s: [["applause", 0.3]] },
    { c: "中間最厚內餡<br><span class=\"acc\">叫 Solo！</span>", a: {"fx": "spot"}, s: [["drumfill", 0.4]] },
    { c: "主旋律退場<br><span class=\"acc\">照和弦輪流即興</span>", a: {"fx": "handoff"}, s: [["chord", 0.3]] },
    { c: "聽薩克斯風節奏<br><span class=\"acc\">看鋼琴變花樣</span>", a: "i:sax", s: [["shimmer", 0.3]] },
    { c: "最後回到主旋律<br><span class=\"acc\">蓋上吐司收尾</span>", a: {"fx": "jbadge", "t": "回到 Head", "sub": "乾乾淨淨漂亮收尾"}, s: [["ding", 0.4]] },
    { c: "下次聽爵士找找<br><span class=\"acc\">第一片吐司結束</span>", a: {"fx": "vinyl", "t": "HEAD · SOLO", "y": "SANDWICH"}, s: [["needle", 0.3]] },
    { c: "聽歌你會特別等<br><span class=\"acc\">主旋律回來嗎？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Ever get lost halfway through a jazz tune? Just remember one simple thing: a sandwich.",
  "Most modern jazz pieces follow the exact same blueprint: Head, Solo, Head.",
  "The first slice of bread is the \"Head\" — the song's original main melody.",
  "The whole band plays that catchy theme together so your ears lock onto what the song is.",
  "Next comes the thickest filling in the middle: the \"Solo.\"",
  "The main melody steps aside while musicians take turns improvising over the same chord changes.",
  "Now you can savor how the sax plays with rhythm or how the pianist invents new twists.",
  "Once everyone has had their say, the band returns to the main melody — the top slice — for a clean finish.",
  "Next time you listen to jazz, try spotting where that first slice of bread ends.",
  "When listening to music, do you wait for the main melody to return? Tell me below."
];
