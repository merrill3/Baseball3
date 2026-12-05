// The Library's Reference (M3 step 3.2 task 5, Session 57; B3.reference): an entry for every address the Library's columns
// use and every term on its main page, each with a name, a one-line short and a paragraph; get, shelf and all agree.
'use strict';
const assert = require('assert');
const fs = require('fs');
const path = require('path');
const { loadCore } = require('../lib/load');

module.exports = function (reg) {
  const t = reg.test;
  const B3 = loadCore();
  const R = B3.reference;

  // The main page's terms (js/ui/library.js' TERMS), read from the file since it is a browser script.
  function terms() {
    const src = fs.readFileSync(path.join(__dirname, '..', '..', 'js', 'ui', 'library.js'), 'utf8');
    const m = /const TERMS = \[([\s\S]*?)\];/.exec(src);
    assert.ok(m, 'js/ui/library.js has TERMS');
    const out = [];
    const re = /\[\s*'[^']*'\s*,\s*'([^']+)'\s*\]/g;
    let x;
    while ((x = re.exec(m[1]))) out.push(x[1]);
    assert.ok(out.length >= 5, 'TERMS read');
    return out;
  }

  t('every column\'s Reference address and every main-page term has an entry', () => {
    for (const a of B3.library.REFS()) assert.ok(R.get(a), 'an entry for ' + a);
    for (const a of terms()) assert.ok(R.get(a), 'an entry for the term ' + a);
    for (const id of ['season', 'tiebreakers', 'postseason', 'rosters', 'injuries', 'positions']) assert.ok(R.get('rules/' + id), 'rules/' + id);
  });

  t('every entry has its parts, a unique address, and links that land', () => {
    const seen = {};
    const shelves = R.SHELVES.map((s) => s.k);
    for (const e of R.all()) {
      assert.ok(!seen[e.addr], 'unique ' + e.addr);
      seen[e.addr] = true;
      assert.strictEqual(e.addr, e.shelf + '/' + e.id);
      assert.ok(shelves.indexOf(e.shelf) >= 0, e.addr + ' on a shelf');
      assert.ok(/^[a-z0-9-]+$/.test(e.id), e.addr + ' id is an address part');
      for (const k of ['name', 'short', 'text']) assert.ok(typeof e[k] === 'string' && e[k].length > 2, e.addr + ' has ' + k);
      assert.ok(e.short.length <= 110, e.addr + '\'s short is one line');
      for (const a of e.see.concat(e.pairs)) assert.ok(R.get(a), e.addr + ' links to ' + a);
      if (e.ladder) {
        assert.strictEqual(e.ladder.at.length, R.LADDER.length, e.addr + '\'s ladder has 5 levels');
        assert.ok(e.ladder.at.every((v) => typeof v === 'number'), e.addr + '\'s ladder is numbers');
        assert.ok(e.shelf === 'ratings', 'only ratings have ladders');
      }
    }
  });

  t('get, shelf and all agree; all is A to Z', () => {
    const all = R.all();
    let n = 0;
    for (const s of R.SHELVES) {
      const sh = R.shelf(s.k);
      assert.ok(sh.length > 0, s.k + ' has entries');
      for (const e of sh) { assert.strictEqual(e.shelf, s.k); assert.strictEqual(R.get(e.addr), e); }
      n += sh.length;
    }
    assert.strictEqual(n, all.length);
    for (let i = 1; i < all.length; i++) assert.ok(all[i - 1].name.toLowerCase().localeCompare(all[i].name.toLowerCase()) <= 0, 'A to Z');
    assert.strictEqual(R.get('stats/nope'), null);
    assert.strictEqual(R.get(''), null);
    assert.ok(R.get('STATS/WOBA'), 'addresses read in any case');
  });

  t('a stat\'s league value this season, when a franchise is loaded', () => {
    const L = B3.league.create(3), S = B3.season.create(L, { user: 'NYB' });
    assert.strictEqual(R.league('stats/woba', B3.library.day(L, S).C), null, 'nothing before a game');
    B3.season.sim(L, S, { to: 8 });
    const C = B3.library.day(L, S).C;
    assert.ok(/^\.\d{3}$/.test(R.league('stats/woba', C)));
    assert.ok(/^\d\.\d\d$/.test(R.league('stats/era', C)));
    assert.ok(/%$/.test(R.league('stats/k-pct', C)));
    assert.strictEqual(R.league('stats/war', C), null);
    assert.strictEqual(R.league('ratings/contact', C), null);
    assert.strictEqual(R.league('stats/woba', null), null);
  });
};
