/* 爵士101 EP208｜把小號吹出耳語感的金屬塞子（11 句，對應 align.json） */
window.EP_SCENE = {
  key: "爵士101_EP208_弱音小號金屬塞子",
  title: "把小號吹出耳語感的金屬塞子",
  mood: "chet",
  sc: [
    { c: "小號聲像貼耳邊<br><span class=\"acc\">講悄悄話？</span>", a: {"fx": "whisper", "t": "像在耳邊輕語"}, s: [["hush", 0.3]] },
    { c: "深夜爵士唱片裡<br><span class=\"acc\">尖細帶點金屬味</span>", a: "i:trumpet", s: [["shimmer", 0.3]] },
    { c: "秘密在喇叭口：<br><span class=\"acc\">哈蒙弱音器</span>", a: {"fx": "jbadge", "t": "哈蒙弱音器", "sub": "Harmon Mute"}, s: [["ding", 0.4]] },
    { c: "原本中間有小管<br><span class=\"acc\">能吹出哇哇聲</span>", a: {"fx": "brassband"}, s: [["pop", 0.3]] },
    { c: "<span class=\"acc\">1950 年代</span>戴維斯<br>把管子直接拔掉！", a: {"fx": "year", "v": 1950}, s: [["pop", 0.6]] },
    { c: "只留外殼塞喇叭<br><span class=\"acc\">湊近麥克風吹</span>", a: "i:mic", s: [["hush", 0.3]] },
    { c: "音量變小音色<br><span class=\"acc\">變得極度親密</span>", a: {"fx": "spot", "dim": 1}, s: [["wind", 0.2]] },
    { c: "拆掉零件的塞子<br><span class=\"acc\">酷派爵士標籤</span>", a: {"fx": "vinyl", "t": "COOL JAZZ", "y": "1950s"}, s: [["needle", 0.3]] },
    { c: "無數人愛上深夜<br><span class=\"acc\">爵士的起點</span>", a: {"fx": "moon"}, s: [["shimmer", 0.3]] },
    { c: "下次聽到沙沙<br><span class=\"acc\">金屬音色就知道！</span>", a: "i:trumpet", s: [["ding", 0.4]] },
    { c: "亮晶晶的小號<br><span class=\"acc\">還是耳語弱音？</span>", a: {"fx": "contrast", "l1": "派別一", "a": "亮晶晶小號", "l2": "派別二", "b": "耳語弱音小號"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "Have you ever heard a trumpet that sounds like someone whispering right in your ear?",
  "Trumpets are usually bright and loud, yet on late-night jazz records they turn dry, thin, and metallic.",
  "The secret is a metal plug tucked into the bell: the Harmon mute.",
  "Originally, it had a little stem in the center to make \"wah-wah\" sounds.",
  "In the 1950s, trumpet icon Miles Davis pulled that center stem straight out,",
  "leaving just the shell in the bell and playing inches from the microphone.",
  "The volume dropped, yet the tone turned intimately close — like breath in cold night air.",
  "That stripped-down mute became the signature sound of Cool Jazz,",
  "and the moment countless listeners fell in love with late-night jazz.",
  "Next time you hear that hushed metallic shimmer, you'll know what's inside the bell.",
  "Do you prefer bright, bold trumpet or that whispered muted tone? Tell me below."
];
