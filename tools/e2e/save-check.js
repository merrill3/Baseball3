// Browser check of saving (M2 step 2.4, Session 40; moved to M3's pages in step 3.1 task 4, Session 45): opens index.html from
// file:// at desktop and phone sizes: a new franchise from the welcome page, sims from Home, reload (the autosave), Export
// from ☰ (a gzip file that reads back), Delete and Restore backup, Import (with the overwrite question in a popup), the
// refusals' plain messages (a team's color with markup among them), Back after Restore from Settings (the M3 review), no
// console errors, no sideways scroll. At desktop size it also sims to the end of the season and reports the save's size.
// Usage: node tools/e2e/save-check.js [--quick] [outDir]   (--quick skips the full season)
'use strict';
const path = require('path');
const fs = require('fs');
const zlib = require('zlib');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');

const ROOT = path.resolve(__dirname, '..', '..');
const argv = process.argv.slice(2);
const quick = argv.includes('--quick');
const outDir = path.resolve(argv.find((a) => !a.startsWith('--')) || path.join(__dirname, 'out'));
const SIZES = [{ name: 'desktop', width: 1280, height: 800, full: !quick }, { name: 'phone', width: 390, height: 844, full: false }];
const URL = pathToFileURL(path.join(ROOT, 'index.html')).href;

