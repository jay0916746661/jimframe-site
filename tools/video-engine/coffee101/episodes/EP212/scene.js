/* 咖啡101 EP212｜咖啡師專用燕麥奶的秘密（13 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP212_咖啡師專用燕麥奶秘密",
  title: "咖啡師專用燕麥奶的秘密",
  mood: "cafe_bossa",
  sc: [
    { c: "咖啡廳換植物奶<br><span class=\"acc\">燕麥奶拿鐵首選！</span>", a: {"fx": "cup_steam", "t": "燕麥奶拿鐵"}, s: [["cup", 0.3]] },
    { c: "超市一般燕麥奶<br><span class=\"acc\">倒進去變豆花？</span>", a: {"fx": "stamp", "t": "結塊變豆花"}, s: [["stamp", 0.45]] },
    { c: "不是你技術不好<br><span class=\"acc\">咖啡師專用版！</span>", a: {"fx": "badge", "t": "咖啡師專用版", "sub": "Barista Edition 燕麥奶"}, s: [["ding", 0.4]] },
    { c: "一般植物奶遇上<br><span class=\"acc\">又熱又酸濃縮</span>", a: {"fx": "pour", "t": "熱酸濃縮遇植物奶"}, s: [["pour", 0.3]] },
    { c: "植物蛋白受酸<br><span class=\"acc\">容易凝固結塊</span>", a: {"fx": "compare", "l1": "一般燕麥奶", "a": "遇酸結塊", "l2": "咖啡師專用", "b": "滑順不結塊"}, s: [["buzz", 0.3]] },
    { c: "脂肪蛋白質結構<br><span class=\"acc\">跟牛奶不同</span>", a: {"fx": "badge", "t": "結構不同", "sub": "奶泡粗糙容易消掉"}, s: [["pop", 0.3]] },
    { c: "打起來奶泡粗糙<br><span class=\"acc\">一下子就消掉</span>", a: {"fx": "whisk"}, s: [["whisk", 0.3]] },
    { c: "第一：加微量<br><span class=\"acc\">酸度調節劑</span>", a: {"fx": "badge", "t": "磷酸氫二鉀", "sub": "中和咖啡酸度"}, s: [["ding", 0.4]] },
    { c: "中和咖啡酸度<br><span class=\"acc\">大幅降低結塊！</span>", a: {"fx": "truefalse", "l1": "加入調節劑", "a": "中和酸度", "l2": "倒進熱濃縮", "b": "不再變豆花"}, s: [["shimmer", 0.4]] },
    { c: "第二：調配適量<br><span class=\"acc\">植物油（菜籽油）</span>", a: {"fx": "badge", "t": "適量植物油", "sub": "模擬全脂牛奶滑順感"}, s: [["pop", 0.3]] },
    { c: "蒸汽打出細緻<br><span class=\"acc\">拉出愛心微奶泡！</span>", a: {"fx": "eggcoffee", "t": "綿密拉花微奶泡"}, s: [["steam", 0.3]] },
    { c: "穀物甜香搭烘焙<br><span class=\"acc\">稱霸植物奶界！</span>", a: {"fx": "cup_steam", "t": "穀物甜香 × 焦糖香"}, s: [["cup", 0.3]] },
    { c: "點拿鐵你最常選<br><span class=\"acc\">鮮奶、燕麥或豆漿？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "When swapping to plant milk at cafés, oat milk lattes are almost everyone's top pick!",
  "Yet buy regular supermarket oat milk at home, and it won't foam — it even curdles like tofu!",
  "It's not your skills — cafés almost always use \"Barista Edition\" oat milk!",
  "Regular plant milks like soy, almond, or standard oat milk react when hitting hot, acidic espresso:",
  "their plant proteins easily coagulate and curdle,",
  "looking split — and because their fats and proteins differ from dairy,",
  "any foam turns coarse and collapses almost immediately.",
  "So food scientists engineered Barista oat milk: first, adding tiny acidity regulators",
  "like dipotassium phosphate to neutralize coffee's acidity and dramatically cut curdling;",
  "second, blending in plant oil such as rapeseed oil to mimic whole milk's creamy mouthfeel,",
  "letting steam whip silky microfoam fine enough to pour crisp latte art hearts!",
  "Plus oat's gentle cereal sweetness pairs amazingly with roasty caramel notes — no wonder it rules.",
  "For lattes, do you usually pick dairy milk, oat milk, or soy milk?"
];
