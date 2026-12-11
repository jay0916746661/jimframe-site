/* 爵士101 EP191｜薩克斯風手看的是另一份譜（11 句，對應 align.json） */
window.EP_SCENE = {
  key: "爵士101_EP191_薩克斯風移調樂譜",
  title: "薩克斯風手看的是另一份譜",
  mood: "swing",
  sc: [
    { c: "同台演同一首<br><span class=\"acc\">看不同份譜！</span>", a: {"fx": "twobooks"}, s: [["page", 0.3]] },
    { c: "明明吹 <span class=\"acc\">C 大調</span><br>譜上竟不同？", a: {"fx": "sheets"}, s: [["paper", 0.3]] },
    { c: "薩克斯風譜寫<br><span class=\"acc\">D 或 A 大調</span>", a: {"fx": "contrast", "l1": "鋼琴手譜", "a": "C 大調", "l2": "薩克斯風譜", "b": "D / A 大調"}, s: [["pop", 0.3]] },
    { c: "不是印錯譜<br><span class=\"acc\">移調樂器</span>", a: {"fx": "jbadge", "t": "移調樂器", "sub": "薩克斯風與小號"}, s: [["ding", 0.4]] },
    { c: "譜上按 <span class=\"acc\">C</span><br>實際發出<span class=\"acc\">降 B</span>", a: "i:sax", s: [["chord", 0.3]] },
    { c: "換不同尺寸琴<br><span class=\"acc\">指法不用重背</span>", a: {"fx": "jbadge", "t": "樂譜先移調", "sub": "統一指法更順手"}, s: [["pop", 0.3]] },
    { c: "鋼琴手臨時喊<br><span class=\"acc\">改彈降 E 大調</span>", a: {"fx": "bubble", "t": "改降 E 大調！"}, s: [["pop", 0.4]] },
    { c: "腦袋瞬間換算<br><span class=\"acc\">自己樂器調性</span>", a: {"fx": "steps"}, s: [["tick", 0.2], ["tick", 0.6]] },
    { c: "練功必備：<br><span class=\"acc\">十二個調滾瓜爛熟</span>", a: {"fx": "count", "to": 12, "u": "個調性 · 滾瓜爛熟"}, s: [["ding", 1.0]] },
    { c: "看現場注意<br><span class=\"acc\">比手勢換調</span>", a: "s:swing", s: [["applause", 0.3]] },
    { c: "看譜比較頭痛<br><span class=\"acc\">還是記指法？</span>", a: {"fx": "contrast", "l1": "選項一", "a": "看譜", "l2": "選項二", "b": "記指法"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "In the same band playing the same song, the saxophonist reads a completely different chart from the pianist.",
  "Peek at a jazz band's music stands and you'll be puzzled: everyone is playing in C major,",
  "so why does the saxophonist's sheet music say D major or A major?",
  "It's not a misprint — saxophones and trumpets are \"transposing instruments.\"",
  "When a tenor sax player fingers a written C, the note that actually sounds is a piano's B-flat.",
  "So players don't have to relearn fingerings across different sax sizes, the sheet music transposes first.",
  "When the pianist calls out in rehearsal, \"Let's play this one in E-flat major,\"",
  "the saxophonist has to mentally transpose it into their instrument's key on the spot.",
  "That's why jazz musicians drill all twelve keys until they are second nature.",
  "Next time you see a live show, watch for band members flashing hand signals to change keys.",
  "When learning an instrument, is reading music or memorizing fingerings harder? Tell me below."
];
