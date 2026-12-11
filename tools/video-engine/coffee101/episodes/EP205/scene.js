/* 咖啡101 EP205｜手沖細粉為什麼要篩又不能全篩（13 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP205_手沖細粉篩粉秘密",
  title: "手沖細粉為什麼要篩又不能全篩",
  mood: "cafe_acoustic",
  sc: [
    { c: "手沖比賽選手<br><span class=\"acc\">拿篩粉器瘋狂搖？</span>", a: {"fx": "grinder", "t": "像篩麵粉一樣搖"}, s: [["pop", 0.3]] },
    { c: "把細粉全篩掉<br><span class=\"acc\">就會變好喝嗎？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "再貴的磨豆機<br><span class=\"acc\">都會產生「細粉」</span>", a: {"fx": "grinder", "t": "比沙子還細的細粉"}, s: [["whoosh", 0.3]] },
    { c: "細粉在手沖裡<br><span class=\"acc\">常當「老鼠屎」</span>", a: {"fx": "stamp", "t": "顆粒太小"}, s: [["stamp", 0.45]] },
    { c: "接觸面積超大<br><span class=\"acc\">一下子過萃變苦</span>", a: {"fx": "badge", "t": "過度萃取", "sub": "釋放苦味與咬舌澀感"}, s: [["buzz", 0.3]] },
    { c: "細粉往下沉堵住<br><span class=\"acc\">濾紙毛細孔！</span>", a: {"fx": "pour", "t": "濾紙毛細孔被堵住"}, s: [["pour", 0.3]] },
    { c: "水流卡住越滴慢<br><span class=\"acc\">整杯泡太久毀了</span>", a: {"fx": "clock_c", "t": "水流卡住・越滴越慢"}, s: [["clock", 0.3]] },
    { c: "篩網篩掉多餘粉<br><span class=\"acc\">乾淨又甜感明顯</span>", a: {"fx": "cup_steam", "t": "更乾淨、甜感明顯"}, s: [["ding", 0.4]] },
    { c: "但若篩得太乾淨<br><span class=\"acc\">沒調細研磨配合</span>", a: {"fx": "stamp", "t": "切忌全篩光"}, s: [["stamp", 0.45]] },
    { c: "水流太快萃取不足<br><span class=\"acc\">空空的沒層次！</span>", a: {"fx": "compare", "l1": "細粉太多", "a": "塞住變苦澀", "l2": "全篩光", "b": "空洞沒層次"}, s: [["pop", 0.3]] },
    { c: "適量細粉撐起<br><span class=\"acc\">圓潤口感與厚度</span>", a: {"fx": "cup_steam", "t": "圓潤口感＋香氣厚度"}, s: [["cup", 0.3]] },
    { c: "像做菜那一撮鹽<br><span class=\"acc\">太多少都少一味</span>", a: {"fx": "badge", "t": "適量最剛好", "sub": "就像做菜的一小撮鹽"}, s: [["ding", 0.4]] },
    { c: "你手沖會篩粉<br><span class=\"acc\">還是整把直接沖？</span>", a: {"fx": "compare", "l1": "派別一", "a": "仔細篩粉", "l2": "派別二", "b": "整把直接沖"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Ever watched pour-over competitors shake their freshly ground coffee through a flour-like sifter?",
  "Does sifting out all the fine powder really make coffee taste better?",
  "No matter how expensive your grinder is, grinding always creates dust-like particles called \"fines.\"",
  "In pour-over, those fines often act like troublemakers: because they're so tiny,",
  "their huge surface area over-extracts fast, releasing bitterness and tongue-drying astringency.",
  "Worse still, fines sink down and clog the tiny pores of your paper filter,",
  "choking the flow until the drip crawls and ruins the whole cup!",
  "So many baristas sift away excess fines for a cleaner cup with brighter sweetness.",
  "Yet surprisingly, if you sift them out completely without grinding finer to compensate,",
  "water rushes through too fast, leaving an under-extracted, hollow, flat-tasting cup!",
  "It turns out a modest amount of fines builds round body and rich aroma depth —",
  "just like a pinch of salt in cooking: too much ruins the dish, zero feels strangely flat.",
  "Do you sift your grounds for pour-over, or pour the whole batch straight in?"
];
