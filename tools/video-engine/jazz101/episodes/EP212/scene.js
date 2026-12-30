/* 爵士101 EP212｜不賣酒也沒冷氣的傳奇爵士廳（10 句，對應 align.json） */
window.EP_SCENE = {
  key: "爵士101_EP212_紐奧良保存廳",
  title: "不賣酒也沒冷氣的傳奇爵士廳",
  mood: "hot",
  sc: [
    { c: "聽爵士沒賣酒<br><span class=\"acc\">也沒有冷氣！</span>", a: {"fx": "stamp", "t": "無酒・無冷氣"}, s: [["stamp", 0.45]] },
    { c: "紐奧良法國區<br><span class=\"acc\">老木屋「保存廳」</span>", a: {"fx": "pin", "t": "紐奧良 · 保存廳"}, s: [["crowd", 0.2]] },
    { c: "<span class=\"acc\">1961 年</span>成立<br>無吧台牆壁斑駁", a: {"fx": "year", "v": 1961}, s: [["ding", 1.0]] },
    { c: "擠在木頭長凳<br><span class=\"acc\">甚至席地而坐</span>", a: {"fx": "house", "label": "保存廳 · 木頭長凳", "warm": 1}, s: [["crowd", 0.3]] },
    { c: "更特別的是幾乎<br><span class=\"acc\">不用麥克風音響</span>", a: {"fx": "stamp", "t": "純原音演出"}, s: [["hush", 0.3]] },
    { c: "樂手就在你面前<br><span class=\"acc\">幾步遠的地方</span>", a: "s:roots", s: [["drumfill", 0.3]] },
    { c: "傳統紐奧良爵士<br><span class=\"acc\">灌滿整個房間！</span>", a: {"fx": "brassband"}, s: [["applause", 0.4]] },
    { c: "創辦人初衷：<br><span class=\"acc\">保護傳統樂手</span>", a: {"fx": "heart", "t": "純粹聽音樂"}, s: [["shimmer", 0.3]] },
    { c: "六十多年過去<br><span class=\"acc\">每晚大排長龍！</span>", a: {"fx": "count", "to": 60, "u": "多年 · 每天晚上大排長龍"}, s: [["crowd", 0.3]] },
    { c: "沒酒又沒冷氣<br><span class=\"acc\">你願意排隊嗎？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Jazz clubs usually mean drinks and AC — yet this legendary New Orleans venue has neither.",
  "Tucked in the French Quarter is an old wooden building called Preservation Hall.",
  "Since opening in 1961, it has had no bar, no drinks, weathered walls, and no real air conditioning.",
  "Audiences pack onto hard wooden benches or simply sit right on the floor.",
  "Even more special: they barely use microphones or sound systems at all.",
  "Musicians stand just a few steps away with raw brass, clarinet, and upright bass,",
  "filling the entire room with pure traditional New Orleans jazz.",
  "Its founders created this pure listening space to protect aging traditional jazz musicians.",
  "Over sixty years later, long lines still form outside its doors every single night.",
  "With no drinks and no AC, would you queue up for pure acoustic jazz? Tell me below."
];
