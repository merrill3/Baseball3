// Browser check of navigation (M3 step 3.1 tasks 2-3, Session 45): opens index.html from file:// at 1280x800 and 390x844 and
// checks the shell: a first visit lands on the welcome page; a new franchise lands on Home; every address opens its page
// (and the ones that can't open send you on); the tabs; Back returns to the page before; the popup stack (Escape and Back
// close the top popup only and stay on the page, a page change closes every popup, a choice that changes the page leaves no
// popup behind in the history); Settings' panels on the same stack (step 3.3 task 7); the Home style in Settings (step 3.1 task 9, Session 47: each style applied on a paper page
// and on Home without a reload, the page kept, the choice stored and kept after a reload, the skyline's sky choice); no
// console errors and no sideways scroll on any page.
// Usage: node tools/e2e/nav-check.js [outDir]
'use strict';
const path = require('path');
const fs = require('fs');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');

const ROOT = path.resolve(__dirname, '..', '..');
const outDir = path.resolve(process.argv[2] || path.join(__dirname, 'out'));
const SIZES = [{ name: 'desktop', width: 1280, height: 800 }, { name: 'phone', width: 390, height: 844 }];
const URL = pathToFileURL(path.join(ROOT, 'index.html')).href;
const PAGES = ['home', 'manage', 'office', 'library', 'new'];
// Each Home style's marks: its Home's root, and its header band's drawing on the paper pages.
const DRAWN = {
  skyline: { home: '.home .sk-home', band: 'svg.sk-mini' },
  seam: { home: '.home .poster', band: 'svg:not([class])' },
  pinstripes: { home: '.home .ps-home', band: 'svg.ps-band' },
  jersey: { home: '.home .jy-home', band: 'svg.jy-band' }
};

