/* 咖啡101 EP177｜為什麼要現磨現沖（13 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP177_咖啡粉15分鐘走味",
  title: "為什麼要現磨現沖",
  mood: "cafe_acoustic",
  sc: [
    { c: "買咖啡豆<br><span class=\"acc\">請店員先磨？</span>", a: {"fx": "grinder", "t": "先磨成粉好嗎？"}, s: [["cup", 0.3]] },
    { c: "可能浪費<br><span class=\"acc\">一半的香氣！</span>", a: {"fx": "stamp", "t": "香氣流失"}, s: [["stamp", 0.5]] },
    { c: "磨好 <span class=\"acc\">15 分鐘</span><br>就死掉了？", a: {"fx": "clock_c", "t": "15 分鐘口訣"}, s: [["clock", 0.3]] },
    { c: "背後其實有<br><span class=\"acc\">科學道理</span>", a: {"fx": "beans", "t": "香氣怎麼跑掉的？"}, s: [["pop", 0.3]] },
    { c: "完整咖啡豆<br><span class=\"acc\">香氣保險箱</span>", a: {"fx": "beans", "t": "微型香氣保險箱", "sub": "鎖住幾百種芳香物質"}, s: [["ding", 0.4]] },
    { c: "磨成粉後<br><span class=\"acc\">表面積暴增</span>", a: {"fx": "grinder", "t": "接觸空氣暴增數十倍"}, s: [["whoosh", 0.4]] },
    { c: "微小氣孔<br><span class=\"acc\">全部被打開！</span>", a: {"fx": "beans", "t": "氣孔全面打開"}, s: [["pop", 0.3]] },
    { c: "第一：花果香<br><span class=\"acc\">極易揮發</span>", a: {"fx": "cup_steam", "t": "花香與果香"}, s: [["steam", 0.2]] },
    { c: "一磨開就<br><span class=\"acc\">加速飄散</span>", a: {"fx": "grinder", "t": "香氣迅速飄散"}, s: [["wind", 0.2]] },
    { c: "第二：氧氣入侵<br><span class=\"acc\">油脂氧化</span>", a: {"fx": "compare", "l1": "放上一天", "a": "流失大半", "l2": "氧氣入侵", "b": "油脂氧化"}, s: [["pop", 0.3]] },
    { c: "不是不能喝<br><span class=\"acc\">精華已流失</span>", a: {"fx": "badge", "t": "現磨現沖", "sub": "留住最精華香氣"}, s: [["ding", 0.4]] },
    { c: "你買咖啡豆<br><span class=\"acc\">還是咖啡粉？</span>", a: {"fx": "compare", "l1": "自己磨", "a": "整包咖啡豆", "l2": "圖方便", "b": "預磨咖啡粉"}, s: [["pop", 0.3]] },
    { c: "留言告訴我<br><span class=\"acc\">你的習慣！</span>", a: {"fx": "question"}, s: [["pop", 0.2]] }
  ]
};

window.EP_EN = [
  "When buying coffee beans, do you say yes when the clerk offers to grind them?",
  "Careful — that could waste half the aroma before you even brew!",
  "Pour-over fans often hear: \"Ground coffee dies 15 minutes after grinding!\"",
  "It sounds dramatic — more of a reminder than a strict rule — yet it has real science behind it.",
  "A whole coffee bean is like a tiny vault locking hundreds of aroma compounds inside.",
  "Once ground, the surface area exposed to air jumps tenfold to dozens of times over.",
  "All the tiny pores holding those aromas are suddenly opened up!",
  "Two things happen: first, the most delicate floral and fruity notes",
  "are highly volatile and immediately begin escaping into the air.",
  "After a day, much is gone; second, oxygen rushes in and oxidizes the oils into stale, papery notes.",
  "Pre-ground coffee is still drinkable, but its finest aroma fades before you even open the bag.",
  "Do you buy whole beans to grind at home, or pre-ground coffee for convenience?",
  "Tell me in the comments!"
];
