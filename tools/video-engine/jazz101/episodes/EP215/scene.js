/* 爵士101 EP215｜邊拉低音提琴邊哼歌的怪才（10 句，對應 align.json） */
window.EP_SCENE = {
  key: "爵士101_EP215_拉低音提琴哼歌怪才",
  title: "邊拉低音提琴邊哼歌的怪才",
  mood: "swing",
  sc: [
    { c: "低音提琴愛用弓<br><span class=\"acc\">還邊拉邊哼歌！</span>", a: "i:bass", s: [["pluck", 0.3]] },
    { c: "史萊姆史都華<br><span class=\"acc\">1930 年代末爆紅</span>", a: {"fx": "jbadge", "t": "史萊姆史都華", "sub": "1930 年代末獨門絕活"}, s: [["ding", 0.4]] },
    { c: "原本拉小提琴<br><span class=\"acc\">對琴弓超拿手</span>", a: {"fx": "notesflow"}, s: [["shimmer", 0.3]] },
    { c: "嘴巴同時哼出<br><span class=\"acc\">高八度相同旋律</span>", a: {"fx": "octave"}, s: [["chord", 0.4]] },
    { c: "沒想到這招<br><span class=\"acc\">一試成主顧！</span>", a: {"fx": "stamp", "t": "一試成主顧"}, s: [["stamp", 0.45]] },
    { c: "厚實擦弦聲疊上<br><span class=\"acc\">幽默鼻音超洗腦</span>", a: {"fx": "scat"}, s: [["laugh", 0.3]] },
    { c: "二人組暢銷金曲<br><span class=\"acc\">Flat Foot Floogie</span>", a: {"fx": "vinyl", "t": "FLAT FOOT", "y": "FLOOGIE"}, s: [["needle", 0.3]] },
    { c: "常與查理帕克<br><span class=\"acc\">葛拉斯彼合作</span>", a: "s:bebop", s: [["applause", 0.4]] },
    { c: "聽過邊拉琴邊<br><span class=\"acc\">哼歌的演出嗎？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "覺得很酷還是<br><span class=\"acc\">很分心？留言說</span>", a: {"fx": "contrast", "l1": "派別一", "a": "超酷洗腦", "l2": "派別二", "b": "有點分心"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Jazz upright bass is usually plucked with fingers — yet this guy loved using a bow while humming along.",
  "His name was Slam Stewart, who took the late-1930s jazz scene by storm with this signature trick.",
  "He originally started on violin before switching to upright bass, so he was a natural with a bow.",
  "One day he wondered: what if I hum the exact same melody an octave higher while bowing?",
  "He tried it once and never looked back.",
  "Deep, resonant bowed bass layered with his quirky, nasal humming sounded wildly catchy.",
  "Teaming up with guitarist Slim Gaillard, they scored a hit with \"Flat Foot Floogie,\"",
  "and he frequently played alongside legends like Charlie Parker and Dizzy Gillespie.",
  "Have you ever heard someone bow a bass and hum at the same time?",
  "Does it sound super cool or distracting to you? Tell me in the comments."
];
