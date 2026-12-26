'use strict';
const $=i=>document.getElementById(i),v=$('v'),cv=$('cv'),gl=cv.getContext('webgl',{preserveDrawingBuffer:true,antialias:false});
const PW=1600,PH=2400; // 2:3，剛好是 4×6 吋相紙
// 兩色油墨：深色一版、亮色一版
const INK=[{n:'朱紅與墨藍',d:'#14264f',c:'#e8402a'},{n:'粉紅與深綠',d:'#0c4b45',c:'#ff6f8e'},{n:'黃與黑',d:'#171512',c:'#f7bf12'},{n:'天藍與磚紅',d:'#9c241d',c:'#4fb3df'},{n:'橘與紫',d:'#3f2270',c:'#ff8126'},{n:'草綠與深藍',d:'#182a63',c:'#6cc04a'}];
const LINES=['慢慢走','還沒打烊','今天沒事','走到這裡','天快黑了','等一個人','巷口見','晚點回家','隨便走走','風有點大','再坐一下','星期六'];
let ink=0,lay=0,title=LINES[0],stream=null,facing='environment',still=null,shot=false,seq=0,dl=null,lv=[.05,.95],dirty=true;
(async()=>{try{dl=await window.claude?.use?.('downloads')}catch(e){}})();
const tip=(t,ms)=>{$('tip').textContent=t;clearTimeout(tip.t);if(ms)tip.t=setTimeout(()=>$('tip').textContent='',ms)};
const VS='attribute vec2 p;varying vec2 u;void main(){u=vec2(p.x*.5+.5,.5-p.y*.5);gl_Position=vec4(p,0.,1.);}';
const FS=`precision highp float;varying vec2 u;uniform sampler2D img,ty,mk;uniform vec4 fit;uniform vec2 lv,R;uniform vec3 D,C;uniform float mir;
float h(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float L(vec2 q){vec2 t=(q-.5)*fit.xy+fit.zw;t.x=mix(t.x,1.-t.x,mir);vec3 c=texture2D(img,clamp(t,0.,1.)).rgb;return clamp((dot(c,vec3(.3,.59,.11))-lv.x)/(lv.y-lv.x),0.,1.);}
float S(vec2 q){vec2 e=vec2(2.2)/R;float a=L(q);float b=(L(q+vec2(e.x,0.))+L(q-vec2(e.x,0.))+L(q+vec2(0.,e.y))+L(q-vec2(0.,e.y)))*.25;return clamp(a+(a-b)*1.5,0.,1.);}
float dotS(vec2 x,float a,float c,float k){float s=sin(a),o=cos(a);vec2 q=mat2(o,-s,s,o)*x*6.28318/k;float t=.5+.25*(cos(q.x)+cos(q.y));float w=.09;return smoothstep(t-w,t+w,c*1.16-.06);}
void main(){vec2 x=u*vec2(1600.,2400.);
 vec2 m=vec2(5.,-4.)+vec2(0.,(u.x-.5)*7.);vec2 uc=u+m/vec2(1600.,2400.);
 float ld=S(u),lc=S(uc);vec4 td=texture2D(ty,u),tc=texture2D(ty,uc);vec4 kd=texture2D(mk,u),kc=texture2D(mk,uc);
 float cd=pow(1.-ld,1.55)*1.12*kd.r;cd=min(1.,cd+kd.b*(.35+.65*(1.-ld)));float sd=pow(1.-lc,1.55);float cc=(1.-smoothstep(.22,.84,lc)*.97)*kc.g*(1.-.78*smoothstep(.30,.72,sd))*(1.-.9*kc.b);
 float a=dotS(x,.78,cd,9.5),b=dotS(x+m,.26,cc,11.);
 a=max(a*(1.-td.b),td.r);b=max(b*(1.-tc.b),tc.g);
 float g=n(x*.011)*.6+n(x*.05)*.4,f=h(floor(x*.75));
 a*=.93-.10*g-.22*step(.965,f);b*=.94-.13*n(x*.013+40.)-.26*step(.955,h(floor(x*.7)+9.));
 float pf=n(x*vec2(.35,.05))*.5+n(x*vec2(.06,.4)+7.)*.5;vec3 paper=vec3(.945,.94,.915)-.03*pf-.012*h(x);
 vec3 o=paper*mix(vec3(1.),C*1.03,b)*mix(vec3(1.),D*1.05,a);gl_FragColor=vec4(o,1.);}`;
