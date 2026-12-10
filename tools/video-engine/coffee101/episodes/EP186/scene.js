/* 咖啡101 EP186｜日本老派法蘭絨手沖（13 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP186_日本法蘭絨手沖",
  title: "日本老派法蘭絨手沖",
  mood: "cafe_acoustic",
  sc: [
    { c: "去過日本的<br><span class=\"acc\">老派喫茶店嗎？</span>", a: {"fx": "coffeeshop", "t": "日本老派喫茶店"}, s: [["shopbell", 0.3]] },
    { c: "不用濾紙用布<br><span class=\"acc\">有什麼魔力？</span>", a: {"fx": "pour", "t": "毛茸茸的布沖咖啡"}, s: [["pour", 0.3]] },
    { c: "法蘭絨濾布<br><span class=\"acc\">Nel Drip</span>", a: {"fx": "badge", "t": "Nel Drip", "sub": "日本老派手沖經典"}, s: [["ding", 0.4]] },
    { c: "寧願麻煩也用布<br><span class=\"acc\">不用濾紙？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "關鍵在於油脂<br><span class=\"acc\">與細粉的平衡！</span>", a: {"fx": "compare", "l1": "保留", "a": "咖啡油脂", "l2": "攔截", "b": "討厭細粉"}, s: [["ding", 0.4]] },
    { c: "濾紙纖維細密<br><span class=\"acc\">清爽乾淨明亮</span>", a: {"fx": "badge", "t": "紙濾紙", "sub": "攔截油脂・乾淨明亮"}, s: [["page", 0.3]] },
    { c: "金屬濾網孔大<br><span class=\"acc\">濃郁但有渣</span>", a: {"fx": "badge", "t": "金屬濾網", "sub": "油脂細粉全掉進杯"}, s: [["clang", 0.3]] },
    { c: "法蘭絨濾布<br><span class=\"acc\">黃金交叉點！</span>", a: {"fx": "stamp", "t": "黃金交叉點"}, s: [["stamp", 0.45]] },
    { c: "起毛棉布結構<br><span class=\"acc\">擋細粉放油脂</span>", a: {"fx": "pour", "bloom": true, "t": "留住珍貴油脂"}, s: [["pour", 0.3]] },
    { c: "像絲綢般滑順<br><span class=\"acc\">厚實奶油口感</span>", a: {"fx": "cup_steam", "t": "絲綢滑順奶油感"}, s: [["cup", 0.3]] },
    { c: "超麻煩的缺點：<br><span class=\"acc\">不能用洗碗精</span>", a: {"fx": "stamp", "t": "禁用洗碗精"}, s: [["stamp", 0.45]] },
    { c: "泡水放冰箱保存<br><span class=\"acc\">防發霉油耗味</span>", a: {"fx": "badge", "t": "泡水冷藏保存", "sub": "防止發霉與油耗味"}, s: [["pop", 0.3]] },
    { c: "願意為這口滑順<br><span class=\"acc\">每天伺候濾布嗎？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Have you ever visited an old-school kissaten coffeehouse in Japan?",
  "Master brewers there skip paper filters and brew through a fuzzy cloth — what's the magic?",
  "It's called a flannel cloth filter, or \"Nel Drip\" — an icon of classic Japanese pour-over.",
  "Why go through all that extra trouble to use cloth instead of paper?",
  "It all comes down to balancing coffee oils and fine sediment!",
  "Paper filters have tight fibers that trap most oils, giving a clean, bright cup;",
  "metal meshes have wide pores that let oils and fines through — rich, yet gritty at the bottom.",
  "Flannel cloth hits the exact sweet spot right between the two!",
  "Its brushed cotton weave blocks gritty fines while letting precious coffee oils pass through.",
  "The result combines paper-like clarity with a silky, velvety, creamy mouthfeel.",
  "There is one fussy catch: never wash it with dish soap,",
  "and store it submerged in water in the fridge so it won't mold or turn rancid.",
  "Would you baby a cloth filter every day just for that silky sip?"
];
