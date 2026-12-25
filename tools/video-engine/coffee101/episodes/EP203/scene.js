/* 咖啡101 EP203｜Ristretto跟Lungo和濃縮差在哪（13 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP203_Ristretto與Lungo差別",
  title: "Ristretto跟Lungo和濃縮差在哪",
  mood: "cafe_waltz",
  sc: [
    { c: "看到 Ristretto<br><span class=\"acc\">跟 Lungo 當機？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "核心差別都在<br><span class=\"acc\">「粉水比」！</span>", a: {"fx": "badge", "t": "粉水比", "sub": "同樣粉量萃出多少水"}, s: [["ding", 0.4]] },
    { c: "標準 Espresso<br><span class=\"acc\">約萃出 30 毫升</span>", a: {"fx": "cup_steam", "t": "標準濃縮 約 30 ml"}, s: [["pour", 0.3]] },
    { c: "Ristretto 原意：<br><span class=\"acc\">受限制、縮短的</span>", a: {"fx": "badge", "t": "Ristretto", "sub": "提早關水流・取前段精華"}, s: [["ding", 0.4]] },
    { c: "約 15～20 毫升<br><span class=\"acc\">粉水比 1:1～1:1.5</span>", a: {"fx": "compare", "l1": "Ristretto", "a": "1:1 ～ 1:1.5", "l2": "Lungo", "b": "1:3 ～ 1:4"}, s: [["pour", 0.3]] },
    { c: "只取前段液體<br><span class=\"acc\">避開後段苦澀</span>", a: {"fx": "stamp", "t": "避開後段苦澀"}, s: [["stamp", 0.45]] },
    { c: "超濃郁又厚實<br><span class=\"acc\">更甜不那麼苦！</span>", a: {"fx": "cup_steam", "t": "濃郁厚實・較甜順口"}, s: [["cup", 0.3]] },
    { c: "Lungo 是「長的」<br><span class=\"acc\">萃兩倍以上水量</span>", a: {"fx": "pour", "t": "讓熱水持續流過去"}, s: [["pour", 0.3]] },
    { c: "體積大比較淡<br><span class=\"acc\">研磨沒調會變苦</span>", a: {"fx": "badge", "t": "Lungo 長萃", "sub": "體積較大・口感較淡"}, s: [["pop", 0.3]] },
    { c: "後段苦味木質調<br><span class=\"acc\">容易一起洗出來</span>", a: {"fx": "stamp", "t": "易洗出苦味"}, s: [["buzz", 0.3]] },
    { c: "跟濃縮加熱水的<br><span class=\"acc\">美式完全不同！</span>", a: {"fx": "compare", "l1": "Lungo", "a": "全程熱水過粉", "l2": "美式咖啡", "b": "濃縮＋乾淨熱水"}, s: [["ding", 0.4]] },
    { c: "想喝濃又不想苦<br><span class=\"acc\">試試 Ristretto！</span>", a: {"fx": "cup_steam", "t": "推薦試試 Ristretto"}, s: [["cup", 0.3]] },
    { c: "喝義式咖啡你最愛<br><span class=\"acc\">哪一種濃度？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "At an espresso bar, do you only know Espresso and freeze when you see \"Ristretto\" and \"Lungo\"?",
  "Their core difference is simply brew ratio — how much water is extracted from the same coffee dose!",
  "Using the same amount of grounds, a standard Espresso yields roughly 30 ml of liquid.",
  "\"Ristretto\" means \"restricted\" in Italian — the barista stops the shot early,",
  "pulling just 15–20 ml (about 1:1 to 1:1.5), versus ~1:2 for Espresso and 1:3 to 1:4 for Lungo.",
  "Because it captures mostly the early part of extraction before late bitterness washes out,",
  "Ristretto tastes intensely rich and syrupy — often sweeter and less bitter!",
  "By contrast, \"Lungo\" means \"long\" — letting hot water run through for double the volume or more.",
  "That makes a bigger, lighter cup, though without adjusting the grind,",
  "late-stage bitterness and woody flavors easily wash in too.",
  "So even though many think Lungo is like an Americano, it's totally different from espresso plus hot water!",
  "Next time you want bold coffee without harsh bitterness, give Ristretto a try.",
  "Which espresso strength do you love most?"
];
