// The shared look's colors (M3 step 3.1 task 5, Session 46): B3.color's contrast rules for all 30 teams in both schemes,
// the paper's colors in css/style.css matching B3.color.PAPER, and the teams' city facts (geo, scene).
'use strict';
const assert = require('assert');
const fs = require('fs');
const path = require('path');
const { loadCore } = require('../lib/load');

module.exports = function (reg) {
  const t = reg.test;
  const B3 = loadCore();
  const C = B3.color;

  t('contrast and readable fills (WCAG)', () => {
    assert.strictEqual(Math.round(C.contrast('#000', '#fff') * 10) / 10, 21);
    assert.strictEqual(C.contrast('#777777', '#777777'), 1);
    assert.strictEqual(C.hex([255, 0, 16.4]), '#ff0010');
    assert.deepStrictEqual(Array.from(C.rgb('#1F6F43')), [31, 111, 67]);
    assert.throws(() => C.rgb('green'), /not a color/);
    for (const bg of ['#ffffff', '#000000', '#777777', '#FF3EA5', '#F2B705', '#5B6470']) {
      const r = C.readable(bg);
      assert.ok(C.contrast(r.ink, r.bg) >= 4.5 && C.contrast(r.soft, r.bg) >= 4.5, bg);
    }
  });

  t('every team\'s tokens pass the contrast checks in both schemes', () => {
    const lows = {};
    const fails = [];
    for (const scheme of ['light', 'dark']) {
      for (const tm of B3.teams.list) {
        for (const c of C.checks(tm.colors, scheme)) {
          if (c.ratio < c.need) fails.push(tm.id + ' ' + scheme + ': ' + c.what + ' ' + c.ratio.toFixed(2) + ' < ' + c.need);
          if (!lows[c.what] || c.ratio < lows[c.what]) lows[c.what] = c.ratio;
        }
        const x = C.team(tm.colors, scheme);
        // A fill moves only a little, so the team's colors stay theirs (the seam's rule: only as far as text needs).
        assert.ok(x.info.moved.fill0 <= 0.1 && x.info.moved.fill1 <= 0.1, tm.id + ' ' + scheme + ' ' + JSON.stringify(x.info.moved));
        for (const k in x.tokens) assert.ok(/^(#[0-9a-f]{6}|rgba\([\d,.]+\)|transparent)$/.test(x.tokens[k]), k + ' ' + x.tokens[k]);
        assert.strictEqual(x.tokens['--edge'] !== 'transparent', C.contrast(x.tokens['--fill0'], x.tokens['--fill1']) < C.CLOSE);
      }
    }
    assert.deepStrictEqual(fails, []);
    assert.ok(Object.keys(lows).length >= 20);
  });

  t('the house colors (no team picked) pass too', () => {
    for (const scheme of ['light', 'dark']) for (const c of C.checks(C.HOUSE, scheme)) assert.ok(c.ratio >= c.need, scheme + ' ' + c.what);
  });

  t('css/style.css carries B3.color.PAPER\'s values in both schemes', () => {
    const css = fs.readFileSync(path.join(__dirname, '..', '..', 'css', 'style.css'), 'utf8');
    const light = /:root\s*\{([^}]*)\}/.exec(css)[1];
    // The dark tokens sit twice (step 3.3 task 8): in the media query (unless Light is chosen) and under the scheme-dark class.
    const dark = /@media \(prefers-color-scheme: dark\)\s*\{\s*:root:not\(\.scheme-light\)\s*\{([^}]*)\}/.exec(css)[1];
    const forced = /:root\.scheme-dark\s*\{([^}]*)\}/.exec(css)[1];
    const names = { paper: '--paper', paper2: '--paper-2', card: '--card', ink: '--paper-ink', soft: '--paper-soft', line: '--paper-line', danger: '--danger', dangerInk: '--danger-ink' };
    for (const [scheme, block] of [['light', light], ['dark', dark], ['dark', forced]]) {
      for (const k in names) {
        const m = new RegExp(names[k] + ':\\s*(#[0-9a-fA-F]{6})').exec(block);
        assert.ok(m, scheme + ': ' + names[k] + ' is missing from css/style.css');
        assert.strictEqual(m[1].toLowerCase(), C.PAPER[scheme][k].toLowerCase(), scheme + ' ' + names[k]);
      }
    }
  });

  t('teams: all 30 have their city facts (latitude, longitude, time zone) and a scene', () => {
    for (const tm of B3.teams.list) {
      const g = tm.geo;
      assert.ok(g && g.lat > 25 && g.lat < 50 && g.lon < -65 && g.lon > -125, tm.id + ' geo');
      assert.ok([-5, -6, -7, -8].indexOf(g.utc) >= 0, tm.id + ' time zone');
      // The sun's noon falls within an hour and a half of the zone's clock noon (a sanity check of the longitude and zone).
      assert.ok(Math.abs(g.lon / 15 - g.utc) < 1.5, tm.id + ' longitude against its zone');
      assert.strictEqual(g.dst, tm.id !== 'PHX');
      const s = tm.scene;
      assert.ok(s && typeof s.h === 'string' && typeof s.stand === 'string' && Array.isArray(s.x), tm.id + ' scene');
    }
    for (const id of ['NYB', 'CHE', 'TOR', 'PA', 'DAK']) assert.ok(B3.teams.byId(id).scene.quirk, id + ': an odd park has its quirk');
    // A league's teams don't carry them (they are the same in every league, so saves leave them out).
    const L = B3.league.create('color-test');
    assert.ok(L.teams.every((x) => x.geo === undefined && x.scene === undefined));
  });
};
