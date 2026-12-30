/* 爵士101 EP213｜用剪刀剪出來的迷幻爵士名盤（10 句，對應 align.json） */
window.EP_SCENE = {
  key: "爵士101_EP213_剪刀剪出的BitchesBrew",
  title: "用剪刀剪出來的迷幻爵士名盤",
  mood: "modal",
  sc: [
    { c: "這張傳奇名盤<br><span class=\"acc\">是剪刀剪出來的！</span>", a: {"fx": "console"}, s: [["pop", 0.3]] },
    { c: "<span class=\"acc\">1969 年</span>戴維斯<br>十幾位樂手進棚", a: {"fx": "year", "v": 1969}, s: [["ding", 1.0]] },
    { c: "電吉他、電鋼琴<br><span class=\"acc\">甚至兩套鼓齊打</span>", a: "s:fusion", s: [["drumfill", 0.4]] },
    { c: "沒完整樂譜狂飆<br><span class=\"acc\">連續三天即興</span>", a: {"fx": "count", "to": 3, "u": "天 · 錄音室狂飆即興"}, s: [["chord", 0.4]] },
    { c: "好幾小時盤帶<br><span class=\"acc\">交給提歐馬塞羅</span>", a: {"fx": "closet"}, s: [["whoosh", 0.3]] },
    { c: "製作人像電影<br><span class=\"acc\">剪接師一樣！</span>", a: {"fx": "film"}, s: [["projector", 0.3]] },
    { c: "刀片剪開拼貼<br><span class=\"acc\">加回音重複貼上</span>", a: {"fx": "console"}, s: [["paper", 0.4]] },
    { c: "<span class=\"acc\">1970 年</span>發行<br>《Bitches Brew》", a: {"fx": "vinyl", "t": "BITCHES BREW", "y": "1970"}, s: [["needle", 0.3]] },
    { c: "爵士搖滾迷幻<br><span class=\"acc\">融合爵士開山作</span>", a: {"fx": "marquee_fit", "t": "FUSION JAZZ", "sub": "開山之作"}, s: [["shimmer", 0.4]] },
    { c: "後製剪貼的爵士<br><span class=\"acc\">算不算作弊？</span>", a: {"fx": "contrast", "l1": "派別一", "a": "算藝術創作", "l2": "派別二", "b": "算作弊？"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Many think jazz albums are recorded in one straight take — yet this legend was cut with scissors.",
  "In 1969, Miles Davis packed over a dozen musicians into the recording studio,",
  "not just trumpet and sax, but electric guitar, several electric pianos, and even two drum kits.",
  "With no full scores — just rough chord sketches — they jammed intensely for three straight days.",
  "Afterward, hours of recorded tape were handed to producer Teo Macero.",
  "Macero worked just like a film editor:",
  "slicing tape with a razor blade, splicing sections together, adding echo, and looping grooves.",
  "The result was 1970's landmark album, \"Bitches Brew.\"",
  "Fusing jazz, rock, and psychedelic electronics, it became the founding masterpiece of jazz fusion.",
  "Do you think studio tape-splicing counts as cheating in jazz? Tell me in the comments."
];
