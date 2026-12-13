const { chromium } = require('playwright');
const dir = '/home/user/Baseball3/docs/design/savant-mockups/';
const out = '/tmp/claude-0/s/137991233330/scratchpad/shots/';
const files = { m1: '1-percentile-bars.html', m2: '2-pitch-location.html', m3: '3-spin-split.html' };
const sizes = { desk: { width: 1280, height: 800 }, phone: { width: 390, height: 844 } };
(async () => {
  const b = await chromium.launch();
  for (const [k, f] of Object.entries(files)) for (const [s, vp] of Object.entries(sizes)) {
    const p = await b.newPage({ viewport: vp, deviceScaleFactor: s === 'phone' ? 2 : 1 });
    const errs = [], reqs = [];
    p.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') errs.push(m.type() + ': ' + m.text()); });
    p.on('pageerror', e => errs.push('pageerror: ' + e.message));
    p.on('request', r => { if (!r.url().startsWith('file:')) reqs.push(r.url()); });
    await p.goto('file://' + dir + f); await p.waitForTimeout(600);
    const m = await p.evaluate(() => ({ sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, sh: document.documentElement.scrollHeight,
      tiny: [...document.querySelectorAll('body *')].filter(e => e.childElementCount === 0 && e.textContent.trim() && e.offsetParent && parseFloat(getComputedStyle(e).fontSize) < 10.5).map(e => e.textContent.trim().slice(0,12) + '@' + getComputedStyle(e).fontSize).slice(0, 12) }));
    console.log(k, s, 'errors', errs.length, errs.slice(0,3), 'net', reqs.length, 'scrollW', m.sw, '/', m.cw, 'scrollH', m.sh, 'small text', m.tiny.length, m.tiny.slice(0,6).join(' '));
    await p.screenshot({ path: `${out}${k}-${s}.png`, fullPage: true });
    if (k === 'm2') for (const mode of ['heatmap', '3d']) { await p.click(`[data-mode="${mode}"]`); await p.waitForTimeout(800); await p.screenshot({ path: `${out}${k}-${s}-${mode}.png`, fullPage: true });
      const sw = await p.evaluate(() => document.documentElement.scrollWidth); console.log('  ', mode, 'scrollW', sw, errs.length); }
    if (k === 'm3') { await p.click('#btnLabToggle'); await p.waitForTimeout(200); const sw = await p.evaluate(() => document.documentElement.scrollWidth); console.log('   lab scrollW', sw); await p.screenshot({ path: `${out}${k}-${s}-lab.png`, fullPage: true }); }
    if (k === 'm1') { await p.click('.stat-item:nth-child(2) .stat-row'); await p.screenshot({ path: `${out}${k}-${s}-open.png`, fullPage: false }); }
    // grayscale check
    await p.emulateMedia({}); await p.addStyleTag({ content: 'html{filter:grayscale(1)}' }); await p.waitForTimeout(100);
    if (s === 'phone') await p.screenshot({ path: `${out}${k}-${s}-gray.png`, fullPage: false });
    await p.close();
  }
  await b.close();
})();
