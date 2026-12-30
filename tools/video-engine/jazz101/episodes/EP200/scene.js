/* 爵士101 EP200｜樂手沒看譜怎麼記得住那麼多歌（11 句，對應 align.json） */
window.EP_SCENE = {
  key: "爵士101_EP200_樂手沒看譜記歌秘密",
  title: "樂手沒看譜怎麼記得住那麼多歌",
  mood: "swing",
  sc: [
    { c: "上台連譜架都沒<br><span class=\"acc\">怎麼記這麼多歌？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "現場臨時點歌<br><span class=\"acc\">點頭直接開演！</span>", a: "s:swing", s: [["applause", 0.3]] },
    { c: "不是記憶力神<br><span class=\"acc\">超好背積木公式</span>", a: {"fx": "jbadge", "t": "積木公式", "sub": "爵士標準曲的秘密"}, s: [["ding", 0.4]] },
    { c: "最常見曲式：<br><span class=\"acc\">AABA 三十二小節</span>", a: {"fx": "count", "to": 32, "u": "小節 · AABA 曲式"}, s: [["ding", 1.0]] },
    { c: "切成四等份<br><span class=\"acc\">每段八小節</span>", a: {"fx": "jbadge", "t": "8 ＋ 8 ＋ 8 ＋ 8", "sub": "四等份結構"}, s: [["tick", 0.2], ["tick", 0.5]] },
    { c: "A、A、橋段 B<br><span class=\"acc\">最後再回到 A</span>", a: {"fx": "contrast", "l1": "A 段 × 3", "a": "主旋律重複", "l2": "B 段 × 1", "b": "換情緒橋段"}, s: [["chord", 0.4]] },
    { c: "只要記住 A 跟 B<br><span class=\"acc\">拼出整首曲子</span>", a: {"fx": "jbadge", "t": "只記 A 與 B", "sub": "兩小段拼出三十二小節"}, s: [["ding", 0.4]] },
    { c: "不是死背音符<br><span class=\"acc\">記結構與和弦</span>", a: {"fx": "251"}, s: [["chord", 0.4]] },
    { c: "結構對了就能<br><span class=\"acc\">台上盡情即興</span>", a: "s:bebop", s: [["drumfill", 0.4]] },
    { c: "下次試著找出<br><span class=\"acc\">突然轉彎的 B 段</span>", a: {"fx": "jbadge", "t": "找出 B 段", "sub": "聽爵士超有成就感"}, s: [["shimmer", 0.3]] },
    { c: "你記歌靠旋律<br><span class=\"acc\">還是靠歌詞？</span>", a: {"fx": "contrast", "l1": "派別一", "a": "靠旋律", "l2": "派別二", "b": "靠歌詞"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Jazz musicians often step onstage without music stands — how do they memorize hundreds of songs?",
  "At live jazz shows, someone calls a tune, everyone nods, and they play with zero sheet music.",
  "It's not superhuman memory — jazz standards share an easy-to-learn \"building block\" formula.",
  "The most common one is the 32-bar AABA song form.",
  "The whole song divides neatly into four equal sections of eight bars each.",
  "First comes A, then A repeats, then B shifts the mood as a bridge, and finally it returns to A.",
  "In other words, for a 32-bar tune, you really only memorize two short parts — A and B.",
  "Instead of memorizing hundreds of notes, jazz players remember the structure and key chord changes.",
  "Once the form is locked in, melodies and solos can be improvised freely onstage.",
  "Next time you hear a standard, listen for that sudden turn into the B section — it feels awesome!",
  "Do you remember songs mostly by melody or by lyrics? Tell me in the comments."
];
