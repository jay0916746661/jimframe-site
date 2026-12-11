/* 咖啡101 EP221｜混進一顆瑕疵豆就毀掉整杯咖啡（14 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP221_瑕疵豆老鼠屎秘密",
  title: "混進一顆瑕疵豆就毀掉整杯咖啡",
  mood: "cafe_acoustic",
  sc: [
    { c: "精品咖啡豆袋裡<br><span class=\"acc\">顏色特別淺怪豆？</span>", a: {"fx": "beans", "col1": "#E5D7B2", "col2": "#6E4023", "t": "混進怪異淺色豆"}, s: [["pop", 0.3]] },
    { c: "甚至還有被蟲<br><span class=\"acc\">咬過的豆子嗎？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "別想才幾顆沒關係<br><span class=\"acc\">咖啡界老鼠屎！</span>", a: {"fx": "stamp", "t": "超級老鼠屎"}, s: [["stamp", 0.45]] },
    { c: "發育不良或受損<br><span class=\"acc\">統稱「瑕疵豆」</span>", a: {"fx": "badge", "t": "瑕疵豆", "sub": "發育不良或受損豆"}, s: [["pop", 0.3]] },
    { c: "最常見又最頭痛：<br><span class=\"acc\">未熟豆 Quaker</span>", a: {"fx": "beans", "col1": "#E8DBA8", "col2": "#DFC98A", "t": "未熟豆 Quaker"}, s: [["ding", 0.4]] },
    { c: "果實沒長熟就摘<br><span class=\"acc\">缺乏足夠糖分</span>", a: {"fx": "badge", "t": "糖分不足", "sub": "果實尚未成熟即採摘"}, s: [["pop", 0.3]] },
    { c: "進烘豆機難上色<br><span class=\"acc\">看起來白白黃黃</span>", a: {"fx": "compare", "l1": "正常熟豆", "a": "均勻焦糖棕", "l2": "未熟豆", "b": "白白黃黃"}, s: [["pop", 0.3]] },
    { c: "混進幾顆一起磨<br><span class=\"acc\">原本花果香……</span>", a: {"fx": "grinder", "t": "混進手沖一起磨"}, s: [["grinder", 0.3]] },
    { c: "甜感拉低還冒出<br><span class=\"acc\">花生皮、乾紙板味！</span>", a: {"fx": "stamp", "t": "花生皮・乾紙板味"}, s: [["buzz", 0.3]] },
    { c: "更可怕一級瑕疵：<br><span class=\"acc\">發霉豆、全黑豆</span>", a: {"fx": "beans", "col1": "#1E1A18", "col2": "#5A5E4B", "t": "一顆就毀整杯！"}, s: [["stamp", 0.45]] },
    { c: "刺鼻土味腐臭味<br><span class=\"acc\">還恐含黴菌毒素</span>", a: {"fx": "stamp", "t": "恐含黴菌毒素"}, s: [["buzz", 0.3]] },
    { c: "烘豆師烘前後都<br><span class=\"acc\">人工一顆顆挑豆！</span>", a: {"fx": "badge", "t": "手工挑豆", "sub": "守護每一杯乾淨品質"}, s: [["ding", 0.4]] },
    { c: "沖咖啡前花三秒<br><span class=\"acc\">挑掉歪瓜裂棗！</span>", a: {"fx": "clock_c", "t": "沖前花三秒挑豆"}, s: [["tick", 0.3]] },
    { c: "自己沖咖啡時會<br><span class=\"acc\">先挑瑕疵豆嗎？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Ever opened a bag of specialty coffee and spotted a few oddly shaped, pale beans,",
  "or even beans with tiny insect holes?",
  "Don't think \"just a few won't matter\" — some defects are total cup-ruiners!",
  "In specialty coffee, underdeveloped or damaged beans are called \"defect beans.\"",
  "One of the commonest headaches for baristas is the unripe bean, known as a \"Quaker.\"",
  "Picked before the coffee cherry fully ripens, it lacks natural sugars,",
  "so it won't brown properly in the roaster, staying pale, whitish, or yellowish.",
  "Grind just a few Quakers into a floral, fruity pour-over,",
  "and sweetness drops while dry, papery, peanut-skin off-flavors creep in!",
  "Worse still are primary defects like moldy or full-black beans — a single one can wreck a whole cup,",
  "bringing harsh earthy or rotten flavors and even potential mycotoxins.",
  "That's why quality roasters spend hours hand-sorting beans one by one before and after roasting.",
  "Before your next brew, take three seconds to scan your beans and pick out the bad apples!",
  "Do you hand-sort defect beans before brewing at home?"
];
