/* 12/5 試片新增的特效（咖啡101 EP173、爵士101 EP188）。沿用 eng.html 的 svg,T,e3,eb,cl,A,I,G,R 與 fx2.js 的 personG,CR,PAN,MID */
var XFX={
 /* 玻璃杯：下層咖啡、上層蛋黃奶霜慢慢倒滿；calm=1 直接滿杯，q=1 杯旁出現問號 */
 eggcup:function(o,lt){var f=o.calm?1:e3((lt-0.5)/2.2),s='';
  s+='<defs><clipPath id="gc"><path d="M250 90 L510 90 L480 470 L280 470 Z"/></clipPath></defs>';
  s+='<g clip-path="url(#gc)"><rect x="240" y="300" width="280" height="180" fill="#3b2316"/><rect x="240" y="'+(300-160*f)+'" width="280" height="'+(160*f+6)+'" fill="#F3D27A"/>'+
   '<path d="M240 '+(300-160*f)+' q35 -14 70 0 t70 0 t70 0 t70 0" fill="#F8E2A0" opacity="'+f+'"/></g>';
  if(!o.calm&&lt>0.4&&lt<2.9){var w=12*(1-cl((lt-2.4)/0.5));s+='<rect x="'+(380-w/2)+'" y="-40" width="'+w+'" height="'+(340-160*f+40)+'" rx="6" fill="#F3D27A"/>';}
  s+='<path d="M250 90 L510 90 L480 470 L280 470 Z" fill="none" stroke="'+I+'" stroke-width="7" stroke-linejoin="round"/><path d="M275 120 L298 440" stroke="#fff" stroke-width="6" opacity=".35"/>';
  s+='<ellipse cx="380" cy="490" rx="190" ry="18" fill="'+I+'" opacity=".12"/>';
  for(var k=0;k<3;k++){var q=((lt*0.4)+k/3)%1;s+='<path d="M'+(330+k*50)+' '+(60-q*90)+' q-18 -25 0 -50 q18 -25 0 -50" fill="none" stroke="'+G+'" stroke-width="6" stroke-linecap="round" opacity="'+(0.6*Math.sin(q*Math.PI))+'"/>';}
  if(o.q)s+='<g transform="translate(640 '+(250+Math.sin(lt*3)*10)+') scale('+eb((lt-0.4)/0.5)+')">'+T(0,60,'?',200,A,1,900,'DejaVu Serif')+'</g>';
  return svg(s);},
 /* 通用地圖釘（自訂地名與英文小字） */
 mappin:function(o,lt){var p=eb((lt-0.2)/0.4);return svg('<path d="M80 420 C200 380 300 460 420 400 S640 380 700 420" stroke="'+G+'" stroke-width="40" fill="none" opacity=".3" stroke-linecap="round"/><g transform="translate(380 '+(330-40*(1-p))+') scale('+Math.max(0,p)+')"><path d="M0 0 C-70 -90 -70 -200 0 -200 C70 -200 70 -90 0 0 Z" fill="'+R+'"/><circle cy="-135" r="26" fill="#F2E6CF"/></g>'+T(380,480,o.t,64,I,e3((lt-0.5)/0.3))+T(380,535,o.sub,30,G,e3((lt-0.6)/0.3),400,'DejaVu Sans'));},
 /* 打蛋碗：蛋黃、煉乳、糖依序落下 → 打發 → 倒到咖啡上 */
 whisk:function(o,lt){var t=o.at||[0.3,1.0,1.7],w0=o.w||3.1,p0=o.pour||5.7,s='',lab=['蛋黃','煉乳','糖'],col=['#F2B632','#FFF7E6','#FFFFFF'];
  var sw=cl((lt-w0)/2.0),pale=sw;var bx=o.pour?250:380;
  s+='<path d="M'+(bx-190)+' 300 Q'+bx+' 560 '+(bx+190)+' 300 Z" fill="'+(pale>0?'rgb('+Math.round(242+8*pale)+','+Math.round(182+40*pale)+','+Math.round(50+90*pale)+')':'none')+'" opacity="'+(lt>t[0]?0.9:0)+'"/>';
  for(var k=0;k<3;k++){var q=e3((lt-t[k])/0.45);if(q<=0)continue;var y=40+230*q;if(sw>0)continue;s+='<g transform="translate('+(bx-90+k*90)+' '+y+')"><circle r="'+(k?30:38)+'" fill="'+col[k]+'" stroke="'+I+'" stroke-width="4"/></g>'+T(bx-90+k*90,40+230*q-55,lab[k],40,I,1,900);}
  if(sw>0){var sp=lt*9;for(var j=0;j<4;j++){var a=sp+j*1.57;s+='<path d="M'+(bx+Math.cos(a)*120)+' '+(360+Math.sin(a)*30)+' q'+(-Math.sin(a)*40)+' -20 '+(-Math.cos(a)*60)+' 10" stroke="#fff" stroke-width="6" fill="none" opacity=".7"/>';}
   s+='<g transform="rotate('+(Math.sin(lt*14)*14)+' '+bx+' 80)"><line x1="'+bx+'" y1="60" x2="'+bx+'" y2="250" stroke="'+G+'" stroke-width="12" stroke-linecap="round"/><path d="M'+(bx-45)+' 250 Q'+bx+' 420 '+(bx+45)+' 250 Q'+bx+' 330 '+(bx-45)+' 250" fill="none" stroke="'+G+'" stroke-width="6"/></g>'+T(bx,540,'高速打發',40,A,e3((lt-w0)/0.3),900);}
  s+='<path d="M'+(bx-200)+' 300 L'+(bx+200)+' 300" stroke="'+I+'" stroke-width="8" stroke-linecap="round"/><path d="M'+(bx-190)+' 300 Q'+bx+' 560 '+(bx+190)+' 300" fill="none" stroke="'+I+'" stroke-width="7"/>';
  if(o.pour){var pq=e3((lt-p0)/0.5);if(pq>0){var f=e3((lt-p0-0.4)/1.6);s+='<g opacity="'+pq+'" transform="translate(560 120) scale(.62)"><rect x="-130" y="'+(380-170*f)+'" width="260" height="'+(170*f)+'" fill="#F3D27A"/><rect x="-130" y="380" width="260" height="190" fill="#3b2316"/><path d="M-140 120 L140 120 L120 570 L-120 570 Z" fill="none" stroke="'+I+'" stroke-width="10"/></g>'+T(560,540,'熱越南咖啡',36,I,pq,700);}}
  return svg(s);},
 /* 依序出現的字卡；x:1 的那張打紅叉，eq 放在卡與卡之間 */
 cards:function(o,lt){var n=o.items.length,W=760/n,s='';for(var k=0;k<n;k++){var it=o.items[k],p=eb((lt-it.at)/0.35);if(p<=0)continue;var x=W*(k+0.5);
  s+='<g transform="translate('+x+' 280) scale('+p+')"><rect x="'+(-W/2+14)+'" y="-120" width="'+(W-28)+'" height="240" rx="22" fill="'+(it.x?PAN:A)+'"/>'+T(0,18,it.t,it.t.length>4?38:46,it.x?I:'#0E1620',1,900)+'</g>';
  if(it.x){var q=e3((lt-it.at-0.5)/0.2);s+='<path d="M'+(x-70)+' 210 L'+(x+70)+' 350 M'+(x+70)+' 210 L'+(x-70)+' 350" stroke="'+R+'" stroke-width="14" stroke-linecap="round" opacity="'+q+'"/>';}
  if(k&&o.eq)s+=T(W*k,300,o.eq,60,G,p,900,'DejaVu Sans');}
  return svg(s);},
 /* 1946：鮮奶瓶打叉 → 蛋黃取代 → 調酒師名牌 → 一炮而紅 → 自己的咖啡店 */
 milk2egg:function(o,lt){var tt=o.at,s='';var p=e3((lt-0.1)/0.4);
  s+=T(380,60,'1946 · 河內',40,G,p,700);
  var mx=e3((lt-tt.x)/0.25),sw=e3((lt-tt.egg)/0.6);
  s+='<g transform="translate('+(200-60*sw)+' 300)" opacity="'+(1-0.6*sw)+'"><path d="M-55 -150 L55 -150 L55 -110 L85 -60 L85 150 L-85 150 L-85 -60 L-55 -110 Z" fill="#FFFBF2" stroke="'+I+'" stroke-width="6"/><rect x="-85" y="-20" width="170" height="70" fill="'+BL+'"/>'+T(0,28,'鮮奶',40,'#ffffff',1,900)+'</g>';
  s+='<path d="M'+(80-60*sw)+' 170 L'+(320-60*sw)+' 430 M'+(320-60*sw)+' 170 L'+(80-60*sw)+' 430" stroke="'+R+'" stroke-width="16" stroke-linecap="round" opacity="'+mx+'"/>';
  if(sw>0){s+='<path d="M300 300 L400 300" stroke="'+A+'" stroke-width="12" stroke-linecap="round" opacity="'+sw+'"/><path d="M385 275 l28 25 l-28 25" stroke="'+A+'" stroke-width="12" fill="none" opacity="'+sw+'"/>';
   s+='<g transform="translate(560 300) scale('+eb((lt-tt.egg)/0.5)+')"><ellipse rx="120" ry="95" fill="#FFF7E6" stroke="'+I+'" stroke-width="5"/><circle r="55" fill="#F2B632"/></g>'+T(560,455,'打發的蛋黃',36,I,sw,900);}
  var nm=e3((lt-tt.name)/0.4);if(nm>0){s+='<g opacity="'+nm+'" transform="translate(380 '+(130+(1-nm)*20)+')"><rect x="-210" y="-42" width="420" height="72" rx="36" fill="'+PAN+'" stroke="'+A+'" stroke-width="4"/>'+T(0,8,'飯店調酒師 '+o.name,34,I,1,700)+'</g>';}
  var hit=e3((lt-tt.hit)/0.4);if(hit>0){for(var k=0;k<8;k++){var a=k*0.785+lt*0.6,r=150+20*Math.sin(lt*6+k);s+='<line x1="'+(560+Math.cos(a)*r*0.8)+'" y1="'+(300+Math.sin(a)*r*0.7)+'" x2="'+(560+Math.cos(a)*(r+40)*0.8)+'" y2="'+(300+Math.sin(a)*(r+40)*0.7)+'" stroke="'+A+'" stroke-width="8" stroke-linecap="round" opacity="'+hit+'"/>';}}
  var sh=e3((lt-tt.shop)/0.5);if(sh>0){s+='<g opacity="'+sh+'" transform="translate(380 525)"><rect x="-200" y="-40" width="400" height="66" rx="10" fill="'+A+'"/>'+T(0,8,'自己的咖啡店',36,'#0E1620',1,900)+'</g>';}
  return svg(s);},
 /* 遊行隊伍：slow=1 緩慢送葬；dance=1 跳舞；umb=1 撐花傘、揮手帕；join=1 路人從右邊加入 */
 parade:function(o,lt){var s='',cols=['#C24B3A','#E3A544','#4F8FBF','#7FB069','#B05FA8'],n=5;
  s+='<line x1="0" y1="500" x2="760" y2="500" stroke="'+G+'" stroke-width="4"/>';
  function fig(x,k,ph,umb,dim){var b=o.slow?0:Math.abs(Math.sin(lt*(o.dance?7:3)+ph))*-22,c=dim?'#1b2633':MID,g='<g transform="translate('+x+' '+(b)+')">'+personG(0,440,0.62,c,dim?'#2b3744':'#4a3328');
   if(umb){var r=Math.sin(lt*4+ph)*10;g+='<g transform="rotate('+r+' 0 230)"><line x1="40" y1="330" x2="40" y2="200" stroke="'+I+'" stroke-width="5"/><path d="M-30 205 A70 55 0 0 1 110 205 Z" fill="'+cols[k%5]+'"/></g>';}
   else if(o.dance&&!o.slow){g+='<rect x="-60" y="'+(300+Math.sin(lt*9+ph)*16)+'" width="34" height="26" fill="#fff" transform="rotate('+(Math.sin(lt*9+ph)*30)+' -45 310)"/>';}
   if(o.slow&&k===1)g+='<g transform="translate(-20 335) scale(.28)">'+trumpet(10,1,I,A)+'</g>';
   return g+'</g>';}
  var move=o.slow?lt*14:lt*30;
  for(var k=0;k<n;k++){var x=(80+k*150+move)%880-60;s+=fig(x,k,k*1.1,o.umb&&k%2===0,o.slow);}
  if(o.join){var q=e3((lt-0.8)/1.4);for(var j=0;j<3;j++){var x2=820-q*(200-j*60)+j*70;s+='<g opacity="'+q+'">'+fig(x2,j+2,j*0.7+2,true,false)+'</g>';}}
  if(o.slow)s='<rect width="760" height="560" fill="#000" opacity=".25"/>'+s;
  return svg(s);},
 /* 拍子由慢變快 */
 tempo:function(o,lt){var fast=lt>=o.at,bpm=fast?200:60,ph=fast?(lt-o.at)*bpm/60:lt*bpm/60,b=Math.floor(ph)%4,sw=Math.sin(ph*Math.PI),s='';
  s+='<g transform="translate(380 470)"><path d="M-110 0 L-50 -330 L50 -330 L110 0 Z" fill="'+PAN+'" stroke="'+I+'" stroke-width="6"/><g transform="rotate('+(sw*28)+')"><line x1="0" y1="-20" x2="0" y2="-310" stroke="'+A+'" stroke-width="10" stroke-linecap="round"/><rect x="-22" y="-240" width="44" height="34" rx="6" fill="'+I+'"/></g><circle r="14" fill="'+I+'"/></g>';
  for(var k=0;k<4;k++){var on=k===b;s+='<circle cx="'+(560+(k%2)*90)+'" cy="'+(200+Math.floor(k/2)*90)+'" r="'+(on?34:26)+'" fill="'+(on?(fast?R:A):'#2A3847')+'"/>';}
  s+=T(605,90,fast?'FAST':'SLOW',52,fast?R:G,1,900,'DejaVu Sans');
  if(fast)s+=T(150,140,'×3',80,R,e3((lt-o.at)/0.3),900,'DejaVu Sans');
  return svg(s);},
 /* 兩排隊伍：主隊伍＋Second Line */
 secondline:function(o,lt){var s='',p1=e3((lt-0.1)/0.4),p2=e3((lt-0.9)/0.6);
  function row(y,n,col,umb,off,lab,p){var g='<g opacity="'+p+'">';for(var k=0;k<n;k++){var x=90+k*130+off,b=Math.abs(Math.sin(lt*6+k))*-14;g+='<g transform="translate('+x+' '+(y+b)+') scale(.5)">'+personG(0,0,1,col,'#4a3328')+(umb?'<line x1="70" y1="-30" x2="70" y2="-260" stroke="'+I+'" stroke-width="8"/><path d="M-30 -250 A100 80 0 0 1 170 -250 Z" fill="'+['#C24B3A','#E3A544','#4F8FBF','#7FB069','#B05FA8'][k%5]+'"/>':'')+'</g>';}
   return g+T(380,umb?y+90:y-110,lab,34,umb?A:I,1,900,'DejaVu Sans')+'</g>';}
  s+=row(190,5,MID,false,0,'MAIN LINE · 主隊伍',p1);
  s+=row(440,5,'#6b4a2a',true,(1-p2)*300,'SECOND LINE · 第二隊伍',p2);
  return svg(s);},
 /* 左右兩半：哀悼 / 慶祝 */
 split:function(o,lt){var p1=e3((lt-o.t1+0.4)/0.4),p2=e3((lt-o.t2+0.2)/0.4),s='';
  s+='<rect x="20" y="60" width="350" height="440" rx="22" fill="#0a0f15" stroke="#2A3847" stroke-width="4" opacity="'+p1+'"/>';
  s+='<g opacity="'+p1+'"><rect x="180" y="200" width="30" height="170" rx="6" fill="#F2E6CF"/><path d="M195 '+(190-6*Math.sin(lt*8))+' q-14 -22 0 -48 q14 26 0 48" fill="#ffd27a"/>'+T(195,450,'哀悼',64,'#9AA6B2',1,900,'Noto Serif CJK TC')+'</g>';
  s+='<rect x="390" y="60" width="350" height="440" rx="22" fill="'+A+'" opacity="'+p2+'"/>';
  s+='<g opacity="'+p2+'">';for(var k=0;k<6;k++){var q=((lt*0.5)+k/6)%1;s+=T(430+k*55,380-q*260,k%2?'♪':'♫',48,'#0E1620',Math.sin(q*Math.PI),400,'DejaVu Sans');}
  s+=T(565,450,'慶祝',64,'#0E1620',1,900,'Noto Serif CJK TC')+'</g>';
  return svg(s);}
};
var _FX2=FX2;FX2=function(a,lt,d){return XFX[a.fx]?XFX[a.fx](a,lt,d):_FX2(a,lt,d);};
/* 咖啡101 換皮：把爵士色票換成奶油白＋焦糖棕 */
var COFFEE_MAP={'#0e1620':'#F4ECDD','#e6eaee':'#3A281C','#e3a544':'#B86A2B','#1b2633':'#E8DAC3','#2b3744':'#D9C6A8','#141e2a':'#EADFCB','#2a3847':'#D6C3A5','#3a4652':'#C9B394','#5d6b7a':'#9C8267','#9aa6b2':'#7E6650','#c9d2db':'#6B5546','#8fa9f0':'#5F7FA8','#f2e6cf':'#FFFBF2','#0a0f15':'#5A4636'};
function recolor(h){return h.replace(/#[0-9a-fA-F]{6}\b/g,function(c){return COFFEE_MAP[c.toLowerCase()]||c;});}
