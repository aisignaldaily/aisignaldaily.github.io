// node render.js -> s1..s5.jpg (1080x1350). Also makes shots/wall.png + shots/house.png from the live build pages.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const base = 'http://localhost:8766';
  const p = await b.newPage({ viewport: { width: 540, height: 960 }, deviceScaleFactor: 2 });
  for (const [u, f] of [['/builds/wall-quote/', 'wall'], ['/builds/old-house/', 'house']]) {
    await p.goto(base + u, { waitUntil: 'networkidle' }); await p.waitForTimeout(2500);
    await p.screenshot({ path: `shots/${f}.png` });
  }
  const q = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  await q.goto(base + '/media/2026-12-22-intro/intro.html', { waitUntil: 'networkidle' }); await q.waitForTimeout(800);
  for (let i = 1; i <= 5; i++) await (await q.$('#s' + i)).screenshot({ path: `s${i}.jpg`, type: 'jpeg', quality: 92 });
  await b.close(); console.log('done');
})();
