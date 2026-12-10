/* 咖啡101 EP219｜喝完咖啡千萬別馬上刷牙（15 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP219_喝完咖啡別馬上刷牙",
  title: "喝完咖啡千萬別馬上刷牙",
  mood: "cafe_bossa",
  sc: [
    { c: "怕咖啡讓牙變黃<br><span class=\"acc\">喝完立刻刷牙？</span>", a: {"fx": "cup_steam", "t": "喝完馬上衝去刷牙？"}, s: [["cup", 0.3]] },
    { c: "牙醫最怕你這樣<br><span class=\"acc\">恐幫牙齒去角質！</span>", a: {"fx": "stamp", "t": "小心傷牙齒"}, s: [["stamp", 0.45]] },
    { c: "為什麼喝完咖啡<br><span class=\"acc\">不能馬上刷牙？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "關鍵就在於<br><span class=\"acc\">「酸鹼值」！</span>", a: {"fx": "badge", "t": "酸鹼值", "sub": "咖啡屬弱酸性飲料"}, s: [["ding", 0.4]] },
    { c: "弱酸性暫時讓<br><span class=\"acc\">琺瑯質稍微軟化</span>", a: {"fx": "badge", "t": "琺瑯質暫時軟化", "sub": "酸性飲料的影響"}, s: [["pop", 0.3]] },
    { c: "這時立刻沾牙膏<br><span class=\"acc\">用力刷牙……</span>", a: {"fx": "stamp", "t": "立刻刷反而傷牙"}, s: [["buzz", 0.3]] },
    { c: "刷毛摩擦＋研磨劑<br><span class=\"acc\">磨損軟化琺瑯質！</span>", a: {"fx": "compare", "l1": "暫時軟化", "a": "琺瑯質", "l2": "立刻用力刷", "b": "加速磨損"}, s: [["stamp", 0.45]] },
    { c: "牙齒變敏感怕冰<br><span class=\"acc\">琺瑯質變薄</span>", a: {"fx": "badge", "t": "敏感・怕冰怕熱", "sub": "長期磨損的後果"}, s: [["pop", 0.3]] },
    { c: "底層偏黃象牙質<br><span class=\"acc\">透出反而更黃！</span>", a: {"fx": "truefalse", "l1": "原本想", "a": "立刻刷防變黃", "l2": "結果竟", "b": "磨薄反而更黃"}, s: [["buzz", 0.4]] },
    { c: "怕卡咖啡漬<br><span class=\"acc\">到底該怎麼辦？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "先用白開水漱口<br><span class=\"acc\">沖淡酸度與色素</span>", a: {"fx": "pour", "t": "先用白開水漱漱口"}, s: [["pour", 0.3]] },
    { c: "等 <span class=\"acc\">30～60 分鐘</span><br>牙醫學會建議一小時", a: {"fx": "clock_c", "t": "等 30 ～ 60 分鐘"}, s: [["clock", 0.3]] },
    { c: "讓口水自然中和<br><span class=\"acc\">恢復硬度再刷牙</span>", a: {"fx": "badge", "t": "口水天然中和", "sub": "琺瑯質回硬再刷最安全"}, s: [["ding", 0.4]] },
    { c: "下次喝完先喝水<br><span class=\"acc\">別急著拿牙刷囉！</span>", a: {"fx": "cup_steam", "t": "先喝口白開水就好"}, s: [["cup", 0.3]] },
    { c: "喝完咖啡你習慣<br><span class=\"acc\">漱口、刷牙或放飛？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Worried coffee will stain your teeth yellow, so you dash to brush right after your last sip?",
  "Hold on — dentists dread this habit, because it can actually scrub down your enamel!",
  "Why shouldn't you brush right after drinking coffee?",
  "It all comes down to acidity!",
  "Coffee is mildly acidic, which temporarily softens your teeth's tough outer enamel.",
  "If you immediately scrub hard with toothpaste right then,",
  "the bristles and toothpaste abrasives can wear away that softened enamel!",
  "Over time, teeth grow sensitive to hot and cold — and as white enamel thins,",
  "the yellowish dentin underneath shows through, making teeth look even more yellow!",
  "So how do you keep coffee stains away safely?",
  "Right after coffee, rinse with plain water to dilute the acids and pigments,",
  "then wait about 30 to 60 minutes (the ADA recommends a full hour after acidic drinks)",
  "so saliva can neutralize the acid and let enamel harden again before brushing.",
  "Next time, just sip some water first — don't rush for the toothbrush!",
  "After coffee, do you usually rinse, brush, or do nothing at all?"
];
