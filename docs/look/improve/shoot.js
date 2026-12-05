// Screenshots of Improve Team's samples (planning session (d), Session 52), with a check for console errors and sideways scroll,
// then the board (screens.jpg beside this file: every shot on one sheet).
//   node docs/look/improve/shoot.js [OUTDIR]   (the shots; default: docs/look/improve/shots, not kept in the repo)
// Each shot: the overview at 390×844 or 1280×800, light or dark, in one Home style's header band; 'full' shots the whole page.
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
  { name: 'phone-winter', w: 390, h: 844, scheme: 'light', style: 'pinstripes', q: '&phase=winter' },
  { name: 'desktop-light', w: 1280, h: 800, scheme: 'light', style: 'seam' },
  { name: 'desktop-light-full', w: 1280, h: 800, scheme: 'light', style: 'seam', full: true },
  { name: 'desktop-dark', w: 1280, h: 800, scheme: 'dark', style: 'skyline' },
  { name: 'desktop-winter', w: 1280, h: 800, scheme: 'dark', style: 'jersey', q: '&phase=winter', full: true },
  { name: 'desktop-subject', w: 1280, h: 800, scheme: 'light', style: 'jersey', hash: '#/improve/trades' }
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
    await page.goto(URL + '?style=' + s.style + (s.q || '') + (s.hash || '#/improve'));
    await page.waitForSelector('html[data-ready="1"]', { timeout: 30000 });
    await page.waitForTimeout(400);
    const wide = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    if (wide > 0) { bad++; console.log(s.name + ': sideways scroll ' + wide + ' px'); }
    if (errors.length) { bad++; console.log(s.name + ': console errors\n  ' + errors.join('\n  ')); }
    await page.screenshot({ path: path.join(OUT, s.name + '.png'), fullPage: !!s.full });
    console.log(s.name + ' ok');
    await ctx.close();
  }
  // The board.
  const img = (n, w, cap) => '<figure style="margin:0;width:' + w + 'px"><img src="data:image/png;base64,' + fs.readFileSync(path.join(OUT, n + '.png')).toString('base64') + '" style="width:' + w +
    'px;display:block;border:1px solid #bbb"><figcaption>' + cap + '</figcaption></figure>';
  const row = (x) => '<div style="display:flex;gap:28px;align-items:flex-start;margin-bottom:34px">' + x.join('') + '</div>';
  const html = '<body style="margin:0;padding:36px;background:#e9e6df;font:600 22px system-ui;color:#222;width:2700px">' +
    '<h1 style="margin:0 0 6px;font-size:40px">Improve Team\'s overview: a sample (planning session (d), Session 52)</h1>' +
    '<p style="margin:0 0 28px;font-weight:500">Your direction (sell, hold, buy) with the deadline, what you need from outside (your bench\'s fixes sent to Manage Team), who\'s out there, the year\'s dates and your contracts (invented: M7 builds them). ' +
    'Seed 1, the New York Bodegas on Sunday, July 4, 2027; the winter shots are the same page on a made-up November day. Every choice is Claude\'s default.</p>' +
    row([img('phone-light', 390, 'Phone, light (the skyline\'s band)'), img('phone-dark', 390, 'Phone, dark (the seam\'s band)'),
      img('phone-winter', 390, 'Phone, the winter (pinstripes)'), img('phone-light-full', 390, 'Phone, the whole page'),
      img('desktop-subject', 960, 'Any other address: the page bar (the jersey\'s band)')]) +
    row([img('desktop-light', 1280, 'Desktop, light (the seam\'s band)'), img('desktop-dark', 1280, 'Desktop, dark (the skyline\'s band)')]) +
    row([img('desktop-light-full', 1280, 'Desktop, the whole page'), img('desktop-winter', 1280, 'Desktop, the winter, dark (the jersey\'s band)')]) + '</body>';
  const bp = await browser.newPage({ viewport: { width: 2772, height: 1000 } });
  await bp.setContent(html);
  await bp.waitForTimeout(500);
  await bp.screenshot({ path: path.join(__dirname, 'screens.jpg'), fullPage: true, type: 'jpeg', quality: 78 });
  await browser.close();
  console.log(bad ? bad + ' problem(s)' : 'all shots clean; the board is screens.jpg');
  process.exit(bad ? 1 : 0);
})();
