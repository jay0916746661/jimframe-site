/* 咖啡101 EP176｜為什麼會有咖啡口臭（13 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP176_咖啡口臭原因",
  title: "為什麼會有咖啡口臭",
  mood: "cafe_bossa",
  sc: [
    { c: "喝完咖啡<br><span class=\"acc\">嘴巴有怪味？</span>", a: {"fx": "cup_steam", "t": "口氣怪怪的？"}, s: [["cup", 0.3]] },
    { c: "罪魁禍首<br><span class=\"acc\">不只是咖啡！</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "喝完拿鐵<br><span class=\"acc\">咖啡口臭</span>", a: {"fx": "badge", "t": "咖啡口臭", "sub": "喝完沒多久就出現"}, s: [["pop", 0.4]] },
    { c: "為何喝咖啡<br><span class=\"acc\">特別有口氣？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "原因一：<br><span class=\"acc\">硫磺味化合物</span>", a: {"fx": "beans", "t": "芳香化合物殘留舌苔"}, s: [["pop", 0.3]] },
    { c: "原因二更關鍵：<br><span class=\"acc\">嘴巴變乾了！</span>", a: {"fx": "stamp", "t": "嘴巴變乾"}, s: [["stamp", 0.5]] },
    { c: "用咖啡取代喝水<br><span class=\"acc\">口腔乾澀</span>", a: {"fx": "compare", "l1": "喝咖啡", "a": "口腔乾澀", "l2": "少喝水", "b": "缺乏咀嚼"}, s: [["cup", 0.3]] },
    { c: "口水是天然<br><span class=\"acc\">清潔劑</span>", a: {"fx": "badge", "t": "口水清潔力", "sub": "沖走口腔細菌"}, s: [["ding", 0.4]] },
    { c: "沖洗力下降<br><span class=\"acc\">細菌狂歡</span>", a: {"fx": "bubble", "t": "怪味出來了！"}, s: [["pop", 0.4]] },
    { c: "牛奶加糖拿鐵<br><span class=\"acc\">細菌自助餐</span>", a: {"fx": "compare", "l1": "牛奶", "a": "乳製品", "l2": "加糖", "b": "細菌最愛"}, s: [["pop", 0.4]] },
    { c: "喝完咖啡<br><span class=\"acc\">馬上喝白開水</span>", a: {"fx": "pour", "t": "喝幾口水漱口"}, s: [["pour", 0.3]] },
    { c: "無糖口香糖<br><span class=\"acc\">刺激口水分泌</span>", a: {"fx": "badge", "t": "無糖口香糖", "sub": "幫助分泌口水"}, s: [["ding", 0.4]] },
    { c: "喝完咖啡你會<br><span class=\"acc\">馬上喝水嗎？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Ever notice a strange taste or odor in your mouth right after drinking coffee?",
  "The real culprit isn't just the coffee itself!",
  "Many people notice off breath soon after a morning latte — often called \"coffee breath.\"",
  "Why does coffee make bad breath so noticeable?",
  "First, coffee naturally contains sulfur-like aroma compounds that linger on the tongue.",
  "The second, bigger reason is simply a dry mouth!",
  "Coffee's astringency dries the mouth, and many people drink it instead of water without chewing.",
  "Saliva is our natural cleanser that washes bacteria away — when it drops,",
  "bacteria in the mouth multiply rapidly, and the odor quickly follows.",
  "A latte with milk and sugar is even worse — dairy and sugar are a feast for bacteria!",
  "The fix is easy: rinse your mouth with plain water right after finishing your coffee.",
  "Or chew sugar-free gum to stimulate saliva, which helps a lot.",
  "Do you drink water right after coffee? Let me know in the comments!"
];