(async () => {
  fs.mkdirSync(outDir, { recursive: true });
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
    const at = () => page.evaluate(() => ({ hash: location.hash, page: (document.getElementById('view') || {}).dataset ? document.getElementById('view').dataset.page : null, depth: B3.popup.depth() }));
    const onPage = (name) => page.waitForFunction((n) => document.getElementById('view') && document.getElementById('view').dataset.page === n && location.hash === '#/' + n, name, { timeout: 15000 })
      .then(() => true, () => false);
    const overflow = () => page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth);
    const settle = () => page.waitForTimeout(250);
    // Settings (step 3.3 task 7): the gear opens the list; a row opens its panel on top.
    const saves = async () => { await page.click('[data-act="menu"]'); await page.click('.settings [data-act="saves"]'); };
    const panel = async (act) => { await page.click('[data-act="menu"]'); await page.click('.settings [data-act="' + act + '"]'); };
    const expect = async (what, name, depth) => {
      if (!(await onPage(name))) { bad(what + ': expected #/' + name + ', at ' + JSON.stringify(await at())); return; }
      await settle();
      const a = await at();
      if (depth !== undefined && a.depth !== depth) bad(what + ': ' + a.depth + ' popups open, expected ' + depth);
    };

    // A first visit: the welcome page, no tabs; an address that needs a franchise sends you there.
    await page.goto(URL);
    await expect('first visit', 'welcome');
    if (await page.isVisible('nav.tabs')) bad('the tabs show with no franchise');
    await page.screenshot({ path: path.join(outDir, 'nav-' + size.name + '-welcome.png') });
    await page.evaluate(() => { location.hash = '#/manage'; });
    await expect('#/manage with no franchise', 'welcome');

    // A new franchise lands on Home.
    await page.click('[data-act="start-new"]');
    await expect('Start a new franchise', 'new');
    await page.click('.team-btn >> nth=7');
    const team = await page.textContent('.team-btn >> nth=7');
    await page.click('[data-act="start"]');
    await expect('start', 'home');
    const brand = await page.textContent('.brand-team');
    if (!team.replace(/\s+/g, '').startsWith(brand.replace(/\s+/g, '').slice(0, 6))) bad('top bar shows "' + brand + '" for ' + team);
    if (!(await page.isVisible('nav.tabs'))) bad('no tabs with a franchise');

    // Every address opens its page; the ones that can't open send you on.
    for (const p of PAGES) {
      await page.evaluate((n) => { location.hash = '#/' + n; }, p);
      await expect('#/' + p, p, 0);
      if (!(await page.$('#view h1'))) bad('#/' + p + ' has no heading');
      if (await overflow()) bad('#/' + p + ' scrolls sideways');
      await page.screenshot({ path: path.join(outDir, 'nav-' + size.name + '-' + p + '.png') });
    }
    // The Front Office's addresses (step 3.3 task 10) and the old Improve Team and Finances addresses sent on to them.
    const subs = ['#/office/trades', '#/office/free-agency', '#/office/draft', '#/office/development', '#/office/finances',
      '#/office/finances/contracts', '#/office/finances/league'];
    const old = [['#/improve', '#/office'], ['#/finances', '#/office/finances'], ['#/finances/league', '#/office/finances/league']];
    for (const [from, to] of subs.map((x) => [x, x]).concat(old)) {
      await page.evaluate((h) => { location.hash = h; }, from);
      const ok = await page.waitForFunction((t) => location.hash === t && document.getElementById('view').dataset.page === 'office', to, { timeout: 15000 }).then(() => true, () => false);
      if (!ok) { bad(from + ': expected ' + to + ', at ' + JSON.stringify(await at())); continue; }
      await settle();
      if (!(await page.$('#view h1'))) bad(from + ' has no heading');
      if (await overflow()) bad(from + ' scrolls sideways');
      const lit = await page.evaluate(() => [(document.querySelector('nav.tabs a[aria-current="page"]') || {}).dataset, (document.querySelector('.fo-bar [aria-current="page"]') || {}).textContent]);
      if (!lit[0] || lit[0].tab !== 'office') bad(from + ': the Front Office tab is not lit');
      if (!lit[1]) bad(from + ': no page lit in the Front Office\'s bar');
      if (to.startsWith('#/office/finances') && !(await page.$('.fo-switch [aria-current="page"]'))) bad(from + ': Finances\' switch has no view lit');
      await page.screenshot({ path: path.join(outDir, 'nav-' + size.name + '-' + to.slice(2).replace(/\//g, '-') + '.png') });
    }
    const tabs = await page.evaluate(() => [...document.querySelectorAll('nav.tabs a')].map((a) => a.dataset.tab + ':' + a.textContent.trim()));
    if (tabs.length !== 4 || !tabs.some((x) => x.startsWith('office:') && /Office/.test(x))) bad('the tabs are ' + tabs.join(', '));
    // Back goes past an old address (it was replaced): from #/office/finances/league (sent on from #/finances/league) to the page before.
    await page.goBack();
    if (!(await page.waitForFunction(() => location.hash === '#/office/finances', null, { timeout: 15000 }).then(() => true, () => false))) bad('Back after an old address: at ' + JSON.stringify(await at()));
    for (const [from, to] of [['#/welcome', 'home'], ['#/nowhere', 'home'], ['#/', 'home']]) {
      await page.evaluate((h) => { location.hash = h; }, from);
      await expect(from, to);
    }

    // The tabs, and Back returns to the page before.
    for (const p of ['manage', 'library', 'office', 'home']) {
      await page.click('nav.tabs a[data-tab="' + p + '"]');
      await expect('tab ' + p, p);
      const cur = await page.getAttribute('nav.tabs a[aria-current="page"]', 'data-tab');
      if (cur !== p) bad('tab ' + p + ': the lit tab is ' + cur);
    }
    for (const p of ['office', 'library']) {
      await page.goBack();
      await expect('Back to ' + p, p);
    }
    await page.click('nav.tabs a[data-tab="home"]');
    await expect('tab home', 'home');

    // The popup stack. Escape closes the menu and stays on Home.
    await page.click('[data-act="menu"]');
    await settle();
    if ((await at()).depth !== 1) bad('☰ did not open the menu');
    await page.screenshot({ path: path.join(outDir, 'nav-' + size.name + '-menu.png') });
    await page.keyboard.press('Escape');
    await expect('Escape', 'home', 0);
    // Back closes the menu and stays on Home.
    await page.click('[data-act="menu"]');
    await settle();
    await page.goBack();
    await expect('Back with the menu open', 'home', 0);
    // A confirmation on top of Settings' Saves panel: Escape closes it only, Back then the panel, then the list; Cancel closes
    // only the confirmation.
    await saves();
    await page.click('.popup-panel [data-act="delete"]');
    await settle();
    if ((await at()).depth !== 3) bad('Delete did not open a confirmation on top of the Saves panel');
    await page.screenshot({ path: path.join(outDir, 'nav-' + size.name + '-confirm.png') });
    await page.keyboard.press('Escape');
    await expect('Escape on the confirmation', 'home', 2);
    await page.goBack();
    await expect('Back after the confirmation', 'home', 1);
    await page.goBack();
    await expect('Back after the panel', 'home', 0);
    await saves();
    await page.click('.popup-panel [data-act="delete"]');
    await settle();
    await page.click('.popup [data-act="no"]');
    await expect('Cancel on the confirmation', 'home', 2);
    await page.click('.popup-panel [data-act="back"]');
    await expect('‹ on the panel', 'home', 1);
    await page.click('.popup [data-act="close-popup"]');
    await expect('× on the menu', 'home', 0);
    // The popups left no history behind: Back goes to the page before Home (the library, from the tabs above).
    await page.goBack();
    await expect('Back after the popups', 'library', 0);
    await page.click('nav.tabs a[data-tab="home"]');
    await expect('tab home', 'home');

    // A page change closes every popup.
    await saves();
    await page.click('.popup-panel [data-act="delete"]');
    await settle();
    await page.evaluate(() => { location.hash = '#/office'; });
    await expect('a page change with three popups open', 'office', 0);
    if (await page.$('.popup, .scrim')) bad('a popup is still in the page after the page changed');
    // A choice that changes the page: New franchise from ☰ lands on New with no popup, and Back returns to the Front Office.
    await page.click('[data-act="menu"]');
    await page.click('.popup [data-act="new"]');
    await expect('New franchise from ☰', 'new', 0);
    await page.goBack();
    await expect('Back from New franchise', 'office', 0);

    // Home style (step 3.1 task 9): a pick in Settings restyles the page on screen without a reload, keeps the page and is
    // stored; the skyline is the default and its sky has a choice of its own.
    const styleNow = () => page.evaluate(() => ({ name: B3.look.style().name, body: document.body.className, stored: localStorage.getItem('baseball3.homeStyle'),
      mark: window.__navMark === 1 }));
    await page.evaluate(() => { window.__navMark = 1; }); // a reload would drop it
    const names = await page.evaluate(() => B3.look.styles().map((x) => x.name));
    if (names[0] !== 'skyline' || (await styleNow()).name !== 'skyline') bad('the skyline is not the default Home style');
    if (names.length < 2) bad('only ' + names.length + ' Home style registered');
    for (const where of ['office', 'home']) {
      await page.click('nav.tabs a[data-tab="' + where + '"]');
      await expect('tab ' + where, where, 0);
      for (const n of names.slice(1).concat(names[0])) { // to each other style, then back to the default
        await panel('style');
        await page.click('.popup-panel [data-act="style-' + n + '"]');
        await settle();
        const st = await styleNow();
        if (st.name !== n || !st.body.split(' ').includes('home-' + n) || st.stored !== n) bad('Home style ' + n + ' on ' + where + ': ' + JSON.stringify(st));
        if (!st.mark) bad('Home style ' + n + ' reloaded the page');
        if (!(await page.$('.popup [data-act="style-' + n + '"][aria-checked="true"]'))) bad('Settings does not mark ' + n + ' as the Home style');
        if (n === 'skyline') {
          // The sky's own choice, shown only under the skyline: first pitch, then your clock again.
          for (const m of ['pitch', 'clock']) {
            await page.click('.popup [data-act="setting-' + m + '"]');
            const got = await page.evaluate(() => [B3.skyline.mode(), localStorage.getItem('baseball3.skylineSky')]);
            if (got[0] !== m || got[1] !== m) bad('the sky follows ' + m + ': got ' + got.join(', '));
          }
        } else if (await page.$('.popup [data-act="setting-pitch"]')) bad('the sky\'s choice shows under ' + n);
        await page.keyboard.press('Escape');
        await page.keyboard.press('Escape');
        await expect('Home style ' + n + ' on ' + where, where, 0);
        const drawn = await page.evaluate((x) => !!document.querySelector(x.home ? x.m.home : '.band:not([hidden]) ' + x.m.band),
          { m: DRAWN[n] || { home: '#none', band: '#none' }, home: where === 'home' });
        if (!drawn) bad('Home style ' + n + ': ' + where + ' is not drawn in it');
        if (await overflow()) bad('Home style ' + n + ': ' + where + ' scrolls sideways');
        await page.screenshot({ path: path.join(outDir, 'nav-' + size.name + '-style-' + n + '-' + where + '.png') });
      }
    }
    // The skyline's own choice shows only after the skyline is pressed (the owner's request, Session 48); the season graph's
    // choice (games over .500, run margin or wins and losses) is stored and kept.
    await panel('style');
    if (await page.$('.popup [data-act="setting-pitch"]')) bad('the sky\'s choice shows before the skyline is pressed');
    await page.click('.popup [data-act="style-skyline"]');
    if (!(await page.$('.popup [data-act="setting-pitch"]'))) bad('the sky\'s choice does not show after the skyline is pressed');
    await page.click('.popup-panel [data-act="back"]');
    await page.click('.settings [data-act="graph"]');
    for (const g of ['wl', 'runs', 'over']) {
      await page.click('.popup [data-act="graph-' + g + '"]');
      const got = await page.evaluate(() => [B3.look.graph(), localStorage.getItem('baseball3.graph')]);
      if (got[0] !== g || got[1] !== g) bad('the season graph ' + g + ': got ' + got.join(', '));
    }
    await page.keyboard.press('Escape');
    await page.keyboard.press('Escape');
    // The choice outlives a reload.
    await panel('style');
    await page.click('.popup [data-act="style-' + names[1] + '"]');
    await page.keyboard.press('Escape');
    await page.keyboard.press('Escape');
    // The popups' history steps finish first: a reload while one is under way can be aborted (Session 60, seen once).
    await page.waitForFunction(() => B3.popup.depth() === 0 && !(history.state && history.state.b3popup), null, { timeout: 15000 });
    await page.reload();
    await expect('reload', 'home', 0);
    const kept = await styleNow();
    if (kept.name !== names[1] || !(await page.$('.home .poster'))) bad('after a reload the Home style is ' + kept.name);
    await panel('style');
    await page.click('.popup [data-act="style-' + names[0] + '"]');
    await page.keyboard.press('Escape');
    await page.keyboard.press('Escape');
    await expect('back to ' + names[0], 'home', 0);

    if (await overflow()) bad('page scrolls sideways at the end');
    for (const e of errors) bad('console error: ' + e);
    console.log(size.name + ' ' + size.width + 'x' + size.height + ': ' + errors.length + ' console errors');
    await ctx.close();
  }
  await browser.close();
  if (problems.length) {
    console.log('\nFAIL\n' + problems.join('\n'));
    process.exit(1);
  }
  console.log('nav check passed (screenshots in ' + outDir + ')');
})().catch((e) => { console.error(e); process.exit(1); });
