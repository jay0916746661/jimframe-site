/* 咖啡101 EP191｜濾杯內壁紋路不是裝飾（13 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP191_手沖濾杯紋路肋骨",
  title: "濾杯內壁紋路不是裝飾",
  mood: "cafe_acoustic",
  sc: [
    { c: "仔細看過手沖<br><span class=\"acc\">濾杯內壁嗎？</span>", a: {"fx": "pour", "t": "濾杯裡的紋路"}, s: [["pour", 0.3]] },
    { c: "一條條凸起紋路<br><span class=\"acc\">以為只是好看？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "控制流速風味的<br><span class=\"acc\">關鍵機關！</span>", a: {"fx": "stamp", "t": "關鍵機關"}, s: [["stamp", 0.45]] },
    { c: "在咖啡界叫作<br><span class=\"acc\">「肋骨」Ribs</span>", a: {"fx": "badge", "t": "肋骨 Ribs", "sub": "濾杯內壁凸起紋路"}, s: [["ding", 0.4]] },
    { c: "如果內壁光滑<br><span class=\"acc\">沒有支撐空間</span>", a: {"fx": "compare", "l1": "光滑內壁", "a": "濾紙貼死", "l2": "有肋骨", "b": "撐出縫隙"}, s: [["pop", 0.3]] },
    { c: "濕濾紙緊緊貼住<br><span class=\"acc\">杯壁與出水口</span>", a: {"fx": "stamp", "t": "貼死阻礙排水"}, s: [["buzz", 0.3]] },
    { c: "排氣變難、變慢<br><span class=\"acc\">容易泡出苦澀</span>", a: {"fx": "clock_c", "t": "拉長萃取易苦澀"}, s: [["clock", 0.3]] },
    { c: "撐出細小縫隙<br><span class=\"acc\">排氣排水通道</span>", a: {"fx": "pour", "bloom": true, "t": "專屬排氣排水道"}, s: [["pour", 0.3]] },
    { c: "空氣順暢排出<br><span class=\"acc\">咖啡穩定流下！</span>", a: {"fx": "cup_steam", "t": "水流順暢穩定"}, s: [["cup", 0.3]] },
    { c: "肋骨越長越深<br><span class=\"acc\">排水越快</span>", a: {"fx": "compare", "l1": "肋骨長又深", "a": "排水快・清爽", "l2": "肋骨短又淺", "b": "流速慢・厚實"}, s: [["ding", 0.5]] },
    { c: "清爽明亮 vs<br><span class=\"acc\">厚實濃郁</span>", a: {"fx": "cup_steam", "t": "肋骨直接影響風味"}, s: [["cup", 0.3]] },
    { c: "下次買濾杯<br><span class=\"acc\">記得先摸肋骨！</span>", a: {"fx": "badge", "t": "先摸摸看肋骨", "sub": "挑對你愛的風味"}, s: [["pop", 0.3]] },
    { c: "你家濾杯是哪種<br><span class=\"acc\">紋路設計？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Have you ever looked closely inside a pour-over coffee dripper?",
  "Those raised ridges along the walls — many assume they're just decorative,",
  "yet they're actually a key mechanism controlling flow rate and flavor!",
  "In the coffee world, those raised lines are called \"ribs.\"",
  "Imagine if the inside of a dripper were completely smooth with no support at the base:",
  "wet filter paper would cling tightly to the walls and drainage hole,",
  "trapping air and slowing the flow, which stretches extraction and risks bitterness.",
  "Ribs create tiny gaps between filter and dripper, forming dedicated channels for air and water.",
  "Once air escapes smoothly, coffee flows out at a steady pace!",
  "Even cooler, rib design shapes taste: longer, deeper ribs drain faster",
  "for a cleaner, brighter cup; shorter, shallower ribs slow the flow for a richer, fuller body.",
  "Next time you shop for a dripper, feel the ribs inside first!",
  "What kind of rib pattern does your dripper at home have?"
];
