// Screenshots of Settings' samples (planning session (c), Session 51), with a check for console errors and sideways scroll,
// then the board (screens.jpg beside this file: every shot on one sheet).
//   node docs/look/settings/shoot.js [OUTDIR]   (the shots; default: docs/look/settings/shots, not kept in the repo)
// Each shot: Settings at 390×844 or 1280×800, light or dark, opened at its list or a panel (?open=); 'mid' catches a panel mid-slide.
'use strict';
const path = require('path');
const fs = require('fs');
const { chromium } = require('playwright');

const OUT = path.resolve(process.argv[2] || path.join(__dirname, 'shots'));
const URL = 'file://' + path.join(__dirname, 'sample.html');
const SHOTS = [
  { name: 'phone-list', w: 390, h: 844, scheme: 'light', style: 'skyline', open: 'list' },
  { name: 'phone-list-dark', w: 390, h: 844, scheme: 'dark', style: 'seam', open: 'list' },
  { name: 'phone-mid', w: 390, h: 844, scheme: 'light', style: 'skyline', open: 'list', mid: 'style' },
  { name: 'phone-style', w: 390, h: 844, scheme: 'light', style: 'skyline', open: 'style' },
  { name: 'phone-team', w: 390, h: 844, scheme: 'light', style: 'pinstripes', open: 'team' },
  { name: 'phone-graph', w: 390, h: 844, scheme: 'dark', style: 'jersey', open: 'graph' },
  { name: 'phone-saves', w: 390, h: 844, scheme: 'light', style: 'seam', open: 'saves' },
  { name: 'phone-difficulty', w: 390, h: 844, scheme: 'light', style: 'seam', open: 'difficulty' },
  { name: 'phone-none', w: 390, h: 844, scheme: 'light', style: 'skyline', open: 'list', none: true },
  { name: 'desktop-list', w: 1280, h: 800, scheme: 'light', style: 'seam', open: 'list' },
  { name: 'desktop-style', w: 1280, h: 800, scheme: 'dark', style: 'skyline', open: 'style' },
  { name: 'desktop-screen', w: 1280, h: 800, scheme: 'light', style: 'pinstripes', open: 'screen' },
  { name: 'desktop-howto', w: 1280, h: 800, scheme: 'light', style: 'seam', hash: '#/how-to-play/manage' }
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
    const anim = !!s.mid;
    if (anim) { await ctx.close(); }
    const c2 = anim ? await browser.newContext({ viewport: { width: s.w, height: s.h }, deviceScaleFactor: 1, colorScheme: s.scheme }) : null;
    const pg = anim ? await c2.newPage() : page;
    if (anim) { pg.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); }); pg.on('pageerror', (e) => errors.push(String(e))); }
    await pg.goto(URL + '?style=' + s.style + (s.open ? '&open=' + s.open : '') + (s.none ? '&nofranchise=1' : '') + (s.hash || ''));
    await pg.waitForSelector('html[data-ready="1"]', { timeout: 30000 });
    await pg.waitForTimeout(500);
    await pg.evaluate(() => document.activeElement && document.activeElement.blur());
    if (s.mid) { await pg.click('.settings [data-act="' + s.mid + '"]'); await pg.waitForTimeout(90); }
    const wide = await pg.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    if (wide > 0) { bad++; console.log(s.name + ': sideways scroll ' + wide + ' px'); }
    if (errors.length) { bad++; console.log(s.name + ': console errors\n  ' + errors.join('\n  ')); }
    await pg.screenshot({ path: path.join(OUT, s.name + '.png'), fullPage: !!s.full });
    console.log(s.name + ' ok');
    if (anim) await c2.close(); else await ctx.close();
  }
  // The board.
  const img = (n, w, cap) => '<figure style="margin:0;width:' + w + 'px"><img src="data:image/png;base64,' + fs.readFileSync(path.join(OUT, n + '.png')).toString('base64') + '" style="width:' + w +
    'px;display:block;border:1px solid #bbb"><figcaption>' + cap + '</figcaption></figure>';
  const row = (x) => '<div style="display:flex;gap:28px;align-items:flex-start;margin-bottom:34px">' + x.join('') + '</div>';
  const P = (n, cap) => img(n, 390, cap), D = (n, cap) => img(n, 1280, cap);
  const html = '<body style="margin:0;padding:36px;background:#e9e6df;font:600 22px system-ui;color:#222;width:2700px">' +
    '<h1 style="margin:0 0 6px;font-size:40px">Settings: a sample (planning session (c), Session 51)</h1>' +
    '<p style="margin:0 0 28px;font-weight:500">The gear opens a list in four groups (Your franchise, Playing, Look, Help); a row slides its panel in over the list, and ‹ or Back slides it out. ' +
    'The owner\'s reference gave the mechanics; the look is the game\'s own. Seed 1, the New York Bodegas on Sunday, July 4, 2027. Every choice is Claude\'s default.</p>' +
    row([P('phone-list', 'Phone: the list (light)'), P('phone-mid', 'A panel just opened (it slides in from the right)'), P('phone-style', 'Home style: each style in miniature'),
      P('phone-team', 'Your team (built later)'), P('phone-graph', 'Season graph, drawn from your season (dark)'), P('phone-list-dark', 'The list (dark)')]) +
    row([P('phone-saves', 'Saves'), P('phone-difficulty', 'Difficulty (M4)'), P('phone-none', 'Before a franchise')]) +
    row([D('desktop-list', 'Desktop: the list beside the page'), D('desktop-style', 'Desktop: Home style; the page restyles as you pick (dark)')]) +
    row([D('desktop-screen', 'Desktop: Light and dark'), D('desktop-howto', 'How to play: a page with its own address')]) + '</body>';
  const bp = await browser.newPage({ viewport: { width: 2772, height: 1000 } });
  await bp.setContent(html);
  await bp.waitForTimeout(500);
  await bp.screenshot({ path: path.join(__dirname, 'screens.jpg'), fullPage: true, type: 'jpeg', quality: 78 });
  await browser.close();
  console.log(bad ? bad + ' problem(s)' : 'all shots clean; the board is screens.jpg');
  process.exit(bad ? 1 : 0);
})();
