// 咖啡101 專屬手繪 SVG 特效與暖奶油底色通用特效
function FX_COFFEE(a, lt, d) {
  var o = a || {}, s = '';
  var A = '#B85D19', I = '#2B1B12', G = '#8A7463', R = '#C83E37', BL = '#4A6FA5', CREAM = '#FFFDF8', ESPR = '#3B2314', GOLD = '#E8B84B';

  function steam(cx, y0, lt, cnt) {
    var r = '';
    cnt = cnt || 3;
    for (var k = 0; k < cnt; k++) {
      var q = ((lt * 0.45) + k / cnt) % 1;
      var x = cx + (k - (cnt - 1) / 2) * 34 + Math.sin(lt * 3 + k * 2) * 10;
      var y = y0 - q * 110;
      r += '<path d="M' + x + ' ' + y + ' q-14 -22 0 -44 q14 -22 0 -44" fill="none" stroke="' + A + '" stroke-width="5" stroke-linecap="round" opacity="' + (0.55 * Math.sin(q * Math.PI)) + '"/>';
    }
    return r;
  }

  switch (a.fx) {
    case 'eggcoffee': {
      // 越南蛋咖啡玻璃杯：下層黑咖啡、上層金黃綿密蛋奶泡＋熱氣
      var p = e3(lt / 0.7), foamH = 120 * e3((lt - 0.3) / 0.8);
      // 托盤
      s += '<ellipse cx="380" cy="485" rx="195" ry="26" fill="#DECBB0" stroke="' + I + '" stroke-width="4"/>';
      // 把手
      s += '<path d="M495 250 C570 250 570 400 490 405" fill="none" stroke="' + I + '" stroke-width="14" stroke-linecap="round"/>';
      s += '<path d="M495 250 C570 250 570 400 490 405" fill="none" stroke="' + CREAM + '" stroke-width="6" stroke-linecap="round"/>';
      // 玻璃杯外框
      s += '<path d="M250 185 L275 465 C280 480 480 480 485 465 L510 185 Z" fill="' + CREAM + '" opacity=".85"/>';
      // 濃縮黑咖啡底層
      s += '<path d="M266 330 L277 460 C282 472 478 472 483 460 L494 330 Z" fill="' + ESPR + '"/>';
      // 綿密金黃蛋奶泡上層（隨時間厚起來）
      var fy = 335 - foamH;
      s += '<path d="M256 ' + fy + ' L266 338 L494 338 L504 ' + fy + ' Z" fill="#F6D57A"/>';
      s += '<ellipse cx="380" cy="' + fy + '" rx="124" ry="22" fill="#FCE5A2" stroke="#E0B24C" stroke-width="3"/>';
      // 可可粉點綴
      if (o.cocoa !== false) {
        for (var k = 0; k < 12; k++) {
          var cx = 315 + ((k * 37) % 130), cy = fy - 6 + ((k * 19) % 14);
          s += '<circle cx="' + cx + '" cy="' + cy + '" r="3.5" fill="' + ESPR + '" opacity=".55"/>';
        }
      }
      // 杯身玻璃高光與輪廓
      s += '<path d="M250 185 L275 465 C280 480 480 480 485 465 L510 185" fill="none" stroke="' + I + '" stroke-width="6" stroke-linejoin="round"/>';
      s += '<ellipse cx="380" cy="185" rx="130" ry="20" fill="none" stroke="' + I + '" stroke-width="5"/>';
      s += '<line x1="286" y1="220" x2="298" y2="435" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".5"/>';
      // 標籤箭頭
      if (o.label) {
        s += T(630, 270, '蛋黃奶泡', 32, A, e3((lt - 0.8) / 0.4), 700);
        s += T(630, 410, '熱越南咖啡', 32, I, e3((lt - 1.1) / 0.4), 700);
      }
      s += steam(380, 155, lt, 3);
      return svg(s);
    }

    case 'whisk': {
      // 高速打發蛋黃＋煉乳＋糖
      var ang = lt * 480, bob = Math.sin(lt * 18) * 6;
      // 碗
      s += '<path d="M170 280 C170 460 590 460 590 280 Z" fill="' + CREAM + '" stroke="' + I + '" stroke-width="7"/>';
      // 金黃泡沫液面
      s += '<ellipse cx="380" cy="285" rx="205" ry="42" fill="#F8D878" stroke="#D9A136" stroke-width="4"/>';
      // 漩渦紋
      s += '<g transform="translate(380 285) rotate(' + (ang * 0.5) + ')">';
      s += '<path d="M-120 0 C-80 -22 80 -22 120 0 C80 22 -80 22 -120 0" fill="none" stroke="#FFF4CC" stroke-width="6" opacity=".8"/>';
      s += '<circle cx="55" cy="-6" r="14" fill="#FFF8DC" opacity=".85"/><circle cx="-65" cy="8" r="10" fill="#FFF8DC" opacity=".8"/>';
      s += '</g>';
      // 打蛋器（上下震動旋轉）
      s += '<g transform="translate(' + (380 + Math.sin(lt * 16) * 26) + ' ' + (220 + bob) + ') rotate(-12)">';
      s += '<rect x="-12" y="-175" width="24" height="115" rx="12" fill="' + A + '" stroke="' + I + '" stroke-width="4"/>';
      s += '<ellipse cx="0" cy="10" rx="46" ry="74" fill="none" stroke="' + I + '" stroke-width="5"/>';
      s += '<ellipse cx="0" cy="10" rx="24" ry="74" fill="none" stroke="' + I + '" stroke-width="4"/>';
      s += '<line x1="0" y1="-60" x2="0" y2="84" stroke="' + I + '" stroke-width="4"/>';
      s += '</g>';
      // 三種原料標籤
      var items = ['蛋黃', '煉乳', '糖'];
      for (var k = 0; k < 3; k++) {
        var pp = eb((lt - 0.25 - k * 0.35) / 0.35);
        s += '<g transform="translate(' + (170 + k * 210) + ' 500) scale(' + Math.max(0, pp) + ')">';
        s += '<rect x="-78" y="-34" width="156" height="64" rx="32" fill="' + CREAM + '" stroke="' + A + '" stroke-width="4"/>';
        s += T(0, 10, items[k], 34, I, 1, 800);
        s += '</g>';
      }
      return svg(s);
    }

    case 'dessert': {
      // 提拉米蘇 / 液態卡士達醬
      var dip = Math.sin(lt * 2.5) * 10;
      // 甜點杯
      s += '<path d="M210 250 L245 450 C252 475 508 475 515 450 L550 250 Z" fill="' + CREAM + '" stroke="' + I + '" stroke-width="6"/>';
      // 層次：濃縮咖啡浸潤＋馬斯卡彭卡士達＋可可粉
      s += '<path d="M242 385 L248 446 C255 466 505 466 512 446 L518 385 Z" fill="#4A2C18"/>';
      s += '<path d="M225 305 L242 385 L518 385 L535 305 Z" fill="#F9E3A6"/>';
      s += '<path d="M214 256 L225 305 L535 305 L546 256 Z" fill="#6E4023"/>';
      // 湯匙舀起
      s += '<g transform="translate(460 ' + (180 + dip) + ') rotate(-28)">';
      s += '<rect x="0" y="-12" width="210" height="20" rx="10" fill="#B69F8A" stroke="' + I + '" stroke-width="4"/>';
      s += '<ellipse cx="-26" cy="-2" rx="54" ry="26" fill="#D4C2AE" stroke="' + I + '" stroke-width="4"/>';
      s += '<ellipse cx="-26" cy="-12" rx="44" ry="18" fill="#FCE5A2"/>';
      s += '</g>';
      // 閃亮星星
      for (var k = 0; k < 5; k++) {
        var q = ((lt * 0.6) + k * 0.2) % 1;
        s += T(150 + k * 115, 160 + (k % 2) * 40, '✦', 36, A, 0.85 * Math.sin(q * Math.PI), 700, 'DejaVu Sans');
      }
      s += T(380, 525, o.t || '液態提拉米蘇', 42, A, e3((lt - 0.5) / 0.4), 900, 'Noto Serif CJK TC');
      return svg(s);
    }

    case 'milkcrisis': {
      // 1946 鮮奶短缺危機：空牛奶瓶＋紅章
      var p = e3(lt / 0.4);
      // 牛奶瓶外框（幾乎空了，只剩底部一點點）
      s += '<g transform="translate(380 285)" opacity="' + p + '">';
      s += '<path d="M-45 -210 L45 -210 L45 -150 L95 -70 L95 165 C95 185 80 195 60 195 L-60 195 C-80 195 -95 185 -95 165 L-95 -70 L-45 -150 Z" fill="' + CREAM + '" stroke="' + I + '" stroke-width="7" stroke-linejoin="round"/>';
      s += '<rect x="-52" y="-224" width="104" height="22" rx="8" fill="' + A + '" stroke="' + I + '" stroke-width="4"/>';
      // 瓶身標籤
      s += '<rect x="-72" y="-10" width="144" height="90" rx="8" fill="#EFE4D2" stroke="' + G + '" stroke-width="3"/>';
      s += T(0, 48, 'MILK', 44, G, 0.9, 900, 'DejaVu Sans');
      // 瓶底只剩極少液體
      s += '<path d="M-88 155 L88 155 L88 165 C88 180 76 188 58 188 L-58 188 C-76 188 -88 180 -88 165 Z" fill="#E6DFD3"/>';
      s += '</g>';
      s += stampG(o.t || '鮮奶短缺', lt, 380, 300);
      return svg(s);
    }

    case 'coffeeshop': {
      // 河內老牌咖啡店門面
      var p = e3(lt / 0.5);
      s += '<g opacity="' + p + '">';
      // 建築本體
      s += '<rect x="130" y="130" width="500" height="360" rx="14" fill="#EFE0C6" stroke="' + I + '" stroke-width="6"/>';
      // 遮雨棚條紋
      for (var k = 0; k < 5; k++) {
        s += '<path d="M' + (120 + k * 104) + ' 205 L' + (224 + k * 104) + ' 205 L' + (214 + k * 104) + ' 265 L' + (130 + k * 104) + ' 265 Z" fill="' + (k % 2 ? A : CREAM) + '" stroke="' + I + '" stroke-width="4"/>';
      }
      // 招牌
      s += '<rect x="160" y="90" width="440" height="85" rx="12" fill="' + ESPR + '" stroke="' + A + '" stroke-width="5"/>';
      s += T(380, 143, o.t || 'CAFÉ GIẢNG · 1946', 32, '#FCE5A2', 1, 900, 'DejaVu Sans');
      // 門與溫暖窗光
      s += '<rect x="180" y="295" width="160" height="195" rx="8" fill="#6E4023" stroke="' + I + '" stroke-width="5"/>';
      s += '<rect x="200" y="315" width="120" height="85" rx="4" fill="#FCE5A2" opacity="' + (0.75 + 0.15 * Math.sin(lt * 4)) + '"/>';
      s += '<rect x="385" y="305" width="195" height="125" rx="8" fill="#FCE5A2" stroke="' + I + '" stroke-width="5" opacity="' + (0.8 + 0.15 * Math.sin(lt * 4)) + '"/>';
      // 窗內小咖啡杯剪影
      s += '<path d="M455 370 L462 410 L504 410 L511 370 Z" fill="' + ESPR + '"/>';
      s += steam(483, 355, lt, 2);
      s += '</g>';
      return svg(s);
    }

    case 'hanoi_pin': {
      // 暖色系地圖釘（適用越南河內或任何產地）
      var p = eb((lt - 0.2) / 0.4);
      s += '<rect x="60" y="60" width="640" height="390" rx="28" fill="#EFE2CD" stroke="#D5C1A1" stroke-width="4"/>';
      // 暖色地圖等高線與河流
      s += '<path d="M80 350 C200 310 310 390 430 330 S620 310 680 350" stroke="' + BL + '" stroke-width="34" fill="none" opacity=".35" stroke-linecap="round"/>';
      s += '<path d="M120 150 Q260 110 390 170 T640 140" stroke="#D5C1A1" stroke-width="4" fill="none" stroke-dasharray="10 10"/>';
      s += '<g transform="translate(380 ' + (310 - 40 * (1 - p)) + ') scale(' + Math.max(0, p) + ')">';
      s += '<path d="M0 0 C-70 -90 -70 -200 0 -200 C70 -200 70 -90 0 0 Z" fill="' + R + '" stroke="' + I + '" stroke-width="5"/>';
      s += '<circle cy="-135" r="28" fill="' + CREAM + '"/>';
      s += '</g>';
      s += T(380, 505, o.t || '越南 · 河內', 54, I, e3((lt - 0.45) / 0.3), 900, 'Noto Serif CJK TC');
      s += T(380, 548, o.sub || 'HANOI, VIETNAM', 28, A, e3((lt - 0.55) / 0.3), 700, 'DejaVu Sans');
      return svg(s);
    }

    case 'cup_steam': {
      // 經典手繪熱咖啡杯＋冒煙
      var p = e3(lt / 0.5);
      s += '<g opacity="' + p + '">';
      s += '<ellipse cx="380" cy="465" rx="205" ry="28" fill="#DECBB0" stroke="' + I + '" stroke-width="5"/>';
      s += '<path d="M510 265 C595 265 595 395 495 405" fill="none" stroke="' + I + '" stroke-width="16" stroke-linecap="round"/>';
      s += '<path d="M510 265 C595 265 595 395 495 405" fill="none" stroke="' + CREAM + '" stroke-width="7" stroke-linecap="round"/>';
      s += '<path d="M235 235 C235 445 275 465 380 465 C485 465 525 445 525 235 Z" fill="' + CREAM + '" stroke="' + I + '" stroke-width="7"/>';
      s += '<ellipse cx="380" cy="235" rx="145" ry="28" fill="' + ESPR + '" stroke="' + I + '" stroke-width="6"/>';
      s += '<ellipse cx="380" cy="235" rx="115" ry="18" fill="#6F4222" opacity=".7"/>';
      s += steam(380, 190, lt, 3);
      if (o.t) s += T(380, 365, o.t, 44, A, 1, 900, 'Noto Serif CJK TC');
      s += '</g>';
      return svg(s);
    }

    case 'year': {
      // 亮色奶油底適配的日曆翻年份
      var v = o.v || 1946;
      var n = Math.round(v - 25 + 25 * e3(lt / 1.2));
      s += '<rect x="190" y="75" width="380" height="380" rx="24" fill="' + CREAM + '" stroke="' + I + '" stroke-width="6"/>';
      s += '<rect x="190" y="75" width="380" height="90" rx="24" fill="' + A + '"/>';
      s += '<rect x="190" y="135" width="380" height="30" fill="' + A + '"/>';
      s += '<rect x="250" y="45" width="20" height="70" rx="10" fill="' + I + '"/><rect x="490" y="45" width="20" height="70" rx="10" fill="' + I + '"/>';
      s += T(380, 355, n, 118, I, 1, 900, 'DejaVu Sans');
      return svg(s);
    }

    case 'count': {
      var to = o.to || 80, val = Math.round(to * e3(lt / 1.3));
      var str = val >= 10000 ? val.toLocaleString() : String(val);
      s += '<rect x="70" y="100" width="620" height="340" rx="28" fill="' + CREAM + '" stroke="' + A + '" stroke-width="6"/>';
      s += T(380, 295, str, 150, A, 1, 900, 'DejaVu Sans');
      if (o.u) s += T(380, 385, o.u, 40, I, 1, 700);
      return svg(s);
    }

    case 'question': {
      var sc = 0.85 + 0.15 * eb(lt / 0.5), wob = Math.sin(lt * 3) * 6;
      s += '<g transform="translate(380 275) scale(' + sc + ') rotate(' + wob + ')">';
      s += '<circle r="195" fill="' + CREAM + '" stroke="' + A + '" stroke-width="10"/>';
      s += T(0, 88, '？', 240, A, 1, 900, 'Noto Serif CJK TC');
      s += '</g>';
      return svg(s);
    }

    case 'bubble': {
      var p = eb((lt - 0.3) / 0.4);
      s += '<g transform="translate(380 260) scale(' + Math.max(0, p) + ')">';
      s += '<path d="M-280 -140 h560 a40 40 0 0 1 40 40 v160 a40 40 0 0 1 -40 40 h-380 l-80 70 l10 -70 h-110 a40 40 0 0 1 -40 -40 v-160 a40 40 0 0 1 40 -40 z" fill="' + CREAM + '" stroke="' + I + '" stroke-width="7"/>';
      s += T(0, 30, o.t || '不會很腥嗎？', 76, I, 1, 900, 'Noto Serif CJK TC');
      s += '</g>';
      return svg(s);
    }

    case 'stamp': {
      s += '<rect x="160" y="80" width="440" height="380" rx="14" fill="' + CREAM + '" stroke="' + I + '" stroke-width="5"/>';
      for (var k = 0; k < 6; k++) {
        s += '<line x1="205" x2="555" y1="' + (140 + k * 50) + '" y2="' + (140 + k * 50) + '" stroke="#D9C8B2" stroke-width="3"/>';
      }
      s += stampG(o.t || '完全不會', lt, 380, 270);
      return svg(s);
    }

    case 'truefalse': {
      var p1 = e3(lt / 0.45), p2 = e3((lt - 1.0) / 0.45);
      s += '<g opacity="' + p1 + '"><rect x="40" y="95" width="320" height="360" rx="22" fill="' + CREAM + '" stroke="' + G + '" stroke-width="5"/>';
      s += T(200, 190, o.l1 || '第一反應', 36, G, 1, 700);
      s += T(200, 300, o.a || '會很腥？', 56, I, 1, 900, 'Noto Serif CJK TC');
      s += T(200, 395, '✕', 64, R, 0.9, 900, 'DejaVu Sans') + '</g>';
      s += '<g opacity="' + p2 + '"><rect x="400" y="95" width="320" height="360" rx="22" fill="#FFF7E6" stroke="' + A + '" stroke-width="6"/>';
      s += T(560, 190, o.l2 || '實際口感', 36, A, 1, 700);
      s += T(560, 300, o.b || '完全不會！', 56, A, 1, 900, 'Noto Serif CJK TC');
      s += T(560, 395, '✓', 64, '#2E8B57', 0.95, 900, 'DejaVu Sans') + '</g>';
      return svg(s);
    }

    case 'pour': {
      // 鵝頸手沖壺注水進濾杯（支援 o.bloom 悶蒸、o.t 標籤）
      var tilt = -12 + Math.sin(lt * 2.5) * 4;
      // 濾杯＋下壺
      s += '<path d="M270 300 L490 300 L430 400 L330 400 Z" fill="' + CREAM + '" stroke="' + I + '" stroke-width="6" stroke-linejoin="round"/>';
      s += '<path d="M315 395 L445 395 L470 505 C472 520 288 520 290 505 Z" fill="' + CREAM + '" stroke="' + I + '" stroke-width="6"/>';
      s += '<path d="M304 455 L456 455 L466 502 C468 514 292 514 294 502 Z" fill="' + ESPR + '"/>';
      // 咖啡粉層
      s += '<ellipse cx="380" cy="335" rx="78" ry="18" fill="#5C361D"/>';
      if (o.bloom) {
        for (var k = 0; k < 6; k++) {
          var q = ((lt * 0.9) + k * 0.17) % 1;
          s += '<circle cx="' + (335 + k * 18) + '" cy="' + (330 - q * 22) + '" r="' + (4 + q * 5) + '" fill="#D9A15B" opacity="' + (1 - q) + '"/>';
        }
      }
      // 細長水流
      var flow = Math.sin(lt * 14) * 3;
      s += '<path d="M480 155 Q425 220 ' + (380 + flow) + ' 332" fill="none" stroke="#6FA8DC" stroke-width="8" stroke-linecap="round" opacity=".85"/>';
      // 鵝頸手沖壺
      s += '<g transform="translate(550 140) rotate(' + tilt + ')">';
      s += '<path d="M-75 18 C-40 18 -30 55 0 55" fill="none" stroke="' + I + '" stroke-width="10" stroke-linecap="round"/>';
      s += '<path d="M0 -30 L85 -30 L100 80 L-15 80 Z" fill="' + A + '" stroke="' + I + '" stroke-width="6" stroke-linejoin="round"/>';
      s += '<path d="M92 -10 C138 -10 138 60 96 65" fill="none" stroke="' + I + '" stroke-width="10" stroke-linecap="round"/>';
      s += '</g>';
      if (o.t) s += T(380, 545, o.t, 36, A, 1, 800);
      return svg(s);
    }

    case 'cheese': {
      // 芬蘭起司咖啡：木杯＋熱咖啡＋起司塊
      s += '<path d="M210 220 C210 430 265 460 380 460 C495 460 550 430 550 220 Z" fill="#C48F5A" stroke="' + I + '" stroke-width="7"/>';
      s += '<path d="M545 270 L615 270 C630 270 630 330 615 330 L535 330" fill="#B57E49" stroke="' + I + '" stroke-width="6"/>';
      s += '<ellipse cx="380" cy="220" rx="170" ry="30" fill="' + ESPR + '" stroke="' + I + '" stroke-width="6"/>';
      // 浸在咖啡裡的起司塊（微浮動）
      var bob = Math.sin(lt * 3) * 6;
      for (var k = 0; k < 3; k++) {
        var cx = 310 + k * 65, cy = 220 + (k % 2 ? 12 : -4) + bob * (k % 2 ? -1 : 1);
        s += '<rect x="' + (cx - 28) + '" y="' + (cy - 22) + '" width="56" height="40" rx="8" fill="#F8DE88" stroke="' + I + '" stroke-width="4" transform="rotate(' + ((k - 1) * 14) + ' ' + cx + ' ' + cy + ')"/>';
      }
      s += steam(380, 175, lt, 3);
      if (o.t) s += T(380, 520, o.t, 40, A, 1, 900, 'Noto Serif CJK TC');
      return svg(s);
    }

    case 'charcoal': {
      // 印尼木炭咖啡：燒紅木炭＋黑咖啡沸騰冒白煙
      var drop = e3(lt / 0.8), cy = 80 + drop * 170;
      s += '<path d="M240 245 L265 465 C270 482 490 482 495 465 L520 245 Z" fill="' + CREAM + '" stroke="' + I + '" stroke-width="7"/>';
      s += '<path d="M250 290 L268 460 C273 472 487 472 492 460 L510 290 Z" fill="' + ESPR + '"/>';
      // 燒紅發光木炭
      var glow = 0.7 + 0.3 * Math.sin(lt * 10);
      s += '<g transform="translate(380 ' + cy + ') rotate(12)">';
      s += '<rect x="-48" y="-26" width="96" height="52" rx="12" fill="#2A1D1A" stroke="#FF5722" stroke-width="6"/>';
      s += '<rect x="-34" y="-12" width="68" height="24" rx="6" fill="#FF6E2B" opacity="' + glow + '"/>';
      s += '</g>';
      // 滋滋白煙＋沸騰氣泡
      for (var k = 0; k < 6; k++) {
        var q = ((lt * 0.8) + k / 6) % 1;
        s += '<circle cx="' + (300 + k * 32) + '" cy="' + (255 - q * 110) + '" r="' + (12 + q * 16) + '" fill="#FFFDF8" opacity="' + (0.65 * Math.sin(q * Math.PI)) + '"/>';
      }
      if (o.t) s += T(380, 530, o.t, 40, A, 1, 900, 'Noto Serif CJK TC');
      return svg(s);
    }

    case 'grinder': {
      // 咖啡豆磨成粉＋香氣飄散
      var rot = lt * 260;
      // 上方豆倉＋手搖磨豆機
      s += '<path d="M295 120 L465 120 L435 215 L325 215 Z" fill="#DECBB0" stroke="' + I + '" stroke-width="6"/>';
      s += '<rect x="305" y="215" width="150" height="215" rx="14" fill="#9E6234" stroke="' + I + '" stroke-width="6"/>';
      // 把手旋轉
      s += '<line x1="380" y1="85" x2="' + (380 + Math.cos(rot * Math.PI / 180) * 95) + '" y2="85" stroke="' + I + '" stroke-width="8" stroke-linecap="round"/>';
      s += '<circle cx="' + (380 + Math.cos(rot * Math.PI / 180) * 95) + '" cy="85" r="16" fill="' + A + '" stroke="' + I + '" stroke-width="4"/>';
      // 飄散香氣粒子
      for (var k = 0; k < 8; k++) {
        var q = ((lt * 0.55) + k / 8) % 1;
        var ang = (k / 8) * Math.PI * 2;
        var px = 380 + Math.cos(ang) * (95 + q * 150), py = 270 + Math.sin(ang) * (55 + q * 110);
        s += '<circle cx="' + px + '" cy="' + py + '" r="' + (7 * (1 - q * 0.5)) + '" fill="' + A + '" opacity="' + (0.75 * (1 - q)) + '"/>';
      }
      if (o.t) s += T(380, 500, o.t, 40, I, 1, 900, 'Noto Serif CJK TC');
      return svg(s);
    }

    case 'pressure': {
      // 濃縮咖啡機壓力表（只顯示傳入的 o.t，絕不捏造數字）
      var ang = -110 + e3(lt / 0.9) * (o.ang || 160);
      s += '<circle cx="380" cy="255" r="175" fill="' + CREAM + '" stroke="' + I + '" stroke-width="10"/>';
      s += '<circle cx="380" cy="255" r="152" fill="none" stroke="#DECBB0" stroke-width="4"/>';
      // 刻度
      for (var k = 0; k < 9; k++) {
        var a0 = (-135 + k * 33.75) * Math.PI / 180;
        s += '<line x1="' + (380 + Math.cos(a0) * 125) + '" y1="' + (255 + Math.sin(a0) * 125) + '" x2="' + (380 + Math.cos(a0) * 145) + '" y2="' + (255 + Math.sin(a0) * 145) + '" stroke="' + (k >= 6 ? R : I) + '" stroke-width="6" stroke-linecap="round"/>';
      }
      // 指針
      s += '<g transform="translate(380 255) rotate(' + ang + ')">';
      s += '<line x1="0" y1="20" x2="0" y2="-120" stroke="' + R + '" stroke-width="9" stroke-linecap="round"/>';
      s += '<circle r="18" fill="' + I + '"/>';
      s += '</g>';
      if (o.t) s += T(380, 495, o.t, 52, A, 1, 900, 'Noto Serif CJK TC');
      return svg(s);
    }

    case 'frappe': {
      // 冰沙咖啡杯（完全無商標！）
      s += '<line x1="415" y1="55" x2="395" y2="210" stroke="#2E8B57" stroke-width="14" stroke-linecap="round"/>';
      // 圓頂蓋＋鮮奶油
      s += '<path d="M270 215 C270 115 490 115 490 215 Z" fill="' + CREAM + '" stroke="' + I + '" stroke-width="6"/>';
      s += '<path d="M300 212 C310 155 450 155 460 212 Z" fill="#FFF7E2"/>';
      // 透明杯身＋冰沙
      s += '<path d="M265 215 L298 470 C302 486 458 486 462 470 L495 215 Z" fill="#C99665" stroke="' + I + '" stroke-width="7" stroke-linejoin="round"/>';
      s += '<path d="M276 260 L299 462 L461 462 L484 260 Z" fill="#B07A48" opacity=".6"/>';
      if (o.t) s += T(380, 535, o.t, 40, A, 1, 900, 'Noto Serif CJK TC');
      return svg(s);
    }

    case 'beans': {
      // 咖啡豆圖示（可設定 o.col1 / o.col2 呈現淺焙深焙、咖啡花、瑕疵豆等）
      var c1 = o.col1 || '#6E4023', c2 = o.col2 || '#9C6234';
      var bob = Math.sin(lt * 3) * 8;
      var pos = [[230, 270, -20, 1.05, c1], [380, 240, 12, 1.2, c2], [530, 285, -14, 1.0, c1]];
      for (var k = 0; k < pos.length; k++) {
        var b = pos[k];
        s += '<g transform="translate(' + b[0] + ' ' + (b[1] + (k % 2 ? bob : -bob)) + ') rotate(' + b[2] + ') scale(' + b[3] + ')">';
        s += '<ellipse cx="0" cy="0" rx="58" ry="82" fill="' + b[4] + '" stroke="' + I + '" stroke-width="6"/>';
        s += '<path d="M0 -74 C-18 -25 18 25 0 74" fill="none" stroke="' + CREAM + '" stroke-width="6" stroke-linecap="round"/>';
        s += '</g>';
      }
      if (o.t) s += T(380, 470, o.t, 46, I, 1, 900, 'Noto Serif CJK TC');
      if (o.sub) s += T(380, 520, o.sub, 32, A, 1, 700);
      return svg(s);
    }

    case 'compare': {
      // 暖奶油風通用左右對比卡（完全由 o.l1/o.a/o.l2/o.b 控制，不捏造任何數字）
      var p1 = e3(lt / 0.45), p2 = e3((lt - 0.9) / 0.45);
      s += '<g opacity="' + p1 + '" transform="translate(0 ' + ((1 - p1) * 24) + ')">';
      s += '<rect x="35" y="95" width="325" height="365" rx="24" fill="' + CREAM + '" stroke="' + G + '" stroke-width="5"/>';
      s += T(198, 195, o.l1 || '', 34, G, 1, 700);
      s += T(198, 300, o.a || '', 54, I, 1, 900, 'Noto Serif CJK TC');
      if (o.s1) s += T(198, 385, o.s1, 30, G, 1, 700);
      s += '</g>';
      s += '<g opacity="' + p2 + '" transform="translate(0 ' + ((1 - p2) * 24) + ')">';
      s += '<rect x="400" y="95" width="325" height="365" rx="24" fill="#FFF7E6" stroke="' + A + '" stroke-width="6"/>';
      s += T(562, 195, o.l2 || '', 34, A, 1, 700);
      s += T(562, 300, o.b || '', 54, A, 1, 900, 'Noto Serif CJK TC');
      if (o.s2) s += T(562, 385, o.s2, 30, I, 1, 700);
      s += '</g>';
      return svg(s);
    }

    case 'badge': {
      // 暖奶油風重點大字徽章（適合呈現口白裡專有名詞、比例、分級等）
      var sc = 0.9 + 0.1 * eb(lt / 0.45);
      s += '<g transform="translate(380 270) scale(' + sc + ')">';
      s += '<rect x="-300" y="-145" width="600" height="290" rx="28" fill="' + CREAM + '" stroke="' + A + '" stroke-width="7"/>';
      var tstr = o.t || '';
      var fsz = tstr.length > 8 ? 64 : (tstr.length > 5 ? 86 : 112);
      s += T(0, 22, tstr, fsz, A, 1, 900, 'Noto Serif CJK TC');
      if (o.sub) s += T(0, 98, o.sub, 36, I, 1, 700);
      s += '</g>';
      return svg(s);
    }

    case 'clock_c': {
      // 暖奶油風時鐘（不預設任何數字，只顯示口白裡傳入的 o.t）
      var handAng = lt * 120;
      s += '<circle cx="380" cy="245" r="165" fill="' + CREAM + '" stroke="' + I + '" stroke-width="10"/>';
      for (var k = 0; k < 12; k++) {
        var a0 = (k * 30) * Math.PI / 180;
        s += '<line x1="' + (380 + Math.cos(a0) * 130) + '" y1="' + (245 + Math.sin(a0) * 130) + '" x2="' + (380 + Math.cos(a0) * 148) + '" y2="' + (245 + Math.sin(a0) * 148) + '" stroke="' + I + '" stroke-width="6" stroke-linecap="round"/>';
      }
      s += '<g transform="translate(380 245) rotate(' + (handAng * 0.2) + ')"><line x1="0" y1="12" x2="0" y2="-75" stroke="' + I + '" stroke-width="10" stroke-linecap="round"/></g>';
      s += '<g transform="translate(380 245) rotate(' + handAng + ')"><line x1="0" y1="14" x2="0" y2="-115" stroke="' + A + '" stroke-width="7" stroke-linecap="round"/></g>';
      s += '<circle cx="380" cy="245" r="14" fill="' + A + '"/>';
      if (o.t) s += T(380, 485, o.t, 48, A, 1, 900, 'Noto Serif CJK TC');
      return svg(s);
    }

    case 'moka': {
      // 摩卡壺＋安全閥
      var puff = Math.sin(lt * 7) * 6;
      s += '<path d="M295 110 L465 110 L435 275 L325 275 Z" fill="#C9C0B5" stroke="' + I + '" stroke-width="7" stroke-linejoin="round"/>';
      s += '<path d="M325 275 L435 275 L475 455 L285 455 Z" fill="#B5ABA0" stroke="' + I + '" stroke-width="7" stroke-linejoin="round"/>';
      s += '<rect x="355" y="75" width="50" height="35" rx="8" fill="' + I + '"/>';
      s += '<path d="M455 140 C535 140 535 265 445 270" fill="none" stroke="' + I + '" stroke-width="16" stroke-linecap="round"/>';
      // 底部安全閥（螺絲高亮）
      s += '<circle cx="458" cy="345" r="18" fill="' + R + '" stroke="' + I + '" stroke-width="4"/>';
      s += '<circle cx="458" cy="345" r="' + (24 + puff * 0.6) + '" fill="none" stroke="' + R + '" stroke-width="4" opacity=".6"/>';
      s += steam(380, 65, lt, 2);
      if (o.t) s += T(380, 520, o.t, 42, A, 1, 900, 'Noto Serif CJK TC');
      return svg(s);
    }
  }
  return '';
}
