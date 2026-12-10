// Real run of the Claude-built app (builds/gift-budget/index.html), recorded with Playwright.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2,
    recordVideo: { dir: path.join(__dirname, 'rec'), size: { width: 780, height: 1688 } } });
  const p = await ctx.newPage();
  await p.goto('file://' + path.resolve(__dirname, '../../builds/gift-budget/index.html'));
  await p.evaluate(() => localStorage.clear()); await p.reload();
  await p.waitForTimeout(600);
  await p.click('#budget'); await p.keyboard.type('500', { delay: 120 }); await p.keyboard.press('Tab');
  await p.waitForTimeout(400); await p.screenshot({ path: 's0_budget.png' });
  const gifts = [['Mom','Cozy scarf','60'],['Dad','Grill tools','85'],['Sam','Headphones','120'],['Aunt Rita','Candle set','45'],['Leo','Building blocks','130'],['Mia','Video game','98']];
  let i = 0;
  for (const [n, g, pr] of gifts) {
    await p.fill('#pName', ''); await p.type('#pName', n, { delay: 40 });
    await p.type('#pIdea', g, { delay: 30 });
    await p.type('#pPrice', pr, { delay: 60 });
    await p.click('button.primary'); await p.waitForTimeout(500);
    i++; await p.screenshot({ path: `s${i}.png` });
  }
  await p.evaluate(() => window.scrollTo(0, 0)); await p.waitForTimeout(500);
  await p.screenshot({ path: 's_over_top.png' });
  await p.screenshot({ path: 's_over_full.png', fullPage: true });
  // tick first gift bought
  const cb = await p.$('#list input[type=checkbox], #list button');
  if (cb) { await cb.scrollIntoViewIfNeeded(); await cb.click(); await p.waitForTimeout(500); }
  await p.screenshot({ path: 's_ticked_full.png', fullPage: true });
  // reload: still saved?
  await p.reload(); await p.waitForTimeout(700);
  await p.screenshot({ path: 's_reload_top.png' });
  await ctx.close(); await b.close();
})();
