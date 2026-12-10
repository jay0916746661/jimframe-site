/* 咖啡101 EP181｜為什麼義大利人站著喝咖啡（11 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP181_義大利站著喝咖啡",
  title: "為什麼義大利人站著喝咖啡",
  mood: "cafe_waltz",
  sc: [
    { c: "去義大利咖啡館<br><span class=\"acc\">別急著找位子！</span>", a: {"fx": "hanoi_pin", "t": "義大利咖啡館", "sub": "ITALY"}, s: [["shopbell", 0.3]] },
    { c: "坐下 vs 站著<br><span class=\"acc\">價格差好幾倍</span>", a: {"fx": "compare", "l1": "站著喝", "a": "平價日常", "l2": "坐下來", "b": "差好幾倍"}, s: [["coins", 0.4]] },
    { c: "傳統咖啡館<br><span class=\"acc\">全擠在吧台前</span>", a: {"fx": "coffeeshop", "t": "義大利傳統吧台"}, s: [["crowd", 0.2]] },
    { c: "結帳、三口喝完<br><span class=\"acc\">不到三分鐘</span>", a: {"fx": "clock_c", "t": "不到三分鐘"}, s: [["cup", 0.4]] },
    { c: "義大利咖啡館<br><span class=\"acc\">兩種價目表！</span>", a: {"fx": "badge", "t": "兩種價目表", "sub": "不是趕時間"}, s: [["ding", 0.4]] },
    { c: "吧台 Al banco<br><span class=\"acc\">一歐元多</span>", a: {"fx": "compare", "l1": "吧台 Al banco", "a": "約一歐元多", "l2": "座位區", "b": "另計服務費"}, s: [["coins", 0.3]] },
    { c: "服務生端過來<br><span class=\"acc\">多一筆桌費</span>", a: {"fx": "stamp", "t": "桌費＋服務費"}, s: [["stamp", 0.45]] },
    { c: "價格瞬間翻倍<br><span class=\"acc\">觀光區三四倍</span>", a: {"fx": "badge", "t": "貴三、四倍", "sub": "觀光區常見價差"}, s: [["coins", 0.4]] },
    { c: "站著喝就像喝水<br><span class=\"acc\">日常補給</span>", a: {"fx": "cup_steam", "t": "快狠準的日常補給"}, s: [["cup", 0.3]] },
    { c: "坐下來是買<br><span class=\"acc\">空間跟悠閒</span>", a: {"fx": "compare", "l1": "站著喝", "a": "快狠準省錢", "l2": "坐下來", "b": "買空間悠閒"}, s: [["pop", 0.3]] },
    { c: "站著省錢<br><span class=\"acc\">還是坐下拍美照？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "When visiting Italy, don't rush to grab a table at a café!",
  "Because sitting down versus standing at the bar can cost several times more!",
  "In a traditional Italian café, you'll see everyone crowded right up at the counter:",
  "pay first, grab a receipt, down an espresso in three sips, and leave — under three minutes.",
  "They aren't in a hurry; Italian cafés simply have two different price lists!",
  "Standing at the bar (Al banco), an espresso may cost just over one euro, while sitting down",
  "with table service adds a seating or service charge to your bill.",
  "The price doubles instantly — and in tourist spots, it can be three or four times higher!",
  "To Italians, standing for coffee is a daily recharge, almost like drinking water.",
  "Fast and affordable — whereas sitting down means paying for the space and relaxed service.",
  "In Italy, would you stand like a local to save money, or sit down for photos? Tell me below!"
];
