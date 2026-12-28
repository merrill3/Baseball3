// Step 7b2p2 (state.md 555): a player's hidden draws are his league's own with B3.tune.RATE.deal on, and today's with it off.
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');

const LISTS = ['regulars', 'bench', 'starters', 'relievers', 'reserves'];
const everyone = (L) => [].concat(...L.teams.map((t) => [].concat(...LISTS.map((k) => t.org[k]))));

module.exports = function (reg) {
  const t = reg, B3 = loadCore();
  const make = (seed, on) => { B3.tune.RATE.deal = on; try { return B3.league.create(seed); } finally { B3.tune.RATE.deal = false; } };
  // Every hidden draw of one player, by name.
  const draws = (p) => {
    const h = B3.ratings.hooks(p), o = { rubber: h.pit.relX, tl: B3.ratings.timingOf(p).l, tc: B3.ratings.timingOf(p).c, steady: h.bat.steady, loft: h.bat.loft, highLow: h.bat.highLow, own: h.pit.own, calling: B3.players.gameCallingOf(p) };
    for (const k of ['FF', 'SL', 'CH']) o[k] = B3.ratings.residOf(p, k);
    return JSON.stringify(o);
  };
  const text = (L) => JSON.stringify(L.teams);
  const A = make('deal-a', true), A2 = make('deal-a', true), C = make('deal-c', true), off = make('deal-a', false);

  t.test('hidden draws: off by default, and then no player carries a tag', () => {
    assert.strictEqual(loadCore().tune.RATE.deal, false);
    assert.ok(everyone(off).every((p) => !('deal' in p)));
  });

  t.test('hidden draws: with no tag they are the numbers they have always been', () => {
    // The first pitcher's and a hitter's own numbers, written down on the code before the lever (959919db).
    assert.deepStrictEqual(JSON.parse(JSON.stringify(PINNED.map(([id, k]) => +at(id, k).toFixed(12)))), PINNED.map((x) => x[2]));
  });
  function at(id, k) {
    const p = { id: id }, [a, b] = k.split(':');
    if (a === 'resid') return B3.ratings.residOf(p, b.slice(0, 2))[b.slice(3)];
    if (a === 'timing') return B3.ratings.timingOf(p)[b];
    if (a === 'like') return B3.ratings.likingOf(p, b);
    if (a === 'rubber') return B3.ratings.hooks(p).pit.relX;
    return B3.ratings.idZ(p, b);
  }

  t.test('hidden draws: the same player in the same league draws the same twice', () => {
    assert.strictEqual(text(A), text(A2));
    everyone(A).slice(0, 40).forEach((p, i) => assert.strictEqual(draws(p), draws(everyone(A2)[i])));
  });

  t.test('hidden draws: in two leagues, the same id draws differently, every trait of it', () => {
    const a = everyone(A), by = new Map(everyone(C).map((p) => [p.id, p])), c = a.map((p) => by.get(p.id)); // rosters sort by quality, so by id
    assert.ok(a.every((p) => p.deal === a[0].deal) && c.every((p) => p.deal === c[0].deal) && a[0].deal !== c[0].deal);
    for (const i of [0, 13, 14, 200]) {
      const x = JSON.parse(draws(a[i])), y = JSON.parse(draws(c[i]));
      for (const k in x) if (k !== 'calling') assert.notStrictEqual(JSON.stringify(x[k]), JSON.stringify(y[k]), a[i].id + ' ' + k);
      assert.notStrictEqual(draws(a[i]), draws({ ...a[i], deal: undefined })); // and not the plain id's
    }
    // A fair deal: over a league each draw stays a normal z, and the two leagues' draws have nothing to do with each other.
    const z = (list) => list.map((p) => B3.ratings.residOf(p, 'SL').spd), za = z(a), zc = z(c), n = za.length;
    const mean = (x) => x.reduce((s, v) => s + v, 0) / x.length, sd = (x) => Math.sqrt(mean(x.map((v) => (v - mean(x)) ** 2)));
    assert.ok(Math.abs(mean(za)) < 4 / Math.sqrt(n) && Math.abs(sd(za) - 1) < 0.08);
    assert.ok(Math.abs(mean(za.map((v, i) => v * zc[i]))) < 4 / Math.sqrt(n));
  });

  t.test('hidden draws: no draw from the league\'s rng is added or moved (names, ages, hands and tendencies are the same on and off)', () => {
    const a = everyone(A), o = everyone(off), by = new Map(o.map((p) => [p.id, p]));
    assert.strictEqual(a.length, o.length);
    for (const p of a) {
      const q = by.get(p.id);
      for (const k of ['name', 'age', 'bats', 'throws', 'pos', 'cross', 'potential', 'tendencies']) assert.strictEqual(JSON.stringify(p[k]), JSON.stringify(q[k]), p.id + ' ' + k);
    }
    assert.strictEqual(JSON.stringify(A.schedule), JSON.stringify(off.schedule));
  });

  t.test('hidden draws: a player keeps them through a season, a trade, a new season and a reload, whatever the lever says then', () => {
    const L = make('deal-a', true), was = new Map(everyone(L).map((p) => [p.id, draws(p)]));
    const S = B3.season.create(L, { user: L.teams[0].id, keepDays: 2 }); // the lever is off again here
    B3.season.sim(L, S, { days: 4 });
    // Across teams, as a trade moves him: the player goes over as he is.
    const x = L.teams[1].org.reserves, y = L.teams[2].org.reserves, p = x[0], q = y[0];
    x[0] = q; y[0] = p;
    const same = (Lg) => { let n = 0; for (const r of everyone(Lg)) if (was.has(r.id)) { assert.strictEqual(draws(r), was.get(r.id), r.id); n++; } assert.strictEqual(n, 1200); };
    same(L);
    x[0] = p; y[0] = q;
    const got = B3.save.unpack(B3.save.parse(B3.save.text(B3.save.pack(L, S))));
    same(got.league);
    B3.season.sim(L, S, { days: 3 }); B3.season.sim(got.league, got.season, { days: 3 });
    assert.strictEqual(JSON.stringify(got.season), JSON.stringify(S)); // it plays on the same
    B3.season.create(got.league, { user: L.teams[0].id }); // another season of the same league
    same(got.league);
  });

  t.test('hidden draws: an old save has no tag, keeps today\'s draws, and stays so with the lever on', () => {
    const S = B3.season.create(off, { user: off.teams[0].id }), save = B3.save.text(B3.save.pack(off, S));
    const was = everyone(off).map(draws);
    B3.tune.RATE.deal = true;
    try {
      const got = B3.save.unpack(B3.save.parse(save));
      assert.ok(everyone(got.league).every((p) => p.deal === undefined));
      everyone(got.league).forEach((p, i) => assert.strictEqual(draws(p), was[i]));
    } finally { B3.tune.RATE.deal = false; }
  });

  t.test('hidden draws: a player signed in midseason gets his league\'s tag, or none in a league without one', () => {
    for (const [L, want] of [[make('deal-a', true), A.teams[0].org.regulars[0].deal], [make('deal-a', false), undefined]]) {
      const S = B3.season.create(L, { user: null }), T = L.teams[0], o = S.org[T.id], hurt = o.active.concat(o.reserves).filter((id) => /^p/.test(id));
      const pit = new Set(everyone(L).filter((p) => p.pitches).map((p) => p.id));
      for (const id of hurt.filter((i) => pit.has(i)).slice(0, 12)) S.inj[id] = { id: id, team: T.id, day: 0, back: 90, list: 'IL60', name: 'sore', part: 'elbow' };
      B3.season.sim(L, S, { days: 2 });
      const signed = everyone(L).filter((p) => p.signed !== undefined);
      assert.ok(signed.length > 0, 'nobody was signed');
      for (const p of signed) assert.strictEqual(p.deal, want);
    }
  });

  t.test('hidden draws: every trait hangs on a text of its own', () => {
    const p = { id: 'p7', deal: 'x', pitches: ['FF', 'SL', 'CH'] }, seen = [];
    // Two traits on one text would be equal numbers.
    const h = B3.ratings.hooks(Object.assign({ ratings: {}, tendencies: {}, arsenal: {} }, p));
    const walk = (x) => { if (typeof x === 'number') seen.push(x); else if (x && typeof x === 'object') Object.values(x).forEach(walk); };
    walk(h.pit.own); walk(h.pit.resid); walk(B3.ratings.timingOf(p)); walk([h.bat.steady, h.bat.loft, h.bat.highLow, B3.ratings.idZ(p, 'gameCalling')]);
    assert.ok(seen.length > 70);
    assert.strictEqual(new Set(seen).size, seen.length);
  });
};

const PINNED = [
  ['p14', 'rubber:', 1.324141538725],
  ['p14', 'resid:SL.spd', -0.068553903296],
  ['p14', 'resid:FF.v', 0.884872701562],
  ['p620', 'resid:CU.e', 1.344276953878],
  ['p620', 'like:CH', 3],
  ['p3', 'timing:l', -1.834908486609],
  ['p3', 'timing:c', 1.015095113038],
  ['p3', 'z:loft', -1.471123715824],
  ['p1', 'z:gameCalling', 0.738795290515],
  ['p620', 'z:aim|side|SL|same', -0.223817990148]
];
