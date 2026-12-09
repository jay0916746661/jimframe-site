/* 咖啡101 EP173｜蛋咖啡（11 句，對應 align.json） */
window.EP_SCENE = {
  key: '咖啡101_EP173_蛋咖啡',
  title: '越南蛋咖啡',
  mood: 'cafe_acoustic',
  sc: [
    { c: '咖啡裡加<br><span class="acc">生蛋黃？</span>', a: { fx: 'eggcoffee', label: true }, s: [['pour', 0.2], ['cup', 1.8]] },
    { c: '紅了<span class="acc">八十年</span><br>越南蛋咖啡', a: { fx: 'count', to: 80, u: '年 · 越南河內經典' }, s: [['ding', 1.2]] },
    { c: '越南<br><span class="acc">河內必喝</span>', a: { fx: 'hanoi_pin', t: '越南 · 河內', sub: 'HANOI, VIETNAM' }, s: [['pop', 0.3]] },
    { c: '第一反應：<br><span class="acc">不會很腥嗎？</span>', a: { fx: 'bubble', t: '不會很腥嗎？' }, s: [['pop', 0.4]] },
    { c: '其實<br><span class="acc">完全不會！</span>', a: { fx: 'stamp', t: '完全不會' }, s: [['stamp', 0.45]] },
    { c: '高速打發<br><span class="acc">綿密奶蓋</span>', a: { fx: 'whisk' }, s: [['whisk', 0.3], ['pour', 4.5]] },
    { c: '喝起來像<br><span class="acc">液態提拉米蘇</span>', a: { fx: 'dessert', t: '卡士達 · 液態提拉米蘇' }, s: [['spoon', 0.5], ['shimmer', 1.8]] },
    { c: '誕生背後<br><span class="acc">一場危機</span>', a: { fx: 'milkcrisis', t: '鮮奶短缺' }, s: [['stamp', 0.6]] },
    { c: '<span class="acc">1946</span> 河內<br>鮮奶短缺', a: { fx: 'year', v: 1946 }, s: [['tick', 0.2], ['tick', 0.7], ['tick', 1.2]] },
    { c: '蛋黃取代鮮奶<br><span class="acc">一炮而紅</span>', a: { fx: 'coffeeshop', t: 'CAFÉ GIẢNG · 1946' }, s: [['shopbell', 0.4], ['cup', 2.8]] },
    { c: '你敢挑戰<br><span class="acc">蛋咖啡嗎？</span>', a: { fx: 'eggcoffee', label: false }, s: [['steam', 0.2]] }
  ]
};

window.EP_EN = [
  'Whipped raw egg yolk on hot coffee — would you dare try it?',
  'Popular in Vietnam for 80 years, egg coffee tastes like liquid tiramisu!',
  'Anyone who has visited Hanoi has surely heard of this unique egg coffee.',
  'When people hear "raw egg yolk," their first reaction is: "Won\'t it taste eggy?"',
  'Not at all!',
  'Egg yolk, condensed milk, and sugar are whipped into foam over hot Vietnamese coffee.',
  'With no eggy smell, it tastes just like melted custard or liquid tiramisu.',
  'This drink was actually born out of a crisis.',
  'Around 1946, wartime milk shortages hit Hanoi, and hotel bartender Nguyen Van Giang stepped in.',
  'He swapped milk for whipped egg yolk — a huge hit that led to his own café, still famous today.',
  'Next time you visit Vietnam, would you try egg coffee? Tell me in the comments!'
];
