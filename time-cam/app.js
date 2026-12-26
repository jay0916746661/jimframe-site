'use strict';
const $=i=>document.getElementById(i),v=$('v'),out=$('out'),O=out.getContext('2d'),raw=$('raw'),R=raw.getContext('2d');
const M=[['twist','扭曲','動一動、轉個圈，身體會跟著時間彎'],['trail','光軌','晚上拍車流最漂亮，手機靠著不要動'],['clone','分身','手機放好不動，人從左邊走到右邊'],['gone','人潮消失','手機放好不動，讓人一直走過去']];
let mode='twist',W=900,H=1200,stream=null,facing='environment',on=false,busy=false,shot=null,secs={twist:1.2,trail:4,clone:4,gone:8},opts={twist:[.6,1.2,2],trail:[2,4,8,15],clone:[3,4,6,8],gone:[4,8,15]},exp=null,dl=null,seq=0,isFile=false;
(async()=>{try{dl=await window.claude?.use?.('downloads')}catch(e){}})();
const mk=(w,h,o)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return[c,c.getContext('2d',o)]};
let tt=0;const tip=(t,ms)=>{clearTimeout(tt);$('tip').textContent=t;if(ms)tt=setTimeout(()=>$('tip').textContent='',ms)};
// ── 計時器錶盤：快門就是它，曝光時紅針走一圈
function dial(c,p){const x=c.getContext('2d'),n=c.width,r=n/2;x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,n,n);x.translate(r,r);
 let g=x.createLinearGradient(0,-r,0,r);g.addColorStop(0,'#e9edf3');g.addColorStop(.5,'#8d97a8');g.addColorStop(1,'#d5dbe4');x.fillStyle=g;x.beginPath();x.arc(0,0,r*.98,0,7);x.fill();
 x.fillStyle='#0c1a3d';x.beginPath();x.arc(0,0,r*.885,0,7);x.fill();g=x.createRadialGradient(-r*.25,-r*.35,r*.1,0,0,r);g.addColorStop(0,'#fffcf2');g.addColorStop(1,'#e6dec6');x.fillStyle=g;x.beginPath();x.arc(0,0,r*.86,0,7);x.fill();
 if(p>0){x.fillStyle='#dc3a2238';x.beginPath();x.moveTo(0,0);x.arc(0,0,r*.84,-Math.PI/2,-Math.PI/2+p*Math.PI*2);x.fill()}
 for(let i=0;i<60;i++){x.save();x.rotate(i*Math.PI/30);x.fillStyle='#13224a';const b=i%5===0;x.fillRect(-(b?r*.018:r*.007),-r*.8,b?r*.036:r*.014,b?r*.15:r*.08);x.restore()}
 x.save();x.rotate(p*Math.PI*2);x.shadowColor='#0006';x.shadowBlur=r*.05;x.shadowOffsetY=r*.03;x.fillStyle='#dc3a22';x.beginPath();x.moveTo(-r*.035,r*.18);x.lineTo(-r*.014,-r*.72);x.lineTo(r*.014,-r*.72);x.lineTo(r*.035,r*.18);x.fill();x.beginPath();x.arc(0,0,r*.12,0,7);x.fill();x.restore();x.fillStyle='#f7c9bf';x.beginPath();x.arc(-r*.025,-r*.03,r*.03,0,7);x.fill()}
