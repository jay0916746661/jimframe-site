/* 爵士101 EP217｜新手入坑爵士先聽這三樣樂器（9 句，對應 align.json） */
window.EP_SCENE = {
  key: "爵士101_EP217_新手入坑三樣樂器",
  title: "新手入坑爵士先聽這三樣樂器",
  mood: "club",
  sc: [
    { c: "想開始聽爵士<br><span class=\"acc\">被編制搞暈了？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "先從這組下手：<br><span class=\"acc\">鋼琴三重奏！</span>", a: {"fx": "jbadge", "t": "鋼琴三重奏", "sub": "新手入坑首選"}, s: [["ding", 0.4]] },
    { c: "只有三樣樂器：<br><span class=\"acc\">鋼琴·低音·鼓</span>", a: {"fx": "count", "to": 3, "u": "樣樂器 · 鋼琴・低音提琴・爵士鼓"}, s: [["chord", 0.3]] },
    { c: "沒有銅管轟炸<br><span class=\"acc\">聲音乾乾淨淨</span>", a: {"fx": "spot"}, s: [["shimmer", 0.3]] },
    { c: "鋼琴當主角<br><span class=\"acc\">低音提琴走底線</span>", a: "i:piano", s: [["chord", 0.3]] },
    { c: "爵士鼓輕推進<br><span class=\"acc\">讓音樂有呼吸感</span>", a: "i:drums", s: [["drumfill", 0.3]] },
    { c: "三人空間夠大<br><span class=\"acc\">對話一清二楚</span>", a: {"fx": "breath"}, s: [["shimmer", 0.3]] },
    { c: "讀書、工作、放空<br><span class=\"acc\">最不踩雷入門！</span>", a: "s:swing", s: [["applause", 0.3]] },
    { c: "鋼琴、低音、鼓<br><span class=\"acc\">你最想先聽哪樣？</span>", a: {"fx": "jbadge", "t": "鋼琴・低音・鼓", "sub": "留言選你的入坑樂器"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Want to get into jazz, but overwhelmed by all the subgenres and big band lineups?",
  "Start with the \"piano trio\" — you can't go wrong.",
  "It uses just three instruments: piano, upright bass, and drums.",
  "With no wall of blasting horns, the sound stays crystal clear so you hear everyone's role.",
  "The piano plays the melody and chords like the lead storyteller; the bass walks a steady line",
  "to lay the foundation, while the drums lightly nudge the groove so the music breathes.",
  "Best of all, three players leave plenty of open space so their musical conversation shines.",
  "Whether studying, working, or unwinding at night, a piano trio is the safest way into jazz.",
  "If you could pick just one instrument to start your jazz journey — piano, bass, or drums? Tell me below."
];
