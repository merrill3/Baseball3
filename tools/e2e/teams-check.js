// Browser check of every Home style for all 30 teams (M3 step 3.1 task 12, Session 48): opens index.html from file:// at
// 1280x800 and 390x844, light and dark, plays one season (mid-season, then the season over) and, for each style and each
// team, makes that team yours (the season's user) and draws Home. Checks: no console errors, no sideways scroll, Home's
// record matches the season, and every text on a solid color reads (4.5:1, or 3:1 when large; tools/e2e/measure.js). It
// takes a JPEG of each Home and puts the 30 of each style, moment, size and scheme on one board (board-*.png).
// Animations are off (reduced motion) so the colors are measured settled; the skyline's clock is fixed (--clock).
// Usage: node tools/e2e/teams-check.js [--styles=skyline,seam,pinstripes,jersey] [--teams=NYB,SLC] [--scheme=light|dark]
//        [--size=desktop|phone] [--moments=mid,over] [--clock=HH:MM] [--no-shots] [--forced] [outDir]   (about 10 minutes for all)
// --forced (step 3.3 task 8): each scheme is chosen in Settings' Light and dark (baseball3.scheme) while the device is set to
// the other one, so forced light and forced dark are checked.
'use strict';
const path = require('path');
const fs = require('fs');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');
const MEASURE = require('./measure');

const ROOT = path.resolve(__dirname, '..', '..');
const argv = process.argv.slice(2);
const opt = (k, d) => { const a = argv.find((x) => x.startsWith('--' + k + '=')); return a ? a.split('=')[1] : d; };
const list = (k) => { const v = opt(k, ''); return v ? v.split(',') : null; };
const SCHEMES = list('scheme') || ['light', 'dark'];
const SIZES = [{ name: 'desktop', width: 1280, height: 800 }, { name: 'phone', width: 390, height: 844 }]
  .filter((s) => !list('size') || list('size').includes(s.name));
const MOMENTS = list('moments') || ['mid', 'over'];
const CLOCK = opt('clock', '19:30').split(':').reduce((a, x) => a * 60 + +x, 0);
const SHOTS = !argv.includes('--no-shots');
const FORCED = argv.includes('--forced');
const outDir = path.resolve(argv.find((a) => !a.startsWith('--')) || path.join(__dirname, 'out', 'teams'));
const URL = pathToFileURL(path.join(ROOT, 'index.html')).href;
const SEED = 'teams-check';

