// Browser check of Home in each style (M3 step 3.1 task 6, Session 46; every style from task 8, Session 47): opens
// index.html from file:// at 1280x800 and 390x844 for each Home style (chosen as Settings stores it) and two teams (by
// default New York Bodegas and Salt Lake Powder, whose first color is a white) and takes screenshots of Opening Day,
// mid-season with a sim's reach lit, Sim to a date, a paper page with the header band, and the season over (the last with
// --full). Checks: no console errors, no sideways scroll, the record and the date on Home match the season, and the text on
// solid colors reads (4.5:1, measured from the drawn colors; text on a gradient, as on the skyline's sky, is left to the
// Node tests of its colors). The skyline's clock is fixed (--clock, 7:30 PM by default) so its pictures repeat.
// Usage: node tools/e2e/home-check.js [--full] [--styles=skyline,seam,pinstripes,jersey] [--teams=NYB,SLC] [--scheme=light|dark] [--clock=HH:MM] [outDir]
'use strict';
const path = require('path');
const fs = require('fs');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');

const ROOT = path.resolve(__dirname, '..', '..');
const argv = process.argv.slice(2);
const opt = (k, d) => { const a = argv.find((x) => x.startsWith('--' + k + '=')); return a ? a.split('=')[1] : d; };
const full = argv.includes('--full');
const TEAMS = opt('teams', 'NYB,SLC').split(',');
const SCHEMES = opt('scheme', 'light,dark').split(',');
const STYLES = opt('styles', 'skyline,seam,pinstripes,jersey').split(',');
const CLOCK = opt('clock', '19:30').split(':').reduce((a, x) => a * 60 + +x, 0);
// Each style's marks: its record on Home, the reach a sim would play, how long its drawing takes to settle after a sim.
const MARKS = {
  skyline: { record: '.sk-race .big, .sk-hero .match.num', lit: '.sk-deck .sk-scaf.on', settle: 2000 },
  seam: { record: '.big.W .n, .big.L .n', lit: '.seam .ahead', settle: 800 },
  pinstripes: { record: '.ps-rec', lit: '.ps-cloth .lit', settle: 800 },
  jersey: { record: '.jy-rec', lit: '.jy-piping .pp-lit', settle: 1200 }
};
const outDir = path.resolve(argv.find((a) => !a.startsWith('--')) || path.join(__dirname, 'out'));
const SIZES = [{ name: 'desktop', width: 1280, height: 800 }, { name: 'phone', width: 390, height: 844 }];
const URL = pathToFileURL(path.join(ROOT, 'index.html')).href;
const SEED = 'home-check';

// The contrast of every text element under `sel` against the color drawn behind it (the nearest ancestor with a solid
// background; SVG text against its fill's box is skipped).
const MEASURE = (sel) => {
  const rgb = (s) => { const m = /rgba?\(([^)]+)\)/.exec(s); if (!m) return null; const v = m[1].split(',').map(parseFloat); return { c: v.slice(0, 3), a: v.length > 3 ? v[3] : 1 }; };
  const lum = (c) => { const v = c.map((x) => { x /= 255; return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); }); return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]; };
  const ratio = (a, b) => { const A = lum(a), B = lum(b); return (Math.max(A, B) + 0.05) / (Math.min(A, B) + 0.05); };
  const bgOf = (e) => {
    for (let x = e; x; x = x.parentElement) {
      const s = getComputedStyle(x);
      const b = rgb(s.backgroundColor);
      if (b && b.a > 0.99) return b.c;
      if (s.backgroundImage && s.backgroundImage !== 'none') return null; // a gradient: not measured here
    }
    return [255, 255, 255];
  };
  const out = [];
  for (const root of document.querySelectorAll(sel)) {
    for (const e of root.querySelectorAll('*')) {
      if (e.closest('svg') || e.closest('.sr-only')) continue; // SVG text, and text only screen readers get (never drawn)
      const own = Array.prototype.some.call(e.childNodes, (n) => n.nodeType === 3 && n.textContent.trim());
      if (!own || !e.offsetParent) continue;
      const s = getComputedStyle(e);
      if (parseFloat(s.opacity) < 1 || e.closest('[disabled]') || e.closest('[aria-busy="true"]')) continue;
      const fg = rgb(s.color), bg = bgOf(e);
      if (!fg || !bg) continue;
      const big = parseFloat(s.fontSize) >= 24 || (parseFloat(s.fontSize) >= 18.66 && +s.fontWeight >= 700);
      const r = ratio(fg.c, bg);
      out.push({ text: e.textContent.trim().slice(0, 40), r: Math.round(r * 100) / 100, need: big ? 3 : 4.5 });
    }
  }
  return out;
};

