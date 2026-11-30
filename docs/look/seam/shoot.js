// Session 42b: screenshots of the seam's mockups (Playwright, from file://). Checks console errors and sideways scroll.
// Usage: node docs/look/seam/shoot.js OUTDIR [name=query@WxH ...]   (no shots listed: the standard set below)
'use strict';
const path = require('path');
const { chromium } = require('playwright');
const out = process.argv[2] || '.';
const page0 = 'file://' + path.join(__dirname, 'home.html');
const SET = process.argv.slice(3).length ? process.argv.slice(3) : [
  'phone=@390x844', 'desk=@1280x800'];
(async () => {
  const b = await chromium.launch();
  let bad = 0;
  for (const s of SET) {
    const name = s.slice(0, s.indexOf('=')), rest = s.slice(s.indexOf('=') + 1); const [q, size] = rest.split('@'); const [w, h] = size.split('x').map(Number);
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    const errs = [];
    p.on('console', (m) => { if (m.type() === 'error') errs.push(m.text()); });
    p.on('pageerror', (e) => errs.push(e.message));
    await p.goto(page0 + (q ? '?' + q : ''));
    await p.waitForTimeout(700);
    const sx = await p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    await p.screenshot({ path: path.join(out, name + '.png'), fullPage: s.includes('full') });
    if (errs.length || sx > 0) { bad++; console.log(name, 'ERRORS', errs, 'sideways', sx); } else console.log(name, 'ok');
    await p.close();
  }
  await b.close();
  process.exit(bad ? 1 : 0);
})();
