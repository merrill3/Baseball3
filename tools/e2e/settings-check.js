// Browser check of Settings (M3 step 3.3 tasks 7-9): opens index.html from file:// at 1280x800 and 390x844, in light and in
// dark, before a franchise and with one, and checks: the drawer's list (its four groups' rows, later features' rows hidden);
// every panel opens (sliding in from the right) and closes by ‹, Escape and Back, sliding out, the list kept and the focus
// back on its row; the Light and dark panel (the scheme's class on <html>, B3.look.scheme(), stored; Less motion's class);
// the rows to pages (New franchise, How to play, Words and numbers); How to play's addresses (#/how-to-play and each
// #/how-to-play/<chapter>, with and without a franchise, the crumb "Settings ›" opening Settings); no sideways scroll and no
// console errors. It saves screenshots of the drawer and the panels in docs/look/settings/built/ (or outDir).
// Usage: node tools/e2e/settings-check.js [outDir]   (about 1-2 minutes)
'use strict';
const path = require('path');
const fs = require('fs');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');

const ROOT = path.resolve(__dirname, '..', '..');
const outDir = path.resolve(process.argv[2] || path.join(__dirname, 'out', 'settings'));
const SIZES = [{ name: 'desktop', width: 1280, height: 800 }, { name: 'phone', width: 390, height: 844 }];
const URL = pathToFileURL(path.join(ROOT, 'index.html')).href;
const PANELS = ['saves', 'style', 'graph', 'screen', 'about'];
const ROWS = ['saves', 'new', 'style', 'graph', 'screen', 'howto', 'reference', 'about'];
const HIDDEN = ['team', 'difficulty', 'gameview', 'quick'];
const CLOSERS = ['back-button', 'escape', 'history'];