dial($('hd'),.13);const D=$('sh').firstChild;dial(D,0);
// ── 版面：直放 3:4，橫放 4:3
function size(){const l=innerWidth>innerHeight;const w=l?1200:900,h=l?900:1200;if(!exp&&!shot&&(W!==w||H!==h||out.width!==w)){W=w;H=h;out.width=raw.width=w;out.height=raw.height=h;ring=null}const A=$('win').clientWidth,B=$('win').clientHeight,k=Math.min(A/W,B/H);$('fr').style.width=W*k+'px';$('fr').style.height=H*k+'px'}
let ring=null,ri=0;const RN=()=>innerWidth*devicePixelRatio>900?44:36;
new ResizeObserver(size).observe($('win'));addEventListener('resize',size);
$('modes').append(...M.map(([k,n])=>{const b=document.createElement('button');b.textContent=n;b.dataset.m=k;b.onclick=()=>{if(exp||busy)return;mode=k;ui()};return b}));
function ui(){for(const b of $('modes').children)b.setAttribute('aria-pressed',b.dataset.m===mode);$('dur').textContent=(mode==='twist'?'彎 ':'拍 ')+secs[mode]+' 秒';$('dur').setAttribute('aria-label','換秒數，現在 '+secs[mode]+' 秒');$('vid').style.visibility=mode==='twist'&&typeof MediaRecorder!=='undefined'&&out.captureStream?'':'hidden';$('sh').setAttribute('aria-label',mode==='twist'?'拍一張':'開始曝光');tip(M.find(m=>m[0]===mode)[2],4200)}
$('dur').onclick=()=>{if(exp||busy)return;const o=opts[mode];secs[mode]=o[(o.indexOf(secs[mode])+1)%o.length];ui()};
// ── 來源
function stop(){seq++;stream?.getTracks().forEach(t=>t.stop());stream=null;v.srcObject=null;if(isFile){v.pause();URL.revokeObjectURL(v.src);v.removeAttribute('src');isFile=false}}
function ready(){on=true;$('hello').hidden=true;$('pan').hidden=false;size();ui()}
async function cam(){stop();const me=seq;try{if(!navigator.mediaDevices?.getUserMedia)throw 0;const s=await navigator.mediaDevices.getUserMedia({audio:false,video:{facingMode:{ideal:facing},width:{ideal:1920},height:{ideal:1440},frameRate:{ideal:30}}});if(me!==seq){s.getTracks().forEach(t=>t.stop());return}stream=s;v.srcObject=s;await v.play();$('flip').hidden=false;ready()}catch(e){$('hello').hidden=false;$('pan').hidden=true;$('hello').querySelector('p').textContent='這裡開不了鏡頭。用手機的 Chrome 或 Safari 打開並按允許，或選一支手機裡的影片來玩。'}}
$('start').onclick=cam;$('flip').onclick=()=>{if(exp||busy||shot)return;facing=facing==='user'?'environment':'user';ring=null;cam()};
$('hello').querySelector('input').onchange=async e=>{const f=e.target.files[0];e.target.value='';if(!f)return;stop();isFile=true;v.src=URL.createObjectURL(f);try{await v.play();$('flip').hidden=true;ready()}catch(x){isFile=false;$('hello').querySelector('p').textContent='這支影片打不開。換一支 MP4 再試。'}};
document.addEventListener('visibilitychange',()=>{if(document.hidden)return;if(stream&&stream.getVideoTracks()[0].readyState==='ended')cam();else if(on)v.play().catch(()=>{})});
function grab(x,w,h){const a=v.videoWidth,b=v.videoHeight,k=Math.max(w/a,h/b),dw=a*k,dh=b*k;x.save();if(stream&&facing==='user'){x.translate(w,0);x.scale(-1,1)}x.drawImage(v,(w-dw)/2,(h-dh)/2,dw,dh);x.restore()}
// ── 扭曲：每一條橫線拿不同時間的畫面
function twist(now){if(!ring){const s=.72;ring=Array.from({length:RN()},()=>{const[c,x]=mk(W*s,H*s,{alpha:false});return{c,x,t:-1}});ri=0}
 const span=secs.twist*1000,gap=span/(ring.length-2),last=ring[(ri+ring.length-1)%ring.length];
 if(last.t<0||now-last.t>=gap*.92){const r=ring[ri];grab(r.x,r.c.width,r.c.height);r.t=now;ri=(ri+1)%ring.length}
 const fr=ring.filter(r=>r.t>=0).sort((a,b)=>b.t-a.t);if(!fr.length)return;const N=150,sh=H/N;let j=0;
 for(let i=0;i<N;i++){const want=now-span*(i/N);while(j<fr.length-1&&fr[j+1].t>want)j++;const a=fr[j],b=fr[Math.min(j+1,fr.length-1)],f=a.t>b.t?Math.min(1,Math.max(0,(a.t-want)/(a.t-b.t))):0,sy=i/N*a.c.height,hh=a.c.height/N,y=Math.floor(i*sh),y2=Math.ceil((i+1)*sh)-y;
  O.globalAlpha=1;O.drawImage(a.c,0,sy,a.c.width,hh,0,y,W,y2);if(f>.02){O.globalAlpha=f;O.drawImage(b.c,0,sy,a.c.width,hh,0,y,W,y2)}}O.globalAlpha=1}
