/* 12/5 試片新增的特效（咖啡101 EP173、爵士101 EP188）。沿用 eng.html 的 svg,T,e3,eb,cl,A,I,G,R 與 fx2.js 的 personG,CR,PAN,MID */
var XFX={
 /* 拍子格：mode=steady 每拍都彈／comp 爵士伴奏留白搶拍／count 一二一二三四／swing 長短搖擺／bars12 十二小節藍調地圖 */
 beatgrid:function(o,lt){var s='',m=o.mode||'steady';
  if(m==='bars12'){var bar=Math.floor(lt/0.55)%12,rows=o.rows||[],lab=o.labels||[];
   for(var k=0;k<12;k++){var r=Math.floor(k/4),c=k%4,x=40+c*150,y=40+r*160,on=o.rows?(lt>=rows[r]):(o.loop?k===bar:lt>0.3+k*0.12);
    s+='<rect x="'+x+'" y="'+y+'" width="130" height="130" rx="16" fill="'+(on?A:'#141E2A')+'" stroke="'+(on?A:'#2A3847')+'" stroke-width="4"/>'+T(x+65,y+86,k+1,56,on?'#0E1620':G,1,700,'DejaVu Sans');
    if(o.solo&&k===bar){for(var j=0;j<3;j++)s+=T(x+30+j*35,y+40+((j*37+Math.floor(lt*4))%60),'♪',34,'#0E1620',1,400,'DejaVu Sans');}}
   for(var r2=0;r2<3;r2++)if(lab[r2])s+=T(690,100+r2*160,lab[r2],38,lt>=(rows[r2]||0)?A:G,o.rows?(lt>=rows[r2]?1:0.25):1,900);
   return svg(s);}
  if(m==='count'){var seq=[[0,'1'],[1.0,'2'],[2.0,'1'],[2.5,'2'],[3.0,'3'],[3.5,'4']],sp=0.62;
   for(var k=0;k<seq.length;k++){var t0=seq[k][0]*sp+(o.at!=null?o.at:0.3),on=lt>=t0,hot=lt>=t0&&lt<t0+0.3,x=k<2?300+k*160:150+(k-2)*155,y=k<2?170:380;
    s+='<circle cx="'+x+'" cy="'+y+'" r="'+(hot?62:52)+'" fill="'+(on?A:'#141E2A')+'" stroke="#2A3847" stroke-width="4"/>'+T(x,y+22,seq[k][1],62,on?'#0E1620':G,1,700,'DejaVu Sans');}
   return svg(s);}
  if(m==='swing'){var ph=(lt*1.6)%1;for(var k=0;k<4;k++){var x=40+k*175,on=Math.floor(lt*1.6)%4===k;
    s+='<rect x="'+x+'" y="200" width="'+(on&&ph<0.66?110:110)+'" height="150" rx="14" fill="'+(on&&ph<0.66?A:'#2A3847')+'"/><rect x="'+(x+118)+'" y="200" width="45" height="150" rx="10" fill="'+(on&&ph>=0.66?R:'#1b2633')+'"/>';}
   s+=T(380,130,'長 — 短 · 長 — 短',44,I,1,900)+T(380,440,'SWING',52,A,1,900,'DejaVu Sans');return svg(s);}
  var n=8,b=Math.floor(lt/0.45)%n,pat=m==='comp'?[0,0,1,0,0,0,0,1]:[1,1,1,1,1,1,1,1],hitA=m==='comp'?[2,7]:null;
  for(var k=0;k<n;k++){var x=40+(k%4)*175,y=k<4?120:320,on=k===b,hit=pat[k];
   s+='<rect x="'+x+'" y="'+y+'" width="150" height="150" rx="16" fill="'+(on&&hit?A:(hit?'#2b3744':'#141E2A'))+'" stroke="'+(on?A:'#2A3847')+'" stroke-width="4" '+(hit?'':'stroke-dasharray="10 8"')+'/>'+T(x+75,y+95,hit?'♪':'·',64,on&&hit?'#0E1620':G,1,700,'DejaVu Sans');}
  s+=T(380,540,m==='comp'?'留白、搶拍':'每一拍都彈',40,A,1,900);return svg(s);},

 /* 馬克杯：fill 咖啡色、foam 奶泡、adds=[{t,at,col}] 依序落進杯子的配料、label 杯身字、x=1 打紅叉 */
 cup:function(o,lt){var s='',fill=o.fill||'#3b2316',adds=o.adds||[];
  s+='<path d="M200 180 L560 180 L530 470 Q380 500 230 470 Z" fill="#FFFBF2" stroke="'+I+'" stroke-width="7" stroke-linejoin="round"/><path d="M552 240 Q660 240 650 330 Q640 410 540 410" fill="none" stroke="'+I+'" stroke-width="7"/>';
  s+='<path d="M212 215 L548 215 L527 455 Q380 482 233 455 Z" fill="'+fill+'"/>';
  if(o.foam)s+='<path d="M212 215 L548 215 L544 260 Q380 280 216 260 Z" fill="'+o.foam+'"/>';
  if(o.label)s+=T(380,370,o.label,44,o.fill&&o.fill!=='#3b2316'?'#3b2316':'#FFFBF2',e3((lt-0.3)/0.3),900);
  for(var k=0;k<3;k++){var q=((lt*0.4)+k/3)%1;s+='<path d="M'+(320+k*60)+' '+(160-q*110)+' q-18 -25 0 -50 q18 -25 0 -50" fill="none" stroke="'+G+'" stroke-width="6" stroke-linecap="round" opacity="'+(0.6*Math.sin(q*Math.PI))+'"/>';}
  for(var j=0;j<adds.length;j++){var a=adds[j],p=cl((lt-a.at)/0.7),x=250+j*(260/Math.max(1,adds.length-1||1));if(adds.length===1)x=380;if(p<=0)continue;var y=-20+e3(p)*230;
   s+='<g opacity="'+(p<1?1:Math.max(0,1-(lt-a.at-0.7)/0.6))+'"><circle cx="'+x+'" cy="'+y+'" r="34" fill="'+(a.col||A)+'" stroke="'+I+'" stroke-width="4"/></g>'+T(x,y-50,a.t,36,I,Math.min(1,p*3),900);}
  if(o.x){var q2=e3((lt-o.x)/0.2);s+='<path d="M200 150 L560 480 M560 150 L200 480" stroke="'+R+'" stroke-width="16" stroke-linecap="round" opacity="'+q2+'"/>';}
  return svg(s);},
 /* 手沖：濾杯＋手沖壺；pours=[at...] 每段注水時間，mode='one' 一口氣倒完 */
 pourover:function(o,lt){var s='',ps=o.pours||[0.3],on=false,n=0;for(var k=0;k<ps.length;k++){if(lt>=ps[k])n=k+1;if(lt>=ps[k]&&lt<ps[k]+(o.mode==='one'?99:0.9))on=true;}
  var lvl=Math.min(1,n/ps.length)*(o.mode==='one'?Math.min(1,(lt-ps[0])/1.5):1);
  s+='<path d="M250 200 L510 200 L420 360 L340 360 Z" fill="#FFFBF2" stroke="'+I+'" stroke-width="7" stroke-linejoin="round"/><path d="M270 215 L490 215 L410 350 L350 350 Z" fill="#6b4226"/>';
  if(on)s+='<path d="M270 '+(215+(1-lvl)*100)+' L490 '+(215+(1-lvl)*100)+' L'+(450-0)+' 280 L310 280 Z" fill="#8a5a36" opacity=".8"/>';
  s+='<rect x="290" y="380" width="180" height="140" rx="16" fill="none" stroke="'+I+'" stroke-width="7"/><rect x="296" y="'+(514-110*Math.min(1,n/ps.length))+'" width="168" height="'+(110*Math.min(1,n/ps.length))+'" fill="#3b2316"/>';
  s+='<g transform="translate(560 60) rotate('+(on?-28:-5)+')"><path d="M0 40 L120 40 L110 150 L10 150 Z" fill="'+G+'"/><path d="M5 60 Q-60 40 -110 '+(on?20:60)+'" fill="none" stroke="'+G+'" stroke-width="10"/></g>';
  if(on)s+='<path d="M'+(o.mode==='one'?440:445)+' 120 Q420 160 390 205" stroke="#c9a77a" stroke-width="'+(o.mode==='one'?18:8)+'" fill="none" opacity=".85"/>';
  for(var j=0;j<ps.length&&o.mode!=='one';j++){var lit=lt>=ps[j];s+='<circle cx="'+(130)+'" cy="'+(120+j*80)+'" r="26" fill="'+(lit?A:'#2A3847')+'"/>'+T(130,131+j*80,j+1,30,lit?'#0E1620':G,1,700,'DejaVu Sans');}
  if(o.t)s+=T(300,40,o.t,40,A,e3((lt-0.4)/0.3),900);
  return svg(s);},
 /* 咖啡豆：豆子 → ground=at 時碎成粉，粉粒往外飄（香氣散失）；lock=1 豆子上畫鎖 */
 beans:function(o,lt){var s='',g=o.ground!=null?e3((lt-o.ground)/0.6):0;
  if(g<1){s+='<g opacity="'+(1-g)+'" transform="translate(380 280) rotate(-20) scale('+(1+0.05*Math.sin(lt*3))+')"><ellipse rx="150" ry="200" fill="#5a3520" stroke="'+I+'" stroke-width="6"/><path d="M0 -180 Q-50 0 0 180" stroke="#2a160c" stroke-width="16" fill="none"/></g>';
   if(o.lock)s+='<g opacity="'+(1-g)*e3((lt-0.5)/0.4)+'" transform="translate(380 300)"><rect x="-55" y="-20" width="110" height="90" rx="12" fill="'+A+'"/><path d="M-32 -20 L-32 -55 Q0 -95 32 -55 L32 -20" stroke="'+A+'" stroke-width="14" fill="none"/></g>';}
  if(g>0){for(var k=0;k<60;k++){var a=k*2.4,r=(k%7)*18+20,x=380+Math.cos(a)*r*1.4,y=420+Math.sin(a)*r*0.35;s+='<circle cx="'+x+'" cy="'+y+'" r="'+(5+k%4)+'" fill="#6b4226" opacity="'+g+'"/>';}
   if(o.fly){for(var j=0;j<10;j++){var q=((lt-o.ground)*0.45+j/10)%1;s+=T(160+j*48,400-q*380,j%2?'~':'*',40,o.flycol||A,g*Math.sin(q*Math.PI),900,'DejaVu Sans');}}}
  if(o.t)s+=T(380,540,o.t,40,I,e3((lt-0.4)/0.3),900);
  return svg(s);},
 /* 長條比較：items=[{t,v,at,col,lab}]，max 最大值 */
 bars:function(o,lt){var s='',n=o.items.length,h=Math.min(110,420/n),mx=o.max||Math.max.apply(null,o.items.map(function(x){return x.v;}));
  for(var k=0;k<n;k++){var it=o.items[k],p=e3((lt-(it.at||0.2+k*0.5))/0.7),y=60+k*(h+30),w=520*it.v/mx*p;
   s+=T(110,y+h*0.62,it.t,34,I,cl(p*3),900)+'<rect x="200" y="'+y+'" width="'+Math.max(0,w)+'" height="'+h+'" rx="14" fill="'+(it.col||A)+'"/>';
   if(it.lab){var est=0;for(var c=0;c<it.lab.length;c++)est+=/[\u3000-\u9fff\uff00-\uffef]/.test(it.lab[c])?36:22;var inside=est+30<w,lx=inside?200+w-15-est/2:Math.min(200+w+15+est/2,755-est/2);
    s+=T(lx,y+h*0.64,it.lab,36,inside?'#0E1620':I,cl((p-0.6)*3),900,'DejaVu Sans');}}
  return svg(s);},
 /* 壓力錶：指針轉到 v，max 刻度，mark 標記 [{v,t}] */
 gauge:function(o,lt){var s='',mx=o.max||16,v=o.v*e3((lt-0.2)/1.2)+(lt>1.4?Math.sin(lt*9)*0.1:0),ang=-120+240*v/mx;
  s+='<g transform="translate(380 320)"><circle r="230" fill="#FFFBF2" stroke="'+I+'" stroke-width="8"/>';
  for(var k=0;k<=mx;k+=2){var a=(-120+240*k/mx-90)*Math.PI/180;s+='<line x1="'+Math.cos(a)*185+'" y1="'+Math.sin(a)*185+'" x2="'+Math.cos(a)*215+'" y2="'+Math.sin(a)*215+'" stroke="#2a2420" stroke-width="6"/>'+T(Math.cos(a)*150,Math.sin(a)*150+12,k,32,'#2a2420',1,700,'DejaVu Sans');}
  (o.mark||[]).forEach(function(m){var a=(-120+240*m.v/mx-90)*Math.PI/180;s+='<circle cx="'+Math.cos(a)*200+'" cy="'+Math.sin(a)*200+'" r="16" fill="'+(m.col||R)+'"/>';});
  s+='<g transform="rotate('+ang+')"><path d="M-10 0 L0 -190 L10 0 Z" fill="'+R+'"/></g><circle r="22" fill="#2a2420"/>'+T(0,110,(o.u||'bar'),40,'#2a2420',1,900,'DejaVu Sans')+'</g>';
  if(o.t)s+=T(380,575,o.t,40,A,e3((lt-0.4)/0.3),900);
  return svg(s);},
 /* 清單：items=[{t,at,mark:'✓'|'✗'|''}] 一條條出現 */
 list:function(o,lt){var s='',n=o.items.length,h=Math.min(120,520/n);
  for(var k=0;k<n;k++){var it=o.items[k],p=e3((lt-it.at)/0.35);if(p<=0)continue;var y=20+k*h;
   s+='<g opacity="'+p+'" transform="translate('+(-30*(1-p))+' 0)"><rect x="40" y="'+y+'" width="680" height="'+(h-20)+'" rx="18" fill="'+PAN+'"/>';
   if(it.mark)s+=T(100,y+h*0.58,it.mark,52,it.mark==='✗'?R:'#4caf50',1,900,'DejaVu Sans');
   s+=T(it.mark?410:380,y+h*0.6,it.t,Math.min(44,(h-20)*0.5),I,1,900)+'</g>';}
  return svg(s);},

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
