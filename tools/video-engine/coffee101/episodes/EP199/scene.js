/* 咖啡101 EP199｜台灣在咖啡帶邊緣卻種出精品豆（14 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP199_咖啡帶與台灣精品豆",
  title: "台灣在咖啡帶邊緣卻種出精品豆",
  mood: "cafe_acoustic",
  sc: [
    { c: "全世界能種咖啡<br><span class=\"acc\">限制在窄窄帶狀？</span>", a: {"fx": "hanoi_pin", "t": "全球「咖啡帶」", "sub": "COFFEE BELT"}, s: [["pop", 0.3]] },
    { c: "台灣卡在最邊緣<br><span class=\"acc\">竟種出國際獎豆！</span>", a: {"fx": "badge", "t": "台灣精品豆", "sub": "壓線邊緣照樣奪獎"}, s: [["ding", 0.4]] },
    { c: "南北回歸線之間<br><span class=\"acc\">被稱作「咖啡帶」</span>", a: {"fx": "badge", "t": "咖啡帶", "sub": "北回歸線 ～ 南回歸線"}, s: [["pop", 0.3]] },
    { c: "咖啡樹超挑剔：<br><span class=\"acc\">溫暖、多雨、不結霜</span>", a: {"fx": "beans", "t": "怕冷怕結霜"}, s: [["pop", 0.3]] },
    { c: "巴西、哥倫比亞<br><span class=\"acc\">衣索比亞都在這</span>", a: {"fx": "hanoi_pin", "t": "各大產豆國", "sub": "巴西・哥倫比亞・衣索比亞"}, s: [["ding", 0.4]] },
    { c: "北回歸線橫切過<br><span class=\"acc\">台灣中南部！</span>", a: {"fx": "hanoi_pin", "t": "台灣中南部", "sub": "北回歸線橫切"}, s: [["pop", 0.3]] },
    { c: "嘉義、花蓮地標<br><span class=\"acc\">壓線擠進北緣！</span>", a: {"fx": "stamp", "t": "壓線擠進北緣"}, s: [["stamp", 0.45]] },
    { c: "台灣的超級外掛：<br><span class=\"acc\">高山＋海洋氣候</span>", a: {"fx": "compare", "l1": "外掛一", "a": "高山地形", "l2": "外掛二", "b": "海洋微氣候"}, s: [["ding", 0.4]] },
    { c: "阿里山、霧台<br><span class=\"acc\">古坑草嶺、石壁</span>", a: {"fx": "hanoi_pin", "t": "台灣高山產區", "sub": "阿里山・霧台・古坑"}, s: [["wind", 0.2]] },
    { c: "海拔逾一千公尺<br><span class=\"acc\">雲霧大溫差！</span>", a: {"fx": "count", "to": 1000, "u": "公尺以上 · 日夜溫差大"}, s: [["ding", 0.8]] },
    { c: "白天光合作用<br><span class=\"acc\">夜晚累積糖花香</span>", a: {"fx": "beans", "t": "慢熟累積糖分花果香"}, s: [["shimmer", 0.4]] },
    { c: "讓台灣精品咖啡<br><span class=\"acc\">國際舞台放異彩</span>", a: {"fx": "cup_steam", "t": "國際級台灣精品豆"}, s: [["cup", 0.3]] },
    { c: "喝過台灣本土<br><span class=\"acc\">種植的咖啡嗎？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "最讓你驚豔的是<br><span class=\"acc\">哪一個產區？</span>", a: {"fx": "hanoi_pin", "t": "留言分享產區", "sub": "TAIWAN COFFEE"}, s: [["pop", 0.2]] }
  ]
};

window.EP_EN = [
  "Did you know coffee can only grow within a narrow band wrapping around the middle of the Earth?",
  "Even wilder: Taiwan sits right on the outer edge, yet grows award-winning specialty beans!",
  "This equatorial zone between the Tropics of Cancer and Capricorn is called the \"Coffee Belt.\"",
  "Coffee trees are picky — they need warmth, abundant rain, and zero frost,",
  "which is why giants like Brazil, Colombia, and Ethiopia all sit squarely inside it.",
  "Check a map and you'll see the Tropic of Cancer cuts right through central-southern Taiwan,",
  "past Chiayi and Hualien — squeezing Taiwan right onto the Coffee Belt's northern edge!",
  "At that latitude it shouldn't be easy, yet Taiwan has a superpower: high mountains and ocean microclimates.",
  "Mountain regions like Alishan in Chiayi, Wutai in Pingtung, and Caoling and Shibi in Gukeng",
  "rise over 1,000 meters into misty clouds with dramatic day-to-night temperature swings.",
  "Sunny days fuel photosynthesis while cool nights slow ripening, packing cherries with sweetness and florals,",
  "putting Taiwanese specialty coffee squarely onto the international stage.",
  "Have you ever tasted locally grown Taiwanese coffee?",
  "Which growing region amazed you the most?"
];
