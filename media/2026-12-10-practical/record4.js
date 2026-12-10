// Real run of the Claude-built app, recorded with Playwright (timeline markers -> marks.json)
const { chromium } = require('playwright'); const path = require('path'); const fs=require('fs');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2,
    recordVideo: { dir: path.join(__dirname, 'rec4'), size: { width: 780, height: 1688 } } });
  const T0 = Date.now(); const M = {}; const mark = k => M[k] = (Date.now() - T0) / 1000;
  const p = await ctx.newPage();
  await p.goto('file://' + path.resolve(__dirname, '../../builds/gift-budget/index.html'));
  await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(500);
  await p.click('#budget'); await p.keyboard.type('500', { delay: 40 }); await p.keyboard.press('Tab');
  const gifts = [['Mom','Cozy scarf','60'],['Dad','Grill tools','85'],['Sam','Headphones','120'],['Aunt Rita','Candle set','45'],['Leo','Building blocks','130']];
  for (const [n, g, pr] of gifts) { await p.fill('#pName', n); await p.fill('#pIdea', g); await p.fill('#pPrice', pr); await p.click('button.primary'); await p.waitForTimeout(150); }
  await p.evaluate(() => window.scrollTo(0, 0)); await p.waitForTimeout(1500);
  mark('green'); await p.waitForTimeout(800);
  mark('type6'); await p.click('#pName'); await p.keyboard.type('Mia', { delay: 90 });
  await p.click('#pIdea'); await p.keyboard.type('Video game', { delay: 50 });
  await p.click('#pPrice'); await p.keyboard.type('98', { delay: 120 }); await p.waitForTimeout(300);
  mark('tap'); await p.click('button.primary'); await p.waitForTimeout(80); await p.evaluate(() => window.scrollTo(0, 0)); mark('red');
  await p.waitForTimeout(1800);
  mark('reload'); await p.reload(); await p.waitForTimeout(300); mark('reloaded'); await p.waitForTimeout(1000); mark('scroll'); await p.evaluate(()=>window.scrollTo({top:720,behavior:'smooth'})); await p.waitForTimeout(1300); mark('tick'); const cb=await p.$('#list input[type=checkbox], #list button'); await cb.click(); mark('ticked'); await p.waitForTimeout(1800); mark('end');
  await p.screenshot({ path: 'final_list.png' });
  await ctx.close(); await b.close(); fs.writeFileSync('marks.json', JSON.stringify(M, null, 1)); console.log(M);
})();