(async () => {
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await chromium.launch();
  const problems = [];
  const sizes = {};
  for (const size of SIZES) {
    const ctx = await browser.newContext({ viewport: { width: size.width, height: size.height }, acceptDownloads: true });
    const page = await ctx.newPage();
    const errors = [];
    page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
    page.on('pageerror', (e) => errors.push(String(e)));
    page.on('dialog', (d) => { errors.push('a browser dialog opened: ' + d.message()); d.accept(); });
    const bad = (m) => problems.push(size.name + ': ' + m);
    // Home's status: the top bar's team, and the record and date Home shows (every Home style's .home carries them).
    const status = () => page.evaluate(() => {
      const h = document.querySelector('.home');
      return h && h.dataset.date ? document.querySelector('.brand-team').textContent + ' ' + h.dataset.record + ' | ' + h.dataset.date : null;
    });
    const msg = () => page.evaluate(() => { const m = document.querySelector('.msg'); return m && !m.hidden ? m.textContent : ''; });
    const day = () => page.evaluate(() => { const h = document.querySelector('.home'); return h ? +h.dataset.day : null; });
    const idle = (timeout) => page.waitForFunction(() => !B3.franchise.busy() && document.querySelector('.home') && B3.popup.depth() === 0, null, { timeout: timeout || 300000 });
    const welcome = () => page.waitForSelector('.welcome', { timeout: 30000 });
    const overflow = () => page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth);
    // A save action: Settings (⚙), its Saves panel (step 3.3 task 7), then the action.
    const menu = async (act) => {
      await page.click('[data-act="menu"]');
      await page.click('.settings [data-act="saves"]');
      await page.click('.popup-panel [data-act="' + act + '"]');
    };
    const yes = () => page.click('.popup [data-act="yes"]');

    await page.goto(URL);
    await welcome();
    if (await page.evaluate(() => B3.store.kind) !== 'indexeddb') bad('IndexedDB is not used from file://');
    await page.click('[data-act="start-new"]');
    await page.click('.team-btn >> nth=4');
    const team = (await page.getAttribute('.team-btn >> nth=4', 'data-team'));
    const full = await page.evaluate((id) => B3.teams.byId(id).full, team);
    await page.click('[data-act="start"]');
    await idle();
    if (!/started and saved/.test(await msg())) bad('start: message "' + (await msg()) + '"');
    if (!(await status()).startsWith(full)) bad('start: status "' + (await status()) + '"');
    await page.click('[data-act="sim-week"]');
    await idle();
    const afterWeek = await status();
    if ((await day()) !== 7) bad('sim a week: on day ' + (await day()) + ', status "' + afterWeek + '"');
    await page.screenshot({ path: path.join(outDir, 'save-' + size.name + '.png') });
    if (await overflow()) bad('page scrolls sideways');

    // The autosave: a reload shows the same franchise.
    await page.reload();
    await idle();
    if ((await status()) !== afterWeek) bad('reload: status "' + (await status()) + '", was "' + afterWeek + '"');

    // Export from ☰: a gzip file that reads back as this save.
    let [dl] = await Promise.all([page.waitForEvent('download'), menu('export')]);
    let file = path.join(outDir, 'save-' + size.name + '-' + dl.suggestedFilename());
    await dl.saveAs(file);
    await idle(30000);
    if (!/^Exported/.test(await msg())) bad('export: message "' + (await msg()) + '"');
    const raw = fs.readFileSync(file);
    if (!(raw[0] === 0x1f && raw[1] === 0x8b)) bad('export is not gzip (' + dl.suggestedFilename() + ')');
    const save = JSON.parse(zlib.gunzipSync(raw).toString('utf8'));
    const version = await page.evaluate(() => B3.save.VERSION); // today's, so a new save version doesn't fail this check
    if (save.app !== 'baseball3' || save.saveVersion !== version || save.season.day !== 7) bad('export: wrong contents (app ' + save.app + ', version ' + save.saveVersion + ' of ' + version + ', day ' + save.season.day + ')');

    // Sim today, then Delete (the welcome page) and Restore backup bring it back.
    await page.click('[data-act="sim-today"]');
    await idle();
    const afterDay = await status();
    if (!((await day()) > 7)) bad('sim today did not move the day on');
    await menu('delete');
    await yes();
    await welcome();
    if (!/Restore backup/.test(await msg())) bad('delete: message "' + (await msg()) + '"');
    await menu('restore');
    await idle();
    if ((await status()) !== afterDay) bad('restore after delete: status "' + (await status()) + '", was "' + afterDay + '"');

    // Import the day-7 export: asks first in a popup, then replaces it; the later save becomes the backup.
    await page.setInputFiles('input[data-act="import-file"]', file);
    await page.waitForSelector('.popup [data-act="yes"]', { timeout: 30000 });
    const asked = await page.textContent('.popup .popup-text');
    if (!/Replace your franchise/.test(asked)) bad('import asked "' + asked + '"');
    await yes();
    await page.waitForFunction(() => /^Imported/.test(document.querySelector('.msg').textContent), null, { timeout: 30000 });
    await idle();
    if ((await status()) !== afterWeek) bad('import: status "' + (await status()) + '", was "' + afterWeek + '"');
    const kept = await page.evaluate(() => B3.store.hasBackup());
    if (!kept || kept.day <= 7) bad('import did not keep the later save as the backup');
    await page.reload();
    await idle();
    if ((await status()) !== afterWeek) bad('import then reload: status "' + (await status()) + '"');
    // Cancel keeps the franchise.
    await page.setInputFiles('input[data-act="import-file"]', file);
    await page.waitForSelector('.popup [data-act="no"]', { timeout: 30000 });
    await page.click('.popup [data-act="no"]');
    await idle(10000);
    if (!/cancelled/.test(await msg())) bad('import cancel: message "' + (await msg()) + '"');

    // Refusals: plain messages, the save untouched.
    const tries = [
      ['notes.txt', 'hello there', /not a Diamond Dash save/],
      ['old.json', JSON.stringify({ version: 1, seed: 5, userTeamId: 'X', teams: [] }), /older Diamond Dash \(Baseball1\)/],
      ['newer.json', JSON.stringify(Object.assign({}, save, { saveVersion: 99 })), /newer version/],
      // R2.0b: a version-1 save, from before the ratings overhaul, is refused with its own plain message.
      ['v1.json', JSON.stringify(Object.assign({}, save, { saveVersion: 1 })), /before the ratings overhaul/],
      ['cut.json', JSON.stringify(save).slice(0, 5000), /damaged/],
      ['cut.json.gz', zlib.gzipSync(Buffer.from(JSON.stringify(save))).subarray(0, 3000), /damaged/],
      // A team's color that would put markup into Home (the M3 review, Session 60): refused, nothing runs.
      ['colors.json', JSON.stringify(Object.assign({}, save, { league: Object.assign({}, save.league, { teams: save.league.teams.map((t, i) =>
        (i === 1 ? Object.assign({}, t, { colors: ['#123456"><img src=x onerror="window.__b3x=1">', t.colors[1]] }) : t)) }) })), /damaged/]
    ];
    for (const [name, body, re] of tries) {
      const f = path.join(outDir, 'bad-' + name);
      fs.writeFileSync(f, body);
      await page.evaluate(() => B3.shell.say(''));
      await page.setInputFiles('input[data-act="import-file"]', f);
      await page.waitForFunction(() => document.querySelector('.msg.bad:not([hidden])'), null, { timeout: 10000 }).catch(() => {});
      const m = await msg();
      if (!re.test(m)) bad('import ' + name + ': message "' + m + '"');
      if ((await status()) !== afterWeek) bad('import ' + name + ' changed the franchise');
    }
    if (await page.evaluate(() => window.__b3x)) bad('a save\'s team color ran a script');

    // Restore from Settings leaves no popup entries behind: Back goes to the page before (the M3 review, Session 60).
    await page.evaluate(() => { location.hash = '#/library'; });
    await page.waitForSelector('#view[data-page="library"]');
    await page.evaluate(() => { location.hash = '#/home'; });
    await idle();
    await menu('restore');
    await yes();
    await page.waitForFunction(() => /Backup restored/.test(document.querySelector('.msg').textContent), null, { timeout: 30000 });
    await idle();
    const there = () => page.evaluate(() => ({ hash: location.hash, state: history.state, depth: B3.popup.depth() }));
    const st = await there();
    if (st.hash !== '#/home' || st.state || st.depth) bad('restore from Settings: ' + JSON.stringify(st));
    await page.goBack();
    if (!(await page.waitForFunction(() => location.hash === '#/library' && document.querySelector('#view[data-page="library"]'), null, { timeout: 15000 }).then(() => true, () => false))) bad('Back after Restore: at ' + JSON.stringify(await there()));
    await page.evaluate(() => { location.hash = '#/home'; });
    await idle();

    if (!size.full) {
      // A save in the slot that this version refuses (a newer one): a plain message on the welcome page; a new franchise
      // keeps it as the backup.
      await page.evaluate((x) => B3.store.write(x), Object.assign({}, save, { saveVersion: 99 }));
      await page.reload();
      await welcome();
      const note = await page.textContent('.welcome');
      if (!/newer version.*untouched/.test(note)) bad('a newer save in the slot: the welcome page says "' + note + '"');
      await page.click('[data-act="start-new"]');
      await page.click('.team-btn >> nth=2');
      await page.click('[data-act="start"]');
      await idle();
      const k = await page.evaluate(() => B3.store.hasBackup());
      if (!k || k.day !== 7) bad('a new franchise did not keep the refused save as the backup');
      sizes[size.name] = fs.statSync(file).size;
    } else {
      // A whole season, then the save's size.
      const t0 = Date.now();
      await page.click('[data-act="sim-end"]');
      await page.waitForFunction(() => B3.franchise.get().season.phase === 'done' && !B3.franchise.busy(), null, { timeout: 900000 });
      await idle();
      const secs = (Date.now() - t0) / 1000;
      if (!(await page.$('[data-act="sim-today"]')) === false) bad('sim buttons still show after the season');
      await page.screenshot({ path: path.join(outDir, 'save-season-' + size.name + '.png') });
      [dl] = await Promise.all([page.waitForEvent('download'), menu('export')]);
      file = path.join(outDir, 'save-season-' + dl.suggestedFilename());
      await dl.saveAs(file);
      const gz = fs.statSync(file).size;
      const json = zlib.gunzipSync(fs.readFileSync(file)).length;
      sizes.season = { secs: secs, json: json, gz: gz };
      const before = await status();
      await page.reload();
      await idle();
      if ((await status()) !== before || !(await page.evaluate(() => B3.franchise.get().season.phase === 'done'))) bad('full season then reload: status "' + (await status()) + '"');
      console.log(size.name + ': a whole season simmed in ' + secs.toFixed(0) + ' s; the save ' + (json / 1048576).toFixed(2) + ' MB as JSON, the Export file ' + (gz / 1024).toFixed(0) + ' KB');
    }
    if (await overflow()) bad('page scrolls sideways at the end');
    for (const e of errors) bad('console error: ' + e);
    console.log(size.name + ' ' + size.width + 'x' + size.height + ': ' + (await status()) + ' (' + errors.length + ' console errors)');
    await ctx.close();
  }
  await browser.close();
  if (problems.length) {
    console.log('\nFAIL\n' + problems.join('\n'));
    process.exit(1);
  }
  console.log('save check passed (screenshots in ' + outDir + ')');
})().catch((e) => { console.error(e); process.exit(1); });
