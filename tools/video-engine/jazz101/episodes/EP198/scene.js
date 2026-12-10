/* 爵士101 EP198｜十二個小節撐起半個爵士史（13 句，對應 align.json） */
window.EP_SCENE = {
  key: "爵士101_EP198_十二小節藍調",
  title: "十二個小節撐起半個爵士史",
  mood: "blues",
  sc: [
    { c: "數得出一到十二<br><span class=\"acc\">掌握核心地圖</span>", a: {"fx": "count", "to": 12, "u": "個小節 · 爵士核心地圖"}, s: [["ding", 1.0]] },
    { c: "覺得爵士難懂<br><span class=\"acc\">好像在亂彈？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "樂手心裡的<br><span class=\"acc\">十二小節藍調</span>", a: {"fx": "choruses", "n": 12}, s: [["chord", 0.3]] },
    { c: "怎麼即興都是<br><span class=\"acc\">十二小節循環</span>", a: {"fx": "loop", "t": "12 小節循環"}, s: [["tick", 0.2], ["tick", 0.8]] },
    { c: "像講笑話三段：<br><span class=\"acc\">前四小節主題</span>", a: {"fx": "jbadge", "t": "前 4 小節", "sub": "丟出一個主題"}, s: [["pop", 0.3]] },
    { c: "中四換角度重複<br><span class=\"acc\">後四給出反轉</span>", a: {"fx": "contrast", "l1": "中 4 小節", "a": "換角度重複", "l2": "後 4 小節", "b": "給出反轉"}, s: [["ding", 0.5]] },
    { c: "這套公式到底<br><span class=\"acc\">有多簡單？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "陌生樂手喊聲<br><span class=\"acc\">「降 B 調藍調」</span>", a: {"fx": "bubble", "t": "降 B 調藍調！"}, s: [["pop", 0.4]] },
    { c: "完全不用看譜<br><span class=\"acc\">合奏半小時！</span>", a: "s:swing", s: [["applause", 0.4]] },
    { c: "搖擺到咆哮<br><span class=\"acc\">大師都寫過</span>", a: {"fx": "records"}, s: [["shimmer", 0.3]] },
    { c: "聽爵士時默數<br><span class=\"acc\">一到十二</span>", a: {"fx": "choruses", "n": 12, "fast": 1}, s: [["tick", 0.2], ["tick", 0.6]] },
    { c: "看似失控獨奏<br><span class=\"acc\">精準踩格子裡</span>", a: {"fx": "jbadge", "t": "精準踩格子", "sub": "即興背後有地圖"}, s: [["ding", 0.4]] },
    { c: "你聽爵士會<br><span class=\"acc\">點頭數拍子嗎？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "If you can count from one to twelve, you already hold one of jazz's core maps.",
  "Many listeners find jazz confusing, as if the musicians are just playing random notes.",
  "In reality, they follow a shared map — most famously the \"12-bar blues.\"",
  "No matter how wildly they improvise, the music keeps cycling through twelve bars.",
  "Think of it like a three-part joke: the first four bars introduce the setup,",
  "the middle four repeat it from a new angle, and the final four deliver the twist before looping back.",
  "Just how simple is this formula?",
  "Three musicians who have never met can just call out \"Blues in B-flat,\"",
  "and jam together for half an hour without a single sheet of music.",
  "From early swing to bebop, nearly every jazz master has written a 12-bar blues.",
  "Next time you listen to jazz, quietly count one to twelve, and you'll suddenly notice",
  "those wild, untamed solos are landing right inside the grid.",
  "Do you nod along and count beats when listening to jazz? Tell me in the comments."
];