// ── 曝光
const NS=15;
function begin(){exp={t0:performance.now(),T:secs[mode]*1000,m:mode,s:[],n:0};R.globalAlpha=1;grab(R,W,H);$('rec').hidden=false;tip('');$('sh').setAttribute('aria-label','提早結束')}
function step(now){const e=exp,p=Math.min(1,(now-e.t0)/e.T);dial(D,p);$('rec').textContent='還有 '+Math.max(0,(e.T-(now-e.t0))/1000).toFixed(1)+' 秒，別動手機';
 if(e.m==='trail'){if(!e.n)grab(O,W,H);else{O.globalCompositeOperation='lighten';grab(O,W,H);O.globalCompositeOperation='source-over'}}
 else{if(e.s.length<NS&&p>=e.s.length/(NS-1)-.001){const[c,x]=mk(W,H,{willReadFrequently:true});grab(x,W,H);e.s.push(x)}grab(O,W,H);if(e.m==='clone'&&e.s.length){O.globalAlpha=.32;const q=Math.max(1,Math.floor(e.s.length/3));for(let i=0;i<e.s.length;i+=q)O.drawImage(e.s[i].canvas,0,0);O.globalAlpha=1}}
 e.n++;if(p>=1)finish()}
async function finish(){const e=exp;exp=null;busy=true;$('rec').hidden=true;if(e.m!=='trail'){tip(e.m==='clone'?'正在把每一個你放回去…':'正在把路人拿掉…');await merge(e)}tip('');busy=false;dial(D,0);done()}
const idle=()=>new Promise(r=>setTimeout(r));
// 每個像素找「最常待在那裡」的顏色當背景；分身再把跟背景差最多的那一刻放回來
async function merge(e){const n=e.s.length;if(n<3)return;const cl=e.m==='clone',pick=cl?[...new Set([.02,.26,.5,.74,.98].map(q=>Math.round(q*(n-1))))]:[],BH=60,L=new Uint16Array(n),I=new Uint8Array(n);
 for(let y=0;y<H;y+=BH){const h=Math.min(BH,H-y),d=e.s.map(x=>x.getImageData(0,y,W,h).data),o=O.createImageData(W,h),q=o.data;
  for(let i=0;i<q.length;i+=4){for(let k=0;k<n;k++){const a=d[k],l=a[i]*2+a[i+1]*5+a[i+2];let j=k;while(j>0&&L[j-1]>l){L[j]=L[j-1];I[j]=I[j-1];j--}L[j]=l;I[j]=k}
   const m=n>>1,A=d[I[m-1]],B=d[I[m]],C=d[I[Math.min(n-1,m+1)]];const u=L[Math.min(n-1,m+1)]-L[m]<130,z=L[m]-L[m-1]<130,X=z?A:B,Y=u?C:B;const r=(X[i]+B[i]*2+Y[i])>>2,g=(X[i+1]+B[i+1]*2+Y[i+1])>>2,b=(X[i+2]+B[i+2]*2+Y[i+2])>>2;q[i]=r;q[i+1]=g;q[i+2]=b;q[i+3]=255}
  O.putImageData(o,0,y);if(y%240===0)await idle()}
 if(!cl)return;
 // 差異遮罩在 1/6 尺寸算，抹平雜訊與破洞，再放大成柔邊
 const s=6,w=Math.round(W/s),h=Math.round(H/s),[bc,bx]=mk(w,h,{willReadFrequently:true});bx.drawImage(out,0,0,w,h);const bg=bx.getImageData(0,0,w,h).data,ms=[];
 for(const k of pick){const[c,x]=mk(w,h,{willReadFrequently:true});x.drawImage(e.s[k].canvas,0,0,w,h);const a=x.getImageData(0,0,w,h).data;let f=new Float32Array(w*h);for(let i=0;i<f.length;i++){const j=i*4;f[i]=Math.max(Math.abs(a[j]-bg[j]),Math.abs(a[j+1]-bg[j+1]),Math.abs(a[j+2]-bg[j+2]))}f=blur(f,w,h,2);for(let i=0;i<f.length;i++)f[i]=f[i]>17?1:0;f=blur(blur(f,w,h,3),w,h,2);ms.push(f)}
 for(let q=0;q<pick.length;q++){const[c,x]=mk(w,h),o=x.createImageData(w,h);for(let i=0;i<w*h;i++){let a=Math.min(1,Math.max(0,(ms[q][i]-.22)*2.6));o.data[i*4+3]=a*255}x.putImageData(o,0,0);const[t,tx]=mk(W,H);tx.imageSmoothingQuality='high';tx.drawImage(c,0,0,W,H);tx.globalCompositeOperation='source-in';tx.drawImage(e.s[pick[q]].canvas,0,0);O.drawImage(t,0,0);await idle()}}
