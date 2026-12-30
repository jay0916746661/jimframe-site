/* 咖啡101 EP215｜蒸氣棒打完奶泡為何一定要噴一下（14 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP215_蒸氣棒排氣Purge衛生",
  title: "蒸氣棒打完奶泡為何一定要噴一下",
  mood: "cafe_bossa",
  sc: [
    { c: "咖啡廳吧台傳出<br><span class=\"acc\">「嘶～」超大噴氣聲？</span>", a: {"fx": "bubble", "t": "嘶——！"}, s: [["steam", 0.3]] },
    { c: "不是在耍帥！<br><span class=\"acc\">忘記做可能超噁心</span>", a: {"fx": "stamp", "t": "守護衛生關鍵"}, s: [["stamp", 0.45]] },
    { c: "行話叫做「排氣」<br><span class=\"acc\">Purge 前後都要噴</span>", a: {"fx": "badge", "t": "排氣 Purge", "sub": "打奶泡前、後都要做"}, s: [["steam", 0.3]] },
    { c: "打之前噴：排出<br><span class=\"acc\">管線凝結水珠</span>", a: {"fx": "pour", "t": "先噴掉管內冷凝水"}, s: [["steam", 0.3]] },
    { c: "沒先噴直接打奶<br><span class=\"acc\">奶泡變稀口感水</span>", a: {"fx": "compare", "l1": "先排氣", "a": "綿密奶泡", "l2": "忘了噴", "b": "熱水稀釋變水"}, s: [["pop", 0.3]] },
    { c: "更關鍵是打完後<br><span class=\"acc\">那一下「嘶～」！</span>", a: {"fx": "bubble", "t": "打完立刻再嘶一下"}, s: [["steam", 0.3]] },
    { c: "關開關抽出鋼杯<br><span class=\"acc\">那關鍵的一瞬間</span>", a: {"fx": "pressure", "t": "管內壓力驟降冷卻", "ang": 45}, s: [["pop", 0.3]] },
    { c: "微小負壓容易把<br><span class=\"acc\">牛奶「倒吸」進去！</span>", a: {"fx": "stamp", "t": "牛奶倒吸進管"}, s: [["stamp", 0.45]] },
    { c: "立刻高溫噴出<br><span class=\"acc\">再用乾淨濕布擦！</span>", a: {"fx": "badge", "t": "先高溫噴・再濕布擦", "sub": "標準清潔動作"}, s: [["steam", 0.3]] },
    { c: "否則牛奶在熱管<br><span class=\"acc\">乾掉結塊發臭！</span>", a: {"fx": "stamp", "t": "結塊發臭變質"}, s: [["buzz", 0.3]] },
    { c: "想像下一杯蒸氣<br><span class=\"acc\">經過奶垢噴進杯……</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "這聲「嘶～」是<br><span class=\"acc\">衛生與品質標準！</span>", a: {"fx": "truefalse", "l1": "以為", "a": "吧台耍帥", "l2": "其實", "b": "守護衛生品質"}, s: [["ding", 0.4]] },
    { c: "下次聽到記得<br><span class=\"acc\">幫咖啡師加個分！</span>", a: {"fx": "cup_steam", "t": "專業加分！"}, s: [["cup", 0.3]] },
    { c: "去咖啡廳會特別<br><span class=\"acc\">觀察製作細節嗎？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "At a café bar, have you ever heard that loud \"PSSSSSH!\" blast of steam when ordering a latte?",
  "Baristas aren't showing off — if they skip this step, your latte could get seriously gross!",
  "In barista lingo it's called \"purging,\" and you must do it both before and after steaming milk.",
  "Purging beforehand blows out condensed water trapped inside the steam wand;",
  "skip it, and you blast hot water straight into your milk, leaving thin, watery foam.",
  "Even more crucial is that sharp \"pssssh!\" right after steaming!",
  "The moment the steam valve closes and the wand leaves the pitcher,",
  "cooling pressure inside creates slight suction that can draw milk back up inside the tip.",
  "Without an immediate blast of hot steam and a wipe with a clean damp cloth,",
  "that milk dries, cakes, and sours inside the hot, dark metal pipe!",
  "Imagine the next latte's steam blasting right through stale milk crust into your cup — yikes!",
  "So that loud hiss is a pro barista's essential habit for hygiene and quality.",
  "Next time you hear it, give the barista quiet bonus points!",
  "Do you love watching the little details as baristas make your coffee?"
];
