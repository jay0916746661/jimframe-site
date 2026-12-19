/* 咖啡101 EP211｜摩卡壺底部小螺絲千萬別淹過（14 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP211_摩卡壺安全閥螺絲",
  title: "摩卡壺底部小螺絲千萬別淹過",
  mood: "cafe_waltz",
  sc: [
    { c: "摩卡壺下壺側邊<br><span class=\"acc\">小小黃銅螺絲？</span>", a: {"fx": "moka", "t": "下壺側邊小螺絲"}, s: [["pop", 0.3]] },
    { c: "老手都會警告：<br><span class=\"acc\">裝水別超過它！</span>", a: {"fx": "stamp", "t": "水位勿超過"}, s: [["stamp", 0.45]] },
    { c: "這顆黃銅螺絲<br><span class=\"acc\">到底是幹嘛用的？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] },
    { c: "最重要保命防線：<br><span class=\"acc\">安全洩壓閥！</span>", a: {"fx": "moka", "t": "安全洩壓閥"}, s: [["ding", 0.4]] },
    { c: "加熱下壺利用<br><span class=\"acc\">水蒸氣膨脹壓力</span>", a: {"fx": "pressure", "t": "水蒸氣壓力往上推", "ang": 70}, s: [["steam", 0.3]] },
    { c: "穿過咖啡粉層<br><span class=\"acc\">上壺噴出香濃咖啡</span>", a: {"fx": "moka", "t": "穿過粉層萃取咖啡"}, s: [["pour", 0.3]] },
    { c: "正常運作壓力約<br><span class=\"acc\">1 到 2 個大氣壓</span>", a: {"fx": "badge", "t": "1 ～ 2 大氣壓", "sub": "摩卡壺正常壓力"}, s: [["ding", 0.4]] },
    { c: "粉太細或壓太緊<br><span class=\"acc\">熱水推不上去！</span>", a: {"fx": "pressure", "t": "堵塞壓力越積越高", "ang": 175}, s: [["buzz", 0.3]] },
    { c: "蒸氣壓力越積高<br><span class=\"acc\">變壓力鍋炸彈！</span>", a: {"fx": "stamp", "t": "爆開風險！"}, s: [["stamp", 0.45]] },
    { c: "洩壓閥自動彈開<br><span class=\"acc\">嘶一聲排高壓氣</span>", a: {"fx": "moka", "t": "自動彈開排氣保命"}, s: [["steam", 0.4]] },
    { c: "但若水位淹過它<br><span class=\"acc\">需要洩壓時……</span>", a: {"fx": "compare", "l1": "水位正確", "a": "安全排出蒸氣", "l2": "淹過洩壓閥", "b": "噴滾水或失效"}, s: [["buzz", 0.3]] },
    { c: "噴出滾燙熱水<br><span class=\"acc\">甚至失效卡住！</span>", a: {"fx": "stamp", "t": "危險！勿淹過"}, s: [["stamp", 0.45]] },
    { c: "鐵則：水位在閥下<br><span class=\"acc\">別用力壓實粉！</span>", a: {"fx": "badge", "t": "摩卡壺兩大鐵則", "sub": "水在閥下・粉不壓實"}, s: [["ding", 0.4]] },
    { c: "你煮摩卡壺有過<br><span class=\"acc\">水加太滿嗎？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "When brewing with a Moka pot, have you noticed a tiny brass screw on the side of the base?",
  "Veterans always warn you: \"Never fill water above that screw!\"",
  "What on earth is that little screw actually for?",
  "It's no ornament — it's your Moka pot's most critical lifeline: the safety pressure valve!",
  "A Moka pot works by heating the base so expanding air and steam pressure",
  "push hot water upward through the coffee grounds, brewing rich coffee into the top chamber.",
  "Normally, pressure inside sits around 1 to 2 atmospheres.",
  "Yet if your grounds are too fine or tamped too tightly and hot water can't get through,",
  "steam pressure builds rapidly, turning the pot into a mini pressure-cooker bomb!",
  "That's when the safety valve pops open with a hiss, venting excess steam before it can burst.",
  "If you greedily fill water past that valve and a clog ever happens,",
  "it sprays scalding water instead of steam — or can even jam and fail!",
  "Remember two golden rules: keep water below the valve, and never tamp the grounds down.",
  "Have you ever accidentally overfilled your Moka pot?"
];
