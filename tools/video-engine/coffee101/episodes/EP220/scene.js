/* 咖啡101 EP220｜為什麼咖啡廳濃縮直接給雙份（12 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP220_濃縮為何直接給雙份",
  title: "為什麼咖啡廳濃縮直接給雙份",
  mood: "cafe_waltz",
  sc: [
    { c: "以前點咖啡常聽<br><span class=\"acc\">Single 與 Double</span>", a: {"fx": "compare", "l1": "單份", "a": "Single", "l2": "雙份", "b": "Double"}, s: [["cup", 0.3]] },
    { c: "現在精品咖啡廳<br><span class=\"acc\">直接給你雙份！</span>", a: {"fx": "badge", "t": "直接 Double！", "sub": "精品咖啡廳新標準"}, s: [["ding", 0.4]] },
    { c: "不是老闆特別佛心<br><span class=\"acc\">單份超難沖好喝！</span>", a: {"fx": "stamp", "t": "單份極難萃取"}, s: [["stamp", 0.45]] },
    { c: "Double 雙份濾杯<br><span class=\"acc\">底部平坦寬敞圓柱</span>", a: {"fx": "badge", "t": "雙份圓柱濾杯", "sub": "粉餅阻力均勻平衡"}, s: [["ding", 0.4]] },
    { c: "高壓熱水阻力均勻<br><span class=\"acc\">容易萃出平衡好喝</span>", a: {"fx": "pressure", "t": "阻力均勻・穩定好喝", "ang": 110}, s: [["pour", 0.3]] },
    { c: "單份濾杯下面縮成<br><span class=\"acc\">「漏斗狀」凹槽！</span>", a: {"fx": "compare", "l1": "Double 濾杯", "a": "平坦圓柱", "l2": "Single 濾杯", "b": "漏斗狀凹槽"}, s: [["pop", 0.3]] },
    { c: "中間厚、旁邊薄<br><span class=\"acc\">填壓邊邊易卡死</span>", a: {"fx": "stamp", "t": "填壓不均勻"}, s: [["buzz", 0.3]] },
    { c: "各處流速不同步<br><span class=\"acc\">喝起來又酸又澀！</span>", a: {"fx": "cup_steam", "t": "容易萃取不均"}, s: [["cup", 0.3]] },
    { c: "拿鐵杯越做越大<br><span class=\"acc\">單份像咖啡牛奶水</span>", a: {"fx": "frappe", "t": "大杯拿鐵配單份太淡"}, s: [["pop", 0.3]] },
    { c: "統一用雙份做標準<br><span class=\"acc\">出杯穩定更好喝</span>", a: {"fx": "badge", "t": "雙份標準化", "sub": "穩定・好喝・高效率"}, s: [["ding", 0.4]] },
    { c: "省去一直換把手<br><span class=\"acc\">重調磨豆機刻度！</span>", a: {"fx": "grinder", "t": "不用反覆重調刻度"}, s: [["whoosh", 0.3]] },
    { c: "拿鐵你愛咖啡重<br><span class=\"acc\">雙份還是溫和單份？</span>", a: {"fx": "compare", "l1": "濃郁派", "a": "Double 雙份", "l2": "溫和派", "b": "Single 單份"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Ordering lattes or Americanos used to mean choosing between \"Single\" and \"Double\" shots —",
  "yet notice how modern specialty cafés simply give you a Double shot by default?",
  "It's not just generosity — single shots are notoriously hard to brew well!",
  "Look at the espresso basket shape: a Double basket is a wide, flat-bottomed cylinder,",
  "giving even resistance under high pressure so baristas easily pull sweet, balanced shots.",
  "A Single basket has to fit the same portafilter, so it tapers into a steep funnel-shaped well!",
  "That leaves the coffee puck thick in the middle and thin at the edges, making even tamping tough;",
  "water flows unevenly across the bed, easily producing sour, astringent shots!",
  "Plus modern latte cups keep getting larger — one single shot tastes like faint coffee milk.",
  "So specialty cafés standardized on Double baskets for consistently tastier shots,",
  "saving baristas from constantly swapping portafilters and re-dialing grinders!",
  "In your latte, do you prefer a bold Double or a milder Single shot?"
];
