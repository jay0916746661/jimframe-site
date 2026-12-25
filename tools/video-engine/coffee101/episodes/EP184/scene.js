/* 咖啡101 EP184｜義大利經典阿法奇朵（13 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP184_阿法奇朵淹死真相",
  title: "義大利經典阿法奇朵",
  mood: "cafe_waltz",
  sc: [
    { c: "咖啡廳點過<br><span class=\"acc\">阿法奇朵嗎？</span>", a: {"fx": "dessert", "t": "阿法奇朵 Affogato"}, s: [["spoon", 0.3]] },
    { c: "義大利文原意<br><span class=\"acc\">竟然是「淹死」！</span>", a: {"fx": "stamp", "t": "淹死"}, s: [["stamp", 0.45]] },
    { c: "Affogato<br><span class=\"acc\">淹死在咖啡裡</span>", a: {"fx": "badge", "t": "Affogato", "sub": "溺水・淹死在咖啡裡"}, s: [["ding", 0.4]] },
    { c: "冰涼杯子放進<br><span class=\"acc\">香草冰淇淋</span>", a: {"fx": "dessert", "t": "香草冰淇淋／Gelato"}, s: [["spoon", 0.3]] },
    { c: "直接淋上滾燙<br><span class=\"acc\">濃縮咖啡</span>", a: {"fx": "pour", "t": "熱騰騰濃縮淋下"}, s: [["pour", 0.3]] },
    { c: "淋下那一瞬間<br><span class=\"acc\">冰與火交鋒！</span>", a: {"fx": "compare", "l1": "熱騰騰", "a": "濃縮咖啡", "l2": "冰涼綿密", "b": "冰淇淋"}, s: [["steam", 0.3]] },
    { c: "融化外層變成<br><span class=\"acc\">冰涼咖啡奶昔</span>", a: {"fx": "dessert", "t": "苦香焦糖＋奶昔"}, s: [["spoon", 0.4]] },
    { c: "挖到最裡面<br><span class=\"acc\">仍是固體冰</span>", a: {"fx": "badge", "t": "外融內冰", "sub": "雙重口感享受"}, s: [["pop", 0.3]] },
    { c: "有熱、有冰<br><span class=\"acc\">有苦、有甜</span>", a: {"fx": "compare", "l1": "溫度", "a": "熱 × 冰", "l2": "風味", "b": "苦 × 甜"}, s: [["ding", 0.4]] },
    { c: "在義大利當地<br><span class=\"acc\">屬於甜點菜單</span>", a: {"fx": "hanoi_pin", "t": "義大利餐後甜點", "sub": "用湯匙享用"}, s: [["cup", 0.3]] },
    { c: "紅到海外後<br><span class=\"acc\">常放進飲料單</span>", a: {"fx": "coffeeshop", "t": "甜點還是飲料？"}, s: [["shopbell", 0.3]] },
    { c: "究竟算甜點<br><span class=\"acc\">還是算飲料？</span>", a: {"fx": "compare", "l1": "義大利", "a": "甜點菜單", "l2": "海外咖啡廳", "b": "飲料菜單"}, s: [["pop", 0.3]] },
    { c: "趁熱大口吃冰<br><span class=\"acc\">還是融化用喝？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Have you ever ordered an \"Affogato\" at a café?",
  "The name sounds super elegant, yet in Italian it literally means \"drowned\"!",
  "Yes — Affogato means drowned, and Affogato al Caffè translates to \"drowned in coffee.\"",
  "It's effortlessly simple yet a dessert lover's dream: place a scoop of vanilla ice cream",
  "or Italian gelato into a chilled glass, then pour a hot, fresh shot of espresso right over it.",
  "The moment the hot espresso hits, fire meets ice!",
  "The bitter, caramel-rich espresso melts the outer layer into a lush, chilled coffee milkshake,",
  "while digging deeper reveals still-frozen, creamy ice cream at the center.",
  "Hot and cold, bitter and sweet — all in one cup for maximum contrast.",
  "In Italy, affogato sits firmly on the dessert menu, eaten with a spoon after a meal.",
  "Outside Italy, cafés often list it under drinks instead,",
  "sparking the endless debate over whether it's a dessert or a beverage.",
  "Do you dig into the ice cream while it's hot, or wait until it melts and drink it?"
];
