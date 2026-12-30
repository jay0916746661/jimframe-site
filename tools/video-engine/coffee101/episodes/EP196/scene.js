/* 咖啡101 EP196｜淺焙跟深焙對胃的影響不一樣（14 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP196_淺焙深焙對胃影響",
  title: "淺焙跟深焙對胃的影響不一樣",
  mood: "cafe_bossa",
  sc: [
    { c: "喝黑咖啡胃不適<br><span class=\"acc\">直覺挑淺焙？</span>", a: {"fx": "cup_steam", "t": "覺得淺焙比較溫和？"}, s: [["cup", 0.3]] },
    { c: "科學研究發現<br><span class=\"acc\">結果可能相反！</span>", a: {"fx": "stamp", "t": "結果可能相反"}, s: [["stamp", 0.45]] },
    { c: "刺激胃酸除了<br><span class=\"acc\">咖啡因之外</span>", a: {"fx": "beans", "t": "胃酸刺激原因"}, s: [["pop", 0.3]] },
    { c: "天然酸性物質：<br><span class=\"acc\">「綠原酸」</span>", a: {"fx": "badge", "t": "綠原酸", "sub": "刺激胃部的常見推手"}, s: [["ding", 0.4]] },
    { c: "烘焙溫度越高<br><span class=\"acc\">時間越拉長</span>", a: {"fx": "charcoal", "t": "高溫長時間烘焙"}, s: [["steam", 0.3]] },
    { c: "綠原酸大量分解<br><span class=\"acc\">深焙含量較低</span>", a: {"fx": "compare", "l1": "淺焙豆", "a": "綠原酸較高", "l2": "深焙豆", "b": "綠原酸較低"}, s: [["ding", 0.4]] },
    { c: "維也納大學與<br><span class=\"acc\">慕尼黑工大研究</span>", a: {"fx": "hanoi_pin", "t": "奧地利 · 德國團隊", "sub": "維也納大學 × 慕尼黑工大"}, s: [["pop", 0.3]] },
    { c: "<span class=\"acc\">2010</span> 細胞實驗<br><span class=\"acc\">2014</span> 人體測試", a: {"fx": "year", "v": 2014}, s: [["tick", 0.3]] },
    { c: "深焙產生較多<br><span class=\"acc\">N-甲基吡啶離子</span>", a: {"fx": "badge", "t": "N-甲基吡啶離子", "sub": "充分烘焙下產生較多"}, s: [["ding", 0.4]] },
    { c: "能抑制胃部細胞<br><span class=\"acc\">過度分泌胃酸</span>", a: {"fx": "truefalse", "l1": "直覺印象", "a": "深焙很傷胃", "l2": "研究發現", "b": "能抑制胃酸"}, s: [["shimmer", 0.4]] },
    { c: "喝起來又苦又濃<br><span class=\"acc\">好像很傷胃</span>", a: {"fx": "cup_steam", "t": "苦濃不等於更刺激"}, s: [["cup", 0.3]] },
    { c: "對部分胃敏感者<br><span class=\"acc\">深焙反而較溫和！</span>", a: {"fx": "compare", "l1": "高酸度淺焙", "a": "刺激性較高", "l2": "充分深焙", "b": "反而較溫和"}, s: [["ding", 0.4]] },
    { c: "每人體質不同<br><span class=\"acc\">別空腹喝太濃</span>", a: {"fx": "stamp", "t": "避免空腹濃飲"}, s: [["stamp", 0.45]] },
    { c: "喝哪種烘焙度<br><span class=\"acc\">容易胃怪怪的？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "When black coffee upsets your stomach, do you instinctively reach for a \"milder\" light roast?",
  "Scientific research suggests the exact opposite may be true!",
  "Beyond caffeine, coffee stimulates stomach acid through another factor:",
  "natural acids called \"chlorogenic acids,\" a common trigger for stomach irritation.",
  "As roasting temperatures climb and roast times stretch longer,",
  "much of that chlorogenic acid breaks down — leaving dark roasts with less of it.",
  "Even more fascinating, researchers at the University of Vienna and TU Munich",
  "found in 2010 cell studies and 2014 human trials that",
  "well-roasted dark coffee produces more of a compound called N-methylpyridinium,",
  "which helps curb stomach cells from overproducing acid.",
  "So even though dark roast tastes bold and bitter, as if it were harsher on the stomach,",
  "for some acid-sensitive drinkers, dark roast can actually feel gentler than bright light roast!",
  "Of course everyone differs, and strong coffee on an empty stomach easily causes discomfort.",
  "Which roast level tends to bother your stomach most?"
];
