/* 爵士101 EP216｜為了省版稅發明的借殼寫歌法（11 句，對應 align.json） */
window.EP_SCENE = {
  key: "爵士101_EP216_省版稅借殼寫歌法",
  title: "為了省版稅發明的借殼寫歌法",
  mood: "bebop",
  sc: [
    { c: "你知道嗎？<br><span class=\"acc\">爵士圈的秘密</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "聽起來完全不同<br><span class=\"acc\">底層是同一首歌</span>", a: {"fx": "twobooks"}, s: [["page", 0.3]] },
    { c: "<span class=\"acc\">1940 年代</span>咆勃<br>愛借百老匯名曲", a: "s:bebop", s: [["chord", 0.3]] },
    { c: "錄音室錄原曲<br><span class=\"acc\">得付版稅給原作</span>", a: {"fx": "stamp", "t": "要付版稅"}, s: [["coins", 0.3], ["stamp", 0.5]] },
    { c: "法律保護旋律<br><span class=\"acc\">不管和弦進行！</span>", a: {"fx": "contrast", "l1": "法律保護", "a": "原曲旋律", "l2": "不受限制", "b": "和弦進行"}, s: [["ding", 0.5]] },
    { c: "留下和弦骨架<br><span class=\"acc\">原封不動照用</span>", a: {"fx": "251"}, s: [["chord", 0.3]] },
    { c: "上面寫全新高速<br><span class=\"acc\">旋律＋取新歌名</span>", a: {"fx": "notesflow"}, s: [["whoosh", 0.3]] },
    { c: "這招在音樂上叫<br><span class=\"acc\">「借調曲」</span>", a: {"fx": "jbadge", "t": "Contrafact", "sub": "借調曲・留和弦換旋律"}, s: [["ding", 0.4]] },
    { c: "Anthropology 與<br><span class=\"acc\">Oleo 借同個殼！</span>", a: {"fx": "records"}, s: [["needle", 0.3]] },
    { c: "不只省下版稅<br><span class=\"acc\">逼出超經典新曲</span>", a: {"fx": "trophy"}, s: [["applause", 0.4]] },
    { c: "留和弦換旋律<br><span class=\"acc\">算致敬還鑽漏洞？</span>", a: {"fx": "contrast", "l1": "看法一", "a": "創意致敬", "l2": "看法二", "b": "鑽漏洞？"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Did you know?",
  "Many jazz classics that sound completely different actually share the exact same musical skeleton.",
  "When 1940s bebop took off, players loved improvising over Broadway hits like \"I Got Rhythm.\"",
  "There was just one catch: recording the original tune in a studio meant paying royalties.",
  "Back then, copyright protected the \"melody,\" not the \"chord progression.\"",
  "Clever jazz musicians immediately found a hack: keep the original chord skeleton untouched,",
  "write a brand-new blazing melody on top, and give it a fresh title.",
  "In music, this technique is called a \"Contrafact.\"",
  "Charlie Parker's \"Anthropology\" and Sonny Rollins's \"Oleo\" were both born from the exact same shell.",
  "It didn't just save royalties — it sparked a whole wave of timeless new jazz classics.",
  "Keeping the chords and swapping the melody: clever tribute or loophole? Tell me below."
];
