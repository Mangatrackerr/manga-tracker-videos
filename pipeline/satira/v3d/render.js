// Fotogramas 3D de un vídeo: node render.js <nombre> [desde] [hasta] [paso]
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const name = process.argv[2]; const B = path.resolve(__dirname, '../../build/v3d', name);
const TL = JSON.parse(fs.readFileSync(B + '/timeline.json'));
(async () => {
  const br = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const pg = await br.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  pg.on('pageerror', e => console.log('ERR', e.message)); pg.on('console', m => { if (m.type() === 'error') console.log('CONSOLE', m.text()); });
  await pg.addInitScript(tl => { window.TL = tl; }, TL);
  await pg.goto('file://' + path.resolve(__dirname, 'scene.html') + '?s=' + name); await pg.waitForFunction(() => window.READY === true, null, { timeout: 60000 });
  fs.mkdirSync(B + '/frames', { recursive: true });
  const n = Math.ceil(TL.total * TL.fps) + 2; const a = +(process.argv[3] || 0), b = Math.min(n, +(process.argv[4] || n)), st = +(process.argv[5] || 1);
  const t0 = Date.now();
  for (let i = a; i < b; i += st) {
    await pg.evaluate(t => window.renderAt(t), i / TL.fps);
    await pg.screenshot({ path: `${B}/frames/${String(i).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 92 });
    if (st === 1 && i % 150 === 0) console.log(name, i, '/', n, ((Date.now() - t0) / 1000).toFixed(0) + 's');
  }
  await br.close();
})();
