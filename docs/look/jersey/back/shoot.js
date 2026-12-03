// Jersey A, "the back" (Session 44): screenshots from file:// with Playwright's Chromium.
// Writes shots/ (every frame at twice the pixels, JPEG) and screens.jpg (the board, index.html, at twice the pixels).
// Checks each frame for console errors and sideways scroll at its real size, runs the sim (Stop, the popup, to the end)
// at both sizes, and checks the color rules' contrast for all 30 teams in both schemes.
// Usage: node docs/look/jersey/back/shoot.js            (add --no-board to skip screens.jpg)
'use strict';
const path = require('path');
const fs = require('fs');
const { chromium } = require('playwright');
const DIR = __dirname, url = (f) => 'file://' + path.join(DIR, f);
const FRAMES = [
  ['at=95', 'home'], ['at=95&scheme=dark', 'home-dark'], ['team=DET&at=95', 'detroit'], ['team=SLC&at=95', 'salt-lake'],
  ['team=IND&at=95', 'indianapolis'], ['team=IND&at=95&scheme=dark', 'indianapolis-dark'], ['team=LV&at=95', 'las-vegas'],
  ['team=LV&at=95&scheme=dark', 'las-vegas-dark'], ['at=open', 'opening-day'], ['seed=12&at=100', 'losing-season'],
  ['at=last', 'the-last-day'], ['at=end', 'season-over'], ['seed=12&at=end', 'losing-season-over'], ['team=DET&at=end', 'division-champions'],
  ['at=95&page=leaders', 'leaders'], ['at=95&page=leaders&scheme=dark', 'leaders-dark'], ['at=95&popup=date', 'popup-sim-to-a-date'],
  ['at=95&ahead=month', 'before-a-sim'], ['at=95&play=month&freeze=1100', 'during-a-sim', 1300]
];
(async () => {
  const b = await chromium.launch(), bad = [];
  fs.mkdirSync(path.join(DIR, 'shots'), { recursive: true });
  const watch = (p, tag) => { p.on('console', (m) => { if (m.type() === 'error') bad.push(tag + ': ' + m.text()); }); p.on('pageerror', (e) => bad.push(tag + ': ' + e.message)); };
  // 1. every frame, at both sizes
  for (const [q, name, wait] of FRAMES) for (const [w, h] of [[390, 844], [1280, 800]]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 2 });
    watch(p, q + ' @' + w);
    await p.goto(url('home.html?' + q)); await p.waitForTimeout(wait || 250);
    if (await p.evaluate(() => document.documentElement.scrollWidth > innerWidth)) bad.push(q + ' @' + w + ': sideways scroll');
    await p.screenshot({ path: path.join(DIR, 'shots', name + (w < 900 ? '-phone' : '-desktop') + '.jpg'), type: 'jpeg', quality: 70 });
    await p.close();
  }
  // 2. the sim, driven as a person would: Sim today, a month then Stop, the popup (Escape, then a quick pick), to the end
  for (const [w, h] of [[390, 844], [1280, 800]]) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    watch(p, 'sim @' + w);
    await p.goto(url('home.html?at=95'));
    await p.click('button[data-sim="today"]'); await p.waitForTimeout(250);
    const after1 = await p.textContent('.capline');
    await p.click('button[data-sim="month"]'); await p.waitForTimeout(500);
    const box = await (await p.$('button.stop')).boundingBox();
    await p.mouse.move(box.x + 20, box.y + 10); await p.mouse.down(); await p.mouse.up(); await p.waitForTimeout(300);
    const stopped = !(await p.$('button.stop'));
    await p.click('button[data-sim="date"]'); await p.keyboard.press('Escape');
    const closed = !(await p.$('.sheet'));
    await p.click('button[data-sim="date"]'); await p.click('.opts button'); await p.click('.sheet .ok'); await p.waitForTimeout(2500);
    await p.click('button[data-sim="end"]'); await p.waitForTimeout(7000);
    const end = await p.textContent('.bar .r');
    const okSim = /Game 97 of 162/.test(after1) && stopped && closed && /87-75 · final/.test(end);
    if (!okSim) bad.push('sim @' + w + ': ' + JSON.stringify({ after1, stopped, closed, end }));
    console.log('sim @' + w + ':', okSim ? 'Sim today, Stop, the popup and to the end all work (ends ' + end + ')' : 'FAILED');
    await p.close();
  }
  // 3. contrast: every team, both schemes, from the same theme function the pages use
  {
    const p = await b.newPage();
    await p.goto(url('home.html'));
    const r = await p.evaluate(() => {
      const out = { fails: [], min: {} };
      LOOK.D.teams.forEach((t) => ['light', 'dark'].forEach((s) => {
        const k = JB.theme(t.id, s);
        k.info.checks.forEach((c) => { if (!out.min[c[0]] || c[1] < out.min[c[0]][0]) out.min[c[0]] = [+c[1].toFixed(2), c[2], t.id + ' ' + s]; });
        k.info.minFail.forEach((c) => out.fails.push(t.id + ' ' + s + ' ' + c[0] + ' ' + c[1].toFixed(2)));
      }));
      return out;
    });
    Object.keys(r.min).forEach((k) => console.log('  lowest ' + k + ': ' + r.min[k][0] + ':1 (needs ' + r.min[k][1] + ':1) ' + r.min[k][2]));
    r.fails.forEach((f) => bad.push('contrast: ' + f));
    await p.close();
  }
  // 4. the board
  if (!process.argv.includes('--no-board')) {
    const p = await b.newPage({ viewport: { width: 1760, height: 1000 }, deviceScaleFactor: 2 });
    watch(p, 'board');
    await p.goto(url('index.html')); await p.waitForTimeout(800);
    // frames outside the viewport aren't painted, so the viewport is made as tall as the page
    await p.setViewportSize({ width: 1760, height: await p.evaluate(() => document.documentElement.scrollHeight) });
    await p.waitForTimeout(5000);
    await p.screenshot({ path: path.join(DIR, 'screens.jpg'), type: 'jpeg', quality: 72, fullPage: true });
    await p.close();
  }
  await b.close();
  console.log(bad.length ? 'problems:\n' + bad.join('\n') : 'all ' + FRAMES.length * 2 + ' frames load with no console errors and no sideways scroll; contrast passes for all 30 teams in both schemes' +
    (process.argv.includes('--no-board') ? '' : '; screens.jpg written'));
  process.exit(bad.length ? 1 : 0);
})();
