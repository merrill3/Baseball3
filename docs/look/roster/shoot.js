// Screenshots of the roster player development samples (planning session (d4), Session 55), with a check for console errors and sideways scroll,
// then the board (screens.jpg beside this file: every shot on one sheet).
//   node docs/look/roster/shoot.js [OUTDIR]   (the shots; default: docs/look/roster/shots, not kept in the repo)
// Each shot: the Development page (or another address) at 390×844 or 1280×800, light or dark, in one Home style's header band; 'full' shots the whole page.
'use strict';
const path = require('path');
const fs = require('fs');
const { chromium } = require('playwright');

const OUT = path.resolve(process.argv[2] || path.join(__dirname, 'shots'));
const URL = 'file://' + path.join(__dirname, 'sample.html');
const SHOTS = [
  { name: 'phone-light', w: 390, h: 844, scheme: 'light', style: 'skyline', scroll: '.rs-fading' },
  { name: 'phone-light-full', w: 390, h: 844, scheme: 'light', style: 'skyline', full: true },
  { name: 'phone-dark', w: 390, h: 844, scheme: 'dark', style: 'seam', scroll: '.rs-staff' },
  { name: 'phone-winter', w: 390, h: 844, scheme: 'light', style: 'jersey', q: '&phase=winter' },
  { name: 'phone-player', w: 390, h: 844, scheme: 'light', style: 'pinstripes', hash: '#/library/players/PLAYER', full: true },
  { name: 'phone-ask', w: 390, h: 844, scheme: 'light', style: 'skyline', click: '.rs-staff .rs-askb' },
  { name: 'desktop-light', w: 1280, h: 800, scheme: 'light', style: 'seam', scroll: '.rs-fading' },
  { name: 'desktop-light-full', w: 1280, h: 800, scheme: 'light', style: 'seam', full: true },
  { name: 'desktop-dark', w: 1280, h: 800, scheme: 'dark', style: 'skyline', scroll: '.rs-fading' },
  { name: 'desktop-player', w: 1280, h: 800, scheme: 'dark', style: 'jersey', hash: '#/library/players/PLAYER', full: true },
  { name: 'desktop-ask', w: 1280, h: 800, scheme: 'light', style: 'pinstripes', hash: '#/library/players/FIELDER', click: '.rs-askbox .rs-askb' },
  { name: 'desktop-winter', w: 1280, h: 800, scheme: 'light', style: 'seam', q: '&phase=winter', full: true }
];

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch();
  let bad = 0, PLAYER = null, FIELDER = null;
  for (const s of SHOTS) {
    const ctx = await browser.newContext({ viewport: { width: s.w, height: s.h }, deviceScaleFactor: 1, colorScheme: s.scheme, reducedMotion: 'reduce' });
    const page = await ctx.newPage();
    const errors = [];
    page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
    page.on('pageerror', (e) => errors.push(String(e)));
    let hash = s.hash || '#/office/development';
    if (hash.indexOf('FIELDER') >= 0) hash = hash.replace('FIELDER', FIELDER);
    if (hash.indexOf('PLAYER') >= 0) hash = hash.replace('PLAYER', PLAYER);
    await page.goto(URL + '?style=' + s.style + (s.q || '') + hash);
    await page.waitForSelector('html[data-ready="1"]', { timeout: 30000 });
    await page.waitForTimeout(400);
    if (!PLAYER) PLAYER = await page.evaluate(() => { const a = document.querySelector('.rs-fading .dv-p'); return a ? a.getAttribute('href').split('/').pop() : 'p1'; });
    if (!FIELDER) FIELDER = await page.evaluate(() => { const r = [...document.querySelectorAll('.rs-fading .rs-row')].find((x) => /^(SS|2B|3B|CF|C) /.test(x.querySelector('.dv-line').textContent)); return r ? r.querySelector('.dv-p').getAttribute('href').split('/').pop() : null; });
    if (s.scroll) { await page.evaluate((q) => { const e = document.querySelector(q); if (e) e.scrollIntoView(); window.scrollBy(0, -60); }, s.scroll); await page.waitForTimeout(200); }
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
    '<h1 style="margin:0 0 6px;font-size:40px">Roster player development: a sample (planning session (d4), Session 55)</h1>' +
    '<p style="margin:0 0 28px;font-weight:500">The Front Office\'s Development page with this session\'s parts (the Fading rows: how each is aging, his retirement word and Ask; the staff\'s asks; the retirement watch; how players age), a big-leaguer\'s Development block (his next three years, how each part of him is aging, retirement, what you can ask), the ask popup, and the winter (this winter\'s retirements). ' +
    'Seed 1, the New York Bodegas on Sunday, July 4, 2027; the season\'s veteran changes, the final seasons and the winter\'s retirements are invented. Every choice is Claude\'s default.</p>' +
    row([img('phone-light', 390, 'Phone, light: Fading (the skyline\'s band)'), img('phone-dark', 390, 'Phone, dark: the staff\'s asks (the seam\'s band)'),
      img('phone-ask', 390, 'Phone, the ask popup'), img('phone-winter', 390, 'Phone, winter: the retirements'), img('phone-light-full', 390, 'Phone, the whole page'), img('phone-player', 390, 'Phone, a veteran\'s block')]) +
    row([img('desktop-light', 1280, 'Desktop, light: Fading and the staff\'s asks (the seam\'s band)'), img('desktop-dark', 1280, 'Desktop, dark (the skyline\'s band)')]) +
    row([img('desktop-light-full', 1280, 'Desktop, the whole page'), img('desktop-player', 1280, 'Desktop, a veteran\'s block, dark (the jersey\'s band)')]) +
    row([img('desktop-ask', 1280, 'Desktop, the ask popup: a fading shortstop moved for good'), img('desktop-winter', 1280, 'Desktop, winter: this winter\'s retirements, the staff\'s asks for next season')]) + '</body>';
  const bp = await browser.newPage({ viewport: { width: 2772, height: 1000 } });
  await bp.setContent(html);
  await bp.waitForTimeout(500);
  await bp.screenshot({ path: path.join(__dirname, 'screens.jpg'), fullPage: true, type: 'jpeg', quality: 78 });
  await browser.close();
  console.log(bad ? bad + ' problem(s)' : 'all shots clean; the board is screens.jpg');
  process.exit(bad ? 1 : 0);
})();