function blur(f,w,h,r){const t=new Float32Array(f.length),o=new Float32Array(f.length),n=2*r+1;for(let y=0;y<h;y++){let s=0;for(let x=-r;x<=r;x++)s+=f[y*w+Math.min(w-1,Math.max(0,x))];for(let x=0;x<w;x++){t[y*w+x]=s/n;s+=f[y*w+Math.min(w-1,x+r+1)]-f[y*w+Math.max(0,x-r)]}}for(let x=0;x<w;x++){let s=0;for(let y=-r;y<=r;y++)s+=t[Math.min(h-1,Math.max(0,y))*w+x];for(let y=0;y<h;y++){o[y*w+x]=s/n;s+=t[Math.min(h-1,y+r+1)*w+x]-t[Math.max(0,y-r)*w+x]}}return o}
function done(blob){shot={blob,m:mode};$('modes').hidden=$('ctl').hidden=true;$('ctl').style.display='none';$('modes').style.display='none';$('res').hidden=false;$('flip').style.visibility='hidden';$('cmp').hidden=!!blob;$('save').textContent=blob?'存影片':'存照片';$('st').textContent=''}
$('sh').onclick=()=>{if(busy||rec)return;if(exp){if(exp.n>4)exp.T=performance.now()-exp.t0;return}if(!on||v.readyState<2)return;navigator.vibrate?.(18);if(mode==='twist'){grab(R,W,H);done()}else begin()};
$('again').onclick=()=>{shot=null;stopPlay();$('ctl').style.display=$('modes').style.display='';$('modes').hidden=$('ctl').hidden=false;$('res').hidden=true;$('flip').style.visibility='';size();ui()};
{const c=$('cmp'),h=x=>$('fr').classList.toggle('hold',x);c.onpointerdown=()=>h(true);c.onpointerup=c.onpointerleave=c.onpointercancel=()=>h(false);c.onkeydown=e=>{if(e.key===' '||e.key==='Enter')h(true)};c.onkeyup=()=>h(false);c.oncontextmenu=e=>e.preventDefault()}
// ── 錄影（扭曲）
let rec=null,pv=null;function stopPlay(){if(pv){URL.revokeObjectURL(pv.src);pv.remove();pv=null}}
$('vid').onclick=()=>{if(rec){rec.stop();return}if(busy||exp||!on)return;const type=['video/mp4;codecs=avc1.42E01E','video/mp4','video/webm;codecs=vp9','video/webm'].find(t=>MediaRecorder.isTypeSupported(t)),ch=[];try{rec=new MediaRecorder(out.captureStream(30),{mimeType:type,videoBitsPerSecond:9e6})}catch(e){tip('這個瀏覽器不能錄影，按中間拍照片。',3500);return}
 rec.ondataavailable=e=>e.data.size&&ch.push(e.data);const t0=performance.now(),iv=setInterval(()=>{const s=(performance.now()-t0)/1000;dial(D,Math.min(1,s/8));$('rec').textContent='錄影 '+s.toFixed(1)+' 秒';if(s>=8)rec?.stop()},100);$('rec').hidden=false;$('vid').textContent='停';
 rec.onstop=()=>{clearInterval(iv);rec=null;$('rec').hidden=true;$('vid').textContent='錄 8 秒';dial(D,0);const b=new Blob(ch,{type});if(!b.size)return tip('沒有錄到，再試一次。',3000);done(b);pv=document.createElement('video');pv.src=URL.createObjectURL(b);pv.loop=pv.muted=pv.playsInline=true;pv.style.cssText='position:absolute;inset:0;width:100%;height:100%';$('fr').append(pv);pv.play().catch(()=>{})};rec.start(500)};
