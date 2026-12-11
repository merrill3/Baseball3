// Browser check of the Library (M3 step 3.2 task 6, Session 57): opens index.html from file:// with the Library sample's season
// (docs/look/library/data.js: seed 1, the New York Bodegas 53-37 on July 4, 2027, remade in R2.0b) at 1280x800 and 390x844, in light and dark, and
// checks every Library address: it opens (no "Not found"), no console errors, no sideways scroll, text contrast as drawn (WCAG
// AA: 4.5 for text, 3 for large text); then every header's "?" lands on a Reference entry; sorting by a header and flipping it;
// a filter; search (Enter opens the first result); Back; a news line on Home and Home's "Full standings"; a pitcher's
// locations card after a day is played (its switch and contrast); and the Reference with no franchise.
// Usage: node tools/e2e/library-check.js [outDir] [--quick] (--quick: light at both sizes only)
'use strict';
const path = require('path');
const fs = require('fs');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');

const ROOT = path.resolve(__dirname, '..', '..');
const outDir = path.resolve(process.argv.slice(2).find((a) => a[0] !== '-') || path.join(__dirname, 'out'));
const QUICK = process.argv.includes('--quick');
const URL = pathToFileURL(path.join(ROOT, 'index.html')).href;
const GZ = /gz: "([^"]+)"/.exec(fs.readFileSync(path.join(ROOT, 'docs/look/library/data.js'), 'utf8'))[1];
const SIZES = [{ name: 'desktop', width: 1280, height: 800 }, { name: 'phone', width: 390, height: 844 }];
const SCHEMES = QUICK ? ['light'] : ['light', 'dark'];

// The addresses (the sample season's ids: games from July 3 and an old one; Mark Kendall p16, Daniel Nance p1).
const ADDRS = ['#/library', '#/library/standings', '#/library/standings/wildcard', '#/library/standings/league',
  '#/library/scores', '#/library/scores/2027-04-10', 'GAME_KEPT', 'GAME_OLD', 'GAME_FUTURE',
  '#/library/leaders', '#/library/leaders/batting', '#/library/leaders/pitching/UL', '#/library/leaders/batting/DL',
  '#/library/players', '#/library/players/batting/advanced', '#/library/players/batting/diagnostics', '#/library/players/pitching/standard',
  '#/library/players/pitching/advanced/by-FIP', '#/library/players/pitching/diagnostics', '#/library/players/fielding/standard/pos-SS',
  '#/library/players/ratings/hitters', '#/library/players/ratings/pitchers/reserves', '#/library/players/batting/standard/all/team-NYB',
  '#/library/players/p16', '#/library/players/p1', '#/library/teams', '#/library/teams/batting/advanced', '#/library/teams/pitching/standard',
  '#/library/teams/NYB', '#/library/teams/NYB/roster', '#/library/teams/NYB/schedule', '#/library/teams/NYB/stats', '#/library/teams/NM',
  '#/library/moves', '#/library/moves/injuries', '#/library/moves/team/NYB', '#/library/moves/shuttle',
  '#/library/reference', '#/library/reference/ratings', '#/library/reference/stats', '#/library/reference/rules',
  '#/library/reference/stats/woba', '#/library/reference/ratings/barrel', '#/library/reference/rules/tiebreakers'];

