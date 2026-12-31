// 2027 新年鏡球版。只有 index.html 的 NY_ON 為真時才會載入；首頁把要共用的東西放在 window.JF_NY。
{
const {promo,latest,albums,st,photoSrc,openAlbum,albumOf,dateLabel,esc,L,JF_HIDDEN}=window.JF_NY;
const NYP=/*[照片 id, 長寬比, 燈光色相組]*/[["L1017-A0007540",1.5,0],["L1017-A0007297",1.5,0],["L1018-A0007852",1.5,0],["L1031-A0008894",1.5,0],["L1017-A0007669",1.5,0],["L1017-A0007191",1.5,0],["L1017-A0007599",1.5,0],["L1017-A0007698",1.5,0],["L1017-A0007057",1.5,0],["L1018-A0007848",1.5,1],["L1019-A0008190",1.5,1],["L1016-A0006960",1.5,11],["L1017-A0007073",1.5,11],["L1017-A0007313",1.5,11],["L1017-A0007583",1.5,11],["L1018-A0007888",1.5,11],["L1017-A0007220",1.5,11],["L1017-A0007347",1.5,11],["L1016-A0006884",1.5,11],["L1016-A0006845",1.5,11],["L1016-A0006513",1.5,11],["L1016-A0006556",1.5,10],["L1203-A0002259",1.5,10],["L1016-A0006705",1.5,10],["L1205-A0003385",1.5,10],["L1205-A0003434",1.5,10],["L1203-A0002264",1.5,10],["L1205-A0003191",1.5,10],["L1205-A0003319",1.5,10],["L1205-A0003109",1.5,10],["L1203-A0002261",1.5,10],["L1218-A0004002",1.5,9],["L1218-A0003957",1.5,9],["L1218-A0004041",1.5,9],["L1019-A0008152",1.5,9],["L1019-A0008212",1.5,9],["L1019-A0008200",1.5,9],["L1019-A0008164",1.5,9],["L1218-A0004014",1.5,9],["L1218-A0004020",1.5,9],["L1019-A0008101",1.5,8],["L1205-A0003339",1.5,8],["L1019-A0008074",1.5,8],["L1204-A0002845",1.5,8],["L1204-A0002883",1.5,8],["L1218-A0004025",1.5,8],["L1204-A0002919",1.5,8],["L1019-A0008098",1.5,8],["L1218-A0003943",1.5,8],["L1218-A0004010",1.5,8],["L1018-A0007835",1.5,7],["L1018-A0007856",1.5,7],["L1018-A0008009",1.5,7],["L1018-A0007860",1.5,7],["L1018-A0007807",1.5,7],["L1018-A0007927",1.5,7],["L1018-A0007881",1.5,7],["L1018-A0007821",1.5,7],["L1018-A0007897",1.5,7],["L1018-A0007864",1.5,7],["L1203-A0002287",1.5,7],["L1031-A0008904",1.5,6]];
const ATLAS=[0,4,39,17,3,50,23,2,41,31,22,43,28,45,51,35,48,11,38,55,37,52,18,58,30,12,25,60,1,44,13,46,21,20,24,15,32,47,57,10,49,42,59,40,27,29,8,9,6,33,26,34,61,16,14,36,7,54,5,53,19,56]; // atlas.jpg 第 n 格放的是 NYP 第幾張
const still=matchMedia("(prefers-reduced-motion: reduce)");
const THREE_URL="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js";
const albumFor=id=>albums.find(a=>a.all.includes(id));
const hid=new Set(); // 開頁時向網站確認的最新隱藏名單
const okPhoto=i=>!JF_HIDDEN.has(NYP[i][0])&&!hid.has(NYP[i][0])&&!!albumFor(NYP[i][0]);
const openPhoto=i=>{const id=NYP[i][0],a=albumOf(id);if(a)openAlbum(a,id);};

/* ---------- 首屏骨架（切換語言時只改字，不重建鏡球） ---------- */
promo.classList.add("ny-hero");
promo.innerHTML=`${["b3","b1","b2","b0"].map((b,i)=>`<img class="ny-bg${i?"":" on"}" src="ny2027/${b}.jpg" alt=""${i?"":' fetchpriority="high"'}>`).join("")}<canvas class="ny-spots" aria-hidden="true"></canvas><img class="ny-poster" src="ny2027/ball.webp" alt=""><canvas class="ny-ball" role="img"></canvas><div class="ny-say"><h1></h1><a class="ny-glass" href="#finder"><svg width="22" height="22" viewBox="0 0 34 34" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true"><path d="M2 11V2h9M23 2h9v9M32 23v9h-9M11 32H2v-9"/><circle cx="17" cy="14" r="5"/><path d="M8 27c2-5 5-6 9-6s7 1 9 6"/></svg><span></span></a></div>`;
const $=s=>promo.querySelector(s),cv=$(".ny-ball"),sp=$(".ny-spots"),bgs=[...promo.querySelectorAll(".ny-bg")];
const light=document.createElement("section");light.className="section";light.id="ny-light";
const more=document.createElement("section");more.className="section";more.id="ny-more";
latest.after(light);document.getElementById("contact").before(more);
const GROUPS=[[0,1],[11],[10],[9],[8],[7,6]];
const renderNy=()=>{
 $("h1").textContent=L("2027，舞池見。","See you on the floor, 2027.","2027, 플로어에서 만나요.","2027年、フロアで。");
 $(".ny-say a span").textContent=L("找到我的照片","Find my photos","내 사진 찾기","自分の写真を探す");
 cv.setAttribute("aria-label",L("貼滿舞會照片的鏡球，可以左右轉動，點一格看照片","A mirror ball of dance photos. Drag to turn it, tap a tile to open the photo.","댄스 사진으로 만든 미러볼","ダンス写真のミラーボール"));
 light.innerHTML=`<div class="section-head"><div><h2 class="title2">${L("2026 的光","The lights of 2026","2026년의 빛","2026年の光")}</h2></div></div><div>${GROUPS.map((g,r)=>`<div class="ny-row" style="--t:${46+r*7}s">${NYP.map(([id,ar,k],i)=>g.includes(k)&&okPhoto(i)?`<button type="button" data-ny="${i}" aria-label="${esc(albumFor(id).venue)} ${dateLabel(albumFor(id).date)}"><img src="${photoSrc(id,600)}" width="${Math.round(400*ar)}" height="400" alt="" loading="lazy"></button>`:"").join("")}</div>`).join("")}</div>`;
 const pics=[60,26,8,35].map(i=>okPhoto(i)?i:NYP.findIndex((_,j)=>okPhoto(j)));
 more.innerHTML=`<div class="ny-tiles">${[["./cam/",L("街拍機 28","Street cam 28","스트리트 캠 28","街撮りカメラ 28")],["./studio/",L("限動工具","Story maker","스토리 만들기","ストーリー作成")],["#contact",L("預約拍攝","Book a shoot","촬영 예약","撮影予約")],["#support",L("支持拍攝","Support","후원","サポート")]].map(([h,t],i)=>`<a href="${h}">${pics[i]>=0?`<img src="${photoSrc(NYP[pics[i]][0],600)}" alt="" loading="lazy">`:""}${t}</a>`).join("")}</div>`;
};
window.nyRender=renderNy;renderNy();
light.addEventListener("click",e=>{const b=e.target.closest("[data-ny]");if(b)openPhoto(+b.dataset.ny);});
const sheetOpen=()=>!!st.album;

/* ---------- 背景慢慢換色 ---------- */
let bi=0,seen=true;
new IntersectionObserver(e=>{seen=e[0].isIntersecting;}).observe(cv);
setInterval(()=>{if(still.matches||document.hidden||!seen)return;const o=bgs[bi];bi=(bi+1)%bgs.length;bgs.forEach(b=>{if(b!==o)b.classList.remove("under");});o.classList.remove("on");o.classList.add("under");bgs[bi].classList.add("on");},8000);

/* ---------- 光點 ---------- */
const sx=sp.getContext("2d"),COL=["255,196,120","255,120,190","150,190,255","200,150,255","255,245,225"];
const sprites=COL.map(c=>{const k=document.createElement("canvas");k.width=k.height=64;const x=k.getContext("2d");
 // Safari 沒有 canvas filter，用幾層半透明疊出柔邊
 for(let i=0;i<8;i++){const m=8+i*1.6;x.fillStyle=`rgba(${c},.2)`;x.beginPath();x.moveTo(m+2,m+3);x.lineTo(64-m,m);x.lineTo(62-m,63-m);x.lineTo(m,64-m);x.fill();}return k;});
let sd=11;const rr=()=>(sd=(sd*16807)%2147483647)/2147483647;for(let i=0;i<9;i++)rr();
const dots=Array.from({length:190},()=>({a:rr()*6.283,e:rr()*2.6-1.3,s:.35+rr()*rr()*1.5,c:Math.floor(rr()*5),o:.18+rr()*.5}));
let W=1,H=1,cx=0,cy=0,R=100;
const drawSpots=rot=>{
 sx.clearRect(0,0,W,H);sx.globalCompositeOperation="lighter";
 for(const d of dots){const t=d.a+rot,z=Math.cos(t);if(z<-.35)continue;const k=1/(z+.75),x=cx+Math.sin(t)*k*R*1.75,y=cy+d.e*k*R*2;
  if(x<-60||x>W+60||y<-60||y>H+60||Math.hypot(x-cx,y-cy)<R*1.02)continue;
  const q=R*.17*d.s*(.7+k*.35);sx.globalAlpha=d.o*Math.min(1,(z+.35)*2);sx.save();sx.translate(x,y);sx.rotate(Math.atan2(y-cy,x-cx));sx.drawImage(sprites[d.c],-q*.8,-q/2,q*1.6,q);sx.restore();}
 sx.globalAlpha=1;
};

/* ---------- 鏡球 ---------- */
const start=atlas=>{
 const T=THREE,rd=new T.WebGLRenderer({canvas:cv,alpha:true,antialias:true});
 rd.outputEncoding=T.sRGBEncoding;rd.toneMapping=T.ACESFilmicToneMapping;rd.toneMappingExposure=1.12;
 const sc=new T.Scene(),cam=new T.PerspectiveCamera(26,1,.1,50);
 // 鏡面反射的環境：四張散景拼成一圈，加幾盞燈
 const c=document.createElement("canvas");c.width=1024;c.height=512;const x=c.getContext("2d");
 bgs.forEach((b,i)=>{if(b.naturalWidth)x.drawImage(b,i*256,0,257,512);});x.fillStyle="rgba(6,2,10,.38)";x.fillRect(0,0,1024,512);
 [[150,110,54,"255,244,220"],[420,80,38,"255,214,242"],[640,130,60,"228,239,255"],[850,90,46,"255,255,255"],[300,330,34,"255,184,112"],[740,340,40,"159,196,255"]].forEach(([X,Y,r,k])=>{const g=x.createRadialGradient(X,Y,0,X,Y,r);g.addColorStop(0,`rgb(${k})`);g.addColorStop(.45,`rgb(${k})`);g.addColorStop(1,`rgba(${k},0)`);x.fillStyle=g;x.fillRect(X-r,Y-r,2*r,2*r);});
 const et=new T.CanvasTexture(c);et.mapping=T.EquirectangularReflectionMapping;et.encoding=T.sRGBEncoding;const pm=new T.PMREMGenerator(rd),E=pm.fromEquirectangular(et).texture;pm.dispose();
 const ball=new T.Group();sc.add(ball);
 const tex=new T.Texture(atlas);tex.encoding=T.sRGBEncoding;tex.anisotropy=8;tex.needsUpdate=true;
 // 已隱藏的照片不放上鏡球
 const cells=ATLAS.map((p,s)=>[p,s]).filter(([p])=>okPhoto(p));
 const G={ph:{p:[],n:[],u:[],id:[]},mi:{p:[],n:[],u:[]}};let seed=7;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
 const quad=(g,la,lo,h,w,tilt,uv,id)=>{
  const N=new T.Vector3(Math.cos(la)*Math.sin(lo),Math.sin(la),Math.cos(la)*Math.cos(lo)),X=new T.Vector3(Math.cos(lo),0,-Math.sin(lo)),Y=new T.Vector3().crossVectors(N,X);
  const n=N.clone().addScaledVector(X,(rnd()-.5)*tilt).addScaledVector(Y,(rnd()-.5)*tilt).normalize(),r=Math.cos(Math.max(h,w)/2)*1.004;
  const k=(a,b)=>N.clone().multiplyScalar(r).addScaledVector(X,a*w/2*Math.min(1.12,Math.cos(la+b*h/2)/Math.cos(la))).addScaledVector(Y,b*h/2);
  const v=[k(-1,-1),k(1,-1),k(1,1),k(-1,1)],U=uv&&[[uv[0],uv[1]],[uv[0]+.125,uv[1]],[uv[0]+.125,uv[1]+.125],[uv[0],uv[1]+.125]];
  for(const i of[0,1,2,0,2,3]){g.p.push(v[i].x,v[i].y,v[i].z);g.n.push(n.x,n.y,n.z);if(U)g.u.push(...U[i]);}
  if(uv)g.id.push(id,id);
 };
 const rows=8,dh=Math.PI/rows;let q=0,k=0;
 for(let r=0;r<rows;r++){const la=-Math.PI/2+dh*(r+.5),n=Math.max(3,Math.round(2*Math.PI*Math.cos(la)/dh)),dw=2*Math.PI*Math.cos(la)/n;
  for(let i=0;i<n;i++){const lo=i/n*2*Math.PI+r*.35;k++;
   if(!cells.length||r===0||r===rows-1||k%4===0){for(let a=-1;a<2;a++)for(let b=-1;b<2;b++)quad(G.mi,la+b*dh/3,lo+a*2*Math.PI/n/3,dh/3*.93,dw/3*.93,.16);}
   else{const [p,s]=cells[q++%cells.length];quad(G.ph,la,lo,dh*.965,dw*.965,.07,[(s%8)/8,1-(Math.floor(s/8)+1)/8],p);}}}
 const geo=g=>{const b=new T.BufferGeometry();b.setAttribute("position",new T.Float32BufferAttribute(g.p,3));b.setAttribute("normal",new T.Float32BufferAttribute(g.n,3));if(g.u.length)b.setAttribute("uv",new T.Float32BufferAttribute(g.u,2));return b;};
 const ph=new T.Mesh(geo(G.ph),new T.MeshStandardMaterial({map:tex,emissiveMap:tex,emissive:0xffffff,emissiveIntensity:.62,metalness:.55,roughness:.16,envMap:E,envMapIntensity:.95}));
 const mi=new T.Mesh(geo(G.mi),new T.MeshStandardMaterial({color:0xf4f0ff,metalness:1,roughness:.06,envMap:E,envMapIntensity:1.5}));
 ball.add(ph,mi,new T.Mesh(new T.SphereGeometry(.955,48,32),new T.MeshStandardMaterial({color:0x17101c,metalness:.8,roughness:.5,envMap:E,envMapIntensity:.4})));
 const cap=new T.Mesh(new T.CylinderGeometry(.1,.14,.12,32),new T.MeshStandardMaterial({color:0xbbb3c4,metalness:1,roughness:.22,envMap:E}));cap.position.y=1.03;
 const rod=new T.Mesh(new T.CylinderGeometry(.012,.012,4,10),cap.material);rod.position.y=3;sc.add(cap,rod);
 [[0xfff0dc,1.1,-3,4,4],[0xff5fc0,1.3,4,-1,1],[0x6a9cff,1.1,-4,-2,1]].forEach(([k,i,a,b,d])=>{const l=new T.DirectionalLight(k,i);l.position.set(a,b,d);sc.add(l);});
 ball.rotation.x=.12;
 const size=()=>{const b=cv.getBoundingClientRect();if(!b.width)return;W=b.width;H=b.height;rd.setPixelRatio(Math.min(devicePixelRatio||1,2));rd.setSize(W,H,false);sp.width=W;sp.height=H;
  R=Math.min(W*.43,H*.3);cx=W/2;cy=Math.max(R+80,H*.385);cam.aspect=W/H;cam.position.z=H/2/Math.tan(13*Math.PI/180)/R;cam.setViewOffset(W,H,0,H/2-cy,W,H);cam.updateProjectionMatrix();dirty=true;};
 let vel=.16,down=null,moved=0,last=0,dirty=true;size();new ResizeObserver(size).observe(cv);
 cv.onpointerdown=e=>{down=e.clientX;moved=0;cv.setPointerCapture(e.pointerId);};
 cv.onpointermove=e=>{if(down===null)return;const dx=e.clientX-down;down=e.clientX;moved+=Math.abs(dx);ball.rotation.y+=dx/R;vel=dx/R*45;dirty=true;};
 cv.onpointercancel=()=>{down=null;moved=99;};
 cv.onpointerup=e=>{if(down===null)return;down=null;if(moved>6)return;const b=cv.getBoundingClientRect(),rc=new T.Raycaster();rc.setFromCamera(new T.Vector2((e.clientX-b.left)/W*2-1,1-(e.clientY-b.top)/H*2),cam);const h=rc.intersectObjects([ph,mi])[0];if(h&&h.object===ph)openPhoto(G.ph.id[Math.floor(h.faceIndex)]);};
 let lost=false;cv.addEventListener("webglcontextlost",()=>{lost=true;promo.classList.remove("is-live");});
 const loop=t=>{if(lost)return;requestAnimationFrame(loop);const dt=Math.min(.05,(t-last)/1000);last=t;if(!seen||document.hidden||sheetOpen())return;
  const idle=still.matches?0:.16;if(down===null){vel+=(idle-vel)*Math.min(1,dt*1.6);if(Math.abs(vel)>.001){ball.rotation.y+=vel*dt;dirty=true;}}
  if(!dirty)return;dirty=false;rd.render(sc,cam);drawSpots(ball.rotation.y*.9);promo.classList.add("is-live");};
 requestAnimationFrame(loop);
};
// 先確認最新的隱藏名單，再貼照片；鏡球載不出來就維持靜態鏡球圖
const img=src=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=no;i.src=src;});
const lib=new Promise((ok,no)=>{const s=document.createElement("script");s.src=THREE_URL;s.onload=ok;s.onerror=no;document.head.append(s);});
Promise.all([img("ny2027/atlas.jpg"),lib,fetch("hidden.json").then(r=>r.json()).then(j=>(j.ids||[]).forEach(id=>hid.add(id))).catch(()=>{}),...bgs.map(b=>b.decode().catch(()=>{}))]).then(([a])=>{renderNy();start(a);}).catch(e=>console.warn("鏡球改用靜態圖",e));
}
