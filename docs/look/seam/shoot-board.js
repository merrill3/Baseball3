// Session 42b: screenshots the whole proposal board (index.html) as one JPEG. Usage: node docs/look/seam/shoot-board.js docs/look/seam/screens.jpg
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 2000, height: 6700 }, deviceScaleFactor: 1 });
  const errs = []; p.on('console', (m) => { if (m.type() === 'error') errs.push(m.text()); }); p.on('pageerror', (e) => errs.push(e.message));
  await p.goto('file://' + require('path').join(__dirname, 'index.html'));
  await p.waitForTimeout(6000);
  await p.screenshot({ path: process.argv[2], fullPage: true, type: 'jpeg', quality: 70 });
  console.log('errors', errs);
  await b.close();
})();
