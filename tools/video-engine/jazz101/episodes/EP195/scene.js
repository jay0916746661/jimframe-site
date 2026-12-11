/* 爵士101 EP195｜開演前那句一二三四藏著秘密（12 句，對應 align.json） */
window.EP_SCENE = {
  key: "爵士101_EP195_開演前數拍子秘密",
  title: "開演前那句一二三四藏著秘密",
  mood: "swing",
  sc: [
    { c: "一、二、一二三四<br><span class=\"acc\">決定整首靈魂</span>", a: {"fx": "onetwo"}, s: [["tap", 0.2], ["tap", 0.6]] },
    { c: "彈著手指數拍<br><span class=\"acc\">One, two...</span>", a: {"fx": "jbadge", "t": "One, two...", "sub": "一、二、一二三四"}, s: [["tap", 0.3], ["tap", 0.7]] },
    { c: "不只是提醒<br><span class=\"acc\">要一起開始囉</span>", a: {"fx": "bubble", "t": "準備好了嗎？"}, s: [["pop", 0.3]] },
    { c: "短短兩小節<br><span class=\"acc\">藏三個訊息！</span>", a: {"fx": "count", "to": 3, "u": "個關鍵訊息"}, s: [["ding", 0.8]] },
    { c: "第一是<span class=\"acc\">速度</span><br>狂飆還是微醺", a: {"fx": "tempo"}, s: [["tick", 0.2], ["tick", 0.5]] },
    { c: "第二是<span class=\"acc\">音量</span><br>收斂還是炸場", a: {"fx": "contrast", "l1": "輕輕數", "a": "開頭收斂", "l2": "大聲喊", "b": "直接炸場"}, s: [["drumfill", 0.6]] },
    { c: "最重要第三個：<br><span class=\"acc\">搖擺感！</span>", a: {"fx": "jbadge", "t": "搖擺感", "sub": "SWING FEEL"}, s: [["ding", 0.4]] },
    { c: "不是死板機器<br><span class=\"acc\">語氣與輕重音</span>", a: {"fx": "dots45"}, s: [["tap", 0.3]] },
    { c: "先把這首律動<br><span class=\"acc\">定型在空氣裡</span>", a: {"fx": "breath"}, s: [["shimmer", 0.3]] },
    { c: "兩小節數對了<br><span class=\"acc\">一進來就對味</span>", a: "s:swing", s: [["applause", 0.4]] },
    { c: "下次聽爵士<br><span class=\"acc\">別跳過前奏！</span>", a: {"fx": "vinyl", "t": "COUNT IN", "y": "1-2-3-4"}, s: [["needle", 0.3]] },
    { c: "你喜歡數拍子<br><span class=\"acc\">還是直接進歌？</span>", a: {"fx": "contrast", "l1": "派別一", "a": "帥氣數拍", "l2": "派別二", "b": "直接進歌"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Before a jazz tune begins, the leader counts \"one, two, one-two-three-four\" — setting the song's soul.",
  "On live jazz stages and old records, you've surely heard fingers snapping and a quiet count-in.",
  "Many assume it's just a cue saying, \"Get ready, let's start together.\"",
  "Yet for jazz musicians, those two short bars pack at least three vital messages.",
  "First is tempo — counting fast or slow instantly sets a blazing sprint or a mellow groove.",
  "Second is volume — a soft count means hold back; a loud shout signals an explosive opening.",
  "Most important of all is the third: the swing feel.",
  "Jazz time isn't a rigid machine; the phrasing and accents in the count-in",
  "shape the groove in the air before a single instrument even plays.",
  "Nail those two bars, and the whole band locks in the moment they enter.",
  "Next time you listen to jazz, don't skip the intro — listen closely to that count-in.",
  "Which opening feels cooler: a count-in or jumping straight in? Tell me in the comments."
];
