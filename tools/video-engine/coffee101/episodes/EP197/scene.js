/* 咖啡101 EP197｜維也納咖啡原本給馬車夫保溫（13 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP197_維也納咖啡馬車夫傳說",
  title: "維也納咖啡原本給馬車夫保溫",
  mood: "cafe_waltz",
  sc: [
    { c: "老派喫茶店經典<br><span class=\"acc\">維也納咖啡</span>", a: {"fx": "dessert", "t": "黑咖啡＋大坨鮮奶油"}, s: [["cup", 0.3]] },
    { c: "去維也納當地點<br><span class=\"acc\">其實有超酷名字！</span>", a: {"fx": "hanoi_pin", "t": "奧地利 · 維也納", "sub": "VIENNA"}, s: [["shopbell", 0.3]] },
    { c: "Einspänner<br><span class=\"acc\">「單馬馬車」！</span>", a: {"fx": "badge", "t": "Einspänner", "sub": "字面意思：單馬馬車"}, s: [["ding", 0.4]] },
    { c: "為什麼一杯咖啡<br><span class=\"acc\">要叫做馬車呢？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "傳說 <span class=\"acc\">19 世紀</span>冬天<br>馬車夫一手握韁繩", a: {"fx": "badge", "t": "19 世紀傳說", "sub": "維也納冬日馬車夫"}, s: [["wind", 0.2]] },
    { c: "顛簸石板路易灑<br><span class=\"acc\">寒風一吹就涼掉</span>", a: {"fx": "stamp", "t": "易灑又易涼"}, s: [["stamp", 0.45]] },
    { c: "耐熱玻璃杯裝滿<br><span class=\"acc\">滾燙濃黑咖啡</span>", a: {"fx": "pour", "t": "帶把手的耐熱玻璃杯"}, s: [["pour", 0.3]] },
    { c: "Mokka 或雙份濃縮<br><span class=\"acc\">鋪超厚冷鮮奶油</span>", a: {"fx": "eggcoffee", "t": "鋪上超厚冰鮮奶油"}, s: [["whisk", 0.3]] },
    { c: "天然「隔熱蓋子」<br><span class=\"acc\">牢牢鎖住熱氣！</span>", a: {"fx": "badge", "t": "天然隔熱蓋", "sub": "鎖住底下熱咖啡"}, s: [["ding", 0.4]] },
    { c: "鮮奶油夠厚實<br><span class=\"acc\">馬車晃也不易濺</span>", a: {"fx": "cup_steam", "t": "保溫又防濺出"}, s: [["cup", 0.3]] },
    { c: "喝的時候別攪散<br><span class=\"acc\">透過冰鮮奶油喝</span>", a: {"fx": "stamp", "t": "先別攪散"}, s: [["stamp", 0.45]] },
    { c: "冰涼鮮奶油配<br><span class=\"acc\">滾燙黑咖啡！</span>", a: {"fx": "compare", "l1": "上層", "a": "冰涼微甜鮮奶油", "l2": "下層", "b": "滾燙香濃黑咖啡"}, s: [["shimmer", 0.4]] },
    { c: "你喝維也納咖啡<br><span class=\"acc\">攪勻還是不攪？</span>", a: {"fx": "compare", "l1": "派別一", "a": "不攪拌派", "l2": "派別二", "b": "全攪勻派"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "In Japanese kissaten or classic cafés, you've surely seen \"Vienna Coffee\" — black coffee topped with cream.",
  "Yet order it in Vienna itself, and it actually goes by a much cooler name!",
  "Locally, hot black coffee under a thick cap of cold whipped cream is called \"Einspänner\" — a one-horse carriage.",
  "Why on earth is a coffee named after a carriage?",
  "Legend says 19th-century Viennese coachmen kept one hand tightly on the reins in winter,",
  "leaving one hand for coffee that easily spilled on cobblestones and froze fast in the wind.",
  "So clever Viennese poured piping hot strong black coffee into a heatproof glass with a handle —",
  "called Mokka, or a double espresso today — and crowned it with a thick blanket of cold whipped cream!",
  "That cream acted like a natural insulating lid, locking the heat safely inside",
  "so coachmen could sip slowly without hot coffee splashing out as the carriage bounced.",
  "Don't stir it right away — sip straight through the cool, lightly sweet cream",
  "to reach the steaming rich black coffee beneath for a thrilling hot-and-cold contrast!",
  "With Vienna Coffee, are you Team No-Stir or Team Mix-It-All?"
];
