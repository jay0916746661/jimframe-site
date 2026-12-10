/* 咖啡101 EP204｜過桶咖啡喝完會被測出酒駕嗎（14 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP204_過桶咖啡不會酒駕",
  title: "過桶咖啡喝完會被測出酒駕嗎",
  mood: "cafe_bossa",
  sc: [
    { c: "滿滿威士忌酒香<br><span class=\"acc\">過桶熟成咖啡！</span>", a: {"fx": "cup_steam", "t": "像在喝調酒的咖啡"}, s: [["cup", 0.3]] },
    { c: "喝完開車上路<br><span class=\"acc\">會不會酒駕？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "先講結論：不會醉<br><span class=\"acc\">也不會酒駕！</span>", a: {"fx": "stamp", "t": "不會酒駕"}, s: [["stamp", 0.45]] },
    { c: "濃到誇張的酒香<br><span class=\"acc\">到底是哪來的？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "咖啡界向釀酒界<br><span class=\"acc\">借來的創意</span>", a: {"fx": "compare", "l1": "釀酒界", "a": "橡木酒桶", "l2": "咖啡界", "b": "過桶熟成"}, s: [["ding", 0.4]] },
    { c: "威士忌、蘭姆酒<br><span class=\"acc\">或葡萄酒橡木桶</span>", a: {"fx": "badge", "t": "橡木酒桶", "sub": "威士忌・蘭姆酒・葡萄酒桶"}, s: [["pop", 0.3]] },
    { c: "生豆倒進密封<br><span class=\"acc\">放兩週到三個月</span>", a: {"fx": "clock_c", "t": "密封兩週～三個月"}, s: [["tick", 0.3]] },
    { c: "咖啡生豆像海綿<br><span class=\"acc\">超級會吸味道</span>", a: {"fx": "beans", "col1": "#8DA06A", "col2": "#A3B27C", "t": "生豆像海綿吸飽香氣"}, s: [["pop", 0.3]] },
    { c: "吸進木桶酒香<br><span class=\"acc\">香草與木質調</span>", a: {"fx": "badge", "t": "酒香・香草・木質", "sub": "通通吸進生豆裡"}, s: [["shimmer", 0.4]] },
    { c: "送進約 <span class=\"acc\">200 度</span><br>烘豆機高溫烘焙！", a: {"fx": "charcoal", "t": "攝氏約 200 度高溫烘焙"}, s: [["steam", 0.3]] },
    { c: "酒精沸點僅 <span class=\"acc\">78 度</span><br>高溫早蒸發光！", a: {"fx": "compare", "l1": "酒精沸點", "a": "約 78°C", "l2": "烘豆溫度", "b": "約 200°C"}, s: [["ding", 0.5]] },
    { c: "只留下迷人的<br><span class=\"acc\">酒香風味分子</span>", a: {"fx": "cup_steam", "t": "只留酒香、無酒精"}, s: [["cup", 0.3]] },
    { c: "一杯啤酒就臉紅<br><span class=\"acc\">也能安心微醺！</span>", a: {"fx": "badge", "t": "零酒精微醺感", "sub": "開車也能安心喝"}, s: [["ding", 0.4]] },
    { c: "你喝過酒香最狂<br><span class=\"acc\">哪款過桶咖啡？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Barrel-aged coffee is huge right now — bursting with whiskey or rum aromas like a cocktail!",
  "Wait a second: if you drink a cup and drive, could you actually fail a breathalyzer?",
  "Short answer: black coffee brewed purely from barrel-aged beans won't get you drunk or cause a DUI!",
  "So where does that ridiculously rich boozy aroma come from?",
  "It's a creative technique borrowed from the spirits world.",
  "Processors take freshly emptied oak barrels still fragrant with whiskey, rum, or wine,",
  "seal unroasted green coffee beans inside, and age them for about two weeks to three months.",
  "Because green coffee beans absorb aromas just like a sponge, as they rest and tumble,",
  "they soak up the barrel's boozy aroma, vanilla notes, and woody character.",
  "Here's the key: those beans then go into a roaster around 200°C!",
  "Since alcohol boils at roughly 78°C, high-heat roasting evaporates virtually all of it away,",
  "leaving behind only those gorgeous boozy aroma compounds.",
  "Even if one beer makes you blush, you can safely enjoy this zero-alcohol tipsy vibe.",
  "What's the booziest-smelling barrel-aged coffee you've ever tried?"
];
