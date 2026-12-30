/* 咖啡101 EP222｜喝完咖啡還是想睡的大腦疲勞開關（16 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP222_喝咖啡還想睡大腦開關",
  title: "喝完咖啡還是想睡的大腦疲勞開關",
  mood: "cafe_bossa",
  sc: [
    { c: "明明剛灌一大杯<br><span class=\"acc\">黑咖啡……</span>", a: {"fx": "cup_steam", "t": "剛喝完一大杯黑咖啡"}, s: [["cup", 0.3]] },
    { c: "不到半小時眼皮<br><span class=\"acc\">照樣重到想睡？</span>", a: {"fx": "clock_c", "t": "不到半小時還是想睡"}, s: [["clock", 0.3]] },
    { c: "別怪店偷工減料<br><span class=\"acc\">大腦玩躲貓貓！</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "先認識大腦裡<br><span class=\"acc\">一種物質「腺苷」</span>", a: {"fx": "badge", "t": "腺苷", "sub": "大腦累積的疲勞訊號"}, s: [["ding", 0.4]] },
    { c: "起床後大腦運作<br><span class=\"acc\">不斷累積腺苷</span>", a: {"fx": "clock_c", "t": "白天持續累積腺苷"}, s: [["tick", 0.3]] },
    { c: "卡進大腦接收器<br><span class=\"acc\">按下疲勞開關！</span>", a: {"fx": "stamp", "t": "按下疲勞開關"}, s: [["stamp", 0.45]] },
    { c: "咖啡因之所以提神<br><span class=\"acc\">長得跟腺苷很像！</span>", a: {"fx": "compare", "l1": "疲勞訊號", "a": "腺苷", "l2": "搶位高手", "b": "咖啡因"}, s: [["ding", 0.4]] },
    { c: "搶先佔據接收器<br><span class=\"acc\">暫時感覺不到累</span>", a: {"fx": "badge", "t": "搶先佔位", "sub": "把腺苷擋在門外"}, s: [["pop", 0.3]] },
    { c: "只是蓋住疲勞感<br><span class=\"acc\">沒把腺苷消滅！</span>", a: {"fx": "stamp", "t": "沒有消滅疲勞"}, s: [["stamp", 0.45]] },
    { c: "長期天天喝好幾杯<br><span class=\"acc\">長出更多接收器！</span>", a: {"fx": "beans", "t": "大腦長出更多接收器"}, s: [["pop", 0.3]] },
    { c: "一杯根本不夠塞<br><span class=\"acc\">咖啡因耐受性</span>", a: {"fx": "badge", "t": "咖啡因耐受性", "sub": "開關變多・一杯塞不滿"}, s: [["buzz", 0.3]] },
    { c: "嚴重熬夜睡眠債<br><span class=\"acc\">早被海量腺苷塞爆</span>", a: {"fx": "stamp", "t": "龐大睡眠債"}, s: [["stamp", 0.45]] },
    { c: "藥效一退疲勞感<br><span class=\"acc\">還會加倍反撲！</span>", a: {"fx": "compare", "l1": "硬撐提神", "a": "擋不住睡意", "l2": "咖啡因一退", "b": "疲勞加倍反撲"}, s: [["buzz", 0.3]] },
    { c: "找回提神魔力：<br><span class=\"acc\">安排戒咖啡假期</span>", a: {"fx": "badge", "t": "戒咖啡假期", "sub": "偶爾休息幾天最有效"}, s: [["ding", 0.4]] },
    { c: "讓接收器慢慢<br><span class=\"acc\">恢復正常數量！</span>", a: {"fx": "cup_steam", "t": "重啟提神魔力"}, s: [["cup", 0.3]] },
    { c: "有過喝完咖啡<br><span class=\"acc\">反而更想睡嗎？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Ever chugged a big cup of black coffee,",
  "only to feel your eyelids drooping with sleep less than half an hour later?",
  "Don't blame the café for weak beans — your brain is playing hide-and-seek!",
  "To understand why, meet a brain chemical called \"adenosine.\"",
  "From the moment you wake up, your working brain steadily builds up adenosine;",
  "when it docks into brain receptors, it flips your \"fatigue switch\" to say it's bedtime.",
  "Caffeine keeps you awake because its shape closely mimics adenosine!",
  "It races in to occupy those receptors, blocking adenosine out so you temporarily feel alert.",
  "Yet caffeine only masks tiredness — it never actually clears adenosine away!",
  "Drink several cups daily for a long stretch, and your brain grows even more adenosine receptors;",
  "suddenly one cup can't plug all the switches — that's \"caffeine tolerance.\"",
  "Stack severe late nights and heavy sleep debt on top, and your brain is flooded with adenosine:",
  "even caffeine can't hold back the wave, and when it wears off, fatigue crashes back twice as hard!",
  "The best way to restore caffeine's magic? Take a short \"coffee holiday\" for a few days",
  "so your brain's receptors gradually reset back to normal.",
  "Have you ever felt even sleepier right after drinking coffee?"
];
