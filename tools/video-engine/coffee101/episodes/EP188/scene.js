/* 咖啡101 EP188｜低因咖啡其實還是有咖啡因（12 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP188_低因咖啡仍有咖啡因",
  title: "低因咖啡其實還是有咖啡因",
  mood: "cafe_bossa",
  sc: [
    { c: "晚上怕失眠<br><span class=\"acc\">點了低因咖啡？</span>", a: {"fx": "cup_steam", "t": "低因咖啡 Decaf"}, s: [["cup", 0.3]] },
    { c: "以為一丁點都沒<br><span class=\"acc\">那就誤會大了！</span>", a: {"fx": "stamp", "t": "並非零咖啡因"}, s: [["stamp", 0.45]] },
    { c: "商業去咖啡因<br><span class=\"acc\">水洗或二氧化碳</span>", a: {"fx": "beans", "t": "水洗法・二氧化碳法"}, s: [["pop", 0.3]] },
    { c: "通常只能去除<br><span class=\"acc\">97% 到 99%</span>", a: {"fx": "count", "to": 97, "u": "% ～ 99% · 去除比例"}, s: [["ding", 0.8]] },
    { c: "美國業界慣例<br><span class=\"acc\">去除至少 97%</span>", a: {"fx": "badge", "t": "至少去除 97%", "sub": "美國咖啡業界慣例"}, s: [["pop", 0.3]] },
    { c: "歐盟直接限制<br><span class=\"acc\">殘留比例上限</span>", a: {"fx": "compare", "l1": "即溶低因", "a": "≤ 0.3%", "l2": "烘焙豆", "b": "≤ 0.1%"}, s: [["ding", 0.4]] },
    { c: "FDA 資料：240ml<br><span class=\"acc\">殘留 2～15 毫克</span>", a: {"fx": "badge", "t": "2 ～ 15 毫克", "sub": "240ml 低因沖煮咖啡"}, s: [["pop", 0.3]] },
    { c: "低因濃縮美式<br><span class=\"acc\">3～15 毫克左右</span>", a: {"fx": "cup_steam", "t": "雙份含量會更高"}, s: [["cup", 0.3]] },
    { c: "一般咖啡動輒<br><span class=\"acc\">80～100 毫克</span>", a: {"fx": "compare", "l1": "低因咖啡", "a": "2～15 mg", "l2": "一般咖啡", "b": "80～100 mg"}, s: [["ding", 0.4]] },
    { c: "若體質極敏感<br><span class=\"acc\">或醫療零攝取</span>", a: {"fx": "stamp", "t": "敏感體質注意"}, s: [["stamp", 0.45]] },
    { c: "連喝好幾杯<br><span class=\"acc\">仍會累積感覺！</span>", a: {"fx": "cup_steam", "t": "多杯仍會累積"}, s: [["cup", 0.3]] },
    { c: "晚上嘴饞改點<br><span class=\"acc\">低因還是忍住？</span>", a: {"fx": "compare", "l1": "選項一", "a": "改點低因", "l2": "選項二", "b": "忍住不喝"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Craving coffee at night without losing sleep, so you ordered a decaf?",
  "Hold on — if you think there's zero caffeine inside, think again!",
  "With commercial decaffeination methods — whether water processing or CO2 —",
  "it's nearly impossible to remove 100%, typically taking out about 97% to 99%.",
  "In the US, industry practice targets removing at least 97% of caffeine, while regulations vary globally:",
  "the EU caps residual caffeine directly — up to 0.3% dry weight for instant, and 0.1% for roasted beans.",
  "According to the US FDA, a 240ml cup of brewed decaf still carries about 2 to 15 mg of caffeine;",
  "a single decaf espresso shot can hold around 3 to 15 mg, and a double shot even more.",
  "Compared to regular coffee's 80 to 100 mg, that's tiny and won't disturb most people's sleep;",
  "still, if you're highly caffeine-sensitive or must avoid it entirely for medical reasons,",
  "drinking several cups of decaf in a row can still add up!",
  "When evening cravings hit, do you order decaf or hold off?"
];
