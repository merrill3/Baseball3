// Session 44, jersey B (the fabric): screenshots from file:// (Playwright), with the checks: console errors, sideways
// scroll, the contrast rules for all 30 teams in both schemes, a sim with Stop, and reduced motion.
// Usage: node docs/look/jersey/fabric/shoot.js            (everything: shots/, the checks, screens.jpg)
//        node docs/look/jersey/fabric/shoot.js OUTDIR name=query@WxH ...   (just these frames, as PNG at 1x, for a quick look)
'use strict';
const path = require('path');
const fs = require('fs');
const { chromium } = require('playwright');
const HOME = 'file://' + path.join(__dirname, 'home.html');
const BOARD = 'file://' + path.join(__dirname, 'index.html');
const P = '390x844', D = '1280x800';
// The frames kept in shots/ (each at 2x, JPEG).
const SET = [
  'home-phone=@' + P, 'home-desk=@' + D,
  'det-phone=team=DET@' + P, 'slc-phone=team=SLC@' + P, 'ind-phone=team=IND@' + P, 'lv-phone=team=LV@' + P, 'lv-desk=team=LV@' + D,
  'open-phone=at=open@' + P, 'losing-phone=seed=12&at=120@' + P, 'over-phone=at=end@' + P, 'losing-over-phone=seed=12&at=end@' + P, 'over-desk=at=end@' + D,
  'leaders-phone=page=leaders@' + P, 'leaders-desk=page=leaders@' + D, 'date-phone=popup=date@' + P, 'date-desk=popup=date@' + D,
  'dark-phone=scheme=dark@' + P, 'dark-desk=scheme=dark@' + D, 'dark-ind-phone=team=IND&scheme=dark@' + P, 'dark-leaders-phone=page=leaders&scheme=dark@' + P,
  'ahead-week-desk=ahead=week@' + D, 'during-sim-phone=play=month&freeze=900@' + P
];

async function frame(b, spec, out, opts) {
  const name = spec.slice(0, spec.indexOf('=')), rest = spec.slice(spec.indexOf('=') + 1), at = rest.lastIndexOf('@');
  const q = rest.slice(0, at), [w, h] = rest.slice(at + 1).split('x').map(Number);
  const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: opts.scale });
  const errs = [];
  p.on('console', (m) => { if (m.type() === 'error') errs.push(m.text()); });
  p.on('pageerror', (e) => errs.push(e.message));
  await p.goto(HOME + (q ? '?' + q : ''));
  await p.waitForTimeout(q.includes('play=') ? 1500 : 400);
  const sx = await p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  const file = path.join(out, name + (opts.jpeg ? '.jpg' : '.png'));
  await p.screenshot(opts.jpeg ? { path: file, type: 'jpeg', quality: 80 } : { path: file });
  await p.close();
  const ok = !errs.length && sx <= 0;
  console.log((ok ? 'ok   ' : 'FAIL ') + name + (errs.length ? ' errors: ' + errs.join(' | ') : '') + (sx > 0 ? ' sideways scroll ' + sx + ' px' : ''));
  return ok;
}

