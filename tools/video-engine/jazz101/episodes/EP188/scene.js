/* 爵士101 EP188｜爵士葬禮（12 句，對應 align.json） */
window.EP_SCENE = {
  key: '爵士101_EP188_爵士葬禮',
  title: '把葬禮變成派對的銅管樂隊',
  mood: 'hot',
  sc: [
    { c: '葬禮後半段<br><span class="acc">全場上街跳舞</span>', a: { fx: 'secondline' }, s: [['crowd', 0.1], ['drumfill', 1.4]] },
    { c: '葬禮的印象<br><span class="acc">安靜、哀傷</span>', a: { fx: 'spot', dim: 1 }, s: [['hush', 0.3]] },
    { c: '紐奧良百年<br><span class="acc">爵士葬禮</span>', a: { fx: 'pin', t: '紐奧良 · 爵士葬禮' }, s: [['pop', 0.3]] },
    { c: '出發時<br><span class="acc">沉重聖歌</span>', a: { fx: 'funeral' }, s: [['wind', 0.2]] },
    { c: '離開墓園後<br><span class="acc">鼓點響起</span>', a: 'i:drums', s: [['drumfill', 3.2]] },
    { c: '節奏瞬間加快<br><span class="acc">轉成派對</span>', a: { fx: 'tempo' }, s: [['drumfill', 0.8], ['applause', 1.5]] },
    { c: '街坊與路人<br><span class="acc">自動跟上</span>', a: 's:roots', s: [['crowd', 0.2]] },
    { c: '揮手帕、撐花傘<br><span class="acc">邊走邊跳舞</span>', a: { fx: 'secondline' }, s: [['bigapplause', 0.6]] },
    { c: '<span class="acc">Second Line</span><br>第二隊伍', a: { fx: 'marquee_fit', t: 'SECOND LINE', sub: '第二隊伍' }, s: [['ding', 0.4]] },
    { c: '前半哀悼死亡<br><span class="acc">後半慶祝活過</span>', a: { fx: 'contrast', l1: '前半段', a: '哀悼死亡', l2: '後半段', b: '慶祝活過' }, s: [['chord', 0.4]] },
    { c: '街頭銅管起家<br><span class="acc">帶進爵士史</span>', a: { fx: 'brassband' }, s: [['drumfill', 0.5]] },
    { c: '你的告別式<br><span class="acc">想放哪首歌？</span>', a: { fx: 'question' }, s: [['pop', 0.3]] }
  ]
};

window.EP_EN = [
  'In New Orleans, the second half of a funeral turns into a street dance with a brass band.',
  'Most people think of funerals as quiet and sorrowful.',
  'Yet in New Orleans, the birthplace of jazz, a century-old "jazz funeral" tradition lives on.',
  'As the procession sets off, the brass band plays slow, solemn hymns for the farewell.',
  'Once the burial ends and the procession leaves the cemetery, the leader cues the drums.',
  'The tempo suddenly kicks up, shifting straight into upbeat, joyful music.',
  'Neighbors and passersby naturally fall in line behind the main procession.',
  'Waving handkerchiefs and twirling parasols, they march and dance with family and friends.',
  'This crowd joining the celebration is locally called the "Second Line."',
  'To New Orleans, the first half mourns a death; the second celebrates a life lived.',
  'Many early jazz musicians started in these street brass bands, bringing marching grooves into jazz.',
  'If the day comes, what song would you want played at your farewell? Tell me in the comments.'
];
