// The skyline style's day clock and sky (M3 step 3.1 task 8, Session 47): each city's sun, the stadium's hours, the sky's
// text-safe colors at every moment, and the team tokens on the night for all 30 teams.
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');

module.exports = function (reg) {
  const t = reg.test;
  const B3 = loadCore();
  const S = B3.sky;
  const geo = (id) => B3.teams.byId(id).geo;
  const june25 = B3.calendar.dayOf('2027-06-25');
  const near = (got, want, tol, what) => assert.ok(Math.abs(got - want) <= tol, what + ': ' + S.clockLabel(got) + ', expected about ' + S.clockLabel(want));

  t('each city\'s sunset, as in reality (June 25)', () => {
    // Phoenix keeps standard time all year; Seattle sets late, New York in between (the proposal's checks).
    near(S.solar(june25, geo('PHX')).set, 19 * 60 + 39, 6, 'Phoenix');
    near(S.solar(june25, geo('SEA')).set, 21 * 60 + 8, 6, 'Seattle');
    near(S.solar(june25, geo('NYB')).set, 20 * 60 + 29, 6, 'New York');
    // Opening Day in New York (daylight time since March 14): about 7:15 PM.
    near(S.solar(0, geo('NYB')).set, 19 * 60 + 15, 8, 'New York, Opening Day');
    assert.ok(S.daylight({ y: 2027, m: 3, d: 14 }) && !S.daylight({ y: 2027, m: 3, d: 13 }) && !S.daylight({ y: 2027, m: 11, d: 7 }));
    // At 8:50 PM in late June: night in Phoenix, still the sunset in Seattle.
    const at = 20 * 60 + 50;
    assert.ok(S.env(at, june25, null, geo('PHX')).e < -6, 'Phoenix is dark');
    assert.ok(S.env(at, june25, null, geo('SEA')).e > -1, 'Seattle is not yet dark');
    for (const tm of B3.teams.list) {
      const s = S.solar(june25, tm.geo);
      assert.ok(s.rise > 4 * 60 && s.rise < 7 * 60 && s.set > 19 * 60 && s.set < 21 * 60 + 30, tm.id + ': ' + S.clockLabel(s.rise) + ' to ' + S.clockLabel(s.set));
    }
  });

  t('the moment: phases, the stadium\'s hours, the moon', () => {
    const g = geo('NYB');
    const noon = S.env(13 * 60, june25, 19 * 60 + 5, g);
    assert.strictEqual(noon.phase, 'midday');
    assert.ok(!noon.game && !noon.lit && !noon.city && noon.stars === 0);
    const pitch = S.env(19 * 60 + 5, june25, 19 * 60 + 5, g);
    assert.ok(pitch.game && pitch.lit, 'the lights burn at a 7:05 PM first pitch');
    assert.ok(['golden hour', 'afternoon'].includes(pitch.phase), pitch.phase);
    const late = S.env(23 * 60, june25, 19 * 60 + 5, g);
    assert.ok(!late.game && !late.lit && late.city && late.stars === 1 && late.phase === 'night');
    assert.ok(!S.env(20 * 60, june25, null, g).lit, 'no game, no lights');
    assert.ok(S.env(6 * 60, june25, null, g).morning && S.env(5 * 60 + 20, june25, null, g).phase === 'dawn');
    // A Sunday 1:35 PM game: the lights stay off in the sun.
    assert.ok(!S.env(13 * 60 + 35, june25 + 2, 13 * 60 + 35, g).lit);
    // The moon: phases in 0..1, a month apart the same.
    for (let d = 0; d < 186; d += 7) { const p = S.moonPhase(d); assert.ok(p >= 0 && p < 1); }
    assert.ok(Math.abs(S.moonPhase(30) - S.moonPhase(0) - (30 - 29.530588) / 29.530588) < 0.01 || Math.abs(S.moonPhase(30) - S.moonPhase(0)) > 0.9);
    assert.strictEqual(S.clockLabel(19 * 60 + 5), '7:05 PM');
    assert.strictEqual(S.clockLabel(0), '12:00 AM');
  });

  t('the sky\'s text reads 4.5:1 at every hour, every month, in every city', () => {
    let low = Infinity, where = '';
    for (const tm of B3.teams.list) {
      for (let day = 0; day < 190; day += 15) {
        for (let min = 0; min < 1440; min += 20) {
          const v = S.env(min, day, 19 * 60 + 5, tm.geo);
          for (const c of S.skyChecks(v)) {
            assert.ok(c.ratio >= c.need, tm.id + ' day ' + day + ' ' + S.clockLabel(min) + ': ' + c.what + ' ' + c.ratio.toFixed(2));
            if (c.ratio < low) { low = c.ratio; where = tm.id + ' ' + S.clockLabel(min) + ' ' + c.what; }
          }
          const k = S.tokens(v);
          for (const n of ['--sky-0', '--sky-1', '--sky-2', '--sky-3', '--sky-0t', '--sky-1t', '--far', '--mid', '--sun']) assert.ok(/^#[0-9a-f]{6}$/.test(k[n]), n + ' ' + k[n]);
        }
      }
    }
    assert.ok(low >= 4.5, where);
  });

  t('every team\'s tokens on the night pass the contrast checks', () => {
    const fails = [];
    for (const tm of B3.teams.list) for (const c of S.checks(tm.colors)) if (c.ratio < c.need) fails.push(tm.id + ': ' + c.what + ' ' + c.ratio.toFixed(2));
    assert.deepStrictEqual(fails, []);
    // The proposal's rule: the primary fills when it stands 3:1 on the night (New York's green), else the secondary; Session 48:
    // both worn softened (B3.color.soft; a very light one dimmed), so New York's green is a little grayer, Seattle's ice blue
    // no flashlight.
    const ny = S.team(B3.teams.byId('NYB').colors), sea = S.team(B3.teams.byId('SEA').colors);
    assert.strictEqual(ny['--sk-c0'], B3.color.hex(B3.color.soft('#1f6f43')));
    assert.strictEqual(ny['--sk-fill'], ny['--sk-c0']);
    assert.ok(B3.color.lum(sea['--sk-c0']) < B3.color.lum('#a9d5e6') - 0.15, 'Seattle\'s ice blue dimmed: ' + sea['--sk-c0']);
    assert.throws(() => S.team(['#000000']), /two colors/);
  });
};
