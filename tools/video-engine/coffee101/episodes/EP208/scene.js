/* 咖啡101 EP208｜看懂咖啡包裝上的AA、SHB、G1（14 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP208_咖啡分級AA_SHB_G1",
  title: "看懂咖啡包裝上的AA、SHB、G1",
  mood: "cafe_bossa",
  sc: [
    { c: "咖啡豆包裝上<br><span class=\"acc\">一堆英文密碼？</span>", a: {"fx": "beans", "t": "AA · SHB · G1"}, s: [["pop", 0.3]] },
    { c: "肯亞 AA、SHB、G1<br><span class=\"acc\">真的代表越好喝？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "全球沒統一標準<br><span class=\"acc\">各產國標準不同</span>", a: {"fx": "hanoi_pin", "t": "各產國分級不同", "sub": "非全球統一標準"}, s: [["pop", 0.3]] },
    { c: "肯亞 AA 代表：<br><span class=\"acc\">「豆子的大小」！</span>", a: {"fx": "badge", "t": "肯亞 AA", "sub": "看的是豆子大小"}, s: [["ding", 0.4]] },
    { c: "用不同孔徑篩網<br><span class=\"acc\">去篩選生豆</span>", a: {"fx": "beans", "t": "篩網孔徑分級"}, s: [["pop", 0.3]] },
    { c: "18 號篩網 <span class=\"acc\">7.2mm</span><br>標準大顆封 AA", a: {"fx": "badge", "t": "18 號篩網 · 7.2mm", "sub": "顆粒飽滿・風味潛力高"}, s: [["ding", 0.4]] },
    { c: "中美洲 SHB：<br><span class=\"acc\">看種植海拔！</span>", a: {"fx": "badge", "t": "SHB 極硬豆", "sub": "Strictly Hard Bean"}, s: [["ding", 0.4]] },
    { c: "高海拔長得慢<br><span class=\"acc\">質地堅硬緊實</span>", a: {"fx": "beans", "t": "低溫慢熟更緊實"}, s: [["pop", 0.3]] },
    { c: "瓜地馬拉約海拔<br><span class=\"acc\">1,350 公尺以上</span>", a: {"fx": "count", "to": 1350, "u": "公尺以上 · 瓜地馬拉 SHB"}, s: [["ding", 0.8]] },
    { c: "衣索比亞 G1：<br><span class=\"acc\">看瑕疵豆多寡！</span>", a: {"fx": "badge", "t": "衣索比亞 G1", "sub": "Grade 1 · 瑕疵豆最少"}, s: [["ding", 0.4]] },
    { c: "壞豆、蟲蛀豆<br><span class=\"acc\">最少即最高 G1</span>", a: {"fx": "truefalse", "l1": "壞豆蟲蛀豆", "a": "極少", "l2": "等級認證", "b": "最高 G1"}, s: [["shimmer", 0.4]] },
    { c: "下次看到代號<br><span class=\"acc\">別再霧煞煞啦！</span>", a: {"fx": "compare", "l1": "AA / SHB", "a": "身材與身高", "l2": "G1", "b": "健康檢查"}, s: [["pop", 0.3]] },
    { c: "產地幫你寫好的<br><span class=\"acc\">身材身高健檢報告</span>", a: {"fx": "badge", "t": "身材・身高・健檢", "sub": "看懂咖啡分級密碼"}, s: [["ding", 0.4]] },
    { c: "買豆子你最常看<br><span class=\"acc\">包裝哪一項資訊？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Coffee bags are covered in mysterious English codes:",
  "\"Kenya AA,\" \"Guatemala SHB,\" \"Ethiopia G1\" — do these really mean better flavor?",
  "There's actually no single global grading system; every producing country measures something different!",
  "Take Africa's \"Kenya AA\": it doesn't directly measure taste — it measures bean size!",
  "Kenya sorts green beans through screens of different mesh sizes; aside from rare giant beans,",
  "large beans caught on a size-18 screen (around 7.2 mm) earn the AA grade, prized for rich potential.",
  "Next, Central America's \"SHB\" stands for Strictly Hard Bean — measuring growing altitude!",
  "Cool high-altitude air slows growth, creating denser, harder beans;",
  "in Guatemala, beans grown above roughly 1,350 meters qualify for SHB.",
  "Finally, Ethiopia's \"G1\" means Grade 1 — measuring how few defects are present:",
  "within a standard sample weight, the cleanest lot with the fewest broken or insect-damaged beans gets G1.",
  "So next time you spot these codes, no need to feel lost —",
  "they're simply the origin's report card on size, elevation, and bean health!",
  "What's the first thing you check on a coffee bag when buying beans?"
];
