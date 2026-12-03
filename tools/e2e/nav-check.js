// Browser check of navigation (M3 step 3.1 tasks 2-3, Session 45): opens index.html from file:// at 1280x800 and 390x844 and
// checks the shell: a first visit lands on the welcome page; a new franchise lands on Home; every address opens its page
// (and the ones that can't open send you on); the tabs; Back returns to the page before; the popup stack (Escape and Back
// close the top popup only and stay on the page, a page change closes every popup, a choice that changes the page leaves no
// popup behind in the history); no console errors and no sideways scroll on any page.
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
const PAGES = ['home', 'manage', 'improve', 'finances', 'library', 'new'];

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
    for (const [from, to] of [['#/welcome', 'home'], ['#/nowhere', 'home'], ['#/', 'home']]) {
      await page.evaluate((h) => { location.hash = h; }, from);
      await expect(from, to);
    }

    // The tabs, and Back returns to the page before.
    for (const p of ['manage', 'library', 'finances', 'improve', 'home']) {
      await page.click('nav.tabs a[data-tab="' + p + '"]');
      await expect('tab ' + p, p);
      const cur = await page.getAttribute('nav.tabs a[aria-current="page"]', 'data-tab');
      if (cur !== p) bad('tab ' + p + ': the lit tab is ' + cur);
    }
    for (const p of ['improve', 'finances', 'library']) {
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
    // A confirmation on top of the menu: Escape closes it only, Back then the menu; Cancel closes only the confirmation.
    await page.click('[data-act="menu"]');
    await page.click('.popup [data-act="delete"]');
    await settle();
    if ((await at()).depth !== 2) bad('Delete did not open a confirmation on top of the menu');
    await page.screenshot({ path: path.join(outDir, 'nav-' + size.name + '-confirm.png') });
    await page.keyboard.press('Escape');
    await expect('Escape on the confirmation', 'home', 1);
    await page.goBack();
    await expect('Back after the confirmation', 'home', 0);
    await page.click('[data-act="menu"]');
    await page.click('.popup [data-act="delete"]');
    await settle();
    await page.click('.popup [data-act="no"]');
    await expect('Cancel on the confirmation', 'home', 1);
    await page.click('.popup [data-act="close-popup"]');
    await expect('× on the menu', 'home', 0);
    // The popups left no history behind: Back goes to the page before Home (the library, from the tabs above).
    await page.goBack();
    await expect('Back after the popups', 'library', 0);
    await page.click('nav.tabs a[data-tab="home"]');
    await expect('tab home', 'home');

    // A page change closes every popup.
    await page.click('[data-act="menu"]');
    await page.click('.popup [data-act="delete"]');
    await settle();
    await page.evaluate(() => { location.hash = '#/finances'; });
    await expect('a page change with two popups open', 'finances', 0);
    if (await page.$('.popup, .scrim')) bad('a popup is still in the page after the page changed');
    // A choice that changes the page: New franchise from ☰ lands on New with no popup, and Back returns to Finances.
    await page.click('[data-act="menu"]');
    await page.click('.popup [data-act="new"]');
    await expect('New franchise from ☰', 'new', 0);
    await page.goBack();
    await expect('Back from New franchise', 'finances', 0);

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
