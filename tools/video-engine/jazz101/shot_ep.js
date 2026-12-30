// 通用單集截圖腳本（支援 Mac 本機 Playwright，不寫死 Linux 路徑）
// 用法：node shot_ep.js <eng_ep.html 路徑> <EP編號> <stills|preview|frames> <輸出資料夾>
const path = require('path');
const fs = require('fs');

let chromium;
try {
  ({ chromium } = require('playwright'));
} catch (_) {
  ({ chromium } = require('/usr/local/lib/node_modules/playwright'));
}

const [, , htmlPath, epId, mode, outDir] = process.argv;
if (!htmlPath || !epId || !mode || !outDir) {
  console.error('Usage: node shot_ep.js <eng_ep.html> <epId> <stills|preview|frames> <outDir>');
  process.exit(1);
}

(async () => {
  const b = await chromium.launch({ headless: true });
  const errs = [];
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  p.on('pageerror', e => errs.push(e.message));
  p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });

  const url = 'file://' + path.resolve(htmlPath) + '?ep=' + encodeURIComponent(epId);
  await p.goto(url, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts ? document.fonts.ready : Promise.resolve());
  await p.waitForTimeout(300);

  const info = await p.evaluate(() => ({ total: window.TOTAL, st: window.ST, nScenes: window.E.sc.length }));
  fs.mkdirSync(outDir, { recursive: true });

  if (mode === 'stills') {
    const ts = info.st.slice(0, -1).map((x, i) => Math.min(x + 1.8, info.st[i + 1] - 0.25));
    for (let i = 0; i < ts.length; i++) {
      await p.evaluate(t => window.render(t), Math.max(0.2, ts[i]));
      await p.screenshot({ path: path.join(outDir, `s${String(i).padStart(2, '0')}.jpg`), type: 'jpeg', quality: 75 });
    }
    console.log('stills', epId, ts.length, 'errs', errs.slice(0, 3));
  } else if (mode === 'preview') {
    // 開頭、中段、結尾三張 1080x1920 PNG 樣張
    const st = info.st;
    const midIdx = Math.floor(info.nScenes / 2);
    const endIdx = info.nScenes - 1;
    const picks = [
      ['01_start.png', Math.min(st[0] + 1.5, st[1] - 0.3)],
      ['02_mid.png', Math.min(st[midIdx] + 1.8, st[midIdx + 1] - 0.3)],
      ['03_end.png', Math.min(st[endIdx] + 1.6, info.total - 0.6)],
    ];
    for (const [name, t] of picks) {
      await p.evaluate(x => window.render(x), Math.max(0.2, t));
      await p.screenshot({ path: path.join(outDir, name), type: 'png' });
    }
    console.log('preview', epId, picks.map(x => `${x[0]}@${x[1].toFixed(2)}s`).join(', '), 'errs', errs.slice(0, 3));
  } else if (mode === 'frames') {
    const N = Math.round(info.total * 30);
    for (let f = 0; f < N; f++) {
      await p.evaluate(t => window.render(t), f / 30);
      await p.screenshot({ path: path.join(outDir, `f${String(f).padStart(4, '0')}.jpg`), type: 'jpeg', quality: 88 });
    }
    console.log('frames', epId, N, 'errs', errs.slice(0, 3));
  } else {
    throw new Error('Unknown mode: ' + mode);
  }

  await b.close();
  if (errs.length) process.exitCode = 2;
})();
