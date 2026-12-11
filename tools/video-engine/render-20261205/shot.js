// 單集渲染：node shot.js <cfg 名稱> stills|frames <工作目錄> [worker序號 worker總數]
// 不寫死路徑：Playwright 用 require('playwright')，可用 PW_CHROMIUM 指定瀏覽器路徑
const fs=require('fs'),path=require('path'),vm=require('vm');
let chromium=null; try{chromium=require(process.env.PW_MODULE||'playwright').chromium;}catch(e){}
const [name,mode,work,wk='0',wn='1']=process.argv.slice(2);
const HERE=__dirname,JAZZ=path.join(HERE,'../jazz101');
function load(name){const ctx={};vm.createContext(ctx);const common=path.join(HERE,'cfg','_common.js');vm.runInContext((fs.existsSync(common)?fs.readFileSync(common,'utf8'):'')+fs.readFileSync(path.join(HERE,'cfg',name+'.js'),'utf8')+';this.CFG=CFG;',ctx);
  const C=ctx.CFG;C.T=JSON.parse(fs.readFileSync(path.join(HERE,'cfg',C.timing),'utf8'));
  // 場景開始時間：有 k（第幾個子句開始）就用子句時間，否則一句一場景
  if(C.sc.some(x=>x.k!=null)){C.SST=C.sc.map((x,i)=>{if(x.k==null)throw new Error('場景 '+i+' 缺 k');return i?C.T.clauses[x.k].st:0;});
    for(let i=1;i<C.SST.length;i++)if(C.SST[i]<=C.SST[i-1])throw new Error('場景 '+i+' 時間沒有遞增');}
  else{if(C.sc.length!==C.T.sst.length)throw new Error('場景數 '+C.sc.length+' ≠ 句數 '+C.T.sst.length);C.SST=C.T.sst;}
  // 字幕：去掉稿子裡的編輯標記；fix 依音檔改字（{子句序號: 新字幕}）
  C.CL=C.T.clauses.map((c,i)=>({t:((C.fix&&C.fix[i]!=null)?C.fix[i]:c.t).replace(/【[^】]*】/g,''),st:c.st}));
  // 把「第幾個子句」換成場景內秒數：鍵名結尾 _k（數字或陣列）→ 去掉 _k 的鍵；音效時間寫 'k12' 也一樣
  const rel=(i,k)=>Math.round((C.T.clauses[k].st-Math.max(0,C.SST[i]-0.12))*100)/100;
  const walk=(o,i)=>{if(Array.isArray(o))return o.map(x=>walk(x,i));if(o&&typeof o==='object'){const r={};for(const [key,v] of Object.entries(o)){
     if(key.endsWith('_k'))r[key.slice(0,-2)]=Array.isArray(v)?v.map(k=>rel(i,k)):(typeof v==='object'?Object.fromEntries(Object.entries(v).map(([a,b])=>[a,rel(i,b)])):rel(i,v));else r[key]=walk(v,i);}return r;}return o;};
  C.sc=C.sc.map((x,i)=>({...x,a:walk(x.a,i),s:(x.s||[]).map(([n,t])=>[n,typeof t==='string'&&t[0]==='k'?Math.max(0,rel(i,+t.slice(1))):t])}));
  return C;}