function sh(t,s){const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(o));return o}
const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,VS));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,FS));gl.linkProgram(pr);gl.useProgram(pr);gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.bindAttribLocation(pr,0,'p');gl.vertexAttribPointer(gl.getAttribLocation(pr,'p'),2,gl.FLOAT,false,0,0);
const U=n=>gl.getUniformLocation(pr,n),tex=i=>{const t=gl.createTexture();gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,t);for(const[k,w]of[[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE],[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR]])gl.texParameteri(gl.TEXTURE_2D,k,w);return t};tex(0);tex(1);tex(2);gl.uniform1i(U('img'),0);gl.uniform1i(U('ty'),1);gl.uniform1i(U('mk'),2);
const rgb=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)/255);
// ── 排字：紅色＝深色版、綠色＝亮色版、藍色＝挖白
const mk=()=>{const c=document.createElement('canvas');c.width=PW;c.height=PH;return[c,c.getContext('2d')]},[T,X]=mk(),[K,Y]=mk();
const day=()=>{const d=new Date();return d.getFullYear()+'.'+(d.getMonth()+1)+'.'+d.getDate()};
const LAY=[['大字',big],['直排',tall],['太陽',sun],['留白',quiet]];
const COL={d:'#f0f',w:'#00f',c:'#0ff',dc:'#ff0'}; // d＝只印深色（挖掉照片），w＝留紙白，c＝只印亮色
function fitT(s,w,max){let z=max;X.font=`900 ${z}px Ming,serif`;const m=X.measureText(s).width;if(m>w)z*=w/m;return Math.floor(z)}
function put(s,x,y,z,c,al='left'){X.font=`900 ${z}px Ming,serif`;X.textAlign=al;X.textBaseline='alphabetic';X.fillStyle=c;X.fillText(s,x,y)}
function sm(s,x,y,z,c,al='left'){X.font=`600 ${z}px Barlow,"Noto Sans TC","PingFang TC","Microsoft JhengHei",sans-serif`;X.textAlign=al;X.fillStyle=c;X.fillText(s,x,y)}
function area(x,y,w,h,r=255,g=255){Y.fillStyle=`rgb(${r},${g},0)`;Y.fillRect(x,y,w,h)}
function foot(y){const g=Y.createLinearGradient(0,y,0,y+420);g.addColorStop(0,'rgba(0,0,255,0)');g.addColorStop(1,'rgba(0,0,255,.92)');Y.globalCompositeOperation='lighter';Y.fillStyle=g;Y.fillRect(0,y,PW,PH-y);Y.globalCompositeOperation='source-over'}
function two(s){const a=[...s];if(a.length<=4)return[s];const k=Math.ceil(a.length/2);return[a.slice(0,k).join(''),a.slice(k).join('')]}
function big(){area(0,0,PW,PH);const L=two(title),z=Math.min(...L.map(l=>fitT(l,PW-180,L.length>1?380:470)));let y=PH-210-(L.length-1)*z*1.06;foot(y-z*1.35);for(const l of L){put(l,90+16,y+18,z,'#f00');put(l,90,y,z,COL.w);y+=z*1.06}sm(day(),92,PH-92,54,COL.w)}
function tall(){const w=430;area(0,0,PW-w,PH);X.fillStyle=COL.c;X.fillRect(PW-w,0,w,PH);const a=[...title],z=Math.min(330,Math.floor((PH-520)/a.length/1.04));let y=190+z*.88;for(const c of a){put(c,PW-w/2,y,z,'#ff0','center');y+=z*1.04}X.save();X.translate(PW-w/2+18,PH-110);X.rotate(-Math.PI/2);sm(day(),0,0,58,'#ff0');X.restore()}
function sun(){area(0,0,PW,PH,255,0);const r=560,cx=PW*.56,cy=PH*.36;Y.fillStyle='rgb(255,0,0)';X.fillStyle='#0f0';X.beginPath();X.arc(cx,cy,r,0,7);X.fill();const z=fitT(title,PW-200,300);foot(PH-190-z*1.5);put(title,PW/2,PH-190,z,COL.w,'center');X.globalCompositeOperation='source-over';sm(day(),PW/2,PH-90,50,COL.w,'center')}
function quiet(){const m=90,h=PH*.66;area(m,m,PW-2*m,h-m);const L=two(title),z=Math.min(...L.map(l=>fitT(l,PW-2*m,L.length>1?270:360)));let y=h+z*1.02;for(const l of L){put(l,m-6,y,z,'#f00');y+=z*1.04}X.fillStyle='#0f0';X.fillRect(m,PH-190,PW-2*m,14);sm(day(),m,PH-100,54,'#f00');X.fillStyle='#0f0';X.beginPath();X.arc(PW-m-34,PH-116,34,0,7);X.fill()}
function type(){X.globalCompositeOperation='source-over';X.fillStyle='#000';X.fillRect(0,0,PW,PH);Y.fillStyle='#000';Y.fillRect(0,0,PW,PH);LAY[lay][1]();gl.activeTexture(gl.TEXTURE1);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,T);gl.activeTexture(gl.TEXTURE2);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,K);dirty=true}
// ── 畫面
function size(){const w=$('win'),k=Math.min(w.clientWidth/PW,w.clientHeight/PH);cv.style.width=PW*k+'px';cv.style.height=PH*k+'px';if(!shot)res(Math.min(PW,Math.round(PW*k*Math.min(2.5,devicePixelRatio||1))))}
function res(w){const h=Math.round(w*1.5);if(cv.width!==w){cv.width=w;cv.height=h}gl.viewport(0,0,w,h);dirty=true}
new ResizeObserver(size).observe($('win'));
const sc=document.createElement('canvas');sc.width=48;sc.height=72;const sx=sc.getContext('2d',{willReadFrequently:true});let fr=0;
function src(){return still||(v.readyState>=2&&v.videoWidth?v:null)}
function levels(s,w,h,fast){sx.drawImage(s,0,0,48,72);const d=sx.getImageData(0,0,48,72).data,a=[];for(let i=0;i<d.length;i+=4)a.push((d[i]*.3+d[i+1]*.59+d[i+2]*.11)/255);a.sort((x,y)=>x-y);let lo=a[a.length*.03|0],hi=a[a.length*.965|0];if(hi-lo<.28){const m=(hi+lo)/2;lo=m-.14;hi=m+.14}const k=fast?1:.25;lv=[lv[0]+(lo-lv[0])*k,lv[1]+(hi-lv[1])*k]}
function draw(){const s=src();if(!s)return;const w=s.videoWidth||s.width,h=s.videoHeight||s.height;if(fr++%8===0||still)levels(s,w,h,still||fr<3);gl.activeTexture(gl.TEXTURE0);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,s);
 const A=lay===3?(PW-180)/(PH*.66-90):lay===1?(PW-430)/PH:PW/PH,B=w/h,fx=B>A?A/B:1,fy=B>A?1:B/A;let q=[fx,fy,.5,.5]; // 照片只填滿它那一塊
 if(lay===3){const sx_=PW/(PW-180),sy_=PH/(PH*.66-90);q=[fx*sx_,fy*sy_,.5,.5+fy*sy_*(.5-(90+(PH*.66-90)/2)/PH)]}else if(lay===1){const sx_=PW/(PW-430);q=[fx*sx_,fy,.5+fx*sx_*(.5-((PW-430)/2)/PW),.5]}
 gl.uniform4f(U('fit'),...q);gl.uniform2f(U('lv'),...lv);gl.uniform2f(U('R'),1000,1500);gl.uniform1f(U('mir'),!still&&facing==='user'?1:0);gl.uniform3f(U('D'),...rgb(INK[ink].d));gl.uniform3f(U('C'),...rgb(INK[ink].c));gl.drawArrays(gl.TRIANGLES,0,3)}
