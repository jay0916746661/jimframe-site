/* 爵士101 EP204｜爵士鼓手為什麼只帶四顆鼓出門（12 句，對應 align.json） */
window.EP_SCENE = {
  key: "爵士101_EP204_爵士鼓手只帶四顆鼓",
  title: "爵士鼓手為什麼只帶四顆鼓出門",
  mood: "bebop",
  sc: [
    { c: "搖滾樂團鼓組<br><span class=\"acc\">像一整面牆？</span>", a: "i:drums", s: [["drumfill", 0.3]] },
    { c: "爵士鼓手為何<br><span class=\"acc\">只帶四顆鼓？</span>", a: {"fx": "count", "to": 4, "u": "顆鼓 · 極簡標配"}, s: [["pop", 0.3]] },
    { c: "小巧得像玩具：<br><span class=\"acc\">大鼓＋小鼓</span>", a: "s:stage-drums", s: [["drumfill", 0.3]] },
    { c: "加兩顆中音鼓<br><span class=\"acc\">「咆哮鼓組」</span>", a: {"fx": "jbadge", "t": "Bop Kit", "sub": "咆哮鼓組・共四顆"}, s: [["ding", 0.4]] },
    { c: "不是鼓手偷懶<br><span class=\"acc\">現實生活逼出來</span>", a: {"fx": "stamp", "t": "現實所逼"}, s: [["stamp", 0.45]] },
    { c: "四零年代末紐約<br><span class=\"acc\">俱樂部狹小趕場</span>", a: {"fx": "pin_city", "t": "紐約 · 爵士俱樂部", "sub": "NEW YORK"}, s: [["crowd", 0.2]] },
    { c: "26 吋搬不動<br><span class=\"acc\">縮小到 20 吋</span>", a: {"fx": "contrast", "l1": "大樂團大鼓", "a": "26 吋", "l2": "四零年代末", "b": "縮小到 20 吋"}, s: [["hit", 0.4]] },
    { c: "再縮到 <span class=\"acc\">18 吋</span><br>塞計程車扛著走", a: {"fx": "count", "to": 18, "u": "吋 · 一個人扛著走"}, s: [["ding", 0.8]] },
    { c: "省空間的妥協<br><span class=\"acc\">意外成經典音色</span>", a: "i:drums", s: [["drumfill", 0.3]] },
    { c: "聲音清脆明亮<br><span class=\"acc\">更有對話感</span>", a: {"fx": "contrast", "l1": "小尺寸鼓組", "a": "清脆明亮", "l2": "合奏優勢", "b": "不蓋低音提琴"}, s: [["shimmer", 0.4]] },
    { c: "感謝紐約狹小的<br><span class=\"acc\">街頭與舞台！</span>", a: "s:bebop", s: [["applause", 0.3]] },
    { c: "大鼓組比較帥<br><span class=\"acc\">還是極簡四顆鼓？</span>", a: {"fx": "contrast", "l1": "氣勢派", "a": "搖滾大鼓組", "l2": "韻味派", "b": "極簡四顆鼓"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Ever seen a rock drummer's kit stacked up like a giant wall?",
  "Then why do jazz drummers usually show up with just four drums?",
  "At a jazz gig, the kit looks almost toy-sized: one bass drum, one snare drum,",
  "and two toms — four pieces total, known in the scene as a \"Bop Kit.\"",
  "It wasn't because jazz drummers were lazy — real life forced the change.",
  "In the late 1940s, New York jazz clubs were cramped, and drummers rushed between gigs.",
  "Huge 26-inch big-band bass drums were impossible to haul, so they shrank them to 20 inches,",
  "and by the late 50s and early 60s down to 18 inches — small enough for a cab or one person to carry.",
  "Unexpectedly, that space-saving compromise created a classic jazz sound.",
  "Smaller drums sound crisper and brighter, leaving room for unamplified bass and lively interplay.",
  "So we actually owe part of the classic jazz drum sound to New York's tiny stages and streets.",
  "Do you prefer massive rock kits or the minimal four-piece bop kit? Tell me below."
];
