/* 爵士101 EP207｜第一次進爵士酒吧坐哪裡最好聽（13 句，對應 align.json） */
window.EP_SCENE = {
  key: "爵士101_EP207_爵士酒吧坐哪裡最好聽",
  title: "第一次進爵士酒吧坐哪裡最好聽",
  mood: "club",
  sc: [
    { c: "第一次進爵士酒吧<br><span class=\"acc\">別急著衝第一排！</span>", a: {"fx": "marquee_fit", "t": "JAZZ CLUB", "sub": "座位挑選小撇步"}, s: [["crowd", 0.2]] },
    { c: "以為越前越賺？<br><span class=\"acc\">第一排有時是雷區</span>", a: {"fx": "stamp", "t": "可能是雷區"}, s: [["stamp", 0.45]] },
    { c: "小舞台若剛好坐<br><span class=\"acc\">鼓或薩克斯風前</span>", a: "s:stage-drums", s: [["drumfill", 0.3]] },
    { c: "整晚只聽到<br><span class=\"acc\">震耳欲聾銅鈸聲</span>", a: {"fx": "cymbal"}, s: [["crash", 0.4]] },
    { c: "鋼琴低音全被蓋<br><span class=\"acc\">出門耳朵嗡嗡叫</span>", a: {"fx": "noise", "t": "嗡嗡嗡…"}, s: [["buzz", 0.3]] },
    { c: "那到底坐哪裡<br><span class=\"acc\">最內行？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "距離舞台中段<br><span class=\"acc\">稍微偏中央！</span>", a: {"fx": "jbadge", "t": "中段偏中央", "sub": "最內行的黃金座位"}, s: [["ding", 0.4]] },
    { c: "原音與擴音混合<br><span class=\"acc\">平衡度最好</span>", a: {"fx": "console"}, s: [["shimmer", 0.3]] },
    { c: "聽見鼓刷細節<br><span class=\"acc\">看清樂手使眼色</span>", a: "s:swing", s: [["applause", 0.3]] },
    { c: "想看鋼琴手指法<br><span class=\"acc\">有另一招！</span>", a: "i:piano", s: [["chord", 0.3]] },
    { c: "挑看得到雙手的<br><span class=\"acc\">側面、離音箱遠點</span>", a: {"fx": "contrast", "l1": "看指法", "a": "挑側面座位", "l2": "小提醒", "b": "遠離大音箱"}, s: [["pop", 0.3]] },
    { c: "選對位子讓門票<br><span class=\"acc\">聽覺體驗直接升級</span>", a: {"fx": "spot"}, s: [["ding", 0.4]] },
    { c: "看現場你愛坐<br><span class=\"acc\">第一排還是後排？</span>", a: {"fx": "contrast", "l1": "前排派", "a": "近距離第一排", "l2": "後排派", "b": "後排慢慢聽"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Buying your first ticket to a jazz club? Don't rush straight for the very front row!",
  "Many think closer is always better, yet in a jazz club the front row can backfire.",
  "On a small stage, sitting right in front of the drums or saxophone means",
  "you might spend the whole night blasted by crashing cymbals,",
  "drowning out the piano and bass until you walk out with ringing ears.",
  "So where is the real sweet spot to sit?",
  "Right around the middle of the room, slightly toward the center.",
  "There, the stage's natural acoustics and the sound system blend in ideal balance —",
  "you catch delicate brush strokes and still see musicians trading glances.",
  "If you really want to watch a specific player's hands, like the pianist,",
  "pick a side seat with a clear view of the keyboard, just keep some distance from the speakers.",
  "The right seat instantly upgrades the exact same ticket.",
  "At live shows, do you love the front row or relaxing in the back? Tell me below."
];
