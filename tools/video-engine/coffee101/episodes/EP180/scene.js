/* 咖啡101 EP180｜濃縮咖啡為什麼要9大氣壓（12 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP180_濃縮咖啡9大氣壓",
  title: "濃縮咖啡為什麼要9大氣壓",
  mood: "cafe_waltz",
  sc: [
    { c: "濃縮咖啡需要<br><span class=\"acc\">9 個大氣壓！</span>", a: {"fx": "pressure", "t": "9 個大氣壓 ≈ 海下 90 公尺", "ang": 120}, s: [["steam", 0.3]] },
    { c: "壓力越大<br><span class=\"acc\">越好喝嗎？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "義式黃金標準<br><span class=\"acc\">9 bar</span>", a: {"fx": "badge", "t": "9 bar", "sub": "義式咖啡機黃金標準"}, s: [["ding", 0.4]] },
    { c: "<span class=\"acc\">25 到 30 秒</span><br>強行穿過細粉", a: {"fx": "clock_c", "t": "25 ～ 30 秒萃取"}, s: [["pour", 0.3]] },
    { c: "乳化油脂香氣<br><span class=\"acc\">濃郁上層油脂</span>", a: {"fx": "cup_steam", "t": "濃郁口感＋油脂"}, s: [["cup", 0.4]] },
    { c: "開到 <span class=\"acc\">15 大氣壓</span><br>會更好喝嗎？", a: {"fx": "pressure", "t": "15 個大氣壓？", "ang": 175}, s: [["whoosh", 0.3]] },
    { c: "答案是：<br><span class=\"acc\">反而更難喝！</span>", a: {"fx": "stamp", "t": "反而更難喝"}, s: [["stamp", 0.45]] },
    { c: "粉被壓得太死<br><span class=\"acc\">熱水流不過去</span>", a: {"fx": "pressure", "t": "壓力過高阻礙水流", "ang": 180}, s: [["buzz", 0.3]] },
    { c: "沖出破口<br><span class=\"acc\">又苦又酸</span>", a: {"fx": "compare", "l1": "過萃部分", "a": "變得苦澀", "l2": "沒沖透", "b": "變得尖酸"}, s: [["pop", 0.3]] },
    { c: "精品咖啡新趨勢<br><span class=\"acc\">降到 6 bar</span>", a: {"fx": "pressure", "t": "降壓至 6 bar 左右", "ang": 85}, s: [["ding", 0.5]] },
    { c: "水流溫柔均勻<br><span class=\"acc\">更乾淨甜美</span>", a: {"fx": "cup_steam", "t": "乾淨甜美"}, s: [["cup", 0.3]] },
    { c: "傳統厚重派<br><span class=\"acc\">還是新派明亮？</span>", a: {"fx": "compare", "l1": "傳統派", "a": "厚重濃烈", "l2": "新派", "b": "乾淨明亮"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Making espresso takes 9 atmospheres of pressure — like diving about 90 meters underwater!",
  "But does higher pressure really make better coffee?",
  "If you visit cafés often, you've probably heard of espresso's gold standard: \"9 bar.\"",
  "That strong pressure forces hot water through tightly packed fine grounds in just 25 to 30 seconds,",
  "emulsifying oils and aromas into espresso's signature rich body and golden crema.",
  "So if pressure matters so much, would cranking it to 15 bar taste even better?",
  "The answer: it actually tastes worse!",
  "Too much pressure compacts the coffee puck so tightly that water struggles to flow through,",
  "even blasting channels that leave part of the shot over-extracted and bitter, and part sour.",
  "That's why many specialty baristas now prefer lowering pressure to around 6 bar,",
  "for a gentler, more even extraction that tastes cleaner and sweeter.",
  "Do you prefer bold traditional espresso or clean, bright modern shots? Tell me in the comments!"
];
