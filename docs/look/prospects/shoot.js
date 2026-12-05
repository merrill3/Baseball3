// Screenshots of the prospect development samples (planning session (d3), Session 54), with a check for console errors and sideways scroll,
// then the board (screens.jpg beside this file: every shot on one sheet).
//   node docs/look/prospects/shoot.js [OUTDIR]   (the shots; default: docs/look/prospects/shots, not kept in the repo)
// Each shot: the Prospects page (or another address) at 390×844 or 1280×800, light or dark, in one Home style's header band; 'full' shots the whole page.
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
  { name: 'phone-winter', w: 390, h: 844, scheme: 'light', style: 'jersey', q: '&phase=winter' },
  { name: 'phone-player', w: 390, h: 844, scheme: 'light', style: 'pinstripes', hash: '#/library/players/PLAYER', full: true },
  { name: 'desktop-light', w: 1280, h: 800, scheme: 'light', style: 'seam' },
  { name: 'desktop-light-full', w: 1280, h: 800, scheme: 'light', style: 'seam', full: true },
  { name: 'desktop-dark', w: 1280, h: 800, scheme: 'dark', style: 'skyline' },
  { name: 'desktop-player', w: 1280, h: 800, scheme: 'dark', style: 'jersey', hash: '#/library/players/PLAYER', full: true },
  { name: 'desktop-top100', w: 1280, h: 800, scheme: 'light', style: 'pinstripes', hash: '#/office/development/prospects/top-100' },
  { name: 'desktop-dev', w: 1280, h: 800, scheme: 'light', style: 'seam', hash: '#/office/development', full: true }
];

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch();
  let bad = 0, PLAYER = null;
  for (const s of SHOTS) {
    const ctx = await browser.newContext({ viewport: { width: s.w, height: s.h }, deviceScaleFactor: 1, colorScheme: s.scheme, reducedMotion: 'reduce' });
    const page = await ctx.newPage();
    const errors = [];
    page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
    page.on('pageerror', (e) => errors.push(String(e)));
    let hash = s.hash || '#/office/development/prospects';
    if (hash.indexOf('PLAYER') >= 0) hash = hash.replace('PLAYER', PLAYER);
    await page.goto(URL + '?style=' + s.style + (s.q || '') + hash);
    await page.waitForSelector('html[data-ready="1"]', { timeout: 30000 });
    await page.waitForTimeout(400);
    if (!PLAYER) PLAYER = await page.evaluate(() => { const a = document.querySelector('.pr-top .pr-p'); return a ? a.getAttribute('href').split('/').pop() : 'p1'; });
    if (s.click) { await page.click(s.click); await page.waitForTimeout(400); }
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
    '<h1 style="margin:0 0 6px;font-size:40px">Prospects: a sample (planning session (d3), prospect development, Session 54)</h1>' +
    '<p style="margin:0 0 28px;font-weight:500">The Front Office\'s Prospects page (your farm, top prospects with the one look and the ETA, what is coming up: ready, protect, the draft; the 40 and the option clock), the league\'s top 100, the Development page\'s Prospects card, a prospect\'s scouting report on his player page, and the winter (protection day). ' +
    'Seed 1, the New York Bodegas on Sunday, July 4, 2027; the Prospects groups, their growth since Opening Day and option years before 2027 are invented. Every choice is Claude\'s default.</p>' +
    row([img('phone-light', 390, 'Phone, light (the skyline\'s band)'), img('phone-dark', 390, 'Phone, dark (the seam\'s band)'),
      img('phone-winter', 390, 'Phone, winter: protection day'), img('phone-light-full', 390, 'Phone, the whole page'), img('phone-player', 390, 'Phone, a prospect\'s scouting report')]) +
    row([img('desktop-light', 1280, 'Desktop, light (the seam\'s band)'), img('desktop-dark', 1280, 'Desktop, dark (the skyline\'s band)')]) +
    row([img('desktop-light-full', 1280, 'Desktop, the whole page'), img('desktop-player', 1280, 'Desktop, a prospect\'s scouting report, dark (the jersey\'s band)')]) +
    row([img('desktop-top100', 1280, 'Desktop, the league\'s top 100'), img('desktop-dev', 1280, 'Desktop, (d2)\'s Development page with its Prospects card')]) + '</body>';
  const bp = await browser.newPage({ viewport: { width: 2772, height: 1000 } });
  await bp.setContent(html);
  await bp.waitForTimeout(500);
  await bp.screenshot({ path: path.join(__dirname, 'screens.jpg'), fullPage: true, type: 'jpeg', quality: 78 });
  await browser.close();
  console.log(bad ? bad + ' problem(s)' : 'all shots clean; the board is screens.jpg');
  process.exit(bad ? 1 : 0);
})();
