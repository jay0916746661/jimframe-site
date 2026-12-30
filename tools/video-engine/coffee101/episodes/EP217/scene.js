/* 咖啡101 EP217｜義大利修正咖啡Caffè Corretto（15 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP217_義大利修正咖啡加烈酒",
  title: "義大利修正咖啡Caffè Corretto",
  mood: "cafe_waltz",
  sc: [
    { c: "在台灣咖啡加酒<br><span class=\"acc\">通常晚上酒吧喝</span>", a: {"fx": "cup_steam", "t": "咖啡加酒"}, s: [["cup", 0.3]] },
    { c: "義大利大白天<br><span class=\"acc\">濃縮直接倒烈酒！</span>", a: {"fx": "hanoi_pin", "t": "義大利經典喝法", "sub": "CAFFÈ CORRETTO"}, s: [["shopbell", 0.3]] },
    { c: "Caffè corretto<br><span class=\"acc\">直翻「修正咖啡」</span>", a: {"fx": "badge", "t": "修正咖啡", "sub": "Caffè corretto"}, s: [["ding", 0.4]] },
    { c: "為什麼一杯咖啡<br><span class=\"acc\">需要被「修正」？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "單喝濃縮夠提神<br><span class=\"acc\">加匙酒更有層次！</span>", a: {"fx": "pour", "t": "加上一小匙烈酒"}, s: [["pour", 0.3]] },
    { c: "最正統加葡萄渣<br><span class=\"acc\">白蘭地 Grappa</span>", a: {"fx": "badge", "t": "Grappa", "sub": "義大利葡萄渣白蘭地"}, s: [["ding", 0.4]] },
    { c: "也常換成茴香酒<br><span class=\"acc\">Sambuca 或白蘭地</span>", a: {"fx": "compare", "l1": "經典搭配", "a": "Grappa", "l2": "常見替換", "b": "Sambuca・白蘭地"}, s: [["pop", 0.3]] },
    { c: "義北勞工冬天<br><span class=\"acc\">一早乾杯暖身！</span>", a: {"fx": "cup_steam", "t": "義北：早晨暖身"}, s: [["steam", 0.3]] },
    { c: "中南部則流行<br><span class=\"acc\">飯後當消化酒</span>", a: {"fx": "compare", "l1": "義北寒冷", "a": "早晨暖身", "l2": "中南部", "b": "飯後消化酒"}, s: [["cup", 0.3]] },
    { c: "威尼托講究喝法<br><span class=\"acc\">「Resentin」</span>", a: {"fx": "badge", "t": "Resentin", "sub": "威尼托地區講究喝法"}, s: [["ding", 0.4]] },
    { c: "喝完再倒 Grappa<br><span class=\"acc\">涮乾淨杯底咖啡香</span>", a: {"fx": "pour", "t": "涮一涮杯底一飲而盡"}, s: [["pour", 0.3]] },
    { c: "喜歡愛爾蘭咖啡<br><span class=\"acc\">這杯絕對驚豔！</span>", a: {"fx": "cup_steam", "t": "微醺酒香配咖啡"}, s: [["shimmer", 0.4]] },
    { c: "未滿十八勿飲酒<br><span class=\"acc\">酒後千萬別開車！</span>", a: {"fx": "stamp", "t": "酒後不開車"}, s: [["stamp", 0.45]] },
    { c: "你喜歡「咖啡加酒」<br><span class=\"acc\">的微醺組合嗎？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "最想搭哪一種酒？<br><span class=\"acc\">留言告訴我！</span>", a: {"fx": "cup_steam", "t": "留言分享你的搭配"}, s: [["pop", 0.2]] }
  ]
};

window.EP_EN = [
  "In Taiwan, coffee with alcohol is usually a late-night cocktail at a bar; yet in Italy,",
  "people walk into cafés in broad daylight for a classic shot of espresso spiked with liquor!",
  "This Italian staple is called \"Caffè corretto\" — literally \"corrected coffee.\"",
  "Why does a cup of coffee need to be \"corrected\"?",
  "Italians joke that while espresso wakes you up, a splash of spirits \"fixes\" it with extra depth!",
  "Traditionally, a small pour of Italian pomace brandy — Grappa — goes into steaming espresso,",
  "though anise-sweet Sambuca or regular brandy are popular swaps too.",
  "In chilly northern Italy, workers historically downed one at the bar on winter mornings to warm up,",
  "while central and southern Italy love it as an after-dinner digestif.",
  "In Veneto, there's even a ritual called \"Resentin\": finish your espresso first,",
  "then swirl a splash of Grappa around the empty cup to capture every last drop of coffee aroma!",
  "If you enjoy the cozy kick of Irish coffee, this cup will blow you away!",
  "Of course, no drinking under 18, and never drink and drive.",
  "Are you a fan of coffee-and-spirits pairings?",
  "Which liquor would you pair with espresso? Tell me below!"
];
