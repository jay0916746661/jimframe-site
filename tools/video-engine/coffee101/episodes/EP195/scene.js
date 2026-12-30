/* 咖啡101 EP195｜淺焙豆為什麼特別硬又小顆（14 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP195_淺焙豆硬又小秘密",
  title: "淺焙豆為什麼特別硬又小顆",
  mood: "cafe_acoustic",
  sc: [
    { c: "同樣一百克咖啡豆<br><span class=\"acc\">體積竟然差超多？</span>", a: {"fx": "beans", "t": "同樣 100 克咖啡豆"}, s: [["pop", 0.3]] },
    { c: "深焙一大包<br><span class=\"acc\">淺焙少又超難磨！</span>", a: {"fx": "compare", "l1": "深焙豆", "a": "大包好磨", "l2": "淺焙豆", "b": "小顆又硬"}, s: [["grinder", 0.3]] },
    { c: "不是偷斤減兩<br><span class=\"acc\">烘豆的物理變化！</span>", a: {"fx": "stamp", "t": "物理變化"}, s: [["stamp", 0.45]] },
    { c: "生豆又硬又小<br><span class=\"acc\">鎖水分與纖維</span>", a: {"fx": "beans", "col1": "#8DA06A", "col2": "#A3B27C", "t": "咖啡生豆緊實"}, s: [["pop", 0.3]] },
    { c: "丟進高溫烘豆機<br><span class=\"acc\">水分變水蒸氣</span>", a: {"fx": "charcoal", "t": "高溫加熱烘焙"}, s: [["steam", 0.3]] },
    { c: "化學反應產生<br><span class=\"acc\">大量二氧化碳</span>", a: {"fx": "badge", "t": "水蒸氣＋CO₂", "sub": "內部氣體越積越多"}, s: [["pop", 0.3]] },
    { c: "壓力撐開細胞壁<br><span class=\"acc\">越積越多！</span>", a: {"fx": "pressure", "t": "氣體撐開細胞壁", "ang": 145}, s: [["whoosh", 0.3]] },
    { c: "就像在吹氣球<br><span class=\"acc\">豆子膨脹變大！</span>", a: {"fx": "beans", "t": "像吹氣球一樣膨脹"}, s: [["pop", 0.4]] },
    { c: "烘焙越深、終溫高<br><span class=\"acc\">膨脹得越大顆</span>", a: {"fx": "beans", "col1": "#3B2314", "col2": "#4F2E1A", "t": "深焙豆體積變大"}, s: [["pop", 0.3]] },
    { c: "像海綿充滿孔洞<br><span class=\"acc\">密度低、一捏就碎</span>", a: {"fx": "badge", "t": "深焙：像海綿", "sub": "密度低・質地酥脆"}, s: [["ding", 0.4]] },
    { c: "淺焙熱發展較少<br><span class=\"acc\">膨脹幅度小</span>", a: {"fx": "beans", "col1": "#B87333", "col2": "#C98A4B", "t": "淺焙豆保留緊實"}, s: [["pop", 0.3]] },
    { c: "體積小、密度高<br><span class=\"acc\">硬度超級硬！</span>", a: {"fx": "stamp", "t": "緊實又超硬"}, s: [["stamp", 0.45]] },
    { c: "手搖磨淺焙豆<br><span class=\"acc\">快練出二頭肌！</span>", a: {"fx": "grinder", "t": "磨到懷疑人生"}, s: [["grinder", 0.3]] },
    { c: "磨淺焙跟深焙<br><span class=\"acc\">有感手感差很多嗎？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Ever bought beans of different roasts and noticed: for the exact same 100 grams,",
  "dark roast fills a huge bag, while light roast looks tiny and takes real muscle to grind?",
  "The shop isn't shortchanging you — it's pure roasting physics!",
  "Raw green coffee beans start out small and rock-hard, packed with moisture and dense fibers.",
  "Once tossed into a hot roaster, that moisture turns to steam,",
  "while chemical reactions generate plenty of carbon dioxide gas.",
  "Pressure builds inside until it pushes the bean's cell walls outward,",
  "puffing the bean up larger — just like blowing up a balloon.",
  "So the darker and hotter the roast, the bigger the beans expand,",
  "turning airy and porous like a sponge — low density, brittle enough to crush by hand.",
  "Light roasts undergo less heat development and expand far less,",
  "keeping a tight internal structure: smaller, denser, and super hard!",
  "That's why hand-grinding light roast feels like a bicep workout.",
  "Have you noticed the huge difference in grinding feel between light and dark roasts?"
];