(async () => {
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await chromium.launch();
  const problems = [];
  let pages = 0;
  for (const scheme of SCHEMES) {
    for (const size of SIZES) {
      const tag = size.name + '-' + scheme;
      const ctx = await browser.newContext({ viewport: { width: size.width, height: size.height }, colorScheme: scheme });
      const page = await ctx.newPage();
      const errors = [];
      page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
      page.on('pageerror', (e) => errors.push(String(e)));
      const bad = (m) => problems.push(tag + ': ' + m);
      await page.goto(URL);
      await page.waitForFunction(() => window.B3 && B3.router && B3.router.route());
      await page.evaluate(async (gz) => {
        const bytes = Uint8Array.from(atob(gz), (c) => c.charCodeAt(0));
        const x = await B3.franchise.readImport(new Blob([bytes]));
        await B3.franchise.useImport(x.save);
      }, GZ);
      const ids = await page.evaluate(() => {
        const F = B3.franchise.get(), L = F.league, S = F.season;
        const sc = B3.library.scores(L, S);
        const old = B3.library.scores(L, S, B3.library.scoreDays(L, S)[3]).games.find((g) => !g.kept);
        const fut = L.schedule.games.find((g) => g.day > S.day);
        return { kept: sc.games[0].id, old: old ? old.id : sc.games[0].id, future: fut.id };
      });
      const open = async (a) => {
        await page.evaluate((h) => { location.hash = h; }, a);
        await page.waitForFunction((h) => location.hash === h && document.getElementById('view').dataset.page === 'library', a, { timeout: 8000 }).catch(() => {});
        await page.waitForTimeout(120);
      };
      const look = () => page.evaluate(() => {
        const h1 = document.querySelector('#view h1');
        const out = { hash: location.hash, page: document.getElementById('view').dataset.page, h1: h1 ? h1.textContent : null,
          over: document.documentElement.scrollWidth > window.innerWidth, low: [] };
        // Contrast as drawn: each visible element with its own text, against the first solid background behind it.
        const rgb = (s) => { const m = /rgba?\(([^)]+)\)/.exec(s); if (!m) return null; const p = m[1].split(',').map((x) => parseFloat(x)); return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 }; };
        const lum = (c) => { const f = (v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
        const bgOf = (e) => {
          for (let x = e; x; x = x.parentElement) {
            const cs = getComputedStyle(x);
            if (cs.backgroundImage && cs.backgroundImage !== 'none' && !/^url/.test(cs.backgroundImage)) return null; // a gradient: skipped
            const c = rgb(cs.backgroundColor);
            if (c && c.a > 0.95) return c;
          }
          return { r: 255, g: 255, b: 255, a: 1 };
        };
        for (const e of document.querySelectorAll('#view *')) {
          if (!e.closest('.page-body')) continue;
          const own = [...e.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim());
          if (!own) continue;
          const r = e.getBoundingClientRect();
          if (!r.width || !r.height) continue;
          const cs = getComputedStyle(e);
          if (cs.visibility === 'hidden' || +cs.opacity < 0.9 || e.closest('[disabled], [aria-disabled="true"]')) continue; // inactive controls are exempt (WCAG 1.4.3)
          const fg = rgb(cs.color), bg = bgOf(e);
          if (!fg || !bg) continue;
          const mix = { r: fg.r * fg.a + bg.r * (1 - fg.a), g: fg.g * fg.a + bg.g * (1 - fg.a), b: fg.b * fg.a + bg.b * (1 - fg.a) };
          const l1 = lum(mix), l2 = lum(bg), ratio = (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
          const px = parseFloat(cs.fontSize), big = px >= 24 || (px >= 18.66 && +cs.fontWeight >= 700);
          if (ratio < (big ? 3 : 4.5)) out.low.push(e.tagName.toLowerCase() + '.' + (e.className || '') + ' "' + e.textContent.trim().slice(0, 24) + '" ' + ratio.toFixed(2));
        }
        return out;
      });

      for (let a of ADDRS) {
        a = a === 'GAME_KEPT' ? '#/library/games/' + ids.kept : a === 'GAME_OLD' ? '#/library/games/' + ids.old : a === 'GAME_FUTURE' ? '#/library/games/' + ids.future : a;
        await open(a);
        const r = await look();
        pages++;
        if (r.page !== 'library' || r.hash !== a) bad(a + ': landed on ' + r.hash + ' (' + r.page + ')');
        if (!r.h1 || /not found|no such/i.test(r.h1)) bad(a + ': h1 "' + r.h1 + '"');
        if (r.over) bad(a + ': sideways scroll');
        if (r.low.length) bad(a + ': low contrast: ' + r.low.slice(0, 4).join('; ') + (r.low.length > 4 ? ' (+' + (r.low.length - 4) + ')' : ''));
        if (errors.length) { bad(a + ': console errors: ' + errors.join(' | ')); errors.length = 0; }
        if (scheme === 'light' || a === '#/library') await page.screenshot({ path: path.join(outDir, 'library-' + tag + a.replace(/[#\/]+/g, '-') + '.png') });
      }

      if (scheme === 'light') {
        // Every "?" on the tables lands on a Reference entry.
        const refs = new Set();
        for (const a of ['#/library/players', '#/library/players/batting/advanced', '#/library/players/batting/diagnostics', '#/library/players/pitching/standard',
          '#/library/players/pitching/advanced', '#/library/players/pitching/diagnostics', '#/library/players/fielding', '#/library/players/ratings/hitters',
          '#/library/players/ratings/pitchers', '#/library/standings', '#/library/teams', '#/library/players/p16', '#/library/players/p1']) {
          await open(a);
          for (const h of await page.$$eval('#view a[href^="#/library/reference/"]', (as) => as.map((x) => x.getAttribute('href')))) refs.add(h);
        }
        for (const h of refs) {
          const ok = await page.evaluate((h) => { const a = h.replace('#/library/reference/', ''); return !!(B3.reference && (B3.reference.get(a) || B3.reference.SHELVES.some((s) => s.k === a))); }, h); // an entry or a shelf (the tables' one "?", Session 61)
          if (!ok) bad('"?" ' + h + ' has no Reference entry');
        }
        if (size.name === 'desktop') {
          await open('#/library/reference/stats/woba');
          const r = await look();
          if (!r.h1 || /not found|no such/i.test(r.h1)) bad('a Reference entry: h1 "' + r.h1 + '"');
        }

        // Sorting: a header sorts by it, a second press flips it; Back leaves the page (sorts replace the entry).
        await open('#/library');
        await open('#/library/players');
        const col = await page.$('#view thead th[data-col="HR"] button');
        if (!col) bad('players: no HR header button');
        else {
          await col.click();
          await page.waitForTimeout(250);
          let h = await page.evaluate(() => location.hash);
          if (!/by-HR/.test(h)) bad('sort: ' + h);
          const first = await page.$eval('#view tbody tr', (tr) => tr.dataset.id).catch(() => null);
          await page.click('#view thead th[data-col="HR"] button');
          await page.waitForTimeout(250);
          h = await page.evaluate(() => location.hash);
          if (!/by-HR/.test(h) || !/asc/.test(h)) bad('flip: ' + h);
          const first2 = await page.$eval('#view tbody tr', (tr) => tr.dataset.id).catch(() => null);
          if (first && first === first2) bad('flip: the same first row');
          await page.goBack();
          await page.waitForTimeout(250);
          h = await page.evaluate(() => location.hash);
          if (h !== '#/library') bad('Back after sorting: ' + h);
        }
        // A filter goes to its address.
        await open('#/library/players');
        const sel = await page.$('#view .lib-filters select');
        if (!sel) bad('players: no filter select');
        else {
          const opts = await sel.$$eval('option', (os) => os.map((o) => o.value));
          await sel.selectOption(opts[opts.length - 1]);
          await page.waitForTimeout(300);
          const h = await page.evaluate(() => location.hash);
          if (h === '#/library/players') bad('filter: the address did not change');
        }
        // Search: Enter opens the first result; Back returns.
        await open('#/library');
        await page.fill('#lib-q', 'kendall');
        await page.press('#lib-q', 'Enter');
        await page.waitForTimeout(300);
        let h = await page.evaluate(() => location.hash);
        if (!/^#\/library\/players\/p\d+$/.test(h)) bad('search: ' + h);
        await page.goBack();
        await page.waitForTimeout(300);
        h = await page.evaluate(() => location.hash);
        if (h !== '#/library') bad('Back after search: ' + h);
        // Find on a subject page: "/" opens it; a subject remembers its view; Back returns to where the page was scrolled.
        await open('#/library/standings');
        await page.keyboard.press('/');
        await page.waitForTimeout(150);
        if (!(await page.evaluate(() => document.activeElement && document.activeElement.id === 'lib-q'))) bad('"/" did not open Find');
        await open('#/library/players/pitching/advanced');
        await open('#/library/standings');
        const pl = await page.$eval('#view .lib-bar a[data-subject="players"]', (a) => a.getAttribute('href'));
        if (pl !== '#/library/players/pitching/advanced') bad('the subject bar forgot Players\' view: ' + pl);
        await page.evaluate(() => { location.hash = '#/library/players/batting/standard/all'; });
        await page.waitForTimeout(400);
        await page.evaluate(() => window.scrollTo(0, 900));
        await page.waitForTimeout(400);
        const y0 = await page.evaluate(() => window.scrollY);
        await page.click('#view tbody tr:nth-child(12) .plink');
        await page.waitForTimeout(400);
        await page.goBack();
        await page.waitForTimeout(500);
        const y1 = await page.evaluate(() => window.scrollY);
        if (Math.abs(y1 - y0) > 40) bad('Back: scrolled to ' + y1 + ', was ' + y0);
        // Home: "Full standings" (or "Standings") and a news line.
        await page.evaluate(() => { location.hash = '#/home'; });
        await page.waitForTimeout(500);
        const stand = await page.$('#view a[href="#/library/standings"]');
        if (!stand) bad('Home: no link to the standings');
        const news = await page.$('#view a.news-a');
        if (!news) bad('Home: no news line linked');
        else {
          const href = await news.getAttribute('href');
          await news.click();
          await page.waitForTimeout(400);
          const r = await look();
          if (r.hash !== href || /not found|no such/i.test(r.h1 || '')) bad('Home news: ' + href + ' -> ' + r.hash + ' "' + r.h1 + '"');
        }
        if (errors.length) { bad('interactions: console errors: ' + errors.join(' | ')); errors.length = 0; }
      }
      // A pitcher's locations (from Session 57; the sample save is older, so play a day first): the card, its switch, contrast.
      const pid = await page.evaluate(() => {
        const F = B3.franchise.get(), S = F.season;
        B3.season.sim(F.league, S, { days: 1 });
        return Object.keys(S.loc || {}).sort((a, b) => S.pit[b].P - S.pit[a].P)[0] || null;
      });
      if (!pid) bad('locations: no grid after a day');
      else {
        await open('#/library/players/' + pid);
        const n = await page.$$eval('#view .lp-zone .lp-zsw button', (bs) => bs.length);
        if (n < 2) bad('locations: ' + n + ' switch buttons');
        else {
          await page.click('#view .lp-zone .lp-zsw button:nth-child(2)');
          const st = await page.evaluate(() => ({ on: document.querySelector('#view .lp-zone button[aria-pressed="true"]').dataset.code,
            cells: document.querySelectorAll('#view .lp-zone .lp-zc').length }));
          if (st.on === 'all' || st.cells !== 25) bad('locations: switch ' + JSON.stringify(st));
        }
        const r = await look();
        if (r.over) bad('locations: sideways scroll');
        if (r.low.length) bad('locations: low contrast: ' + r.low.slice(0, 4).join('; '));
        if (errors.length) { bad('locations: console errors: ' + errors.join(' | ')); errors.length = 0; }
        await page.screenshot({ path: path.join(outDir, 'library-' + tag + '-zone.png'), fullPage: true });
      }
      await ctx.close();
    }
  }

  // The Reference with no franchise.
  const ctx = await browser.newContext({ viewport: { width: 390, height: 844 } });
  const page = await ctx.newPage();
  const errors = [];
  page.on('pageerror', (e) => errors.push(String(e)));
  page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto(URL + '#/library/reference/ratings/command');
  await page.waitForTimeout(800);
  const r = await page.evaluate(() => ({ hash: location.hash, page: document.getElementById('view').dataset.page, h1: (document.querySelector('#view h1') || {}).textContent, has: !!B3.franchise.get() }));
  if (r.has) problems.push('no franchise: a franchise is loaded');
  if (r.page !== 'library' || r.hash !== '#/library/reference/ratings/command') problems.push('no franchise: the Reference went to ' + r.hash + ' (' + r.page + ')');
  await page.evaluate(() => { location.hash = '#/library/standings'; });
  await page.waitForTimeout(500);
  const r2 = await page.evaluate(() => document.getElementById('view').dataset.page);
  if (r2 !== 'welcome') problems.push('no franchise: #/library/standings showed ' + r2);
  if (errors.length) problems.push('no franchise: console errors: ' + errors.join(' | '));
  await page.screenshot({ path: path.join(outDir, 'library-nofranchise-reference.png') });
  await ctx.close();
  await browser.close();

  console.log(pages + ' Library pages opened' + (QUICK ? ' (quick)' : ''));
  if (problems.length) { console.log(problems.length + ' problems:\n  ' + problems.join('\n  ')); process.exit(1); }
  console.log('library check passed (screenshots in ' + outDir + ')');
})().catch((e) => { console.error(e); process.exit(1); });
