// Browser check of Home's sims (M3 step 3.1 task 7, Session 46): opens index.html from file:// and drives the sims as a person
// would: Sim today, a week, Sim to a date (the popup's quick picks and its date field), a month stopped partway, a reload
// (the autosave), then To the end. Checks: each sim ends on the day it names; Stop ends the sim after the day being played;
// the progress shows while a sim runs; the save in the browser keeps up (autosave); and the finished season matches
// B3.season.sim's for the same seed, played in Node (every result, every team's record, the postseason's teams). No console
// errors, no sideways scroll. The phone size runs the sims up to the reload; the desktop size plays the whole season.
// Usage: node tools/e2e/sim-check.js [--team=TOR] [--seed=sim-check] [outDir]
'use strict';
const path = require('path');
const fs = require('fs');
const crypto = require('crypto');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');
const { loadCore } = require('../lib/load');

const ROOT = path.resolve(__dirname, '..', '..');
const argv = process.argv.slice(2);
const opt = (k, d) => { const a = argv.find((x) => x.startsWith('--' + k + '=')); return a ? a.split('=')[1] : d; };
const TEAM = opt('team', 'TOR');
const SEED = opt('seed', 'sim-check');
const outDir = path.resolve(argv.find((a) => !a.startsWith('--')) || path.join(__dirname, 'out'));
const SIZES = [{ name: 'phone', width: 390, height: 844, full: false }, { name: 'desktop', width: 1280, height: 800, full: true }];
const URL = pathToFileURL(path.join(ROOT, 'index.html')).href;
const digest = (x) => crypto.createHash('sha1').update(JSON.stringify(x)).digest('hex').slice(0, 16);

// The season as both sides report it: every result, the records, the postseason's teams, where the season stopped.
const SUMMARY = `(S) => ({ day: S.day, phase: S.phase, results: S.results,
  records: Object.keys(S.teams).sort().map((id) => id + ' ' + S.teams[id].W + '-' + S.teams[id].L + ' ' + S.teams[id].RS + '-' + S.teams[id].RA),
  post: S.post || null })`;