(async () => {
  const b = await chromium.launch();
  const args = process.argv.slice(2);
  let bad = 0;
  if (args.length) { // quick look
    for (const s of args.slice(1)) if (!(await frame(b, s, args[0], { scale: 1 }))) bad++;
    await b.close(); process.exit(bad ? 1 : 0);
  }
  const shots = path.join(__dirname, 'shots');
  fs.mkdirSync(shots, { recursive: true });
  for (const s of SET) if (!(await frame(b, s, shots, { scale: 2, jpeg: true }))) bad++;

  // Contrast: every team, both schemes, every rule in FABRIC.theme's checks.
  const p = await b.newPage();
  await p.goto(HOME);
  const fails = await p.evaluate(() => {
    const out = [], worst = {};
    ['light', 'dark'].forEach((sc) => LOOK.D.teams.forEach((t) => FABRIC.theme(t.id, sc).checks.forEach((c) => {
      const k = sc + ' · ' + c.k; if (!worst[k] || c.ratio < worst[k].r) worst[k] = { r: c.ratio, t: t.id, need: c.need };
      if (c.ratio < c.need - 1e-9) out.push(sc + ' ' + t.id + ' ' + c.k + ' ' + c.ratio.toFixed(2));
    })));
    return { out, worst: Object.keys(worst).map((k) => k + ': ' + worst[k].r.toFixed(2) + ' (' + worst[k].t + ', needs ' + worst[k].need + ')') };
  });
  console.log('contrast, the worst team for each rule:\n  ' + fails.worst.join('\n  '));
  if (fails.out.length) { bad++; console.log('CONTRAST FAILS:\n  ' + fails.out.join('\n  ')); } else console.log('ok   contrast: all 30 teams pass every rule in both schemes');

  // A sim with Stop: A month, stopped partway, must leave the record between where it was and where the month ends.
  const errs = []; p.on('pageerror', (e) => errs.push(e.message)); p.on('console', (m) => { if (m.type() === 'error') errs.push(m.text()); });
  await p.setViewportSize({ width: 390, height: 844 });
  await p.goto(HOME + '?at=95');
  const before = await p.textContent('#rec');
  await p.click('button[data-sim="month"]'); await p.waitForTimeout(400);
  const busy = await p.$('button[data-stop]');
  await p.click('button[data-stop]');
  const after = await p.textContent('#rec'); await p.waitForTimeout(300);
  const after2 = await p.textContent('#rec');
  const stopped = !!busy && before !== after && after === after2 && !(await p.$('button[data-stop]'));
  console.log((stopped ? 'ok   ' : 'FAIL ') + 'sim and Stop: ' + before.replace(/\s+/g, ' ') + ' → ' + after2.replace(/\s+/g, ' '));
  if (!stopped) bad++;
  // To the end, then the season-over Home.
  await p.click('button[data-sim="end"]'); await p.waitForFunction(() => /final/.test(document.getElementById('rec').textContent), null, { timeout: 30000 });
  console.log('ok   sim to the end: ' + (await p.textContent('#rec')) + ' · ' + (await p.textContent('.today .match')));
  // The popup: open, pick, Escape closes; then sim from it.
  await p.goto(HOME + '?at=95'); await p.click('button[data-sim="date"]');
  const popOk = !!(await p.$('.sheet')); await p.keyboard.press('Escape'); const closed = !(await p.$('.sheet'));
  console.log((popOk && closed ? 'ok   ' : 'FAIL ') + 'popup opens and Escape closes it'); if (!(popOk && closed)) bad++;
  // Reduced motion: a week's sim with no animation classes running.
  const rp = await b.newPage({ viewport: { width: 390, height: 844 }, reducedMotion: 'reduce' });
  rp.on('pageerror', (e) => errs.push(e.message));
  await rp.goto(HOME + '?at=95'); await rp.click('button[data-sim="week"]'); await rp.waitForTimeout(600);
  const anims = await rp.evaluate(() => document.getAnimations().length);
  console.log((anims === 0 ? 'ok   ' : 'FAIL ') + 'reduced motion: ' + anims + ' animations running after a week\'s sim'); if (anims) bad++;
  if (errs.length) { bad++; console.log('FAIL errors during the interaction checks: ' + errs.join(' | ')); } else console.log('ok   no console errors during the interaction checks');
  await rp.close(); await p.close();

  // The board, at 2x. A single giant capture drops tiles, so it is shot in viewport-sized chunks (each scrolled into view,
  // so its iframes paint) and stitched on a canvas in the browser (no image library needed).
  const VW = 1840, VH = 1400;
  const bp = await b.newPage({ viewport: { width: VW, height: VH }, deviceScaleFactor: 2 });
  const berr = []; bp.on('pageerror', (e) => berr.push(e.message)); bp.on('console', (m) => { if (m.type() === 'error') berr.push(m.text()); });
  await bp.goto(BOARD); await bp.waitForTimeout(3000);
  const total = await bp.evaluate(() => document.documentElement.scrollHeight), parts = [];
  for (let y = 0; y < total; y += VH) {
    const top = Math.min(y, total - VH);
    await bp.evaluate((t) => window.scrollTo(0, t), top); await bp.waitForTimeout(2500);
    parts.push({ y: top, src: 'data:image/png;base64,' + (await bp.screenshot()).toString('base64') });
  }
  const sp = await b.newPage();
  const jpg = await sp.evaluate(async ({ parts, W, H }) => {
    const c = document.createElement('canvas'); c.width = W * 2; c.height = H * 2; const g = c.getContext('2d');
    for (const p of parts) { const im = new Image(); im.src = p.src; await im.decode(); g.drawImage(im, 0, p.y * 2); }
    return c.toDataURL('image/jpeg', 0.62);
  }, { parts, W: VW, H: total });
  fs.writeFileSync(path.join(__dirname, 'screens.jpg'), Buffer.from(jpg.split(',')[1], 'base64'));
  await sp.close();
  console.log((berr.length ? 'FAIL ' : 'ok   ') + 'board → screens.jpg (' + VW * 2 + '×' + total * 2 + ')' + (berr.length ? ' errors: ' + berr.join(' | ') : ''));
  if (berr.length) bad++;
  await b.close();
  console.log(bad ? bad + ' problem(s)' : 'all checks passed');
  process.exit(bad ? 1 : 0);
})();
