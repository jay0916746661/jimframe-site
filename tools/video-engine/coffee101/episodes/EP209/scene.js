/* 咖啡101 EP209｜濃縮咖啡杯為何又厚又圓還烤熱（15 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP209_濃縮杯又厚又圓秘密",
  title: "濃縮咖啡杯為何又厚又圓還烤熱",
  mood: "cafe_waltz",
  sc: [
    { c: "咖啡廳裝濃縮的<br><span class=\"acc\">可愛小杯子</span>", a: {"fx": "cup_steam", "t": "義式濃縮杯"}, s: [["cup", 0.3]] },
    { c: "厚得像裝甲車<br><span class=\"acc\">永遠倒扣機頂？</span>", a: {"fx": "badge", "t": "又厚又圓・倒扣烤熱", "sub": "不只是為了耐摔"}, s: [["pop", 0.3]] },
    { c: "每個細節都是救<br><span class=\"acc\">這 30 毫升濃縮！</span>", a: {"fx": "count", "to": 30, "u": "毫升 · 珍貴濃縮咖啡"}, s: [["ding", 0.8]] },
    { c: "為何杯壁超厚<br><span class=\"acc\">還要先「溫杯」？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "濃縮咖啡的份量<br><span class=\"acc\">實在太小了</span>", a: {"fx": "cup_steam", "t": "份量小、散熱超快"}, s: [["cup", 0.3]] },
    { c: "倒進冰冷薄杯<br><span class=\"acc\">幾秒鐘熱量吸光</span>", a: {"fx": "stamp", "t": "幾秒就降溫"}, s: [["stamp", 0.45]] },
    { c: "油脂消散、香氣弱<br><span class=\"acc\">酸感變得超突出</span>", a: {"fx": "compare", "l1": "冷薄杯", "a": "失溫・香氣散", "l2": "厚溫杯", "b": "鎖住最佳溫度"}, s: [["pop", 0.3]] },
    { c: "厚陶瓷＋事先溫熱<br><span class=\"acc\">超強保溫力！</span>", a: {"fx": "cup_steam", "t": "鎖住最佳品嚐溫度"}, s: [["steam", 0.3]] },
    { c: "再來看看它的<br><span class=\"acc\">杯底設計！</span>", a: {"fx": "badge", "t": "圓弧杯底", "sub": "蛋形或鬱金香形"}, s: [["ding", 0.4]] },
    { c: "內部底部做成<br><span class=\"acc\">蛋形或鬱金香形</span>", a: {"fx": "eggcoffee", "t": "圓滑弧度內部杯底"}, s: [["pop", 0.3]] },
    { c: "咖啡液順著圓滑<br><span class=\"acc\">杯壁緩緩滑落</span>", a: {"fx": "pour", "t": "順著杯壁溫柔滑落"}, s: [["pour", 0.3]] },
    { c: "不衝破表面珍貴<br><span class=\"acc\">金黃油脂 Crema</span>", a: {"fx": "badge", "t": "保護 Crema", "sub": "金黃色油脂完整不破"}, s: [["shimmer", 0.4]] },
    { c: "讓油脂更完整<br><span class=\"acc\">香氣直衝鼻子！</span>", a: {"fx": "cup_steam", "t": "香氣往上集中"}, s: [["steam", 0.3]] },
    { c: "小小一個咖啡杯<br><span class=\"acc\">滿滿物理巧思！</span>", a: {"fx": "badge", "t": "保溫 × 聚香", "sub": "濃縮杯的物理巧思"}, s: [["ding", 0.4]] },
    { c: "你家裡有沒有<br><span class=\"acc\">專屬順口咖啡杯？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Ever noticed those tiny cups used for espresso at coffee shops —",
  "walls thick as armor, rounded inside, and always stacked upside-down atop the machine?",
  "It's not to survive drops — every detail exists to rescue that tiny 30 ml shot!",
  "First, why make the walls so thick and pre-warm them on top of the espresso machine?",
  "Because an espresso shot is so small,",
  "pouring it into a cold, thin cup steals its heat in just a few seconds.",
  "As it cools abruptly, crema fades, roasty aromas weaken, and sourness jumps out.",
  "Thick ceramic plus pre-warming delivers strong heat retention, locking in peak temperature.",
  "Now look inside at the bottom of the cup!",
  "Pro espresso cups curve inside like an egg or a tulip.",
  "As espresso streams from the portafilter, it glides smoothly down the curved walls,",
  "avoiding a harsh splash that would break the precious golden layer of crema,",
  "keeping the crema intact while funneling aromas straight up to your nose.",
  "So much clever physics packed into one tiny cup!",
  "Do you have a favorite go-to coffee mug at home that just makes coffee taste better?"
];
