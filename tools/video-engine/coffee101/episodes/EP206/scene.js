/* 咖啡101 EP206｜沒濾紙時把生雞蛋打進咖啡鍋（14 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP206_牛仔北歐生蛋煮咖啡",
  title: "沒濾紙時把生雞蛋打進咖啡鍋",
  mood: "cafe_acoustic",
  sc: [
    { c: "越南有生蛋黃<br><span class=\"acc\">蛋咖啡，但你知道</span>", a: {"fx": "eggcoffee", "t": "生雞蛋也能煮咖啡？"}, s: [["cup", 0.3]] },
    { c: "美國西部牛仔與<br><span class=\"acc\">北歐移民煮咖啡</span>", a: {"fx": "hanoi_pin", "t": "美國中西部・西部牛仔", "sub": "19 世紀煮法"}, s: [["pop", 0.3]] },
    { c: "整顆雞蛋連殼<br><span class=\"acc\">捏碎丟咖啡鍋！</span>", a: {"fx": "stamp", "t": "整顆連殼丟鍋"}, s: [["stamp", 0.45]] },
    { c: "不是黑暗料理：<br><span class=\"acc\">天然過濾術！</span>", a: {"fx": "badge", "t": "天然過濾術", "sub": "沒有濾紙年代的智慧"}, s: [["ding", 0.4]] },
    { c: "十九世紀大鐵壺<br><span class=\"acc\">咖啡粉加水煮滾</span>", a: {"fx": "moka", "t": "19 世紀大鐵壺直煮"}, s: [["steam", 0.3]] },
    { c: "滿嘴都是咖啡渣<br><span class=\"acc\">又苦又澀怎麼辦？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "生雞蛋打進粉裡<br><span class=\"acc\">拌勻一起煮</span>", a: {"fx": "whisk"}, s: [["whisk", 0.3]] },
    { c: "連蛋殼一起捏碎<br><span class=\"acc\">奇蹟就會發生！</span>", a: {"fx": "badge", "t": "生蛋＋蛋殼", "sub": "丟進鍋裡一起煮滾"}, s: [["ding", 0.4]] },
    { c: "滾燙時蛋白凝固<br><span class=\"acc\">瞬間抓緊咖啡渣</span>", a: {"fx": "pour", "bloom": true, "t": "蛋白質凝固抓渣"}, s: [["steam", 0.3]] },
    { c: "連苦澀多酚物質<br><span class=\"acc\">通通結團浮或沉</span>", a: {"fx": "badge", "t": "抓走苦澀與細渣", "sub": "結成一團分離出來"}, s: [["ding", 0.4]] },
    { c: "最後倒一點冷水<br><span class=\"acc\">幫忙降溫沉澱</span>", a: {"fx": "pour", "t": "加點冷水降溫"}, s: [["pour", 0.3]] },
    { c: "琥珀般清澈透亮<br><span class=\"acc\">北歐蛋咖啡！</span>", a: {"fx": "cup_steam", "t": "清澈滑順・苦澀大降"}, s: [["cup", 0.3]] },
    { c: "露營忘了帶濾紙<br><span class=\"acc\">敢拿雞蛋試試嗎？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "留言告訴我<br><span class=\"acc\">你敢不敢挑戰！</span>", a: {"fx": "eggcoffee", "t": "北歐蛋咖啡"}, s: [["pop", 0.2]] }
  ]
};

window.EP_EN = [
  "Vietnam has whipped-yolk egg coffee — but did you know",
  "old American cowboys and Nordic immigrants in the US Midwest brewed coffee",
  "by crushing a whole raw egg — shell and all — straight into the coffee grounds?!",
  "It wasn't a weird dare; before paper filters existed, it was a brilliant natural filtering trick!",
  "In 19th-century Nordic-American communities and cowboy camps,",
  "people simply tossed coffee grounds and water into a big iron pot and boiled it.",
  "The problem? Every sip was full of gritty grounds, harsh and bitter — so what could they do?",
  "Someone discovered that mixing a raw egg right into the coffee grounds,",
  "even crumbling in the eggshell before boiling, worked pure magic!",
  "At a rolling boil, egg white proteins coagulate into a clump, trapping floating grounds",
  "and bitter, astringent polyphenols together so they float up or sink cleanly to the bottom.",
  "Add a splash of cold water to settle it,",
  "and you pour out crystal-clear, amber-bright, silky smooth \"Scandinavian Egg Coffee\"!",
  "If you forgot paper filters on a camping trip, would you dare try this egg trick?"
];
