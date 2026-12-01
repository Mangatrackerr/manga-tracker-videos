// Renderiza los fotogramas 3D de scene.html con Chromium headless.  Uso: node render.js [desde] [hasta] [paso]  (fotogramas)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const B = path.resolve(__dirname, '../../build/torre3d'); const TL = JSON.parse(fs.readFileSync(B + '/timeline.json'));
(async () => {
  const br = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const pg = await br.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  pg.on('console', m => console.log('page:', m.text())); pg.on('pageerror', e => console.log('ERR', e.message));
  await pg.addInitScript(tl => { window.TL = tl; }, TL);
  await pg.goto('file://' + path.resolve(__dirname, 'scene.html')); await pg.waitForFunction(() => window.READY === true, null, { timeout: 60000 });
  fs.mkdirSync(B + '/frames', { recursive: true });
  const n = Math.ceil(TL.total * TL.fps) + 2; const a = +(process.argv[2] || 0), b = +(process.argv[3] || n), st = +(process.argv[4] || 1);
  const t0 = Date.now();
  for (let i = a; i < b; i += st) {
    await pg.evaluate(t => window.renderAt(t), i / TL.fps);
    await pg.screenshot({ path: `${B}/frames/${String(i).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 92 });
    if (i % 60 === 0) console.log(i, '/', n, ((Date.now() - t0) / 1000).toFixed(0) + 's');
  }
  await br.close();
})();