(async () => {
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await chromium.launch();
  const problems = [];
  const lowest = {};
  const boards = [];
  const t0 = Date.now();
  for (const scheme of SCHEMES) {
    for (const size of SIZES) {
      const device = FORCED ? (scheme === 'dark' ? 'light' : 'dark') : scheme;
      const ctx = await browser.newContext({ viewport: { width: size.width, height: size.height }, colorScheme: device, reducedMotion: 'reduce', deviceScaleFactor: 1 });
      if (FORCED) await ctx.addInitScript((sc) => { try { localStorage.setItem('baseball3.scheme', sc); } catch (e) { /* none */ } }, scheme);
      const page = await ctx.newPage();
      const errors = [];
      page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
      page.on('pageerror', (e) => errors.push(String(e)));
      const idle = () => page.waitForFunction(() => !B3.franchise.busy() && document.querySelector('.home') && B3.popup.depth() === 0, null, { timeout: 300000 });
      await page.goto(URL);
      await page.waitForSelector('.welcome');
      await page.evaluate((seed) => B3.franchise.start('NYB', { seed: seed }).then(() => B3.router.go('#/home', { replace: true })), SEED);
      await idle();
      const sc = await page.evaluate(() => [B3.look.scheme(), getComputedStyle(document.documentElement).getPropertyValue('--paper').trim()]);
      if (sc[0] !== scheme || sc[1] !== (scheme === 'dark' ? '#131518' : '#f5f3ee')) problems.push(scheme + ' ' + size.name + ': the page is in ' + sc.join(' ') + (FORCED ? ' (forced)' : ''));
      const styles = list('styles') || await page.evaluate(() => B3.look.styles().map((x) => x.name));
      const teams = list('teams') || await page.evaluate(() => B3.teams.list.map((t) => t.id));
      for (const moment of MOMENTS) {
        await page.evaluate((m) => B3.franchise.sim(m === 'mid' ? 100 : Infinity), moment);
        await idle();
        for (const style of styles) {
          const ok = await page.evaluate((x) => { const r = B3.look.setStyle(x.style); if (x.style === 'skyline' && B3.skyline) B3.skyline.at(x.clock); return r; }, { style, clock: CLOCK });
          if (!ok) { problems.push('no Home style ' + style); continue; }
          const shots = [];
          for (const team of teams) {
            const tag = style + '-' + moment + '-' + scheme + '-' + size.name + '-' + team;
            const bad = (m) => problems.push(tag + ': ' + m);
            // The team becomes yours: the season's user, its colors on the page, the top bar's name, Home drawn again.
            const got = await page.evaluate((id) => {
              const F = B3.franchise.get(), t = F.league.byId(id);
              if (!t) return null;
              F.season.user = id;
              B3.look.apply(t.colors);
              const name = document.querySelector('.brand-team');
              if (name) name.textContent = t.full;
              B3.router.refresh();
              const h = document.querySelector('.home'), r = F.season.teams[id];
              return { shown: h && h.dataset.record, real: r.W + '-' + r.L, style: B3.look.style().name };
            }, team);
            if (!got) { bad('no such team'); continue; }
            await page.waitForTimeout(60);
            if (got.style !== style) bad('the style is ' + got.style);
            if (got.shown !== got.real) bad('Home shows ' + got.shown + ', the season is ' + got.real);
            if (await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth)) bad('the page scrolls sideways');
            const m = await page.evaluate(MEASURE, '#app');
            const key = style + ' ' + scheme;
            for (const x of m) {
              if (x.r < x.need) bad('"' + x.text + '" reads ' + x.r + ':1 (needs ' + x.need + ')');
              if (!lowest[key] || x.r / x.need < lowest[key].r / lowest[key].need) lowest[key] = Object.assign({ where: tag }, x);
            }
            if (SHOTS) {
              const file = 'home-' + tag + '.jpg';
              await page.screenshot({ path: path.join(outDir, file), type: 'jpeg', quality: 72 });
              shots.push({ file, team });
            }
          }
          if (shots.length) boards.push({ name: 'board-' + style + '-' + moment + '-' + scheme + '-' + size.name, size, shots });
          console.log(style + ' ' + moment + ' ' + scheme + ' ' + size.name + ': ' + teams.length + ' teams (' + Math.round((Date.now() - t0) / 1000) + ' s)');
        }
      }
      for (const e of errors) problems.push(scheme + ' ' + size.name + ': console error: ' + e);
      await ctx.close();
    }
  }
  // The boards: each style, moment, size and scheme's 30 Homes on one picture.
  if (boards.length) {
    const page = await browser.newPage({ viewport: { width: 1600, height: 900 } });
    for (const b of boards) {
      const cols = b.size.name === 'phone' ? 10 : 6, w = Math.floor(1600 / cols) - 6;
      const html = '<!doctype html><meta charset="utf-8"><style>body{margin:0;background:#222;font:12px system-ui;color:#ddd;display:flex;flex-wrap:wrap;gap:6px;padding:3px}' +
        'figure{margin:0;width:' + w + 'px}img{width:100%;display:block}figcaption{padding:2px 0 4px}</style>' +
        b.shots.map((s) => '<figure><img src="' + s.file + '"><figcaption>' + s.team + '</figcaption></figure>').join('');
      const file = path.join(outDir, b.name + '.html');
      fs.writeFileSync(file, html);
      await page.goto(pathToFileURL(file).href);
      await page.waitForFunction(() => Array.prototype.every.call(document.images, (i) => i.complete));
      await page.screenshot({ path: path.join(outDir, b.name + '.png'), fullPage: true });
      fs.unlinkSync(file);
    }
    await page.close();
  }
  await browser.close();
  for (const k of Object.keys(lowest).sort()) {
    const x = lowest[k];
    console.log('lowest contrast, ' + k + ': ' + x.r + ':1 (needs ' + x.need + ') "' + x.text + '" in ' + x.where);
  }
  if (problems.length) {
    console.log('\nFAIL (' + problems.length + ')\n' + problems.slice(0, 80).join('\n') + (problems.length > 80 ? '\n…' : ''));
    process.exit(1);
  }
  console.log('teams check passed in ' + Math.round((Date.now() - t0) / 1000) + ' s (pictures and boards in ' + outDir + ')');
})().catch((e) => { console.error(e); process.exit(1); });
