/* 咖啡101 EP216｜星巴克為何叫Tall、Grande、Venti（12 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP216_星巴克杯型Tall由來",
  title: "星巴克為何叫Tall、Grande、Venti",
  mood: "cafe_bossa",
  sc: [
    { c: "Tall·Grande·Venti<br><span class=\"acc\">點餐搞到霧煞煞？</span>", a: {"fx": "frappe", "t": "Tall · Grande · Venti"}, s: [["pop", 0.3]] },
    { c: "明明 Tall 是高<br><span class=\"acc\">為何反而是最小？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "背後其實藏著<br><span class=\"acc\">一段菜單演變史！</span>", a: {"fx": "badge", "t": "菜單演變史", "sub": "不是為了裝高級"}, s: [["ding", 0.4]] },
    { c: "前執行長霍華舒茲<br><span class=\"acc\">考察義大利咖啡館</span>", a: {"fx": "hanoi_pin", "t": "義大利考察靈感", "sub": "霍華・舒茲"}, s: [["pop", 0.3]] },
    { c: "<span class=\"acc\">1983</span> 考察、<span class=\"acc\">1986</span> 開店<br><span class=\"acc\">1987</span> 收購星巴克", a: {"fx": "year", "v": 1987}, s: [["ding", 1.0]] },
    { c: "最初三種尺寸：<br><span class=\"acc\">Short 8 · Tall 12</span>", a: {"fx": "compare", "l1": "小杯 Short", "a": "8 盎司", "l2": "中杯 Tall", "b": "12 盎司"}, s: [["pop", 0.3]] },
    { c: "最大杯 16 盎司<br><span class=\"acc\">義大利文 Grande</span>", a: {"fx": "badge", "t": "Grande 16 盎司", "sub": "義大利文「大」・邏輯清楚"}, s: [["ding", 0.4]] },
    { c: "越喝越大杯！推<br><span class=\"acc\">20 盎司 Venti</span>", a: {"fx": "count", "to": 20, "u": "盎司 · 義大利文 Venti（20）"}, s: [["ding", 0.8]] },
    { c: "點 Short 人變少<br><span class=\"acc\">從主看板拿掉！</span>", a: {"fx": "stamp", "t": "Short 移出看板"}, s: [["stamp", 0.45]] },
    { c: "結果 Tall 竟然變<br><span class=\"acc\">最小選項（中杯）！</span>", a: {"fx": "badge", "t": "Tall ＝ 最小杯？", "sub": "菜單演變的可愛巧合"}, s: [["pop", 0.3]] },
    { c: "很多門市還是點<br><span class=\"acc\">得到隱藏版 Short</span>", a: {"fx": "cup_steam", "t": "隱藏版 Short 小杯"}, s: [["cup", 0.3]] },
    { c: "點餐習慣講中大特<br><span class=\"acc\">還是講英文名字？</span>", a: {"fx": "compare", "l1": "中文派", "a": "中・大・特大", "l2": "英文派", "b": "Tall・Grande・Venti"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Your first time at Starbucks, did \"Tall, Grande, Venti\" leave you completely confused?",
  "If \"Tall\" literally means tall, why on earth is it the smallest size?",
  "Behind it sits a fun piece of menu history!",
  "These Italian-sounding size names come from former CEO Howard Schultz's trip to Italian cafés.",
  "After visiting Italy in 1983, he opened Il Giornale in 1986, then bought Starbucks in 1987 and brought the menu along.",
  "Originally there were three sizes: 8 oz \"Short,\" 12 oz \"Tall,\"",
  "and the largest 16 oz \"Grande\" (Italian for large) — super logical at the time!",
  "Then Americans wanted even bigger cups, so Starbucks added a 20 oz cup named \"Venti\" — Italian for 20.",
  "As fewer people ordered Short, Starbucks dropped it off the main menu board, leaving Tall, Grande, and Venti.",
  "That created today's funny quirk: \"Tall\" ended up as the smallest option on the board!",
  "Even today, many stores can still ring up that hidden \"Short\" size if you ask.",
  "Do you order using small/medium/large or the English size names?"
];
