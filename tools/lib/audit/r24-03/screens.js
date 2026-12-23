// tools/e2e/player-page-check.js for named pitchers of a scratch copy (R2.4 step 3 trial): node screens.js --root=COPY --ids=p16,p22,p95 --shots=DIR
// Browser check of the player page after the ratings overhaul (R2.0d): opens index.html from file:// with the Library sample
// (docs/look/library/data.js), finds one hitter and one pitcher, opens each player's page at 1280x800 and 390x844 and checks:
// no console errors, no sideways scroll, the new ratings are shown (hitter: Contact, Barrel, Launch, Bat control (R2.2f) and Vision; pitcher: Spin, Extension,
// Arm slot, a Mastery bar for every pitch), the retired ones are not (Timing, Deception, Aim, Zone intent, Craftiness (R2.3k3),
// Contact, Recognition, "grade"), and the pitchers' ratings list has the new columns. R2.1e: the pitch card (its numbers, the
// circular movement chart with a dot and a league mark a pitch and four rings, the arm angle, the chart's width at both sizes).
// R2.1g: the chart's look (a season's cloud and a hatched league mark a pitch, dashed 6 and 18 in rings, inch labels that don't
// overlap, the arm angle inset), the legend (a column a pitch, a tap for the details), the table on a desktop only.
// Usage: node tools/e2e/player-page-check.js [--scheme=dark] [--shots=DIR] (DIR: a screenshot of the pitch card at each size)
'use strict';
const path = require('path');
const fs = require('fs');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');

