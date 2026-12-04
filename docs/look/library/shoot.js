// Screenshots of the Library samples (planning session (a), Session 49), with a check for console errors and sideways scroll.
//   node docs/look/library/shoot.js [OUTDIR]   (default: docs/look/library/shots)
// Each shot: the main page at 390×844 or 1280×800, light or dark, in one Home style's header band; 'full' shots the whole page.
'use strict';
const path = require('path');
const fs = require('fs');
const { chromium } = require('playwright');

const OUT = path.resolve(process.argv[2] || path.join(__dirname, 'shots'));
const URL = 'file://' + path.join(__dirname, 'sample.html');
const SHOTS = [
  { name: 'phone-light', w: 390, h: 844, scheme: 'light', style: 'skyline' },
  { name: 'phone-light-full', w: 390, h: 844, scheme: 'light', style: 'skyline', full: true },
  { name: 'phone-dark', w: 390, h: 844, scheme: 'dark', style: 'seam' },
  { name: 'desktop-light', w: 1280, h: 800, scheme: 'light', style: 'seam' },
  { name: 'desktop-light-full', w: 1280, h: 800, scheme: 'light', style: 'seam', full: true },
  { name: 'desktop-dark', w: 1280, h: 800, scheme: 'dark', style: 'skyline' },
  { name: 'phone-search', w: 390, h: 844, scheme: 'light', style: 'pinstripes', search: 'ma' },
  { name: 'desktop-subject', w: 1280, h: 800, scheme: 'light', style: 'jersey', hash: '#/library/standings' }
];

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch();
  let bad = 0;
  for (const s of SHOTS) {
    const ctx = await browser.newContext({ viewport: { width: s.w, height: s.h }, deviceScaleFactor: 1, colorScheme: s.scheme, reducedMotion: 'reduce' });
    const page = await ctx.newPage();
    const errors = [];
    page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
    page.on('pageerror', (e) => errors.push(String(e)));
    await page.goto(URL + '?style=' + s.style + (s.hash || '#/library'));
    await page.waitForSelector('html[data-ready="1"]', { timeout: 30000 });
    await page.waitForTimeout(400);
    if (s.search) { await page.fill('#lib-q', s.search); await page.waitForTimeout(100); }
    const wide = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    if (wide > 0) { bad++; console.log(s.name + ': sideways scroll ' + wide + ' px'); }
    if (errors.length) { bad++; console.log(s.name + ': console errors\n  ' + errors.join('\n  ')); }
    await page.screenshot({ path: path.join(OUT, s.name + '.png'), fullPage: !!s.full });
    console.log(s.name + ' ok');
    await ctx.close();
  }
  await browser.close();
  console.log(bad ? bad + ' problem(s)' : 'all shots clean');
  process.exit(bad ? 1 : 0);
})();
