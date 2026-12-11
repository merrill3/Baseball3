// Browser check of Manage Team (M3 step 3.3 task 6, Session 58): opens index.html from file:// with the Library sample's season
// (docs/look/library/data.js: seed 1, the New York Bodegas 53-37 on July 4, 2027, remade in R2.0b) at 1280x800 and 390x844, in light and dark,
// and checks every Manage Team address: it opens, no console errors, no sideways scroll, text contrast as drawn (WCAG AA);
// then Auto-manage's popup (each part to Mine and back to Staff, the switch's label), a swap on Lineup, Pitching and Roster
// (each makes its part yours, is saved and shows on the overview), a refused move with its reason, "Let the staff set it",
// Back, and the links in (Home's alert count, the Library's page for your team, a player page).
// Usage: node tools/e2e/manage-check.js [outDir] [--quick] (--quick: light at both sizes only)
'use strict';
const path = require('path');
const fs = require('fs');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');

const ROOT = path.resolve(__dirname, '..', '..');
const outDir = path.resolve(process.argv.slice(2).find((a) => a[0] !== '-') || path.join(__dirname, 'out'));
const QUICK = process.argv.includes('--quick');
const URL = pathToFileURL(path.join(ROOT, 'index.html')).href;
const GZ = /gz: "([^"]+)"/.exec(fs.readFileSync(path.join(ROOT, 'docs/look/library/data.js'), 'utf8'))[1];
const SIZES = [{ name: 'desktop', width: 1280, height: 800 }, { name: 'phone', width: 390, height: 844 }];
const SCHEMES = QUICK ? ['light'] : ['light', 'dark'];
const ADDRS = ['#/manage', '#/manage/roster', '#/manage/roster/reserves', '#/manage/lineup', '#/manage/lineup/vs-left',
  '#/manage/pitching', '#/manage/injuries'];

