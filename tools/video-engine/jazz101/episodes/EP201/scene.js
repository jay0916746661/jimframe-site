/* 爵士101 EP201｜誰說長笛只能在交響樂團吹（12 句，對應 align.json） */
window.EP_SCENE = {
  key: "爵士101_EP201_爵士長笛邊唱邊吹",
  title: "誰說長笛只能在交響樂團吹",
  mood: "calypso",
  sc: [
    { c: "長笛只能穿禮服<br><span class=\"acc\">坐交響樂團吹？</span>", a: {"fx": "hall", "t": "ORCHESTRA"}, s: [["pop", 0.3]] },
    { c: "溫柔又小聲<br><span class=\"acc\">怕被鼓聲淹沒</span>", a: {"fx": "stamp", "t": "怕被淹沒"}, s: [["stamp", 0.45]] },
    { c: "早期確實是<br><span class=\"acc\">這樣沒錯</span>", a: {"fx": "spot", "dim": 1}, s: [["hush", 0.3]] },
    { c: "麥克風進步後<br><span class=\"acc\">1950 年代玩壞了</span>", a: "i:mic", s: [["ding", 0.4]] },
    { c: "赫比・曼恩帶進<br><span class=\"acc\">拉丁與靈魂爵士</span>", a: {"fx": "jbadge", "t": "赫比・曼恩", "sub": "拉丁與靈魂爵士律動"}, s: [["drumfill", 0.4]] },
    { c: "鬼才艾瑞克多爾菲<br><span class=\"acc\">吹出野性嘶吼</span>", a: {"fx": "bird"}, s: [["flap", 0.3]] },
    { c: "超酷爵士技巧：<br><span class=\"acc\">「邊唱邊吹」</span>", a: {"fx": "jbadge", "t": "邊唱邊吹", "sub": "爵士長笛招牌技巧"}, s: [["ding", 0.4]] },
    { c: "吹氣的同時<br><span class=\"acc\">喉嚨跟著發聲</span>", a: {"fx": "breath"}, s: [["wind", 0.2]] },
    { c: "清亮笛聲多了<br><span class=\"acc\">沙啞粗獷顆粒</span>", a: {"fx": "contrast", "l1": "古典長笛", "a": "清亮優雅", "l2": "爵士長笛", "b": "沙啞粗獷"}, s: [["chord", 0.4]] },
    { c: "優雅古典樂器<br><span class=\"acc\">變超強節奏武器</span>", a: "s:free", s: [["applause", 0.4]] },
    { c: "聽過最反差帥的<br><span class=\"acc\">長笛演出是哪首？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "留言跟我分享<br><span class=\"acc\">你的清單！</span>", a: {"fx": "notesflow"}, s: [["pop", 0.2]] }
  ]
};

window.EP_EN = [
  "Do you picture the flute only in tuxedos inside a symphony orchestra?",
  "Many think the flute is too gentle and quiet — easily drowned out by drums in a noisy jazz club.",
  "Early on, that really was true.",
  "Yet once microphones improved in the 1950s, a wave of jazz players turned the flute upside down.",
  "Herbie Mann brought the flute into Latin and soul jazz with infectious, danceable grooves;",
  "and maverick Eric Dolphy made it chirp like birds, shriek, and roar with wild intensity.",
  "Jazz flutists even developed a thrilling technique called \"singing and playing\" at once.",
  "While blowing into the flute, the player hums or sings from the throat simultaneously,",
  "adding a gritty, raspy texture to the bright tone — nothing like classical music.",
  "A graceful classical instrument instantly became a ferocious rhythmic weapon in jazz.",
  "What's the coolest, most surprising flute performance you've ever heard?",
  "Share it with me in the comments."
];
