/* 咖啡101 EP213｜熱咖啡跟冰咖啡為何差這麼多（14 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP213_熱咖啡與冰咖啡風味差",
  title: "熱咖啡跟冰咖啡為何差這麼多",
  mood: "cafe_acoustic",
  sc: [
    { c: "同一支咖啡豆<br><span class=\"acc\">熱喝又香又苦</span>", a: {"fx": "cup_steam", "t": "熱咖啡：香濃苦韻"}, s: [["steam", 0.3]] },
    { c: "一加冰塊變冰飲<br><span class=\"acc\">酸味清爽全出來！</span>", a: {"fx": "frappe", "t": "冰咖啡：酸香清爽"}, s: [["cup", 0.3]] },
    { c: "這可不是錯覺<br><span class=\"acc\">是舌頭在偏心！</span>", a: {"fx": "stamp", "t": "舌頭在偏心"}, s: [["stamp", 0.45]] },
    { c: "人類味蕾其實<br><span class=\"acc\">超看「溫度」臉色</span>", a: {"fx": "badge", "t": "溫度決定味覺", "sub": "味蕾對溫度極敏感"}, s: [["ding", 0.4]] },
    { c: "剛沖好逾 <span class=\"acc\">70 度</span><br>超過 67 度熱痛線", a: {"fx": "badge", "t": "70°C ＞ 67°C", "sub": "超過口腔熱痛門檻"}, s: [["steam", 0.3]] },
    { c: "過燙干擾分辨<br><span class=\"acc\">聞到烘焙與苦韻</span>", a: {"fx": "cup_steam", "t": "高溫：烘焙香與苦韻"}, s: [["cup", 0.3]] },
    { c: "降溫之後有<br><span class=\"acc\">兩件事同時發生</span>", a: {"fx": "compare", "l1": "變化一", "a": "香氣變弱", "l2": "變化二", "b": "味覺更清晰"}, s: [["pop", 0.3]] },
    { c: "第一：溫度越低<br><span class=\"acc\">注意力轉到味道</span>", a: {"fx": "badge", "t": "揮發變慢", "sub": "重心轉回舌頭味道"}, s: [["pop", 0.3]] },
    { c: "第二：TRPM5 通道<br><span class=\"acc\">15～35 度最敏感</span>", a: {"fx": "badge", "t": "TRPM5 通道", "sub": "15°C ～ 35°C 隨溫變化"}, s: [["ding", 0.4]] },
    { c: "降到 <span class=\"acc\">31～44 度</span><br>果酸甜感更清晰！", a: {"fx": "compare", "l1": "超過 70°C", "a": "苦韻與焦香", "l2": "31～44°C", "b": "果酸與甜感"}, s: [["shimmer", 0.4]] },
    { c: "加冰稀釋濃度<br><span class=\"acc\">淺焙像果汁順口！</span>", a: {"fx": "frappe", "t": "淺焙冰飲像果汁"}, s: [["pour", 0.3]] },
    { c: "深焙豆喝熱的<br><span class=\"acc\">展焦糖巧克力厚實</span>", a: {"fx": "cup_steam", "t": "深焙熱喝最厚實"}, s: [["cup", 0.3]] },
    { c: "先喝一口熱的<br><span class=\"acc\">放涼一點再喝喝看</span>", a: {"fx": "clock_c", "t": "體驗從熱到涼的變化"}, s: [["tick", 0.3]] },
    { c: "你是「熱咖啡派」<br><span class=\"acc\">還是「冰咖啡派」？</span>", a: {"fx": "compare", "l1": "派別一", "a": "熱咖啡派", "l2": "派別二", "b": "冰咖啡派"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Ever notice how the exact same coffee tastes rich and bitter when served hot,",
  "yet turns bright, fruity, and refreshing the moment you add ice?",
  "It's not your imagination — your tongue is playing favorites!",
  "Human taste buds are surprisingly sensitive to temperature.",
  "Freshly brewed coffee above 70°C crosses the mouth's roughly 67°C heat-pain threshold;",
  "scalding heat blurs subtle tastes, leaving mostly bold aromas and heavy roast bitterness.",
  "As the cup cools down, two things happen at the same time.",
  "First, cooler coffee releases fewer aromas, shifting your brain's focus onto tastes on your tongue.",
  "Second, the TRPM5 channel signaling sweet, bitter, and umami shifts activity between 15°C and 35°C.",
  "Studies show that around 31°C to 44°C, fruity acidity and sweetness stand out far more clearly;",
  "add ice to cool and slightly dilute it, and light roasts drink as smoothly as fruit juice!",
  "Meanwhile, dark roasts shine best hot, showing off rich caramel and chocolate body.",
  "Next time, take one sip hot, then taste it again as it cools.",
  "Are you Team Hot Coffee or Team Iced Coffee?"
];
