/* 爵士101 EP205｜讓爵士聽起來有點憂鬱的秘密音符（11 句，對應 align.json） */
window.EP_SCENE = {
  key: "爵士101_EP205_憂鬱藍調音BlueNotes",
  title: "讓爵士聽起來有點憂鬱的秘密音符",
  mood: "blues",
  sc: [
    { c: "輕快爵士裡<br><span class=\"acc\">微酸壞壞的感覺</span>", a: {"fx": "question"}, s: [["chord", 0.3]] },
    { c: "很有爵士味秘密：<br><span class=\"acc\">藍調音 Blue Notes</span>", a: {"fx": "jbadge", "t": "Blue Notes", "sub": "藍調音"}, s: [["ding", 0.4]] },
    { c: "傳統西洋大調<br><span class=\"acc\">乾淨又陽光</span>", a: {"fx": "keys"}, s: [["chord", 0.3]] },
    { c: "第 3、5、7 音<br><span class=\"acc\">微微往下降</span>", a: {"fx": "jbadge", "t": "降 3 · 降 5 · 降 7", "sub": "非裔美國音樂家巧思"}, s: [["sour", 0.4]] },
    { c: "落在兩個琴鍵間<br><span class=\"acc\">「灰色地帶」</span>", a: {"fx": "keys", "thin": 1}, s: [["sour", 0.3]] },
    { c: "管樂與人聲靠氣息<br><span class=\"acc\">把音往下壓</span>", a: "i:sax", s: [["breath", 0.3]] },
    { c: "滑出嘆氣憂鬱感<br><span class=\"acc\">但鋼琴音高固定</span>", a: "i:piano", s: [["chord", 0.3]] },
    { c: "同時擠壓滑過<br><span class=\"acc\">相鄰兩個琴鍵！</span>", a: {"fx": "keys"}, s: [["sour", 0.3], ["chord", 1.2]] },
    { c: "製造出微酸<br><span class=\"acc\">摩擦的聽覺效果</span>", a: {"fx": "jbadge", "t": "微酸摩擦感", "sub": "鋼琴手的神技巧"}, s: [["shimmer", 0.3]] },
    { c: "一點點故意不準<br><span class=\"acc\">有了靈魂與溫度</span>", a: {"fx": "heart", "t": "靈魂與溫度"}, s: [["chord", 0.4]] },
    { c: "你愛陽光正向<br><span class=\"acc\">還是微酸憂鬱？</span>", a: {"fx": "contrast", "l1": "風格一", "a": "陽光正向", "l2": "風格二", "b": "微酸憂鬱"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Why does even an upbeat jazz tune carry a bittersweet, slightly mischievous edge?",
  "That unmistakable \"jazzy\" secret lies in a few special pitches called \"Blue Notes.\"",
  "In a traditional Western major scale, every note sounds bright, clean, and sunny.",
  "African American musicians gently lowered specific notes — especially the 3rd, 5th, and 7th.",
  "Even cooler: it isn't always an exact half step, but a \"gray zone\" right between two piano keys.",
  "Saxophones, trumpets, and voices can bend the pitch downward with breath and embouchure,",
  "sliding into a sighing bluesy feel — yet a piano's pitches are fixed, so what can it do?",
  "Jazz pianists invented a trick: crushing or sliding across two adjacent keys together,",
  "creating that tart, rubbing shimmer in your ears.",
  "It's this tiny bit of intentional \"out-of-tuneness\" that gives jazz its soul and warmth.",
  "Do you prefer bright, sunny music or something with a bittersweet edge? Tell me below."
];
