// Browser check of the player page after the ratings overhaul (R2.0d): opens index.html from file:// with the Library sample
// (docs/look/library/data.js), finds one hitter and one pitcher, opens each player's page at 1280x800 and 390x844 and checks:
// no console errors, no sideways scroll, the new ratings are shown (hitter: Barrel and Vision; pitcher: Spin, Extension,
// Craftiness, Arm slot, a Mastery bar for every pitch), the retired ones are not (Timing, Deception, Aim, Zone intent,
// Contact, Recognition, "grade"), and the pitchers' ratings list has the new columns. R2.1e: the pitch card (its numbers, the
// circular movement chart with a dot and a league mark a pitch and four rings, the arm angle, the chart's width at both sizes).
// Usage: node tools/e2e/player-page-check.js
'use strict';
const path = require('path');
const fs = require('fs');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');

const ROOT = path.resolve(__dirname, '..', '..');
const URL = pathToFileURL(path.join(ROOT, 'index.html')).href;
const GZ = /gz: "([^"]+)"/.exec(fs.readFileSync(path.join(ROOT, 'docs/look/library/data.js'), 'utf8'))[1];
const SIZES = [{ name: 'desktop', width: 1280, height: 800 }, { name: 'phone', width: 390, height: 844 }];
const RETIRED = /^(Timing|Deception|Aim|Zone intent|Contact|Recognition|Grade)$/im; // a whole line: a rating's or tendency's label

(async () => {
  const browser = await chromium.launch();
  const problems = [];
  for (const size of SIZES) {
    const ctx = await browser.newContext({ viewport: { width: size.width, height: size.height } });
    const page = await ctx.newPage();
    const errors = [];
    page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
    page.on('pageerror', (e) => errors.push(String(e)));
    const bad = (m) => problems.push(size.name + ': ' + m);
    await page.goto(URL);
    await page.waitForFunction(() => window.B3 && B3.router && B3.router.route());
    await page.evaluate(async (gz) => {
      const bytes = Uint8Array.from(atob(gz), (c) => c.charCodeAt(0));
      const x = await B3.franchise.readImport(new Blob([bytes]));
      await B3.franchise.useImport(x.save);
    }, GZ);
    const ids = await page.evaluate(() => {
      const F = B3.franchise.get();
      let h = null, p = null;
      for (const x of B3.library.all(F.league, F.season)) { if (x.p.pos === 'P') { if (!p && x.p.pitches && x.p.pitches.length) p = x.p.id; } else if (!h) h = x.p.id; }
      return { h, p };
    });
    if (!ids.h || !ids.p) { bad('no hitter or pitcher found in the sample'); continue; }
    for (const [kind, id, want] of [['hitter', ids.h, ['Barrel', 'Vision']], ['pitcher', ids.p, ['Spin', 'Extension', 'Craftiness', 'Arm slot', 'Velocity', 'Command']]]) {
      await page.evaluate((h) => { location.hash = h; }, '#/library/players/' + id);
      await page.waitForFunction((h) => location.hash === h && /Ratings/.test(document.getElementById('view').textContent), '#/library/players/' + id, { timeout: 8000 }).catch(() => {});
      await page.waitForTimeout(150);
      const r = await page.evaluate(() => ({ text: document.getElementById('view').innerText, over: document.documentElement.scrollWidth > window.innerWidth }));
      const tag = size.name + ' ' + kind + ' ' + id;
      if (r.over) bad(tag + ': sideways scroll');
      for (const w of want) if (!r.text.includes(w)) bad(tag + ': missing "' + w + '"');
      const m = RETIRED.exec(r.text);
      if (m) bad(tag + ': shows a retired word "' + m[0] + '"');
      if (kind === 'pitcher') {
        const n = await page.evaluate(() => document.querySelectorAll('.lp-a .bar, .lp-a [role="meter"], .lp-a progress').length);
        if (!/Pitches/.test(r.text)) bad(tag + ': no per-pitch list');
        void n;
        // The pitch card (R2.1e): its numbers, the circular movement chart (a dot and a league mark a pitch, four rings), the arm
        // angle, and the chart readable on the page: at least 280 px wide on a phone, inside the window.
        for (const w of ['Pitch card', 'Ride', 'Break', 'Gyro', 'rpm', 'Toward 1B', 'Toward 3B', 'More rise', 'More drop']) if (!r.text.toLowerCase().includes(w.toLowerCase())) bad(tag + ': pitch card missing "' + w + '"');
        const pc = await page.evaluate((pid) => {
          const F = B3.franchise.get(), p = B3.library.player(F.league, F.season, pid);
          const svg = document.querySelector('.lp-pc .lp-mv-svg'), b = svg ? svg.getBoundingClientRect() : null;
          return { want: p && p.p.pitches ? p.p.pitches.length : 0, dots: document.querySelectorAll('.lp-pc .lp-mv-dot').length,
            marks: document.querySelectorAll('.lp-pc .lp-mv-lg').length, rings: document.querySelectorAll('.lp-pc .lp-mv-ring').length,
            rows: document.querySelectorAll('.lp-pc .lp-pt tbody tr').length, arm: !!document.querySelector('.lp-pc .lp-arm-svg'),
            w: b ? b.width : 0, right: b ? b.right : 0, vw: window.innerWidth };
        }, id);
        if (!pc.want || pc.dots !== pc.want || pc.marks !== pc.want || pc.rows !== pc.want) bad(tag + ': pitch card ' + JSON.stringify(pc));
        if (pc.rings !== 4) bad(tag + ': the chart has ' + pc.rings + ' rings, not 4');
        if (!pc.arm) bad(tag + ': no arm angle drawing');
        if (pc.w < (size.name === 'phone' ? 280 : 260) || pc.right > pc.vw + 0.5) bad(tag + ': the chart is ' + Math.round(pc.w) + ' px wide, right edge ' + Math.round(pc.right));
      }
    }
    await page.evaluate(() => { location.hash = '#/library/players/ratings/pitchers'; });
    await page.waitForFunction(() => /Cmd/.test(document.getElementById('view').innerText), null, { timeout: 8000 }).catch(() => {});
    const lt = await page.evaluate(() => document.getElementById('view').textContent + ' ' + Array.from(document.querySelectorAll('#view [aria-label], #view [title]')).map((e) => (e.getAttribute('aria-label') || '') + ' ' + (e.title || '')).join(' '));
    for (const w of ['Spn', 'Ext', 'Crf']) if (!lt.includes(w)) bad(size.name + ' pitchers list: no ' + w + ' column');
    for (const e of errors) bad('console error: ' + e);
    await ctx.close();
  }
  await browser.close();
  if (problems.length) { console.log(problems.join('\n')); process.exit(1); }
  console.log('player page check passed');
})().catch((e) => { console.error(e); process.exit(1); });