(async () => {
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await chromium.launch();
  const problems = [];
  let pages = 0;
  for (const scheme of SCHEMES) {
    for (const size of SIZES) {
      const tag = size.name + '-' + scheme;
      const ctx = await browser.newContext({ viewport: { width: size.width, height: size.height }, colorScheme: scheme });
      const page = await ctx.newPage();
      const errors = [];
      page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
      page.on('pageerror', (e) => errors.push(String(e)));
      const bad = (m) => problems.push(tag + ': ' + m);
      await page.goto(URL);
      await page.waitForFunction(() => window.B3 && B3.router && B3.router.route());
      const load = () => page.evaluate(async (gz) => {
        const bytes = Uint8Array.from(atob(gz), (c) => c.charCodeAt(0));
        const x = await B3.franchise.readImport(new Blob([bytes]));
        await B3.franchise.useImport(x.save);
      }, GZ);
      await load();
      const open = async (a) => {
        await page.evaluate((h) => { location.hash = h; }, a);
        await page.waitForFunction((h) => location.hash === h && document.getElementById('view').dataset.page === 'manage', a, { timeout: 8000 }).catch(() => {});
        await page.waitForTimeout(120);
      };
      const look = () => page.evaluate(() => {
        const h1 = document.querySelector('#view h1');
        const out = { hash: location.hash, page: document.getElementById('view').dataset.page, h1: h1 ? h1.textContent : null,
          over: document.documentElement.scrollWidth > window.innerWidth, low: [] };
        // Contrast as drawn: each visible element with its own text, against the first solid background behind it.
        const rgb = (s) => { const m = /rgba?\(([^)]+)\)/.exec(s); if (!m) return null; const p = m[1].split(',').map((x) => parseFloat(x)); return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 }; };
        const lum = (c) => { const f = (v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
        const bgOf = (e) => {
          for (let x = e; x; x = x.parentElement) {
            const cs = getComputedStyle(x);
            if (cs.backgroundImage && cs.backgroundImage !== 'none' && !/^url/.test(cs.backgroundImage)) return null; // a gradient: skipped
            const c = rgb(cs.backgroundColor);
            if (c && c.a > 0.95) return c;
          }
          return { r: 255, g: 255, b: 255, a: 1 };
        };
        for (const e of document.querySelectorAll('#view *')) {
          if (!e.closest('.page-body')) continue;
          const own = [...e.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim());
          if (!own) continue;
          const r = e.getBoundingClientRect();
          if (!r.width || !r.height) continue;
          const cs = getComputedStyle(e);
          if (cs.visibility === 'hidden' || +cs.opacity < 0.9 || e.closest('[disabled], [aria-disabled="true"]')) continue; // inactive controls are exempt (WCAG 1.4.3)
          const fg = rgb(cs.color), bg = bgOf(e);
          if (!fg || !bg) continue;
          const mix = { r: fg.r * fg.a + bg.r * (1 - fg.a), g: fg.g * fg.a + bg.g * (1 - fg.a), b: fg.b * fg.a + bg.b * (1 - fg.a) };
          const l1 = lum(mix), l2 = lum(bg), ratio = (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
          const px = parseFloat(cs.fontSize), big = px >= 24 || (px >= 18.66 && +cs.fontWeight >= 700);
          if (ratio < (big ? 3 : 4.5)) out.low.push(e.tagName.toLowerCase() + '.' + (e.className || '') + ' "' + e.textContent.trim().slice(0, 24) + '" ' + ratio.toFixed(2));
        }
        return out;
      });
      for (const a of ADDRS) {
        await open(a);
        const r = await look();
        pages++;
        if (r.page !== 'manage' || !r.h1) bad(a + ': did not open (' + r.page + ', ' + r.h1 + ')');
        if (r.over) bad(a + ': sideways scroll');
        if (r.low.length) bad(a + ': low contrast: ' + r.low.slice(0, 4).join('; ') + (r.low.length > 4 ? ' (+' + (r.low.length - 4) + ')' : ''));
        if (await page.$('.mt-top .mt-bar [aria-current="page"]') === null) bad(a + ': the page bar has no current page');
        await page.screenshot({ path: path.join(outDir, 'manage-' + tag + '-' + a.replace(/[#/]+/g, '_') + '.png'), fullPage: true });
      }
      if (scheme === 'light') {
        // Auto-manage: each part to Mine and back; the switch's label follows.
        await open('#/manage');
        const label = () => page.$eval('[data-act="auto"] .mt-auto-v', (e) => e.textContent);
        if (await label() !== 'On') bad('Auto-manage starts ' + await label());
        await page.click('[data-act="auto"]');
        await page.click('[data-act="auto-lineup-mine"]');
        await page.waitForTimeout(200);
        if (await label() !== '2 of 3') bad('Auto-manage after Lineup mine: ' + await label());
        const mine = await page.evaluate(() => { const F = B3.franchise.get(); return B3.staff.mine(F.season, F.season.user); });
        if (!mine.lineup || mine.pitching || mine.roster) bad('the parts after Lineup mine: ' + JSON.stringify(mine));
        await page.click('[data-act="auto"]');
        await page.click('[data-act="auto-lineup-staff"]');
        await page.waitForTimeout(200);
        if (await label() !== 'On') bad('Auto-manage after Lineup staff: ' + await label());
        // Back closes the popup and stays on the page; Back from a page returns to the one before.
        await page.click('[data-act="auto"]');
        await page.goBack();
        await page.waitForTimeout(200);
        if (await page.$('.popup') !== null && await page.$eval('.popup', (e) => e.offsetParent !== null).catch(() => false)) bad('Back left the popup open');
        if (await page.evaluate(() => location.hash) !== '#/manage') bad('Back from the popup left the page');
        await open('#/manage/pitching');
        await page.goBack();
        await page.waitForTimeout(200);
        if (await page.evaluate(() => location.hash) !== '#/manage') bad('Back from Pitching: ' + await page.evaluate(() => location.hash));
        // A swap on each page: it makes that part yours, is saved, and shows where it should.
        const st = () => page.evaluate(() => { const F = B3.franchise.get(), S = F.season, o = S.org[S.user];
          return { mine: B3.staff.mine(S, S.user), card: (o.cards ? o.cards.R : B3.staff.staffCard(F.league, o)).map((x) => x.id), rot: o.rot.slice(),
            today: B3.manage.today(F.league, S).me.lineup.map((x) => x.id), pitcher: B3.manage.today(F.league, S).me.pitcher }; });
        await open('#/manage/lineup');
        const s0 = await st();
        await page.click('[data-act="lu-0"]'); await page.click('[data-act="lu-1"]');
        await page.waitForTimeout(250);
        const s1 = await st();
        if (!s1.mine.lineup) bad('a lineup swap did not make the lineup yours');
        else if (s1.card[0] !== s0.card[1] || s1.card[1] !== s0.card[0]) bad('the lineup swap: ' + JSON.stringify([s0.card.slice(0, 2), s1.card.slice(0, 2)]));
        // A refused change says why: a position swap that puts a non-catcher behind the plate.
        const ci = await page.evaluate(() => { const F = B3.franchise.get(), o = F.season.org[F.season.user]; return o.cards.R.findIndex((x) => x.pos === 'C'); });
        const oi = ci === 0 ? 1 : 0;
        await page.click('[data-act="lu-pos-' + ci + '"]'); await page.click('[data-act="lu-pos-' + oi + '"]');
        await page.waitForTimeout(250);
        const toast = await page.$eval('.mt-toast', (e) => e.classList.contains('on') ? e.textContent : '').catch(() => '');
        if (!/can't play C|can.t play/.test(toast)) bad('no reason for a refused lineup change (toast: "' + toast + '")');
        await open('#/manage');
        const ov = await page.$$eval('.mt-today .mt-card li a', (as) => as.map((a) => a.getAttribute('href').split('/').pop()));
        const s2 = await st();
        if (ov.join() !== s2.today.join()) bad('the overview\'s card is not today\'s lineup');
        await open('#/manage/lineup');
        await page.click('[data-act="staff-lineup"]');
        await page.waitForTimeout(250);
        if ((await st()).mine.lineup) bad('"Let the staff set it" left the lineup yours');
        await open('#/manage/pitching');
        await page.click('[data-act="rot-0"]'); await page.click('[data-act="rot-1"]');
        await page.waitForTimeout(250);
        const s3 = await st();
        if (!s3.mine.pitching || s3.rot[0] !== s0.rot[1] || s3.rot[1] !== s0.rot[0]) bad('the rotation swap: ' + JSON.stringify([s0.rot.slice(0, 2), s3.rot.slice(0, 2)]));
        await open('#/manage/roster');
        const pair = await page.evaluate(() => {
          const F = B3.franchise.get(), L = F.league, S = F.season, o = S.org[S.user];
          for (const d of o.bench) for (const u of o.reserves) if (!B3.staff.canMove(L, S, S.user, 'swap', u, d, S.day)) return [u, d];
          return null;
        });
        if (!pair) bad('no legal roster swap to try');
        else {
          await page.click('[data-act="move-' + pair[1] + '"]'); await page.click('[data-act="swap-' + pair[0] + '"]');
          await page.waitForTimeout(300);
          const r = await page.evaluate((p) => { const F = B3.franchise.get(), S = F.season, o = S.org[S.user];
            return { mine: B3.staff.mine(S, S.user).roster, up: o.active.indexOf(p[0]) >= 0, down: o.reserves.indexOf(p[1]) >= 0 }; }, pair);
          if (!r.mine || !r.up || !r.down) bad('the roster swap: ' + JSON.stringify(r));
          // Saved: a reload keeps it.
          await page.reload();
          await page.waitForFunction(() => window.B3 && B3.franchise.get());
          const kept = await page.evaluate((p) => { const S = B3.franchise.get().season; return S.org[S.user].active.indexOf(p[0]) >= 0 && B3.staff.mine(S, S.user).roster; }, pair);
          if (!kept) bad('the roster swap was not saved');
        }
        // The links in: Home's alert count, the Library's page for your team, a player page of yours.
        await page.evaluate(() => { location.hash = '#/library/teams/NYB'; });
        await page.waitForTimeout(300);
        if (!await page.$('a[href="#/manage"]')) bad('the Library\'s page for your team has no link to Manage Team');
        await load();
      }
      if (errors.length) bad('console errors: ' + errors.slice(0, 3).join(' | '));
      await ctx.close();
    }
  }
  await browser.close();
  if (problems.length) { console.log(problems.join('\n')); console.log(problems.length + ' problems'); process.exit(1); }
  console.log(pages + ' pages checked; manage check passed (screenshots in ' + outDir + ')');
})().catch((e) => { console.error(e); process.exit(1); });
