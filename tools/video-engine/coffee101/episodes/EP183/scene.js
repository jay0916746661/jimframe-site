/* 咖啡101 EP183｜土耳其沙煮咖啡（15 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP183_土耳其沙煮咖啡",
  title: "土耳其沙煮咖啡",
  mood: "cafe_arabic",
  sc: [
    { c: "咖啡壺直接埋進<br><span class=\"acc\">滾燙沙子裡煮？</span>", a: {"fx": "charcoal", "t": "沙子煮咖啡"}, s: [["steam", 0.3]] },
    { c: "沒有明火卻能<br><span class=\"acc\">一直冒泡！</span>", a: {"fx": "cup_steam", "t": "像變魔術一樣"}, s: [["pour", 0.3]] },
    { c: "土耳其街頭<br><span class=\"acc\">沙煮咖啡</span>", a: {"fx": "hanoi_pin", "t": "土耳其 · 沙煮咖啡", "sub": "KUMDA KAHVE"}, s: [["pop", 0.3]] },
    { c: "不是噱頭<br><span class=\"acc\">物理原理超聰明</span>", a: {"fx": "badge", "t": "均勻傳熱", "sub": "沙煮背後的巧思"}, s: [["ding", 0.4]] },
    { c: "導熱極佳銅壺<br><span class=\"acc\">怕明火不均</span>", a: {"fx": "cup_steam", "t": "傳統土耳其銅壺"}, s: [["cup", 0.3]] },
    { c: "明火容易沸騰<br><span class=\"acc\">破壞泡沫變苦</span>", a: {"fx": "stamp", "t": "怕煮出焦苦"}, s: [["stamp", 0.45]] },
    { c: "約 <span class=\"acc\">200 度</span>細沙<br>立體加熱毯", a: {"fx": "badge", "t": "約 200 度", "sub": "細沙立體加熱毯"}, s: [["steam", 0.3]] },
    { c: "均勻包覆壺身<br><span class=\"acc\">溫和穩定傳導</span>", a: {"fx": "cup_steam", "t": "穩定傳導熱能"}, s: [["pour", 0.3]] },
    { c: "控制埋沙深淺<br><span class=\"acc\">精準調火力</span>", a: {"fx": "compare", "l1": "埋深一點", "a": "迅速升溫冒泡", "l2": "拉淺一點", "b": "熱度立刻減緩"}, s: [["pop", 0.3]] },
    { c: "一拉一埋之間<br><span class=\"acc\">掌握起泡節奏</span>", a: {"fx": "pour", "bloom": true, "t": "精準控火"}, s: [["steam", 0.3]] },
    { c: "倒完一杯又冒<br><span class=\"acc\">真的無限續杯？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "細粉與水高溫<br><span class=\"acc\">產生大量泡沫</span>", a: {"fx": "whisk"}, s: [["whisk", 0.3]] },
    { c: "銅壺原本就裝<br><span class=\"acc\">多杯份量</span>", a: {"fx": "cup_steam", "t": "壺內多杯份量"}, s: [["cup", 0.3]] },
    { c: "反覆起泡<span class=\"acc\">三四次</span><br>像無限續杯", a: {"fx": "badge", "t": "反覆起泡三到四次", "sub": "熱沙持續傳熱"}, s: [["ding", 0.4]] },
    { c: "去旅遊會想點<br><span class=\"acc\">沙煮咖啡拍片嗎？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Have you ever seen a coffee pot buried straight into scorching hot sand to brew?",
  "With no open flame, the coffee keeps foaming up as if it never runs out!",
  "This eye-catching Turkish street method is called sand coffee — Kumda Kahve.",
  "Many think the sand is just a gimmick, yet the physics behind it is super clever!",
  "Traditional Turkish coffee uses fast-conducting copper pots, which over an uneven flame",
  "can boil too violently, ruining the foam and scorching the flavor.",
  "Burying the pot in fine sand heated to around 200°C works like a 3D heating blanket,",
  "wrapping the base and sides evenly for gentle, steady heat transfer.",
  "Even better, the maker controls the heat simply by how deep the pot sits in the sand:",
  "bury it deeper to boil and foam quickly; lift it shallower to slow the heat right down.",
  "As for those viral videos where another cup foams right back up after pouring,",
  "fine coffee grounds and water naturally create thick, abundant foam at high heat,",
  "and the copper pot already holds several servings inside.",
  "Steady heat from the sand lets it foam up three or four times, looking like endless refills.",
  "Would you order a sand coffee on your travels and film it? Tell me in the comments!"
];
