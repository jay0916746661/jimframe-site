// 爵士101 補充特效（搭配 eng_ep.html 使用，不改動舊版 fx2.js）
function FX_EXTRA(a, lt, d) {
  var o = a || {}, s = '';
  switch (a.fx) {
    case 'funeral': {
      // 慢速沉重送葬隊伍＋銅管樂手剪影
      var x0 = -30 + lt * 18;
      s += '<rect x="0" y="470" width="760" height="90" fill="#091018"/>';
      // 柔和街燈光暈
      s += '<defs><radialGradient id="lampG" cx="50%" cy="20%" r="70%"><stop offset="0" stop-color="#E3A544" stop-opacity=".35"/><stop offset="1" stop-color="#E3A544" stop-opacity="0"/></radialGradient></defs>';
      s += '<circle cx="150" cy="140" r="150" fill="url(#lampG)"/>';
      s += '<rect x="146" y="130" width="8" height="340" fill="#2b3744"/><circle cx="150" cy="125" r="14" fill="#E3A544" opacity=".8"/>';
      // 4 位行進剪影（緩慢步伐）
      for (var k = 0; k < 4; k++) {
        var px = 170 + k * 130 + (x0 % 60), bob = Math.abs(Math.sin(lt * 2.2 + k)) * 5;
        s += '<g transform="translate(' + px + ' ' + (390 - bob) + ')">';
        s += '<circle cx="0" cy="-95" r="26" fill="#2b3744"/>';
        s += '<rect x="-24" y="-128" width="48" height="14" rx="4" fill="#1b2633"/><rect x="-34" y="-116" width="68" height="6" rx="3" fill="#1b2633"/>';
        s += '<path d="M-28 0 L-22 -65 L22 -65 L28 0 Z" fill="#1f2c3a"/>';
        s += '<rect x="-18" y="0" width="12" height="75" rx="5" fill="#1b2633"/><rect x="6" y="0" width="12" height="75" rx="5" fill="#1b2633"/>';
        // 銅管剪影
        if (k === 1 || k === 3) {
          s += '<path d="M18 -55 L70 -65 L86 -82 L86 -48 L70 -61" fill="none" stroke="' + A + '" stroke-width="6" stroke-linejoin="round"/>';
        }
        s += '</g>';
      }
      // 緩慢飄升的低沉音符
      for (var m = 0; m < 4; m++) {
        var q = ((lt * 0.25) + m * 0.25) % 1;
        s += T(260 + m * 110, 250 - q * 160, m % 2 ? '♩' : '♪', 40, BL, 0.65 * Math.sin(q * Math.PI), 700, 'DejaVu Sans');
      }
      return svg(s);
    }
    case 'secondline': {
      // 歡樂 Second Line：彩傘旋轉＋揮手帕＋律動音符
      var beat = Math.sin(lt * 9), jump = Math.abs(Math.sin(lt * 6)) * 22;
      s += '<rect x="0" y="480" width="760" height="80" fill="#14202e"/>';
      var cols = [A, '#e36b48', BL, '#72c99b'];
      for (var k = 0; k < 4; k++) {
        var px = 120 + k * 175, jb = Math.abs(Math.sin(lt * 6.5 + k * 1.1)) * 26;
        var tilt = Math.sin(lt * 6.5 + k) * 9;
        s += '<g transform="translate(' + px + ' ' + (420 - jb) + ') rotate(' + tilt + ')">';
        // 花傘
        if (k % 2 === 0) {
          var rot = Math.sin(lt * 5 + k) * 14;
          s += '<g transform="translate(36 -150) rotate(' + rot + ')">';
          s += '<line x1="0" y1="0" x2="0" y2="115" stroke="#c8d2dc" stroke-width="5"/>';
          s += '<path d="M-78 0 C-70 -68 70 -68 78 0 Z" fill="' + cols[k] + '" stroke="' + I + '" stroke-width="4"/>';
          s += '<path d="M-78 0 Q-58 14 -39 0 Q-20 14 0 0 Q20 14 39 0 Q58 14 78 0" fill="none" stroke="' + I + '" stroke-width="4"/>';
          s += '</g>';
        } else {
          // 揮舞白色手帕
          var wv = Math.sin(lt * 10 + k) * 20;
          s += '<g transform="translate(40 -130) rotate(' + wv + ')">';
          s += '<path d="M0 0 Q38 -35 62 -10 Q42 28 8 34 Z" fill="#F2E6CF" stroke="' + A + '" stroke-width="3"/>';
          s += '</g>';
        }
        // 跳舞人物
        s += '<circle cx="0" cy="-95" r="24" fill="' + I + '"/>';
        s += '<path d="M-24 -65 L24 -65 L32 0 L-32 0 Z" fill="' + cols[(k + 1) % 4] + '" opacity=".9"/>';
        s += '<path d="M-14 0 L-22 55 M14 0 L24 52" stroke="' + I + '" stroke-width="10" stroke-linecap="round"/>';
        s += '<path d="M-20 -55 L-46 -80 M20 -55 L42 -95" stroke="' + I + '" stroke-width="8" stroke-linecap="round"/>';
        s += '</g>';
      }
      for (var n = 0; n < 6; n++) {
        var q = ((lt * 0.7) + n / 6) % 1;
        s += T(80 + n * 120, 200 - q * 150, n % 2 ? '♫' : '♪', 44, A, 0.85 * Math.sin(q * Math.PI), 700, 'DejaVu Sans');
      }
      return svg(s);
    }
    case 'tempo': {
      // 節奏切換：左慢右快（從哀傷轉狂歡）
      var sw = lt > 1.2;
      var p = e3((lt - 1.2) / 0.4);
      var bpm = Math.round(62 + 128 * p);
      // 左半慢、右半快指標
      s += '<rect x="60" y="90" width="640" height="360" rx="28" fill="#131e2b" stroke="' + (sw ? A : G) + '" stroke-width="6"/>';
      s += T(380, 175, sw ? 'TEMPO UP!' : 'SLOW DIRGE', 42, sw ? A : BL, 1, 800, 'DejaVu Sans');
      s += T(380, 315, bpm + ' BPM', 106, sw ? A : I, 1, 900, 'DejaVu Sans');
      // 底部節拍點
      var spb = 60 / bpm, beat = Math.floor(lt / spb) % 4;
      for (var k = 0; k < 4; k++) {
        var on = k === beat;
        s += '<circle cx="' + (210 + k * 114) + '" cy="395" r="' + (on ? 24 : 16) + '" fill="' + (on ? (sw ? A : BL) : '#2a3847') + '"/>';
      }
      return svg(s);
    }
    case 'contrast': {
      // 左右對比卡（前半段哀悼 vs 後半段慶祝）
      var p1 = e3(lt / 0.45), p2 = e3((lt - 1.1) / 0.45);
      s += '<g opacity="' + p1 + '" transform="translate(0 ' + ((1 - p1) * 30) + ')">';
      s += '<rect x="40" y="80" width="320" height="400" rx="22" fill="#141e2a" stroke="' + BL + '" stroke-width="5"/>';
      s += T(200, 210, o.l1 || '前半段', 38, BL, 1, 700);
      s += T(200, 310, o.a || '哀悼死亡', 60, I, 1, 900, 'Noto Serif CJK TC');
      s += T(200, 410, o.i1 || '♩', 64, BL, 0.85, 700, 'DejaVu Sans');
      s += '</g>';
      s += '<g opacity="' + p2 + '" transform="translate(0 ' + ((1 - p2) * 30) + ')">';
      s += '<rect x="400" y="80" width="320" height="400" rx="22" fill="#231c10" stroke="' + A + '" stroke-width="6"/>';
      s += T(560, 210, o.l2 || '後半段', 38, A, 1, 700);
      s += T(560, 310, o.b || '慶祝活過', 60, A, 1, 900, 'Noto Serif CJK TC');
      s += T(560, 410, o.i2 || '♫', 64, A, 0.95, 700, 'DejaVu Sans');
      s += '</g>';
      return svg(s);
    }
    case 'brassband': {
      // 銅管樂隊小號＋鼓點
      var bob = Math.sin(lt * 8) * 8;
      s += '<g transform="translate(110 ' + (60 + bob) + ')">' + trumpet(16 + Math.sin(lt * 4) * 8, 1.05, I, A) + '</g>';
      for (var k = 0; k < 5; k++) {
        var q = ((lt * 0.65) + k * 0.2) % 1;
        s += '<circle cx="' + (640 + q * 90) + '" cy="' + (250 + (k - 2) * 34) + '" r="' + (10 + q * 16) + '" fill="none" stroke="' + A + '" stroke-width="4" opacity="' + (1 - q) + '"/>';
      }
      return svg(s);
    }
    case 'marquee_fit': {
      // 自適應字距的劇院發光招牌，避免長英文超出框線
      var txt = o.t || 'SECOND LINE';
      var fsz = txt.length > 9 ? Math.round(520 / txt.length * 1.15) : 64;
      s += '<rect x="330" y="340" width="100" height="190" fill="#1b2633"/>';
      s += '<rect x="60" y="130" width="640" height="220" rx="16" fill="#4a1418" stroke="' + A + '" stroke-width="6"/>';
      for (var k = 0; k < 14; k++) {
        var on = (Math.floor(lt * 6) + k) % 2 === 0;
        var col = on ? '#fff2a8' : '#7a5a20';
        s += '<circle cx="' + (85 + k * 45) + '" cy="150" r="7" fill="' + col + '"/>';
        s += '<circle cx="' + (85 + k * 45) + '" cy="330" r="7" fill="' + col + '"/>';
      }
      s += T(380, 245, txt, fsz, '#F7DC8C', 1, 900, 'DejaVu Serif');
      if (o.sub) s += T(380, 305, o.sub, 34, I, 0.95, 700);
      return svg(s);
    }
  }
  return '';
}
