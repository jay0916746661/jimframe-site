/* 咖啡101 EP174｜手沖分段注水（13 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP174_手沖分段注水",
  title: "手沖分段注水",
  mood: "cafe_acoustic",
  sc: [
    { c: "手沖咖啡<br><span class=\"acc\">為何分段倒水？</span>", a: {"fx": "pour", "t": "倒一下、停一下"}, s: [["pour", 0.2]] },
    { c: "咖啡師很少<br><span class=\"acc\">一口氣倒完</span>", a: {"fx": "pour", "bloom": true}, s: [["pour", 0.3]] },
    { c: "分成三段<br><span class=\"acc\">甚至五段</span>", a: {"fx": "badge", "t": "三段～五段", "sub": "分段慢慢注水"}, s: [["pop", 0.3]] },
    { c: "分段注水<br><span class=\"acc\">或「斷水」</span>", a: {"fx": "badge", "t": "斷水", "sub": "手沖核心技巧"}, s: [["ding", 0.4]] },
    { c: "一口氣倒完<br><span class=\"acc\">一刀流</span>", a: {"fx": "pour", "t": "水流快速穿過"}, s: [["pour", 0.2]] },
    { c: "清爽乾淨<br><span class=\"acc\">但容易偏淡</span>", a: {"fx": "cup_steam", "t": "清爽乾淨"}, s: [["cup", 0.4]] },
    { c: "每次暫停<br><span class=\"acc\">水位下降</span>", a: {"fx": "pour", "bloom": true, "t": "延長接觸時間"}, s: [["pour", 0.3]] },
    { c: "調整每段水量<br><span class=\"acc\">微調酸甜苦</span>", a: {"fx": "compare", "l1": "一刀流", "a": "清爽乾淨", "l2": "分段注水", "b": "微調平衡"}, s: [["pop", 0.3]] },
    { c: "四六沖煮法<br><span class=\"acc\">前 40% 調酸甜</span>", a: {"fx": "count", "to": 40, "u": "% · 調整酸味與甜味"}, s: [["ding", 0.8]] },
    { c: "後 60% 分段<br><span class=\"acc\">決定濃淡厚度</span>", a: {"fx": "count", "to": 60, "u": "% · 決定濃淡與厚度"}, s: [["ding", 0.8]] },
    { c: "沒有絕對對錯<br><span class=\"acc\">看你想喝哪種</span>", a: {"fx": "cup_steam", "t": "風味隨你選"}, s: [["cup", 0.3]] },
    { c: "分段倒水<br><span class=\"acc\">還是一刀流？</span>", a: {"fx": "compare", "l1": "派別一", "a": "分段倒水", "l2": "派別二", "b": "一刀流"}, s: [["pop", 0.3]] },
    { c: "留言分享<br><span class=\"acc\">你的沖法！</span>", a: {"fx": "question"}, s: [["pop", 0.2]] }
  ]
};

window.EP_EN = [
  "When making pour-over coffee, why do baristas pour and pause instead of pouring all at once?",
  "Have you noticed baristas rarely pour all the hot water in one single go?",
  "Instead, they prefer pouring slowly in three or even five separate stages.",
  "In pour-over brewing, this is called pulse pouring.",
  "Pouring all at once — a single pour — sends water through the grounds very quickly.",
  "The result is usually light and clean, though it can easily turn out too weak.",
  "By contrast, pausing between pours lets the water level drop inside the dripper.",
  "That extends contact time and lets you fine-tune acidity, sweetness, and bitterness.",
  "In the famous 4:6 method, the first 40% of the water balances acidity and sweetness.",
  "The remaining 60%, split into pours, controls the overall strength and body.",
  "Of course, there is no single right way — it all depends on the taste you want.",
  "Do you prefer pulse pouring or a clean single pour?",
  "Share your brewing method in the comments!"
];
