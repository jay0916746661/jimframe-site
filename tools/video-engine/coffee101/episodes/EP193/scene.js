/* 咖啡101 EP193｜氮氣咖啡為什麼像生啤酒綿密（15 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP193_氮氣咖啡氣泡秘密",
  title: "氮氣咖啡為什麼像生啤酒綿密",
  mood: "cafe_bossa",
  sc: [
    { c: "裝在啤酒杯裡<br><span class=\"acc\">像黑啤酒流瀑布？</span>", a: {"fx": "cup_steam", "t": "瀑布般的咖啡"}, s: [["pour", 0.3]] },
    { c: "一滴奶都沒加<br><span class=\"acc\">卻像加鮮奶油！</span>", a: {"fx": "stamp", "t": "零牛奶滑順"}, s: [["stamp", 0.45]] },
    { c: "氮氣冷萃咖啡<br><span class=\"acc\">靈感來自黑啤酒</span>", a: {"fx": "badge", "t": "氮氣冷萃", "sub": "靈感來自愛爾蘭黑啤酒"}, s: [["ding", 0.4]] },
    { c: "高壓打入氮氣<br><span class=\"acc\">拉霸龍頭倒出</span>", a: {"fx": "pressure", "t": "高壓打入食用氮氣", "ang": 110}, s: [["steam", 0.3]] },
    { c: "跟加氣泡水<br><span class=\"acc\">差別超級大！</span>", a: {"fx": "compare", "l1": "氣泡水", "a": "二氧化碳", "l2": "氮氣咖啡", "b": "食用氮氣"}, s: [["pop", 0.3]] },
    { c: "二氧化碳變碳酸<br><span class=\"acc\">刺刺又帶酸味</span>", a: {"fx": "badge", "t": "二氧化碳", "sub": "溶於水・刺刺帶酸"}, s: [["steam", 0.3]] },
    { c: "氮氣幾乎不溶水<br><span class=\"acc\">氣泡細小非常多</span>", a: {"fx": "badge", "t": "微小氮氣泡", "sub": "幾乎不溶於水"}, s: [["ding", 0.4]] },
    { c: "微氣泡緩緩上浮<br><span class=\"acc\">邊緣往下沉</span>", a: {"fx": "pour", "bloom": true, "t": "微細氣泡對流"}, s: [["pour", 0.3]] },
    { c: "超療癒瀑布效應<br><span class=\"acc\">頂端綿密泡沫</span>", a: {"fx": "eggcoffee", "t": "瀑布效應＋綿密泡沫"}, s: [["shimmer", 0.4]] },
    { c: "細緻氣泡包舌頭<br><span class=\"acc\">大幅降低苦味</span>", a: {"fx": "cup_steam", "t": "降低苦味與尖銳感"}, s: [["cup", 0.3]] },
    { c: "不加糖、不加奶<br><span class=\"acc\">喝出奶油滑順</span>", a: {"fx": "dessert", "t": "奶油般的滑順甜感"}, s: [["ding", 0.4]] },
    { c: "咖啡瀑布效應<br><span class=\"acc\">很快就會靜止</span>", a: {"fx": "clock_c", "t": "瀑布很快靜止"}, s: [["tick", 0.3]] },
    { c: "回溫或加冰塊<br><span class=\"acc\">泡沫會慢慢消掉</span>", a: {"fx": "stamp", "t": "趁冰涼趕快喝"}, s: [["stamp", 0.45]] },
    { c: "你有喝過<br><span class=\"acc\">氮氣咖啡嗎？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "比較像咖啡還是<br><span class=\"acc\">無酒精黑啤酒？</span>", a: {"fx": "compare", "l1": "派別一", "a": "更像咖啡", "l2": "派別二", "b": "像無酒精黑啤"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Have you ever tried coffee served in a pint glass that cascades like a dark stout beer?",
  "Not a single drop of milk inside, yet it tastes as silky as whipped cream!",
  "Called Nitro Cold Brew, this drink really was inspired by Irish stout beer.",
  "Chilled cold brew is infused with food-grade nitrogen under pressure and poured from a tap.",
  "You might wonder how it differs from adding sparkling water — the difference is huge!",
  "Sparkling water uses carbon dioxide, which dissolves into carbonic acid — sharp and tangy.",
  "Nitrogen barely dissolves in water and creates bubbles far tinier than carbon dioxide.",
  "As those microscopic bubbles slowly rise inside and sink along the glass walls,",
  "they create a hypnotic \"cascade effect\" topped with a thick, velvety foam head.",
  "That fine microfoam coats your tongue, softening the cold brew's bitterness and bite,",
  "giving a creamy, smooth sweetness even with zero sugar or milk.",
  "Unlike malt-stabilized stout, coffee's cascade settles quickly,",
  "and the foam fades as it warms or melts ice — so enjoy it cold right away!",
  "Have you ever tried nitro coffee?",
  "Does it feel more like coffee or a non-alcoholic dark beer to you?"
];
