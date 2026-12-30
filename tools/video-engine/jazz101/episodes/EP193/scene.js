/* 爵士101 EP193｜爵士鋼琴手為什麼不照拍子彈（11 句，對應 align.json） */
window.EP_SCENE = {
  key: "爵士101_EP193_鋼琴手Comping伴奏",
  title: "爵士鋼琴手為什麼不照拍子彈",
  mood: "club",
  sc: [
    { c: "手懸在半空中<br><span class=\"acc\">不照拍子彈！</span>", a: "i:piano", s: [["chord", 0.3]] },
    { c: "流行樂鋼琴<br><span class=\"acc\">穩踩每一拍</span>", a: {"fx": "dots45"}, s: [["tick", 0.2]] },
    { c: "爵士鋼琴手<br><span class=\"acc\">搶拍又留白</span>", a: {"fx": "keys"}, s: [["chord", 0.4]] },
    { c: "不是彈錯了<br><span class=\"acc\">這叫 Comping</span>", a: {"fx": "jbadge", "t": "Comping", "sub": "爵士伴奏的藝術"}, s: [["ding", 0.4]] },
    { c: "穩拍交給<br><span class=\"acc\">低音提琴與鼓</span>", a: "s:stage-drums", s: [["drumfill", 0.3]] },
    { c: "鋼琴手解放：<br><span class=\"acc\">跟獨奏者對話</span>", a: {"fx": "handoff"}, s: [["chord", 0.4]] },
    { c: "薩克斯風吹密<br><span class=\"acc\">鋼琴就留白</span>", a: "i:sax", s: [["hush", 0.3]] },
    { c: "換氣的空檔<br><span class=\"acc\">丟和弦回應</span>", a: {"fx": "contrast", "l1": "薩克斯風", "a": "停頓換氣", "l2": "鋼琴", "b": "丟和弦聊天"}, s: [["chord", 0.4]] },
    { c: "聽爵士現場<br><span class=\"acc\">別只盯主奏</span>", a: "s:swing", s: [["applause", 0.3]] },
    { c: "把耳朵分一半<br><span class=\"acc\">聽鋼琴的空隙</span>", a: {"fx": "breath"}, s: [["shimmer", 0.3]] },
    { c: "你聽歌會注意<br><span class=\"acc\">背後伴奏嗎？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Watch a jazz pianist accompany a band — their hands hover in midair, refusing to play on the beat.",
  "In pop music, piano accompaniment usually lands steadily on every beat as a solid foundation.",
  "In jazz, pianists seem to break every rule — jumping ahead of the beat, pausing, leaving whole bars empty.",
  "They aren't making mistakes; in jazz, this art of accompaniment is called \"Comping.\"",
  "Because keeping steady time belongs to the upright bass and the drums,",
  "the pianist is freed up to have a musical conversation with the soloist.",
  "When the saxophone plays dense lines, the piano leaves space; when the sax pauses to breathe,",
  "the pianist drops in a chord or two in reply, just like two people chatting.",
  "So at a live jazz show, don't just focus on the lead player —",
  "give half your attention to the piano's open spaces, and you'll hear a brilliant dialogue.",
  "When listening to music, do you pay attention to the backing instruments? Tell me below."
];