(async () => {
  fs.mkdirSync(outDir, { recursive: true });
  // The same season played straight through in Node.
  const t0 = Date.now();
  const B3 = loadCore();
  const L = B3.league.create(SEED);
  const S = B3.season.create(L, { user: TEAM });
  B3.season.sim(L, S);
  const want = eval(SUMMARY)(S);
  console.log('node: the season played straight through in ' + ((Date.now() - t0) / 1000).toFixed(1) + ' s: day ' + want.day + ', ' + want.phase);

  const browser = await chromium.launch();
  const problems = [];
  for (const size of SIZES) {
    const ctx = await browser.newContext({ viewport: { width: size.width, height: size.height } });
    const page = await ctx.newPage();
    const errors = [];
    page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
    page.on('pageerror', (e) => errors.push(String(e)));
    page.on('dialog', (d) => { errors.push('a browser dialog opened: ' + d.message()); d.dismiss(); });
    const bad = (m) => problems.push(size.name + ': ' + m);
    const idle = () => page.waitForFunction(() => !B3.franchise.busy() && document.querySelector('.home') && B3.popup.depth() === 0, null, { timeout: 600000 });
    const day = () => page.evaluate(() => B3.franchise.get().season.day);
    const shown = () => page.evaluate(() => +document.querySelector('.home').dataset.day);
    const reach = (k) => page.evaluate((x) => { const F = B3.franchise.get(); const r = B3.home.content(F.league, F.season).reach[x]; return r ? { to: r.to === Infinity ? null : r.to, games: r.games } : null; }, k);
    const saved = () => page.evaluate(() => B3.store.load().then((x) => x ? x.season.day : null));
    const overflow = () => page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth);
    const sim = async (k, what) => {
      const r = await reach(k);
      await page.click('[data-sim="' + k + '"]');
      await idle();
      const d = await day();
      if (r && r.to !== null && d !== r.to) bad(what + ': ended on day ' + d + ', expected ' + r.to);
      if ((await shown()) !== d) bad(what + ': Home shows day ' + (await shown()) + ', the season is on ' + d);
      if ((await saved()) !== d) bad(what + ': the save is on day ' + (await saved()) + ', the season on ' + d + ' (autosave)');
      return d;
    };

    await page.goto(URL);
    await page.waitForSelector('.welcome');
    await page.evaluate((x) => B3.franchise.start(x.team, { seed: x.seed }).then(() => B3.router.go('#/home', { replace: true })), { team: TEAM, seed: SEED });
    await idle();

    // Sim today, then a week.
    await sim('today', 'Sim today');
    await sim('week', 'A week');

    // Sim to a date: the quick picks name their days; the date field picks any day; the popup sims through it.
    await page.click('[data-sim="date"]');
    await page.waitForSelector('.popup .date-opt');
    const picks = await page.evaluate(() => { const F = B3.franchise.get(); return B3.homeSim.datePicks(B3.home.content(F.league, F.season)); });
    const keys = picks.map((p) => p.key);
    for (const k of ['series', 'break', 'month', 'last']) if (keys.indexOf(k) < 0) bad('Sim to a date has no "' + k + '" pick (' + keys.join(', ') + ')');
    const d0 = await day();
    if (picks.some((p) => p.day < d0)) bad('a quick pick lies in the past');
    await page.click('.popup [data-act="date-month"]');
    const btn = await page.textContent('.popup [data-act="date-go"]');
    const sum = await page.evaluate(() => { const F = B3.franchise.get(); return B3.homeSim.dateSum(B3.home.content(F.league, F.season), B3.calendar.monthEnd(F.season.day)); });
    if (!new RegExp('Sim ' + sum.games + ' games?').test(btn)) bad('the popup\'s button says "' + btn + '", for ' + sum.games + ' games');
    await page.screenshot({ path: path.join(outDir, 'sim-' + size.name + '-date.png') });
    // The date field: 3 days from today.
    const pickDay = d0 + 3;
    await page.fill('.popup input[type="date"]', await page.evaluate((d) => B3.calendar.iso(d), pickDay));
    await page.dispatchEvent('.popup input[type="date"]', 'change');
    const pressed = await page.evaluate(() => Array.from(document.querySelectorAll('.popup .date-opt[aria-pressed="true"]')).length);
    if (pressed > 0 && !picks.some((p) => p.day === pickDay)) bad('a quick pick stays lit after the date field changed');
    await page.click('.popup [data-act="date-go"]');
    await idle();
    if ((await day()) !== pickDay + 1) bad('Sim to a date (' + pickDay + '): ended on day ' + (await day()) + ', expected ' + (pickDay + 1));
    // Escape closes the popup without a sim.
    const before = await day();
    await page.click('[data-sim="date"]');
    await page.waitForSelector('.popup .date-opt');
    await page.keyboard.press('Escape');
    await page.waitForTimeout(300);
    if ((await page.evaluate(() => B3.popup.depth())) !== 0 || (await day()) !== before) bad('Escape did not close Sim to a date without a sim');

    // A month, stopped partway: the progress shows; Stop ends it after the day being played.
    const m = await reach('month');
    await page.click('[data-sim="month"]');
    await page.waitForFunction((d) => B3.franchise.get().season.day >= d + 3, before, { timeout: 60000 });
    const prog = await page.evaluate(() => ({ stop: !!document.querySelector('[data-act="stop"]'), meta: (document.querySelector('.meta') || {}).textContent || '', eyebrow: (document.querySelector('.eyebrow') || {}).textContent || '' }));
    if (!prog.stop) bad('no Stop while a month sims');
    if (!/ of \d+ games?/.test(prog.meta) || !/^Simulating/.test(prog.eyebrow)) bad('no progress while a month sims ("' + prog.eyebrow + '" / "' + prog.meta + '")');
    const atPress = await page.evaluate(() => {
      const s = document.querySelector('[data-act="stop"]');
      s.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true, cancelable: true }));
      return B3.franchise.get().season.day;
    });
    // The picture after the press (a picture of a drawn sky can take longer than the month's last days).
    await page.screenshot({ path: path.join(outDir, 'sim-' + size.name + '-running.png') });
    await idle();
    const atEnd = await day();
    if (atEnd - atPress > 1 || atEnd < atPress) bad('Stop pressed on day ' + atPress + ', the sim ended on day ' + atEnd);
    if (atEnd >= m.to) bad('Stop: the month ran to its end (day ' + atEnd + ')');
    if ((await saved()) !== atEnd) bad('Stop: the save is on day ' + (await saved()) + ', the season on ' + atEnd);
    if (await overflow()) bad('the page scrolls sideways');

    // A reload: the autosave carries on.
    const rec = await page.evaluate(() => document.querySelector('.home').dataset.record);
    await page.reload();
    await idle();
    if ((await day()) !== atEnd || (await page.evaluate(() => document.querySelector('.home').dataset.record)) !== rec) bad('reload: not the same franchise (day ' + (await day()) + ')');

    if (size.full) {
      // To the end, then the season against Node's.
      const t1 = Date.now();
      await page.click('[data-sim="end"]');
      await page.waitForFunction(() => B3.franchise.get().season.day > 120, null, { timeout: 600000 });
      await page.screenshot({ path: path.join(outDir, 'sim-' + size.name + '-to-the-end.png') });
      await idle();
      console.log(size.name + ': to the end from day ' + atEnd + ' in ' + ((Date.now() - t1) / 1000).toFixed(1) + ' s');
      const got = await page.evaluate('(' + SUMMARY + ')(B3.franchise.get().season)');
      if (got.phase !== 'done') bad('To the end: the season is in phase ' + got.phase);
      if (digest(got.results) !== digest(want.results)) {
        const ids = Object.keys(want.results).filter((id) => JSON.stringify(want.results[id]) !== JSON.stringify(got.results[id]));
        bad('the results differ from B3.season.sim\'s for the same seed (' + ids.length + ' games, first ' + ids[0] + ')');
      }
      if (digest(got.records) !== digest(want.records)) bad('the records differ from B3.season.sim\'s');
      if (digest(got.post) !== digest(want.post)) bad('the postseason\'s teams differ from B3.season.sim\'s');
      if (got.day !== want.day) bad('the season ended on day ' + got.day + ', Node\'s on ' + want.day);
      if (!(await page.$('[data-sim]')) === false) bad('the sims still show after the season');
      await page.waitForTimeout(800);
      await page.screenshot({ path: path.join(outDir, 'sim-' + size.name + '-over.png') });
      console.log(size.name + ': the season matches B3.season.sim (' + Object.keys(got.results).length + ' games, digest ' + digest(got.results) + ')');
    }
    for (const e of errors) bad('console error: ' + e);
    console.log(size.name + ' ' + size.width + 'x' + size.height + ': done, ' + errors.length + ' console errors');
    await ctx.close();
  }
  await browser.close();
  if (problems.length) {
    console.log('\nFAIL\n' + problems.join('\n'));
    process.exit(1);
  }
  console.log('sim check passed (screenshots in ' + outDir + ')');
})().catch((e) => { console.error(e); process.exit(1); });
