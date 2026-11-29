// Browser check of saving (M2 step 2.4, Session 40): opens index.html from file:// at desktop and phone sizes and drives the
// title page's temporary franchise box: start a franchise, sim, reload (the autosave), Export (a gzip file that reads back),
// Delete and Restore backup, Import (with the overwrite question), the refusals' plain messages, no console errors, no
// sideways scroll. At desktop size it also sims to the end of the season and reports the save's size.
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
    const dialogs = [];
    page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
    page.on('pageerror', (e) => errors.push(String(e)));
    page.on('dialog', (d) => { dialogs.push(d.message()); d.accept(); });
    const bad = (m) => problems.push(size.name + ': ' + m);
    const status = () => page.textContent('.fr-status').catch(() => null);
    const msg = () => page.textContent('.franchise-box .msg');
    const idle = () => page.waitForSelector('[data-act="export"]', { timeout: 300000 });
    const overflow = () => page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth);

    await page.goto(URL);
    await page.waitForSelector('[data-act="start"]');
    if (await page.evaluate(() => B3.store.kind) !== 'indexeddb') bad('IndexedDB is not used from file://');
    await page.selectOption('.team-pick', { index: 4 });
    const team = await page.evaluate(() => document.querySelector('.team-pick').selectedOptions[0].textContent);
    await page.click('[data-act="start"]');
    await idle();
    if (!/started and saved/.test(await msg())) bad('start: message "' + (await msg()) + '"');
    if (!(await status()).startsWith(team)) bad('start: status "' + (await status()) + '"');
    await page.click('[data-act="week"]');
    await idle();
    const afterWeek = await status();
    if (!/Day 8 of/.test(afterWeek)) bad('sim a week: status "' + afterWeek + '"');
    await page.screenshot({ path: path.join(outDir, 'save-' + size.name + '.png') });
    if (await overflow()) bad('page scrolls sideways');

    // The autosave: a reload shows the same franchise.
    await page.reload();
    await idle();
    if ((await status()) !== afterWeek) bad('reload: status "' + (await status()) + '", was "' + afterWeek + '"');

    // Export: a gzip file that reads back as this save.
    let [dl] = await Promise.all([page.waitForEvent('download'), page.click('[data-act="export"]')]);
    let file = path.join(outDir, 'save-' + size.name + '-' + dl.suggestedFilename());
    await dl.saveAs(file);
    const raw = fs.readFileSync(file);
    if (!(raw[0] === 0x1f && raw[1] === 0x8b)) bad('export is not gzip (' + dl.suggestedFilename() + ')');
    const save = JSON.parse(zlib.gunzipSync(raw).toString('utf8'));
    if (save.app !== 'baseball3' || save.saveVersion !== 1 || save.season.day !== 7) bad('export: wrong contents');

    // Sim a day, then Delete and Restore backup bring it back.
    await page.click('[data-act="day"]');
    await idle();
    const afterDay = await status();
    await page.click('[data-act="delete"]');
    await page.waitForSelector('[data-act="start"]');
    await page.waitForSelector('[data-act="restore"]');
    await page.click('[data-act="restore"]');
    await idle();
    if ((await status()) !== afterDay) bad('restore after delete: status "' + (await status()) + '", was "' + afterDay + '"');

    // Import the day-7 export: asks first, then replaces it; the day-8 save becomes the backup.
    const asked = dialogs.length;
    await page.setInputFiles('input[type=file]', file);
    await page.waitForFunction(() => /^Imported/.test(document.querySelector('.franchise-box .msg').textContent), null, { timeout: 30000 });
    if (dialogs.length !== asked + 1 || !/Replace your franchise/.test(dialogs[dialogs.length - 1] || '')) bad('import did not ask before overwriting');
    if ((await status()) !== afterWeek) bad('import: status "' + (await status()) + '", was "' + afterWeek + '"');
    await page.reload();
    await idle();
    if ((await status()) !== afterWeek) bad('import then reload: status "' + (await status()) + '"');

    // Refusals: plain messages, the save untouched.
    const tries = [
      ['notes.txt', 'hello there', /not a Diamond Dash save/],
      ['old.json', JSON.stringify({ version: 1, seed: 5, userTeamId: 'X', teams: [] }), /older Diamond Dash \(Baseball1\)/],
      ['newer.json', JSON.stringify(Object.assign({}, save, { saveVersion: 99 })), /newer version/],
      ['cut.json', JSON.stringify(save).slice(0, 5000), /damaged/],
      ['cut.json.gz', zlib.gzipSync(Buffer.from(JSON.stringify(save))).subarray(0, 3000), /damaged/]
    ];
    for (const [name, body, re] of tries) {
      const f = path.join(outDir, 'bad-' + name);
      fs.writeFileSync(f, body);
      await page.evaluate(() => { const m = document.querySelector('.franchise-box .msg'); m.textContent = ''; m.classList.remove('bad'); });
      await page.setInputFiles('input[type=file]', f);
      await page.waitForFunction(() => document.querySelector('.franchise-box .msg.bad'), null, { timeout: 10000 }).catch(() => {});
      const m = await msg();
      if (!re.test(m)) bad('import ' + name + ': message "' + m + '"');
      if ((await status()) !== afterWeek) bad('import ' + name + ' changed the franchise');
    }

    if (!size.full) {
      // A save in the slot that this version refuses (a newer one): a plain message on load; a new franchise keeps it as the backup.
      await page.evaluate((x) => B3.store.write(x), Object.assign({}, save, { saveVersion: 99 }));
      await page.reload();
      await page.waitForSelector('[data-act="start"]');
      await page.waitForFunction(() => document.querySelector('.franchise-box .msg.bad'), null, { timeout: 10000 }).catch(() => {});
      if (!/newer version.*untouched/.test(await msg())) bad('a newer save in the slot: message "' + (await msg()) + '"');
      await page.click('[data-act="start"]');
      await idle();
      const kept = await page.evaluate(() => B3.store.hasBackup());
      if (!kept || kept.day !== 7) bad('a new franchise did not keep the refused save as the backup');
    }

    if (size.full) {
      // A whole season, then the save's size.
      const t0 = Date.now();
      await page.click('[data-act="end"]');
      await page.waitForFunction(() => /regular season is over/.test((document.querySelector('.fr-status') || {}).textContent || ''), null, { timeout: 600000 });
      await idle();
      const secs = (Date.now() - t0) / 1000;
      [dl] = await Promise.all([page.waitForEvent('download'), page.click('[data-act="export"]')]);
      file = path.join(outDir, 'save-season-' + dl.suggestedFilename());
      await dl.saveAs(file);
      const gz = fs.statSync(file).size;
      const json = zlib.gunzipSync(fs.readFileSync(file)).length;
      sizes.season = { secs: secs, json: json, gz: gz };
      await page.reload();
      await idle();
      if (!/regular season is over/.test(await status())) bad('full season then reload: status "' + (await status()) + '"');
      console.log(size.name + ': a whole season simmed in ' + secs.toFixed(0) + ' s; the save ' + (json / 1048576).toFixed(2) + ' MB as JSON, the Export file ' + (gz / 1024).toFixed(0) + ' KB');
    } else {
      sizes[size.name] = fs.statSync(file).size;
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