$('save').onclick=async()=>{const s=shot,n=new Date(),nm='time_'+n.getFullYear()+String(n.getMonth()+1).padStart(2,'0')+String(n.getDate()).padStart(2,'0')+'_'+s.m+'_'+String(n.getTime()).slice(-5);$('st').textContent='準備中…';try{const b=s.blob||await new Promise(r=>out.toBlob(r,'image/jpeg',.94)),f=nm+(s.blob?(b.type.includes('mp4')?'.mp4':'.webm'):'.jpg');
 if(dl)await dl.save({filename:f,data:b});else{const F=new File([b],f,{type:b.type.split(';')[0]});if(matchMedia('(pointer:coarse)').matches&&navigator.canShare?.({files:[F]})){try{await navigator.share({files:[F]})}catch(e){if(e.name==='AbortError'){$('st').textContent='';return}throw e}}else{const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=f;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),6e4)}}$('st').textContent='已送出存檔。'}catch(e){$('st').textContent='沒有存成。長按畫面可以存照片，或用手機瀏覽器打開再試。'}};
// ── 主迴圈
let lt=-1;(function loop(){requestAnimationFrame(loop);const now=performance.now();if(!on||shot||busy||v.readyState<2)return;const fresh=v.currentTime!==lt;lt=v.currentTime;if(!fresh&&!exp)return;if(exp)step(now);else if(mode==='twist')twist(now);else grab(O,W,H)})();
// 從 IG、FB、Threads、LINE 點進來時，內建瀏覽器常常開不了鏡頭和麥克風，先提醒換瀏覽器
if(/Instagram|FBAN|FBAV|Barcelona|Threads|Line\/|Dcard/i.test(navigator.userAgent)){const d=document.createElement('p');d.id='iab';d.textContent='鏡頭打不開的話，點右上角選單，改用 Chrome 或 Safari 開';d.style.cssText='position:fixed;z-index:9;left:0;right:0;top:0;margin:0;padding:calc(env(safe-area-inset-top) + 10px) 54px 10px 14px;background:#fff;color:#111;font-size:15px;font-weight:600;box-shadow:0 2px 10px #0005';const b=document.createElement('button');b.textContent='關';b.style.cssText='position:absolute;right:4px;bottom:0;min-height:44px;color:#111;padding:0 12px';b.onclick=()=>d.remove();d.append(b);document.body.append(d)}
