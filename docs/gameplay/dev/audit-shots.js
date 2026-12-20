// Player Development planning, the audit's screenshots: today's Development page (the game) and M3's unbuilt sample
// (docs/look/develop/sample.html), at 390x844 and 1280x800, from file://. Counts the taps from Home and logs console errors.
'use strict';
const path = require('path'), fs = require('fs'), { pathToFileURL } = require('url'), { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '../../..'), OUT = path.join(__dirname, 'shots');
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const b = await chromium.launch();
  for (const s of [{ n: 'phone', w: 390, h: 844 }, { n: 'desktop', w: 1280, h: 800 }]) {
    const ctx = await b.newContext({ viewport: { width: s.w, height: s.h } }), p = await ctx.newPage(), errs = [];
    p.on('pageerror', (e) => errs.push(String(e))); p.on('console', (m) => { if (m.type() === 'error') errs.push(m.text()); });
    await p.goto(pathToFileURL(path.join(ROOT, 'index.html')).href);
    await p.click('[data-act="start-new"]'); await p.click('.team-btn >> nth=7'); await p.click('[data-act="start"]');
    await p.waitForFunction(() => location.hash === '#/home'); await p.waitForTimeout(800);
    await p.screenshot({ path: path.join(OUT, s.n + '-1-home.png') });
    const links = await p.$$eval('a, button', (els) => els.map((e) => (e.textContent || '').trim()).filter((t) => /office|front/i.test(t)));
    await p.evaluate(() => { location.hash = '#/office'; }); await p.waitForTimeout(500);
    await p.screenshot({ path: path.join(OUT, s.n + '-2-office.png'), fullPage: true });
    const dev = await p.$$eval('a, button', (els) => els.map((e) => (e.textContent || '').trim() + ' -> ' + (e.getAttribute('href') || e.dataset.act || '')).filter((t) => /develop/i.test(t)));
    await p.evaluate(() => { location.hash = '#/office/development'; }); await p.waitForTimeout(500);
    await p.screenshot({ path: path.join(OUT, s.n + '-3-development.png'), fullPage: true });
    const text = await p.evaluate(() => document.getElementById('view').innerText.slice(0, 600));
    console.log(s.n, 'office links:', links, 'development links:', dev, '\n page text:', JSON.stringify(text), '\n errors:', errs);
    await p.goto(pathToFileURL(path.join(ROOT, 'docs/look/develop/sample.html')).href + '#/office/development'); await p.waitForTimeout(1200);
    await p.screenshot({ path: path.join(OUT, s.n + '-4-m3-sample.png'), fullPage: true });
    await ctx.close();
  }
  await b.close();
})();
