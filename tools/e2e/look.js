// A quick look at Library pages (M3 step 3.2, Session 57): loads the Library sample's season (docs/look/library/data.js: seed 1,
// the New York Bodegas 53-37 on July 4, 2027, remade in R2.0b) into the game from file://, then opens each address and screenshots it, printing
// the page, its h1, sideways scroll and any console errors. Checks nothing by itself.
// Usage: node tools/e2e/look.js '#/library' '#/library/standings' [--phone|--desk] [--dark] [--full] [--out=dir]
const path = require('path'), fs = require('fs'), { pathToFileURL } = require('url'), { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '..', '..');
const outArg = process.argv.find((a) => a.startsWith('--out='));
const OUT = path.resolve(outArg ? outArg.slice(6) : path.join(__dirname, 'out'));
fs.mkdirSync(OUT, { recursive: true });
const src = fs.readFileSync(path.join(ROOT, 'docs/look/library/data.js'), 'utf8');
const gz = /gz: "([^"]+)"/.exec(src)[1];
const addrs = process.argv.slice(2).filter((a) => a[0] === '#');
const sizes = process.argv.includes('--phone') ? [[390, 844]] : process.argv.includes('--desk') ? [[1280, 800]] : [[1280, 800], [390, 844]];
const dark = process.argv.includes('--dark');
(async () => {
  const b = await chromium.launch();
  for (const [w, hh] of sizes) {
    const ctx = await b.newContext({ viewport: { width: w, height: hh }, colorScheme: dark ? 'dark' : 'light' });
    const p = await ctx.newPage();
    const errs = [];
    p.on('console', (m) => { if (m.type() === 'error') errs.push(m.text()); });
    p.on('pageerror', (e) => errs.push(String(e)));
    await p.goto(pathToFileURL(path.join(ROOT, 'index.html')).href);
    await p.waitForFunction(() => window.B3 && B3.router && B3.router.route());
    await p.evaluate(async (gz) => {
      const bytes = Uint8Array.from(atob(gz), (c) => c.charCodeAt(0));
      const x = await B3.franchise.readImport(new Blob([bytes]));
      await B3.franchise.useImport(x.save);
    }, gz);
    for (const a of addrs) {
      const t0 = Date.now();
      await p.evaluate((a) => { location.hash = a; }, a);
      await p.waitForTimeout(400);
      const info = await p.evaluate(() => ({ page: document.getElementById('view').dataset.page, h1: (document.querySelector('h1') || {}).textContent, over: document.documentElement.scrollWidth > innerWidth }));
      const name = a.replace(/[#\/]+/g, '_') + '-' + w + (dark ? '-dark' : '') + '.png';
      await p.screenshot({ path: path.join(OUT, name), fullPage: process.argv.includes('--full') });
      console.log(w, a, JSON.stringify(info), (Date.now() - t0) + 'ms', name);
    }
    if (errs.length) console.log('ERRORS', errs);
    await ctx.close();
  }
  await b.close();
})();
