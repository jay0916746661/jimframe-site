/* 咖啡101 EP198｜手沖粉水比1比15不只差在濃淡（16 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP198_手沖粉水比1比15",
  title: "手沖粉水比1比15不只差在濃淡",
  mood: "cafe_acoustic",
  sc: [
    { c: "手沖入門比例：<br><span class=\"acc\">1:15 到 1:16</span>", a: {"fx": "badge", "t": "1:15 ～ 1:16", "sub": "手沖最常見入門比例"}, s: [["ding", 0.4]] },
    { c: "舉例：15 克粉<br><span class=\"acc\">配 225 克水</span>", a: {"fx": "compare", "l1": "咖啡粉", "a": "15 克", "l2": "熱水", "b": "225 克"}, s: [["pour", 0.3]] },
    { c: "覺得太濃多倒水<br><span class=\"acc\">真的會變好喝？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "多倒水不只變淡<br><span class=\"acc\">完全不是這樣！</span>", a: {"fx": "stamp", "t": "不只差在濃淡"}, s: [["stamp", 0.45]] },
    { c: "水不只是稀釋劑<br><span class=\"acc\">更是「溶劑」</span>", a: {"fx": "pour", "t": "水是萃取溶劑"}, s: [["pour", 0.3]] },
    { c: "1:15 拉到 <span class=\"acc\">1:18</span><br>每克粉沖更多水", a: {"fx": "compare", "l1": "原比例", "a": "1:15", "l2": "拉高比例", "b": "1:18"}, s: [["pour", 0.3]] },
    { c: "好喝的酸與甜<br><span class=\"acc\">前中段就萃完了</span>", a: {"fx": "cup_steam", "t": "前中段：酸質與甜味"}, s: [["ding", 0.4]] },
    { c: "水倒越多沖越久<br><span class=\"acc\">後段苦澀全洗出</span>", a: {"fx": "stamp", "t": "洗出苦澀雜味"}, s: [["buzz", 0.3]] },
    { c: "研磨度不變下<br><span class=\"acc\">硬往濾杯多倒水</span>", a: {"fx": "pour", "t": "過度沖刷咖啡粉"}, s: [["pour", 0.3]] },
    { c: "變淡卻反而<br><span class=\"acc\">過度萃取變苦澀！</span>", a: {"fx": "compare", "l1": "以為", "a": "變清爽好喝", "l2": "結果", "b": "又淡又苦澀"}, s: [["stamp", 0.45]] },
    { c: "想喝淡不想苦<br><span class=\"acc\">該怎麼辦？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "咖啡師秘技：<br><span class=\"acc\">繞道加水 Bypass</span>", a: {"fx": "badge", "t": "Bypass", "sub": "繞道加水稀釋法"}, s: [["ding", 0.4]] },
    { c: "1:14 或 1:15 沖完<br><span class=\"acc\">直接下壺加熱水</span>", a: {"fx": "pour", "t": "移開濾杯再加水"}, s: [["pour", 0.3]] },
    { c: "保留乾淨甜美<br><span class=\"acc\">輕鬆調出濃淡！</span>", a: {"fx": "cup_steam", "t": "乾淨甜美又順口"}, s: [["cup", 0.3]] },
    { c: "下次覺得太濃<br><span class=\"acc\">試試直接加水！</span>", a: {"fx": "badge", "t": "先移濾杯・再稀釋", "sub": "告別過萃苦澀"}, s: [["ding", 0.4]] },
    { c: "你平常手沖習慣<br><span class=\"acc\">幾比幾的粉水比？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "When learning pour-over, the classic starting ratio is around 1:15 to 1:16 —",
  "for example, 15 grams of coffee grounds to 225 grams of water.",
  "If it tastes too strong, will pouring extra water straight through really taste better?",
  "Many think extra water just makes coffee milder — not at all!",
  "In pour-over, water isn't just a diluter; it's an active solvent.",
  "Stretching your ratio from 1:15 to 1:18 means every gram of coffee gets washed by more hot water.",
  "The tasty acidity and sweetness extract early; pouring more water for longer",
  "washes out late-stage bitterness, astringency, and woody off-notes.",
  "So keeping the same grind size and simply pouring more water through the dripper",
  "makes your cup weaker — yet paradoxically more bitter and astringent from over-extraction!",
  "So how do you make it lighter without turning it bitter?",
  "Baristas use a clever trick called \"Bypass.\"",
  "Brew normally at 1:14 or 1:15, remove the dripper, then add clean hot water straight into the server.",
  "You keep the cleanest, sweetest flavors while dialing in your exact preferred strength!",
  "Next time your brew feels too strong, skip pouring through the grounds — dilute directly instead.",
  "What brew ratio do you usually use for pour-over?"
];