(function loop(){requestAnimationFrame(loop);if(shot&&!dirty)return;if(still&&!dirty)return;dirty=false;draw()})();
// ── 操作
$('ck').append(...INK.map((k,i)=>{const b=document.createElement('button');b.setAttribute('aria-label',k.n);b.innerHTML=`<i style="background:linear-gradient(90deg,${k.c} 50%,${k.d} 50%)"></i>`;b.onclick=()=>{ink=i;skin();dirty=true};return b}));
function skin(){document.documentElement.style.setProperty('--ink',INK[ink].d);document.querySelector('meta[name=theme-color]').content=INK[ink].d;[...$('ck').children].forEach((b,i)=>b.setAttribute('aria-pressed',i===ink))}
let tq=0;async function setT(t,box=true){title=t||' ';if(box)$('ti').value=t;const me=++tq;try{await Promise.all([document.fonts.load('900 100px Ming',title),document.fonts.load('600 50px Barlow','2026.')])}catch(e){}if(me===tq)type()}
$('ti').oninput=e=>{if(!e.isComposing)setT($('ti').value.trim(),false)};$('ti').addEventListener('compositionend',()=>setT($('ti').value.trim(),false));$('ti').onkeydown=e=>{if(e.key==='Enter'&&!e.isComposing)$('ti').blur()};
$('lay2').onclick=()=>$('lay').onclick();$('nx').onclick=()=>setT(LINES[(LINES.indexOf(title)+1)%LINES.length]);$('lay').onclick=()=>{lay=(lay+1)%LAY.length;type();tip('版面：'+LAY[lay][0],1100)};
function stop(){seq++;stream?.getTracks().forEach(t=>t.stop());stream=null;v.srcObject=null}
async function cam(){stop();const me=seq;try{if(!navigator.mediaDevices?.getUserMedia)throw 0;const s=await navigator.mediaDevices.getUserMedia({audio:false,video:{facingMode:{ideal:facing},width:{ideal:1920},height:{ideal:1440}}});if(me!==seq){s.getTracks().forEach(t=>t.stop());return}stream=s;v.srcObject=s;await v.play();still=null;$('flip').hidden=false;tip('對準，按中間的圓鈕',2600)}catch(e){if(me!==seq)return;await demo();tip('現在是範例。按「選照片」換成你的，或用手機 Chrome、Safari 打開拍照')}}
async function demo(){const m=new Image();m.src='img/demo.jpg';await m.decode();if(!stream)useImg(m)}
function useImg(m){const k=Math.min(1,2400/Math.max(m.naturalWidth,m.naturalHeight)),c=document.createElement('canvas');c.width=m.naturalWidth*k;c.height=m.naturalHeight*k;c.getContext('2d').drawImage(m,0,0,c.width,c.height);still=c;dirty=true}
function done(){shot=true;$('flip').style.visibility='hidden';res(PW);draw();dirty=false;$('row').hidden=true;$('res').hidden=false;$('st').textContent='文字、顏色、版面都還能改';}
$('row').hidden=false;$('sh').onclick=()=>{const s=src();if(!s)return;navigator.vibrate?.(15);if(s===v){const c=document.createElement('canvas');c.width=v.videoWidth;c.height=v.videoHeight;const x=c.getContext('2d');if(facing==='user'){x.translate(c.width,0);x.scale(-1,1)}x.drawImage(v,0,0);still=c}tip('');done()};
document.querySelector('#row input').onchange=async e=>{const f=e.target.files[0];e.target.value='';if(!f)return;try{const m=new Image();m.src=URL.createObjectURL(f);await m.decode();stop();useImg(m);URL.revokeObjectURL(m.src);tip('');done()}catch(x){tip('這張打不開，換一張 JPG 再試',3500)}};
$('again').onclick=()=>{shot=false;$('flip').style.visibility='';$('res').hidden=true;$('row').hidden=false;$('st').textContent='';size();if(stream){still=null;dirty=true}else cam()};
$('flip').onclick=()=>{facing=facing==='user'?'environment':'user';cam()};
$('save').onclick=async()=>{draw();const b=await new Promise(r=>cv.toBlob(r,'image/jpeg',.93)),n='poster_'+String(Date.now()).slice(-7)+'.jpg';try{if(dl)await dl.save({filename:n,data:b});else{const F=new File([b],n,{type:'image/jpeg'});if(matchMedia('(pointer:coarse)').matches&&navigator.canShare?.({files:[F]})){try{await navigator.share({files:[F]})}catch(e){if(e.name==='AbortError')return;throw e}}else{const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=n;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),6e4)}}$('st').textContent='已送出存檔。尺寸剛好可以印 4×6 相紙'}catch(e){$('st').textContent='沒有存成，用手機瀏覽器打開再試'}};
document.addEventListener('visibilitychange',()=>{if(!document.hidden&&stream&&stream.getVideoTracks()[0].readyState==='ended')cam()});
skin();setT(LINES[0]);size();cam();
if(/Instagram|FBAN|FBAV|Barcelona|Threads|Line\/|Dcard/i.test(navigator.userAgent)){const d=document.createElement('p');d.textContent='鏡頭打不開的話，點右上角選單，改用 Chrome 或 Safari 開';d.style.cssText='position:fixed;z-index:9;left:0;right:0;top:0;margin:0;padding:calc(env(safe-area-inset-top) + 10px) 54px 10px 14px;background:#fff;color:#111;font-size:15px;font-weight:600;box-shadow:0 2px 10px #0005';const b=document.createElement('button');b.textContent='關';b.style.cssText='position:absolute;right:4px;bottom:0;min-height:44px;color:#111;padding:0 12px';b.onclick=()=>d.remove();d.append(b);document.body.append(d)}
