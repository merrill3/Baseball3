// Screenshots of the Development samples (planning session (d2), Session 53), with a check for console errors and sideways scroll,
// then the board (screens.jpg beside this file: every shot on one sheet).
//   node docs/look/develop/shoot.js [OUTDIR]   (the shots; default: docs/look/develop/shots, not kept in the repo)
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
  { name: 'phone-player', w: 390, h: 844, scheme: 'light', style: 'pinstripes', hash: '#/library/players/PLAYER', full: true },
  { name: 'phone-focus', w: 390, h: 844, scheme: 'light', style: 'skyline', click: '.dv-rising .dv-focus' },
  { name: 'desktop-light', w: 1280, h: 800, scheme: 'light', style: 'seam' },
  { name: 'desktop-light-full', w: 1280, h: 800, scheme: 'light', style: 'seam', full: true },
  { name: 'desktop-dark', w: 1280, h: 800, scheme: 'dark', style: 'skyline' },
  { name: 'desktop-player', w: 1280, h: 800, scheme: 'dark', style: 'jersey', hash: '#/library/players/PLAYER', full: true }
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
    let hash = s.hash || '#/office/development';
    if (hash.indexOf('PLAYER') >= 0) hash = hash.replace('PLAYER', PLAYER);
    await page.goto(URL + '?style=' + s.style + (s.q || '') + hash);
    await page.waitForSelector('html[data-ready="1"]', { timeout: 30000 });
    await page.waitForTimeout(400);
    if (!PLAYER) PLAYER = await page.evaluate(() => { const a = document.querySelector('.dv-rising .dv-p'); return a ? a.getAttribute('href').split('/').pop() : 'p1'; });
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
    '<h1 style="margin:0 0 6px;font-size:40px">Development: a sample (planning session (d2), the player development system, Session 53)</h1>' +
    '<p style="margin:0 0 28px;font-weight:500">The Front Office\'s Development page (your 40 by age, rising, fading, the season\'s changes, prospects to come, how players grow) and the player page\'s Development block (the one look of potential, the focus, each rating\'s stage). ' +
    'Seed 1, the New York Bodegas on Sunday, July 4, 2027; the season\'s growth is invented by the draft growth function (three monthly steps). Every choice is Claude\'s default.</p>' +
    row([img('phone-light', 390, 'Phone, light (the skyline\'s band)'), img('phone-dark', 390, 'Phone, dark (the seam\'s band)'),
      img('phone-focus', 390, 'Phone, the focus popup'), img('phone-light-full', 390, 'Phone, the whole page'), img('phone-player', 390, 'Phone, a player\'s Development block')]) +
    row([img('desktop-light', 1280, 'Desktop, light (the seam\'s band)'), img('desktop-dark', 1280, 'Desktop, dark (the skyline\'s band)')]) +
    row([img('desktop-light-full', 1280, 'Desktop, the whole page'), img('desktop-player', 1280, 'Desktop, a player\'s Development block, dark (the jersey\'s band)')]) + '</body>';
  const bp = await browser.newPage({ viewport: { width: 2772, height: 1000 } });
  await bp.setContent(html);
  await bp.waitForTimeout(500);
  await bp.screenshot({ path: path.join(__dirname, 'screens.jpg'), fullPage: true, type: 'jpeg', quality: 78 });
  await browser.close();
  console.log(bad ? bad + ' problem(s)' : 'all shots clean; the board is screens.jpg');
  process.exit(bad ? 1 : 0);
})();
