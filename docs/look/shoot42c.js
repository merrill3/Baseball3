// Session 42c: screenshots one board (pennant or jersey index.html) from file:// and checks for console errors and
// sideways scroll inside each phone. Usage: node docs/look/shoot42c.js pennant|jersey OUT.jpg [scale]
const path = require('path');
const { chromium } = require('playwright');
(async () => {
  const which = process.argv[2], out = process.argv[3], scale = Number(process.argv[4] || 1);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1340, height: 1200 }, deviceScaleFactor: scale });
  const errs = []; p.on('console', (m) => { if (m.type() === 'error') errs.push(m.text()); }); p.on('pageerror', (e) => errs.push(e.message));
  await p.goto('file://' + path.join(__dirname, which, 'index.html'));
  await p.waitForTimeout(800);
  const wide = await p.evaluate(() => [...document.querySelectorAll('.phone .scr')].map((s) => s.scrollWidth - s.clientWidth));
  await p.screenshot({ path: out, fullPage: true, type: 'jpeg', quality: 82 });
  console.log(which, 'errors', errs.length ? errs : 'none', 'sideways', wide);
  await b.close();
})();
