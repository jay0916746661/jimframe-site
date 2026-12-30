/* 咖啡101 EP201｜看一眼咖啡粉床就知道有沒有沖壞（12 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP201_看咖啡粉床體檢報告",
  title: "看一眼咖啡粉床就知道有沒有沖壞",
  mood: "cafe_acoustic",
  sc: [
    { c: "手沖完別急著<br><span class=\"acc\">丟掉濾紙！</span>", a: {"fx": "stamp", "t": "先等等別丟"}, s: [["stamp", 0.45]] },
    { c: "剩下的咖啡粉床<br><span class=\"acc\">就是體檢報告！</span>", a: {"fx": "badge", "t": "咖啡粉床", "sub": "這杯手沖的體檢報告"}, s: [["ding", 0.4]] },
    { c: "專業咖啡師行話<br><span class=\"acc\">「看粉床」</span>", a: {"fx": "pour", "t": "低頭看一眼咖啡渣"}, s: [["pop", 0.3]] },
    { c: "最理想的粉床：<br><span class=\"acc\">平坦的沙灘</span>", a: {"fx": "badge", "t": "平坦沙灘", "sub": "均勻鋪在濾杯底部"}, s: [["ding", 0.4]] },
    { c: "濾紙壁上不會<br><span class=\"acc\">高掛厚厚粉牆</span>", a: {"fx": "truefalse", "l1": "理想狀態", "a": "底部平坦", "l2": "濾紙周圍", "b": "乾淨無高牆"}, s: [["pop", 0.3]] },
    { c: "水流控制很穩<br><span class=\"acc\">萃取率最平衡</span>", a: {"fx": "cup_steam", "t": "萃取均勻平衡"}, s: [["cup", 0.3]] },
    { c: "中間凹出大洞<br><span class=\"acc\">像火山口一樣！</span>", a: {"fx": "stamp", "t": "變成火山口"}, s: [["buzz", 0.3]] },
    { c: "水柱太猛或繞圈<br><span class=\"acc\">範圍太小了</span>", a: {"fx": "pour", "t": "粉全被沖到邊邊"}, s: [["pour", 0.3]] },
    { c: "中間過萃變苦<br><span class=\"acc\">邊邊沒泡夠變水</span>", a: {"fx": "compare", "l1": "中間過沖", "a": "萃出苦味", "l2": "邊邊沒泡", "b": "又雜又水"}, s: [["pop", 0.3]] },
    { c: "花三秒看粉床<br><span class=\"acc\">發現變火山口</span>", a: {"fx": "clock_c", "t": "花三秒檢查粉床"}, s: [["tick", 0.3]] },
    { c: "注水放柔、繞大<br><span class=\"acc\">尾段輕搖整平</span>", a: {"fx": "pour", "bloom": true, "t": "輕輕畫圓搖晃整平"}, s: [["pour", 0.3]] },
    { c: "你沖完像平地<br><span class=\"acc\">還是火山口？</span>", a: {"fx": "compare", "l1": "狀態一", "a": "平坦沙灘", "l2": "狀態二", "b": "火山口"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Right after making pour-over, do you toss the filter straight into the trash? Wait a second!",
  "The \"coffee bed\" left inside the dripper is actually your brew's health report!",
  "Pro baristas almost always glance down at the grounds afterward — \"reading the coffee bed.\"",
  "An ideal coffee bed looks like a flat, even beach sitting smoothly across the bottom,",
  "without a thick wall of coffee grounds clinging high up the filter walls.",
  "That means your pour stayed steady and hot water extracted every ground evenly.",
  "On the flip side, a deep crater in the middle with high walls of grounds up the sides",
  "means your stream was too forceful or your pouring circle was too tight, blasting grounds outward.",
  "The center gets over-extracted and bitter while the edges stay under-extracted, leaving a muddled cup.",
  "Next time, spend three seconds checking the bed — if you spot a crater,",
  "pour gentler, widen your circles, or give the dripper a quick gentle swirl at the end to level it.",
  "Does your coffee bed usually look like a flat beach or a volcano crater?"
];
