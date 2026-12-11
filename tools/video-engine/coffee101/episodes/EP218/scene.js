/* 咖啡101 EP218｜手沖水壺拿高跟拿低味道差超多（13 句，對應 align.json） */
window.EP_SCENE = {
  key: "咖啡101_EP218_手沖壺拿高拿低差別",
  title: "手沖水壺拿高跟拿低味道差超多",
  mood: "cafe_acoustic",
  sc: [
    { c: "手沖咖啡時有注意<br><span class=\"acc\">水壺拿多高嗎？</span>", a: {"fx": "pour", "t": "水壺高度差很大"}, s: [["pour", 0.3]] },
    { c: "短短<span class=\"acc\">五公分</span>差距<br>決定甜美或苦澀！", a: {"fx": "count", "to": 5, "u": "公分 · 決定乾淨甜美或苦澀"}, s: [["ding", 0.8]] },
    { c: "背後藏著超有趣<br><span class=\"acc\">流體力學！</span>", a: {"fx": "badge", "t": "流體力學", "sub": "水柱高度決定攪拌力"}, s: [["pop", 0.3]] },
    { c: "壓低、貼近液面<br><span class=\"acc\">慢慢柔沖</span>", a: {"fx": "pour", "t": "低位柔沖・水流平順"}, s: [["pour", 0.3]] },
    { c: "減少翻攪、溫失少<br><span class=\"acc\">喝起來乾淨溫潤</span>", a: {"fx": "cup_steam", "t": "乾淨、溫潤口感"}, s: [["cup", 0.3]] },
    { c: "適度拉高到水柱<br><span class=\"acc\">微震未斷臨界點</span>", a: {"fx": "pour", "bloom": true, "t": "適度拉高・臨界高度"}, s: [["pour", 0.3]] },
    { c: "帶氣泡產生湍流<br><span class=\"acc\">充分翻攪拉高萃取</span>", a: {"fx": "badge", "t": "均勻湍流", "sub": "充分翻攪・拉高萃取率"}, s: [["ding", 0.4]] },
    { c: "千萬別拉太高！<br><span class=\"acc\">散成水珠啪啦響</span>", a: {"fx": "stamp", "t": "別拉太高斷水珠"}, s: [["stamp", 0.45]] },
    { c: "空氣阻力太大<br><span class=\"acc\">翻不到底部的粉！</span>", a: {"fx": "compare", "l1": "臨界高度", "a": "充分翻攪粉床", "l2": "拉太高散開", "b": "只打在水面表層"}, s: [["pop", 0.3]] },
    { c: "流速快又在強攪<br><span class=\"acc\">高度沖太久……</span>", a: {"fx": "pour", "t": "過度翻攪風險"}, s: [["pour", 0.3]] },
    { c: "細粉沖底塞濾紙<br><span class=\"acc\">過萃變苦又變雜！</span>", a: {"fx": "stamp", "t": "過萃變苦變雜"}, s: [["buzz", 0.3]] },
    { c: "試試低位柔沖與<br><span class=\"acc\">臨界高度的差別</span>", a: {"fx": "compare", "l1": "低位柔沖", "a": "乾淨溫潤", "l2": "臨界高度", "b": "飽滿高萃取"}, s: [["ding", 0.4]] },
    { c: "你習慣貼近粉面<br><span class=\"acc\">還是拉高高沖？</span>", a: {"fx": "question"}, s: [["pop", 0.3]] }
  ]
};

window.EP_EN = [
  "When making pour-over coffee, do you pay attention to how high you hold the kettle?",
  "Don't underestimate a 5 cm difference — it decides between clean sweetness and harsh bitterness!",
  "It all comes down to fascinating fluid dynamics!",
  "Holding a gooseneck kettle low near the surface for a gentle pour keeps the stream smooth,",
  "minimizing agitation and heat loss for a cleaner, rounder cup.",
  "Raise the kettle moderately — right to the point where the stream shimmers without breaking into droplets —",
  "and it draws tiny bubbles into the bed, creating even turbulence that boosts extraction!",
  "Just don't pour too high: once the stream breaks into splashing droplets midair,",
  "air resistance robs its momentum so it only splashes the surface without stirring the bottom.",
  "At the same time, pouring fast at peak agitation height for too long",
  "drives fines to the bottom to clog the filter, causing over-extraction and bitter, muddy flavors!",
  "Next brew, compare a gentle low pour against that sweet-spot height.",
  "Do you usually pour close to the coffee bed or high up in the air?"
];
