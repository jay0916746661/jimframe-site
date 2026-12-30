/* 咖啡101 EP178｜星冰樂原本不是星巴克發明的（11 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP178_星冰樂由來",
  title: "星冰樂原本不是星巴克發明的",
  mood: "cafe_bossa",
  sc: [
    { c: "夏天必點<br><span class=\"acc\">星冰樂</span>", a: {"fx": "frappe", "t": "是星巴克發明的嗎？"}, s: [["cup", 0.3]] },
    { c: "其實原本是<br><span class=\"acc\">別人家的招牌！</span>", a: {"fx": "stamp", "t": "並非原創"}, s: [["stamp", 0.45]] },
    { c: "提到冰沙咖啡<br><span class=\"acc\">Frappuccino</span>", a: {"fx": "frappe", "t": "冰沙咖啡代名詞"}, s: [["pop", 0.3]] },
    { c: "最早版本不是<br><span class=\"acc\">星巴克原創</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "<span class=\"acc\">1990 年代</span><br>美國波士頓", a: {"fx": "hanoi_pin", "t": "美國 · 波士頓", "sub": "THE COFFEE CONNECTION"}, s: [["pop", 0.3]] },
    { c: "Frappe ＋<br><span class=\"acc\">Cappuccino</span>", a: {"fx": "compare", "l1": "奶昔", "a": "Frappe", "l2": "卡布奇諾", "b": "Cappuccino"}, s: [["ding", 0.5]] },
    { c: "高層一開始<br><span class=\"acc\">覺得不夠正統</span>", a: {"fx": "bubble", "t": "不夠正統咖啡"}, s: [["pop", 0.4]] },
    { c: "<span class=\"acc\">1994 年</span>收購<br>買下商標權", a: {"fx": "year", "v": 1994}, s: [["coins", 0.3], ["ding", 1.4]] },
    { c: "重新研發配方<br><span class=\"acc\">隔年夏天開賣</span>", a: {"fx": "frappe", "t": "果汁機新配方大賣"}, s: [["whisk", 0.3]] },
    { c: "最賺錢的<br><span class=\"acc\">明星商品之一</span>", a: {"fx": "coffeeshop", "t": "改變全球咖啡習慣"}, s: [["shopbell", 0.4]] },
    { c: "你點星冰樂<br><span class=\"acc\">還是黑咖啡？</span>", a: {"fx": "compare", "l1": "冰涼派", "a": "星冰樂", "l2": "純粹派", "b": "黑咖啡"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "The summer staple Frappuccino — did you think Starbucks invented it?",
  "It was actually someone else's signature drink first!",
  "When people think of blended iced coffee, Starbucks' Frappuccino comes straight to mind.",
  "Yet the name and earliest version were not originally created by Starbucks!",
  "In the early 1990s, a Boston chain called The Coffee Connection",
  "combined \"Frappe\" and \"Cappuccino\" to invent this cold drink and registered the trademark.",
  "At first, Starbucks executives resisted selling blended drinks as not \"authentic coffee.\"",
  "Then in 1994, Starbucks acquired the company and picked up the Frappuccino trademark.",
  "They redesigned it with a blender recipe and launched it across North America the next summer — an instant hit!",
  "It became one of Starbucks' biggest moneymakers and reshaped how young people drink coffee worldwide.",
  "What's your go-to Frappuccino, or do you stick to black coffee? Tell me in the comments!"
];
