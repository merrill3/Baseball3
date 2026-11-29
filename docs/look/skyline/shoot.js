// Makes screens.jpg from index.html (every frame of the proposal) and checks each frame for console errors
// and sideways scroll at its real size. Usage: node docs/look/skyline/shoot.js   (needs Playwright's Chromium)
'use strict';
const path = require('path');
const { chromium } = require('playwright');
const DIR = __dirname, url = (f) => 'file://' + path.join(DIR, f);
(async () => {
  const b = await chromium.launch(), bad = [];
  const pages = ['s=nyb-mid', 's=nyb-mid&preview=month&pick=60', 's=slc-day', 's=lv-open', 's=ind-losing', 's=nyb-over',
    's=nyb-mid&freeze=sim', 's=nyb-mid&popup=date', 's=nyb-mid&page=leaders', 's=slc-day&page=leaders'];
  for (const q of pages) for (const [w, h] of [[390, 844], [1280, 800]]) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    p.on('console', (m) => { if (m.type() === 'error') bad.push(q + ' ' + w + ': ' + m.text()); });
    p.on('pageerror', (e) => bad.push(q + ' ' + w + ': ' + e));
    await p.goto(url('home.html?' + q)); await p.waitForTimeout(150);
    if (await p.evaluate(() => document.documentElement.scrollWidth > innerWidth)) bad.push(q + ' ' + w + ': sideways scroll');
    await p.close();
  }
  const p = await b.newPage({ viewport: { width: 1760, height: 1000 } });
  await p.goto(url('index.html')); await p.waitForTimeout(500);
  // frames outside the viewport aren't painted, so the viewport is made as tall as the page
  await p.setViewportSize({ width: 1760, height: await p.evaluate(() => document.documentElement.scrollHeight) });
  await p.waitForTimeout(2500);
  await p.screenshot({ path: path.join(DIR, 'screens.jpg'), type: 'jpeg', quality: 80, fullPage: true });
  await b.close();
  console.log(bad.length ? 'problems:\n' + bad.join('\n') : 'all frames load with no errors and no sideways scroll; screens.jpg written');
})();
