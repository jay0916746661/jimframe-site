// 單集渲染：node shot.js <cfg 名稱> stills|frames <工作目錄> [worker序號 worker總數]
// 不寫死路徑：Playwright 用 require('playwright')，可用 PW_CHROMIUM 指定瀏覽器路徑
const fs=require('fs'),path=require('path'),vm=require('vm');
const {chromium}=require(process.env.PW_MODULE||'playwright');
const [name,mode,work,wk='0',wn='1']=process.argv.slice(2);
const HERE=__dirname,JAZZ=path.join(HERE,'../jazz101');
function load(name){const ctx={};vm.createContext(ctx);vm.runInContext(fs.readFileSync(path.join(HERE,'cfg',name+'.js'),'utf8')+';this.CFG=CFG;',ctx);
  const C=ctx.CFG;C.T=JSON.parse(fs.readFileSync(path.join(HERE,'cfg',C.timing),'utf8'));
  if(C.sc.length!==C.T.sst.length)throw new Error('場景數 '+C.sc.length+' ≠ 句數 '+C.T.sst.length);return C;}
function build(C,out){
  let h=fs.readFileSync(path.join(JAZZ,'eng.html'),'utf8');
  const D={dur:C.T.dur,sst:C.T.sst,clauses:C.T.clauses.map(c=>({t:c.t,st:c.st}))};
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
(async()=>{const C=load(name);fs.mkdirSync(work,{recursive:true});const html=path.join(work,'eng.html');build(C,html);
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
