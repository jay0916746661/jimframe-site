/* 咖啡101 EP189｜咖啡樹會開茉莉花香的白花（14 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP189_茉莉花香咖啡白花",
  title: "咖啡樹會開茉莉花香的白花",
  mood: "cafe_acoustic",
  sc: [
    { c: "每天喝咖啡<br><span class=\"acc\">看過咖啡花嗎？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "超像茉莉花<br><span class=\"acc\">幾天就謝光了！</span>", a: {"fx": "badge", "t": "雪白咖啡花", "sub": "花期只有短短幾天"}, s: [["shimmer", 0.4]] },
    { c: "咖啡豆其實是<br><span class=\"acc\">果實裡的種子</span>", a: {"fx": "beans", "t": "咖啡果實的種子"}, s: [["pop", 0.3]] },
    { c: "結果之前先開<br><span class=\"acc\">一整片小白花</span>", a: {"fx": "badge", "t": "先開花、再結果", "sub": "星形雪白小花"}, s: [["shimmer", 0.3]] },
    { c: "乾燥後迎大雨<br><span class=\"acc\">莊園同時爆發</span>", a: {"fx": "pour", "t": "雨季第一場大雨"}, s: [["pour", 0.3]] },
    { c: "星形小白花<br><span class=\"acc\">像積了一層白雪</span>", a: {"fx": "badge", "t": "樹枝積白雪", "sub": "超夢幻白色花海"}, s: [["shimmer", 0.4]] },
    { c: "香氣迷人帶著<br><span class=\"acc\">茉莉與柑橘花香</span>", a: {"fx": "cup_steam", "t": "茉莉花 × 柑橘花香"}, s: [["steam", 0.3]] },
    { c: "豆子本身也含<br><span class=\"acc\">相似芳香分子</span>", a: {"fx": "beans", "t": "天然芳香分子"}, s: [["pop", 0.3]] },
    { c: "適當處理淺焙<br><span class=\"acc\">喝出白花香</span>", a: {"fx": "cup_steam", "t": "精品咖啡白花香"}, s: [["cup", 0.3]] },
    { c: "白色花海超短命<br><span class=\"acc\">盛開到凋謝</span>", a: {"fx": "clock_c", "t": "短短兩到三天"}, s: [["clock", 0.3]] },
    { c: "只有<span class=\"acc\">兩到三天</span><br>結出綠色果實", a: {"fx": "beans", "col1": "#5E8C4A", "col2": "#79A860", "t": "開始結出綠果實"}, s: [["pop", 0.3]] },
    { c: "手工採摘烘乾<br><span class=\"acc\">咖啡花茶</span>", a: {"fx": "cup_steam", "t": "咖啡花茶"}, s: [["pour", 0.3]] },
    { c: "喝起來清香<br><span class=\"acc\">幾乎沒苦味</span>", a: {"fx": "badge", "t": "清香無苦味", "sub": "莊園限定咖啡花茶"}, s: [["ding", 0.4]] },
    { c: "想喝咖啡花茶<br><span class=\"acc\">還是看花海？</span>", a: {"fx": "compare", "l1": "選項一", "a": "喝咖啡花茶", "l2": "選項二", "b": "看咖啡花海"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "You drink coffee every day — but have you ever seen a coffee tree in bloom?",
  "Its blossoms look just like jasmine, and you need luck to catch them before they fade in days!",
  "The coffee beans we brew are actually the seeds inside coffee cherries;",
  "and before bearing fruit, coffee trees burst into blankets of snow-white blossoms.",
  "After a dry spell and the first heavy rain of the season, an entire farm blooms all at once,",
  "covered in star-shaped white flowers that look like fresh snow on the branches!",
  "Even better is their scent — rich with jasmine and citrus blossom. Coincidentally,",
  "coffee beans themselves share similar natural aroma compounds,",
  "which is why well-processed light roasts can taste of delicate white flowers.",
  "Yet this white sea of blossoms is fleeting — from full bloom to falling petals,",
  "it often lasts just two to three days before tiny green cherries start to form.",
  "Some farms even hand-pick fading blossoms",
  "and dry them into coffee blossom tea — fragrant with almost no bitterness.",
  "Would you rather try coffee blossom tea or visit a farm during full bloom?"
];
