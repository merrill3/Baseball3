// Makes screens.jpg (at twice the pixels) from index.html, one 2x picture of each frame in shots/, (every frame of the proposal) and checks each frame for console errors
// and sideways scroll at its real size. Usage: node docs/look/skyline/shoot.js   (needs Playwright's Chromium)
'use strict';
const path = require('path');
const { chromium } = require('playwright');
const DIR = __dirname, url = (f) => 'file://' + path.join(DIR, f);
(async () => {
  const b = await chromium.launch(), bad = [];
  require('fs').mkdirSync(path.join(DIR, 'shots'), { recursive: true });
  const pages = [['s=nyb-mid&layers=0', 'home-before-layers'], ['s=nyb-mid', 'home'], ['s=nyb-mid&preview=month&pick=60', 'home-preview-month'],
    ['s=slc-day', 'salt-lake-day-game'], ['s=lv-open', 'las-vegas-opening-day'], ['s=ind-losing', 'indianapolis-losing'], ['s=nyb-over', 'season-over'],
    ['s=nyb-mid&freeze=sim', 'sim-running'], ['s=nyb-mid&popup=date', 'popup-sim-to-a-date'], ['s=nyb-mid&page=leaders', 'leaders'], ['s=slc-day&page=leaders', 'leaders-salt-lake']];
  for (const [q, name] of pages) for (const [w, h] of [[390, 844], [1280, 800]]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 2 });
    p.on('console', (m) => { if (m.type() === 'error') bad.push(q + ' ' + w + ': ' + m.text()); });
    p.on('pageerror', (e) => bad.push(q + ' ' + w + ': ' + e));
    await p.goto(url('home.html?' + q)); await p.waitForTimeout(150);
    if (await p.evaluate(() => document.documentElement.scrollWidth > innerWidth)) bad.push(q + ' ' + w + ': sideways scroll');
    // every frame at twice the pixels, in shots/
    await p.screenshot({ path: path.join(DIR, 'shots', name + (w < 900 ? '-phone' : '-desktop') + '.jpg'), type: 'jpeg', quality: 88 });
    await p.close();
  }
  const p = await b.newPage({ viewport: { width: 1760, height: 1000 }, deviceScaleFactor: 2 });
  await p.goto(url('index.html')); await p.waitForTimeout(500);
  // frames outside the viewport aren't painted, so the viewport is made as tall as the page
  await p.setViewportSize({ width: 1760, height: await p.evaluate(() => document.documentElement.scrollHeight) });
  await p.waitForTimeout(2500);
  await p.screenshot({ path: path.join(DIR, 'screens.jpg'), type: 'jpeg', quality: 78, fullPage: true });
  await b.close();
  console.log(bad.length ? 'problems:\n' + bad.join('\n') : 'all frames load with no errors and no sideways scroll; screens.jpg written');
})();