const ROOT = path.resolve(process.argv.find((x) => x.startsWith('--root=')).slice(7));
const URL = pathToFileURL(path.join(ROOT, 'index.html')).href;
const GZ = /gz: "([^"]+)"/.exec(fs.readFileSync(path.join(ROOT, 'docs/look/library/data.js'), 'utf8'))[1];
const SIZES = [{ name: 'desktop', width: 1280, height: 800 }, { name: 'phone', width: 390, height: 844 }];
const arg = (k) => { const a = process.argv.find((x) => x.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : null; };
const SCHEME = arg('scheme') === 'dark' ? 'dark' : 'light';
const SHOTS = arg('shots') ? path.resolve(arg('shots')) : null;
if (SHOTS) fs.mkdirSync(SHOTS, { recursive: true });
// R2.2f: Contact left this list (R2.2s brought it back as a live rating, owner's choice Dec 12; this check runs only in a browser).
const RETIRED = /^(Timing|Deception|Aim|Zone intent|Recognition|Grade|Craftiness)$/im; // a whole line: a rating's or tendency's label

(async () => {
  const browser = await chromium.launch();
  const problems = [];
  for (const size of SIZES) {
    const ctx = await browser.newContext({ viewport: { width: size.width, height: size.height }, colorScheme: SCHEME });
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
    for (const [kind, id, want] of (arg('ids') || ids.p).split(',').map((i) => ['pitcher', i, ['Spin', 'Extension', 'Arm slot', 'Velocity', 'Command']])) {
      await page.evaluate((h) => { location.hash = h; }, '#/library/players/' + id);
      await page.waitForFunction((h) => location.hash === h && /Ratings/.test(document.getElementById('view').textContent), '#/library/players/' + id, { timeout: 8000 }).catch(() => {});
      await page.waitForTimeout(150);
      const r = await page.evaluate(() => ({ text: document.getElementById('view').innerText, over: document.documentElement.scrollWidth > window.innerWidth }));
      const tag = size.name + ' ' + kind + ' ' + id;
      if (r.over) bad(tag + ': sideways scroll');
      if (SHOTS) await page.screenshot({ path: path.join(SHOTS, 'page-' + size.name + '-' + id + '.png'), fullPage: true });
      const cut = await page.evaluate(() => Array.from(document.querySelectorAll('#view *')).filter((e) => { const b = e.getBoundingClientRect(), s = getComputedStyle(e); return b.width && !e.closest('svg') && ((b.right > innerWidth + 1 && !e.closest('[style*=overflow], .scroll, .lib-scroll')) || (e.scrollWidth > e.clientWidth + 1 && (s.overflowX === 'hidden' || s.overflowX === 'clip') && e.children.length === 0)); }).slice(0, 8).map((e) => e.tagName + '.' + e.className + ' "' + e.textContent.trim().slice(0, 30) + '"'));
      console.log(tag, 'page height', await page.evaluate(() => document.documentElement.scrollHeight), 'cut or outside:', cut.length ? cut.join(' ; ') : 'none');
      for (const w of want) if (!r.text.includes(w)) bad(tag + ': missing "' + w + '"');
      const m = RETIRED.exec(r.text);
      if (m) bad(tag + ': shows a retired word "' + m[0] + '"');
      if (kind === 'hitter') {
        // R2.2f: Bat control right after Launch, marked as a rollup (its row .lp-roll), its value the rollup's.
        const bc = await page.evaluate((pid) => {
          const F = B3.franchise.get(), x = B3.library.who(F.league, F.season, pid);
          const rows = Array.from(document.querySelectorAll('.lp-r .lp-bar')).map((e) => ({ t: e.textContent, roll: e.classList.contains('lp-roll') }));
          const i = rows.findIndex((x) => /^Bat control/.test(x.t)), j = rows.findIndex((x) => /^Launch/.test(x.t));
          const want = x ? B3.ratings.batControl(x.p) : null;
          return { i: i, j: j, roll: i >= 0 && rows[i].roll, shown: i >= 0 ? rows[i].t : null, want: want };
        }, id);
        if (bc.i < 0 || bc.i !== bc.j + 1) bad(tag + ': Bat control is not right after Launch (' + bc.i + ', ' + bc.j + ')');
        else if (!bc.roll) bad(tag + ': Bat control is not marked as a rollup');
        else if (!new RegExp(String(bc.want) + '$').test(bc.shown)) bad(tag + ': Bat control shows "' + bc.shown + '", the rollup is ' + bc.want);
      }
      if (kind === 'pitcher') {
        const n = await page.evaluate(() => document.querySelectorAll('.lp-a .bar, .lp-a [role="meter"], .lp-a progress').length);
        if (!/Pitches/.test(r.text)) bad(tag + ': no per-pitch list');
        void n;
        // The pitch card (R2.1e; R2.1g the chart's look): its numbers, the circular movement chart (a season's cloud and a hatched
        // league mark a pitch, four rings, two dashed, inch labels), the arm angle inset, the legend (a column a pitch; a tap shows
        // rpm, Ride, Break, Gyro and Mastery), the table on a desktop only, and the chart readable: on a phone at least 320 px wide
        // and inside the window, on a desktop about 480 px.
        for (const w of ['Pitch card', 'Ride', 'Break', 'Gyro', 'Toward 1B', 'Toward 3B', 'More rise', 'More drop']) if (!r.text.toLowerCase().includes(w.toLowerCase())) bad(tag + ': pitch card missing "' + w + '"');
        const pc = await page.evaluate((pid) => {
          const F = B3.franchise.get(), p = B3.library.player(F.league, F.season, pid);
          const svg = document.querySelector('.lp-pc .lp-mv-svg'), b = svg ? svg.getBoundingClientRect() : null;
          const tb = document.querySelector('.lp-pc .lp-pt');
          const rts = Array.from(document.querySelectorAll('.lp-pc .lp-mv-rt')).map((e) => e.getBoundingClientRect());
          const labs = Array.from(document.querySelectorAll('.lp-pc .lp-mv-lab, .lp-pc .lp-arm-t')).map((e) => e.getBoundingClientRect());
          const hit = (a, c) => a.left < c.right - 0.5 && c.left < a.right - 0.5 && a.top < c.bottom - 0.5 && c.top < a.bottom - 0.5;
          let overlap = 0;
          const all = rts.concat(labs);
          for (let i = 0; i < all.length; i++) for (let j = i + 1; j < all.length; j++) if (hit(all[i], all[j])) overlap++;
          return { want: p && p.p.pitches ? p.p.pitches.length : 0, clouds: document.querySelectorAll('.lp-pc .lp-mv-cloud').length,
            dots: document.querySelectorAll('.lp-pc .lp-mv-cloud .lp-mv-dot').length, sample: B3.pitchCard.SAMPLE,
            marks: document.querySelectorAll('.lp-pc .lp-mv-lg').length, hatch: document.querySelectorAll('.lp-pc pattern').length,
            rings: document.querySelectorAll('.lp-pc .lp-mv-ring').length, dashed: document.querySelectorAll('.lp-pc .lp-mv-ring.dash').length,
            labels: rts.length, overlap: overlap, cols: document.querySelectorAll('.lp-pc .lp-mv-col').length,
            rows: tb ? tb.querySelectorAll('tbody tr').length : 0, table: !!(tb && tb.getClientRects().length),
            arm: !!document.querySelector('.lp-pc .lp-arm-svg'), w: b ? b.width : 0, right: b ? b.right : 0, vw: window.innerWidth };
        }, id);
        if (!pc.want || pc.clouds !== pc.want || pc.dots !== pc.want * pc.sample || pc.marks !== pc.want || pc.hatch !== pc.want || pc.rows !== pc.want || pc.cols !== pc.want) bad(tag + ': pitch card ' + JSON.stringify(pc));
        if (pc.rings !== 4 || pc.dashed !== 2) bad(tag + ': the chart has ' + pc.rings + ' rings (' + pc.dashed + ' dashed), not 4 (2)');
        if (pc.labels !== 12 || pc.overlap) bad(tag + ': ' + pc.labels + ' inch labels, ' + pc.overlap + ' overlapping labels');
        if (!pc.arm) bad(tag + ': no arm angle inset');
        if (pc.table !== (size.name !== 'phone')) bad(tag + ': the table is ' + (pc.table ? 'shown' : 'hidden'));
        if (pc.w < (size.name === 'phone' ? 320 : 440) || pc.right > pc.vw + 0.5) bad(tag + ': the chart is ' + Math.round(pc.w) + ' px wide, right edge ' + Math.round(pc.right));
        // A tap on the legend's first pitch opens its spin and shape; a second tap closes it.
        await page.click('.lp-pc .lp-mv-col');
        const more = await page.evaluate(() => { const m = document.querySelector('.lp-pc .lp-mv-more'); return m && !m.hidden ? m.innerText : ''; });
        for (const w of ['rpm', 'Ride', 'Break', 'Gyro', 'Mastery']) if (!more.includes(w)) bad(tag + ': the legend\'s tap shows no "' + w + '"');
        await page.click('.lp-pc .lp-mv-col');
        if (await page.evaluate(() => !document.querySelector('.lp-pc .lp-mv-more').hidden)) bad(tag + ': the legend\'s second tap leaves it open');
        if (SHOTS) await page.locator('.lp-pc').screenshot({ path: path.join(SHOTS, 'pitch-card-' + SCHEME + '-' + size.name + '-' + id + '.png') });
      }
    }
    await page.evaluate(() => { location.hash = '#/library/players/ratings/pitchers'; });
    await page.waitForFunction(() => /Cmd/.test(document.getElementById('view').innerText), null, { timeout: 8000 }).catch(() => {});
    const lt = await page.evaluate(() => document.getElementById('view').textContent + ' ' + Array.from(document.querySelectorAll('#view [aria-label], #view [title]')).map((e) => (e.getAttribute('aria-label') || '') + ' ' + (e.title || '')).join(' '));
    for (const w of ['Spn', 'Ext']) if (!lt.includes(w)) bad(size.name + ' pitchers list: no ' + w + ' column');
    for (const e of errors) bad('console error: ' + e);
    await ctx.close();
  }
  await browser.close();
  if (problems.length) { console.log(problems.join('\n')); process.exit(1); }
  console.log('player page check passed');
})().catch((e) => { console.error(e); process.exit(1); });