function build(C,out){
  let h=fs.readFileSync(path.join(JAZZ,'eng.html'),'utf8');
  const D={dur:C.T.dur,sst:C.SST,clauses:C.CL};
  const ENT=C.en.map(([ci,t])=>[C.T.clauses[ci].st,t]);
  const cfg='<script>var EPS=[{key:'+JSON.stringify(C.channel+C.ep)+',title:'+JSON.stringify(C.short)+',mood:'+JSON.stringify(C.mood)+',sc:'+JSON.stringify(C.sc)+'}];var EN={};var EPD=['+JSON.stringify(D)+'];var ENT='+JSON.stringify(ENT)+';var THEME='+JSON.stringify(C.theme)+';</script>';
  h=h.replace('<script src="../data.js"></script>','<script src="file://'+path.join(HERE,'../data.js')+'"></script>');
  for(const f of ['common.js','chord.js'])h=h.replace('<script src="'+f+'"></script>','<script src="file://'+path.join(JAZZ,f)+'"></script>');
  h=h.replace('<script src="scenes.js"></script>',cfg);
  h=h.replace('<script src="fx2.js"></script>','<script src="file://'+path.join(JAZZ,'fx2.js')+'"></script><script src="file://'+path.join(HERE,'fx_extra.js')+'"></script>');
  h=h.replace('<script src="en.js"></script>','').replace('<script src="epdata.js"></script>','');
  let css='';
  if(C.theme==='coffee')css='<style>body{background:#F4ECDD}#v{background:radial-gradient(ellipse at 40% 35%,#FBF6EC 0%,#F4ECDD 60%,#EADCC4 100%)!important;color:#3A281C!important}#grain{opacity:.05!important}.acc{color:#B86A2B}.tag{color:#B86A2B}.sub{color:#3A281C;text-shadow:0 1px 6px #FBF6EC}.en{color:#6B5546;text-shadow:0 1px 6px #FBF6EC}#bar{background:#B86A2B}</style>';
  h=h.replace('</head>',css+'</head>');
  const post='<script>document.getElementById("tag").textContent='+JSON.stringify(C.tag)+';'+
   'if(THEME==="coffee"){var _af=artFor2;artFor2=function(a,lt,d){return recolor(_af(a,lt,d));};}'+
   'var _rd=render;render=function(t){_rd(t);var k=0;while(k<ENT.length-1&&t>=ENT[k+1][0]-0.08)k++;var e=document.getElementById("en");if(e.textContent!==ENT[k][1])e.textContent=ENT[k][1];};cur=-1;render(0);</script>';
  h=h.replace('</body>',post+'</body>');
  fs.writeFileSync(out,h);}
(async()=>{const C=load(name);if(mode==='json'){console.log(JSON.stringify({sc:C.sc,SST:C.SST,mood:C.mood,timing:C.timing}));return;}fs.mkdirSync(work,{recursive:true});const html=path.join(work,'eng.html');build(C,html);
 const b=await chromium.launch(process.env.PW_CHROMIUM?{executablePath:process.env.PW_CHROMIUM}:{});const errs=[];
 const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text());});
 await p.goto('file://'+html);await p.waitForTimeout(800);
 const TOTAL=await p.evaluate(()=>TOTAL);
 if(mode==='stills'){fs.mkdirSync(path.join(work,'st'),{recursive:true});const ts=await p.evaluate(()=>ST.slice(0,-1).map((x,i)=>Math.min(x+2.2,ST[i+1]-0.3)));
  for(let i=0;i<ts.length;i++){await p.evaluate(t=>render(t),ts[i]);await p.screenshot({path:path.join(work,'st','s'+String(i).padStart(2,'0')+'.jpg'),type:'jpeg',quality:70});}}
 if(mode==='at'){for(const t of process.argv.slice(5).map(Number)){await p.evaluate(t=>render(t),t);await p.screenshot({path:path.join(work,'at_'+t+'.jpg'),type:'jpeg',quality:80});}}
 if(mode==='frames'){const dir=path.join(work,'f');fs.mkdirSync(dir,{recursive:true});const N=Math.round(TOTAL*30);let n=0;
  for(let f=+wk;f<N;f+=+wn){await p.evaluate(t=>render(t),f/30);await p.screenshot({path:path.join(dir,'f'+String(f).padStart(4,'0')+'.jpg'),type:'jpeg',quality:88});n++;}
  console.log('frames',n,'of',N);}
 console.log(name,mode,'TOTAL',TOTAL,'errs',JSON.stringify(errs.slice(0,5)));await b.close();})();
