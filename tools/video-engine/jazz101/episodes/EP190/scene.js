/* 爵士101 EP190｜讓爵士從三分鐘變四十分鐘的黑膠（10 句，對應 align.json） */
window.EP_SCENE = {
  key: "爵士101_EP190_黑膠解放爵士",
  title: "讓爵士從三分鐘變四十分鐘的黑膠",
  mood: "hardbop",
  sc: [
    { c: "早期爵士唱片<br><span class=\"acc\">每首只三分鐘</span>", a: {"fx": "vinyl", "t": "78 RPM", "y": "3 MIN"}, s: [["needle", 0.2]] },
    { c: "三、四零年代<br><span class=\"acc\">三分鐘就結束</span>", a: {"fx": "clock"}, s: [["tick", 0.2], ["tick", 0.8]] },
    { c: "<span class=\"acc\">78 轉</span>蟲膠唱片<br>一面三到四分", a: {"fx": "count", "to": 78, "u": "轉 · 蟲膠唱片極限"}, s: [["needle", 0.3]] },
    { c: "進錄音室看碼錶<br><span class=\"acc\">獨奏硬砍半</span>", a: {"fx": "stamp", "t": "時間到了"}, s: [["stamp", 0.5]] },
    { c: "<span class=\"acc\">1948 年</span>革命<br>長播黑膠 LP", a: {"fx": "year", "v": 1948}, s: [["ding", 1.0]] },
    { c: "單面二十幾分<br><span class=\"acc\">整張逾四十分</span>", a: {"fx": "contrast", "l1": "78 轉蟲膠", "a": "3～4 分鐘", "l2": "LP 黑膠", "b": "40 分鐘以上"}, s: [["whoosh", 0.4]] },
    { c: "這項科技革命<br><span class=\"acc\">解放了爵士樂</span>", a: {"fx": "vinyl", "t": "LP 33⅓", "y": "1948"}, s: [["needle", 0.3]] },
    { c: "不用再趕時間<br><span class=\"acc\">長篇即興展開</span>", a: "s:50s", s: [["applause", 0.4]] },
    { c: "五零年代名盤<br><span class=\"acc\">黑膠革命產物</span>", a: {"fx": "records"}, s: [["shimmer", 0.4]] },
    { c: "三分鐘小品<br><span class=\"acc\">還是長篇即興？</span>", a: {"fx": "contrast", "l1": "精巧派", "a": "三分鐘小品", "l2": "沉浸派", "b": "十分鐘即興"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Early jazz records were all three minutes long — not by choice, but because records ran out of space.",
  "Ever noticed how almost every 1930s and 40s jazz recording wraps up in about three minutes?",
  "That's because 78 RPM shellac discs could only hold three to four minutes per side.",
  "Musicians who jammed for ten minutes live had to watch the stopwatch and cut solos in half in the studio.",
  "Then in 1948, Columbia Records introduced the 33⅓ RPM long-playing vinyl record — the LP.",
  "Each side stretched to over twenty minutes, fitting more than forty minutes on a single album.",
  "This technological breakthrough set jazz completely free.",
  "Musicians no longer had to rush and could build long, sweeping improvisations in the studio.",
  "Nearly all the legendary jazz albums of the 1950s were born from this vinyl revolution.",
  "Do you prefer crisp three-minute jazz gems or ten-minute improvisations? Tell me below."
];