(async () => {
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await chromium.launch();
  const problems = [];
  let lowest = null;
  for (const style of STYLES) {
  const mk = MARKS[style];
  if (!mk) { problems.push('no marks for the style ' + style); continue; }
  for (const scheme of SCHEMES) {
    for (const size of SIZES) {
      for (const team of TEAMS) {
        const ctx = await browser.newContext({ viewport: { width: size.width, height: size.height }, colorScheme: scheme, deviceScaleFactor: 1 });
        // The style as Settings stores it, before the page's scripts run.
        await ctx.addInitScript((st) => { try { localStorage.setItem('baseball3.homeStyle', st); } catch (e) { /* none */ } }, style);
        const page = await ctx.newPage();
        const errors = [];
        page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
        page.on('pageerror', (e) => errors.push(String(e)));
        const tag = style + '-' + scheme + '-' + size.name + '-' + team;
        const bad = (m) => problems.push(tag + ': ' + m);
        const shot = (name) => page.screenshot({ path: path.join(outDir, 'home-' + tag + '-' + name + '.png') });
        const idle = () => page.waitForFunction(() => !B3.franchise.busy() && document.querySelector('.home') && B3.popup.depth() === 0, null, { timeout: 300000 });
        const overflow = () => page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth);
        const check = async (what, sel) => {
          if (await overflow()) bad(what + ': the page scrolls sideways');
          const m = await page.evaluate(MEASURE, sel || '#app');
          for (const x of m) {
            if (x.r < x.need) bad(what + ': "' + x.text + '" reads ' + x.r + ':1 (needs ' + x.need + ')');
            if (!lowest || x.r / x.need < lowest.r / lowest.need) lowest = Object.assign({ where: tag + ' ' + what }, x);
          }
        };
        const sameAsSeason = async (what) => {
          const got = await page.evaluate((sel) => {
            const F = B3.franchise.get(), r = F.season.teams[F.season.user], h = document.querySelector('.home');
            const drawn = Array.prototype.map.call(document.querySelectorAll(sel), (e) => e.textContent.trim()).join('-').replace(/\s+/g, '');
            return { shown: h.dataset.record, real: r.W + '-' + r.L, drawn: drawn, style: B3.look.style().name,
              date: h.dataset.date, real2: B3.calendar.label(F.season.day, 'long') };
          }, mk.record);
          if (got.style !== style) bad(what + ': the style is ' + got.style);
          if (got.shown !== got.real || got.drawn !== got.real) bad(what + ': Home shows ' + got.drawn + ', the season is ' + got.real);
          if (got.date !== got.real2) bad(what + ': Home\'s date ' + got.date + ', the season\'s ' + got.real2);
        };

        await page.goto(URL);
        await page.waitForSelector('.welcome');
        await check('the welcome page');
        await shot('welcome');
        await page.evaluate((x) => B3.franchise.start(x.team, { seed: x.seed }).then(() => B3.router.go('#/home', { replace: true })), { team, seed: SEED });
        await idle();
        if (style === 'skyline') await page.evaluate((m) => B3.skyline.at(m), CLOCK);
        await page.waitForTimeout(mk.settle); // the seam's colors cross-fade (0.5 s); the skyline's time-lapse (1.8 s)
        await sameAsSeason('Opening Day');
        await check('Opening Day');
        await shot('opening');

        // Mid-season: about game 95.
        await page.evaluate(() => B3.franchise.sim(100));
        await idle();
        await page.waitForTimeout(mk.settle);
        await sameAsSeason('mid-season');
        await check('mid-season');
        if (size.name === 'desktop') await page.hover('[data-sim="month"]');
        else await page.focus('[data-sim="month"]');
        await page.waitForTimeout(150);
        const lit = await page.evaluate((sel) => document.querySelectorAll(sel).length, mk.lit);
        if (!lit) bad('a month\'s reach is not lit on Home');
        await shot('mid');

        // Sim to a date.
        await page.click('[data-sim="date"]');
        await page.waitForSelector('.popup .date-opt');
        await page.waitForTimeout(200);
        await check('Sim to a date', '.popup');
        await shot('date');
        await page.keyboard.press('Escape');
        await page.waitForTimeout(200);

        // A paper page with the header band.
        await page.click('.tab[data-tab="manage"]');
        await page.waitForSelector('.page-head');
        await page.waitForTimeout(200);
        await check('Manage Team');
        if (!(await page.evaluate(() => { const b = document.querySelector('.band'); return b && !b.hidden && b.querySelector('svg'); }))) bad('no header band on Manage Team');
        await shot('manage');
        await page.click('.tab[data-tab="home"]');
        await idle();

        if (full) {
          await page.evaluate(() => B3.franchise.sim(Infinity));
          await idle();
          await page.waitForTimeout(mk.settle);
          await sameAsSeason('the season over');
          await check('the season over');
          await shot('over');
        }
        for (const e of errors) bad('console error: ' + e);
        console.log(tag + ': done, ' + errors.length + ' console errors');
        await ctx.close();
      }
    }
  }
  }
  await browser.close();
  if (lowest) console.log('lowest contrast: ' + lowest.r + ':1 (needs ' + lowest.need + ') "' + lowest.text + '" in ' + lowest.where);
  if (problems.length) {
    console.log('\nFAIL\n' + problems.join('\n'));
    process.exit(1);
  }
  console.log('home check passed (screenshots in ' + outDir + ')');
})().catch((e) => { console.error(e); process.exit(1); });