(async () => {
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await chromium.launch();
  const problems = [];
  for (const scheme of ['light', 'dark']) {
    for (const size of SIZES) {
      const tag = scheme + '-' + size.name;
      const ctx = await browser.newContext({ viewport: { width: size.width, height: size.height }, colorScheme: scheme, deviceScaleFactor: 1 });
      const page = await ctx.newPage();
      const errors = [];
      page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
      page.on('pageerror', (e) => errors.push(String(e)));
      page.on('dialog', (d) => { errors.push('a browser dialog opened: ' + d.message()); d.dismiss(); });
      const bad = (m) => problems.push(tag + ': ' + m);
      const depth = () => page.evaluate(() => B3.popup.depth());
      const overflow = () => page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth);
      const view = () => page.evaluate(() => ({ page: document.getElementById('view').dataset.page, hash: location.hash }));
      const settle = (ms) => page.waitForTimeout(ms || 300);
      const shot = (name) => page.screenshot({ path: path.join(outDir, tag + '-' + name + '.jpg'), type: 'jpeg', quality: 78 });

      const openList = async () => {
        await page.click('[data-act="menu"]');
        await settle(250);
        if ((await depth()) !== 1) bad('the gear did not open Settings');
        const box = await page.evaluate(() => { const r = document.querySelector('.popup.settings').getBoundingClientRect(); return { w: r.width, x: r.left, h: r.height }; });
        const wantW = size.width >= 760 ? 420 : size.width;
        if (Math.abs(box.w - wantW) > 1 || box.x !== 0) bad('the drawer is ' + box.w + ' px wide at ' + box.x + ' (want ' + wantW + ' at 0)');
      };
      // Opens a panel and closes it by one of the three ways; checks the slide in and out and the focus back on the row.
      const panel = async (act, closer, shotName) => {
        await page.click('.settings > .popup-body [data-act="' + act + '"]');
        const anim = await page.evaluate(() => { const p = document.querySelector('.settings .popup-panel'); return p ? getComputedStyle(p).animationName : null; });
        if (anim === null) { bad('the ' + act + ' panel did not open'); return; }
        if (anim !== 'set-in') bad('the ' + act + ' panel does not slide in (animation ' + anim + ')');
        await settle(320);
        if ((await depth()) !== 2) bad('the ' + act + ' panel: ' + (await depth()) + ' popups open, want 2');
        const p = await page.evaluate(() => {
          const el = document.querySelector('.settings .popup-panel'), d = el.closest('.popup.settings').getBoundingClientRect(), r = el.getBoundingClientRect();
          return { panel: el.dataset.panel, fits: Math.abs(r.left - d.left) < 1 && Math.abs(r.width - d.width) < 1, back: !!el.querySelector('[data-act="back"]'),
            wide: el.querySelector('.popup-body').scrollWidth > el.querySelector('.popup-body').clientWidth + 1 };
        });
        if (p.panel !== act) bad('the panel shown is ' + p.panel + ', want ' + act);
        if (!p.fits) bad('the ' + act + ' panel does not fill the drawer');
        if (!p.back) bad('the ' + act + ' panel has no ‹');
        if (p.wide) bad('the ' + act + ' panel scrolls sideways');
        if (shotName) await shot(shotName);
        if (closer === 'back-button') await page.click('.settings .popup-panel [data-act="back"]');
        else if (closer === 'escape') await page.keyboard.press('Escape');
        else await page.goBack();
        await settle(60);
        const out = await page.evaluate(() => { const el = document.querySelector('.settings .popup-panel'); return el ? el.classList.contains('popup-out') : 'gone'; });
        if (out !== true) bad('the ' + act + ' panel did not slide out by ' + closer + ' (' + out + ')');
        await settle(320);
        const after = await page.evaluate(() => ({ depth: B3.popup.depth(), left: !!document.querySelector('.settings .popup-panel'), focus: document.activeElement && document.activeElement.dataset.act }));
        if (after.depth !== 1) bad(closer + ' on the ' + act + ' panel left ' + after.depth + ' popups open, want 1');
        if (after.left) bad('the ' + act + ' panel is still in the page after ' + closer);
        if (after.focus !== act) bad('after ' + closer + ' the focus is on ' + after.focus + ', not the ' + act + ' row');
      };
      const listRows = async (want, hidden) => {
        const acts = await page.evaluate(() => [...document.querySelectorAll('.settings > .popup-body .set-row')].map((b) => b.dataset.act));
        for (const a of want) if (!acts.includes(a)) bad('the list has no ' + a + ' row');
        for (const a of hidden) if (acts.includes(a)) bad('the list shows ' + a + ' (a later feature)');
        const heads = await page.evaluate(() => [...document.querySelectorAll('.settings > .popup-body .set-head')].map((x) => x.textContent));
        if (heads.join('|') !== 'Your franchise|Look|Help') bad('the groups are ' + heads.join(', '));
      };

      // ---- Before a franchise: the welcome page's gear ----
      await page.goto(URL);
      await page.waitForSelector('.welcome');
      await openList();
      await listRows(ROWS, HIDDEN);
      await shot('none-list');
      let i = 0;
      for (const act of PANELS) await panel(act, CLOSERS[i++ % 3], act === 'saves' ? 'none-saves' : null);
      await page.click('.settings > .popup-body [data-act="saves"]');
      await settle();
      const saves0 = await page.evaluate(() => [...document.querySelectorAll('.popup-panel .set-row')].map((b) => b.dataset.act));
      if (saves0.includes('export') || saves0.includes('delete')) bad('Export or Delete shows before a franchise');
      if (!saves0.includes('import')) bad('no Import before a franchise');
      await page.keyboard.press('Escape');
      await settle();
      if (await overflow()) bad('the welcome page scrolls sideways with Settings open');
      await page.keyboard.press('Escape');
      await settle();
      if ((await depth()) !== 0) bad('Escape did not close Settings');

      // How to play before a franchise: the list, a chapter, the crumb.
      const chapters = await page.evaluate(() => B3.settings.CHAPTERS.map((c) => c[0]));
      const howto = async (when) => {
        await page.evaluate(() => { location.hash = '#/how-to-play'; });
        await settle();
        let v = await view();
        if (v.page !== 'how-to-play' || v.hash !== '#/how-to-play') bad(when + ': #/how-to-play opened ' + JSON.stringify(v));
        const info = await page.evaluate(() => ({ crumb: (document.querySelector('.page-head .crumb') || {}).textContent, n: document.querySelectorAll('.howto-ch').length,
          title: (document.querySelector('.page-title') || {}).textContent }));
        if (info.crumb !== 'Settings ›') bad(when + ': the crumb reads ' + info.crumb);
        if (info.n !== chapters.length || info.title !== 'How to play') bad(when + ': How to play shows ' + JSON.stringify(info));
        if (await overflow()) bad(when + ': How to play scrolls sideways');
        for (const k of chapters) {
          await page.click('.howto-ch[data-chapter="' + k + '"] a');
          await settle(120);
          v = await view();
          const open = await page.evaluate(() => [...document.querySelectorAll('.howto-ch.is-open')].map((x) => x.dataset.chapter));
          if (v.hash !== '#/how-to-play/' + k || v.page !== 'how-to-play' || open.join() !== k) bad(when + ': chapter ' + k + ' opened ' + JSON.stringify(v) + ' ' + open);
          if (await overflow()) bad(when + ': chapter ' + k + ' scrolls sideways');
        }
        await shot((when === 'before a franchise' ? 'none' : 'franchise') + '-howto');
        await page.goBack();
        await settle(150);
        v = await view();
        if (v.hash !== '#/how-to-play/' + chapters[chapters.length - 2]) bad(when + ': Back from a chapter went to ' + v.hash);
        await page.click('[data-act="crumb-settings"]');
        await settle();
        if ((await depth()) !== 1 || !(await page.$('.popup.settings'))) bad(when + ': the crumb did not open Settings');
        await page.keyboard.press('Escape');
        await settle();
      };
      await howto('before a franchise');
      // Words and numbers goes to the Library's Reference, which opens without a franchise.
      await openList();
      await page.click('.settings [data-act="reference"]');
      await settle(400);
      let v = await view();
      if (v.hash !== '#/library/reference' || (await depth()) !== 0) bad('Words and numbers opened ' + JSON.stringify(v) + ' with ' + (await depth()) + ' popups');

      // ---- With a franchise ----
      await page.evaluate(() => B3.franchise.start('NYB', { seed: 'settings-check' }).then(() => B3.router.go('#/home', { replace: true })));
      await page.waitForFunction(() => !B3.franchise.busy() && document.querySelector('.home') && B3.popup.depth() === 0, null, { timeout: 60000 });
      await page.evaluate(() => B3.franchise.sim(40));
      await page.waitForFunction(() => !B3.franchise.busy() && document.querySelector('.home'), null, { timeout: 120000 });
      await settle(400);
      await openList();
      await listRows(ROWS, HIDDEN);
      await shot('list');
      i = 0;
      for (const act of PANELS) for (const closer of CLOSERS) await panel(act, closer, closer === 'escape' ? act : null);
      // The saves' actions are in the Saves panel under their old names.
      await page.click('.settings > .popup-body [data-act="saves"]');
      await settle();
      const saves1 = await page.evaluate(() => [...document.querySelectorAll('.popup-panel .set-row')].map((b) => b.dataset.act));
      for (const a of ['export', 'import', 'restore', 'delete']) if (!saves1.includes(a)) bad('the Saves panel has no ' + a);
      await page.keyboard.press('Escape');
      await settle();

      // Light and dark: each choice sets <html>'s class, B3.look.scheme(), the stored value and the list's value line.
      const other = scheme === 'light' ? 'dark' : 'light';
      await page.click('.settings > .popup-body [data-act="screen"]');
      await settle();
      for (const [pick, want] of [[other, other], [scheme, scheme], ['device', scheme]]) {
        await page.click('.popup-panel [data-act="scheme-' + pick + '"]');
        await settle(80);
        const got = await page.evaluate(() => ({ cls: document.documentElement.className, sc: B3.look.scheme(), stored: localStorage.getItem('baseball3.scheme'),
          paper: getComputedStyle(document.documentElement).getPropertyValue('--paper').trim(), checked: (document.querySelector('.popup-panel [data-act^="scheme-"][aria-checked="true"]') || {}).dataset }));
        const wantPaper = want === 'dark' ? '#131518' : '#f5f3ee';
        if (got.sc !== want || got.stored !== pick || got.paper !== wantPaper || !got.checked || got.checked.act !== 'scheme-' + pick) bad('Light and dark ' + pick + ': ' + JSON.stringify(got));
        if (pick !== 'device' && !got.cls.split(' ').includes('scheme-' + pick)) bad('Light and dark ' + pick + ': no class on <html> (' + got.cls + ')');
        if (pick === 'device' && /scheme-/.test(got.cls)) bad('Follow the device left a class on <html> (' + got.cls + ')');
        if (pick === other) await shot('screen-forced-' + other);
      }
      await page.click('.popup-panel [data-act="motion-less"]');
      if (!(await page.evaluate(() => document.documentElement.classList.contains('motion-less') && B3.look.calm() && localStorage.getItem('baseball3.motion') === 'less'))) bad('Less motion did not take');
      await page.click('.popup-panel [data-act="back"]');
      await settle(80);
      if (await page.$('.settings .popup-panel')) bad('with Less motion the panel did not close at once');
      const line = await page.textContent('.settings [data-act="screen"] .set-value');
      if (line !== 'Follow the device · Less motion') bad('the Light and dark row reads ' + line);
      await page.click('.settings > .popup-body [data-act="screen"]');
      await settle(80);
      await page.click('.popup-panel [data-act="motion-device"]');
      if (await page.evaluate(() => document.documentElement.classList.contains('motion-less'))) bad('Follow the device kept Less motion');
      await page.keyboard.press('Escape');
      await settle();

      // Home style and Season graph change the page behind and the list's lines.
      await page.click('.settings > .popup-body [data-act="style"]');
      await settle();
      await page.click('.popup-panel [data-act="style-seam"]');
      await settle(150);
      if (!(await page.evaluate(() => B3.look.style().name === 'seam' && !!document.querySelector('.home .poster')))) bad('Home style: the seam did not draw Home');
      if (size.width >= 760) await shot('style-picked');
      await page.click('.popup-panel [data-act="style-skyline"]');
      await settle(150);
      if (!(await page.$('.popup-panel [data-act="setting-pitch"]'))) bad('the sky\'s choice does not show after the skyline is pressed');
      await page.keyboard.press('Escape');
      await settle();
      if ((await page.textContent('.settings [data-act="style"] .set-value')) !== 'The skyline') bad('the Home style row does not follow the pick');
      await page.click('.settings > .popup-body [data-act="graph"]');
      await settle();
      await page.click('.popup-panel [data-act="graph-runs"]');
      if ((await page.evaluate(() => B3.look.graph())) !== 'runs') bad('the season graph did not change');
      await page.goBack();
      await settle();
      if ((await page.textContent('.settings [data-act="graph"] .set-value')) !== 'Run margin') bad('the Season graph row does not follow the pick');
      await page.click('.settings > .popup-body [data-act="graph"]');
      await page.click('.popup-panel [data-act="graph-over"]');
      await page.keyboard.press('Escape');
      await settle();
      // Back with the list open closes Settings and stays on Home.
      await page.goBack();
      await settle();
      v = await view();
      if ((await depth()) !== 0 || v.page !== 'home') bad('Back on the list: ' + JSON.stringify(v) + ', ' + (await depth()) + ' popups');
      if (await overflow()) bad('Home scrolls sideways after Settings');

      // How to play with a franchise, and New franchise from the list.
      await howto('with a franchise');
      await openList();
      await page.click('.settings [data-act="howto"]');
      await settle(400);
      v = await view();
      if (v.hash !== '#/how-to-play' || (await depth()) !== 0) bad('How to play\'s row opened ' + JSON.stringify(v));
      await openList();
      await page.click('.settings [data-act="new"]');
      await settle(400);
      v = await view();
      if (v.page !== 'new' || (await depth()) !== 0) bad('New franchise\'s row opened ' + JSON.stringify(v));

      for (const e of errors) bad('console error: ' + e);
      console.log(tag + ' ' + size.width + 'x' + size.height + ': ' + errors.length + ' console errors');
      await ctx.close();
    }
  }
  await browser.close();
  if (problems.length) {
    console.log('\nFAIL\n' + problems.join('\n'));
    process.exit(1);
  }
  console.log('settings check passed (screenshots in ' + outDir + ')');
})().catch((e) => { console.error(e); process.exit(1); });
