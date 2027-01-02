// scratch: counts made steals, reaches of the steal-throw chance, and sbe events. Run with cwd = repo (read only).
'use strict';
const R = '/home/user/Baseball3';
const { loadCore } = require(R + '/tools/lib/load');
const { ratedPair } = require(R + '/tools/lib/testteams');
const { check } = require(R + '/tools/lib/gamecheck');
const games = +process.argv[2], seed = process.argv[3], P = process.env.PSET; // PSET: override p
const B3 = loadCore();
if (P !== undefined && B3.tune.ERR.steal) B3.tune.ERR.steal = Object.assign({}, B3.tune.ERR.steal, { p: +P });
const SE = B3.tune.ERR.steal, pv = SE ? SE.p : B3.tune.ERR.stealThrow;
const C = { made: 0, early: 0, from1: 0, from2: 0, reach: 0, hit: 0, sbe: 0, problems: 0, sb: 0, dbl: 0, walkoffN0: 0, text: {}, k: {}, pos: {}, trail: 0, trailOn: 0, pron: 0, boxE: 0, boxEbad: 0 };
const create = B3.rng.create;
B3.rng.create = function () { const r = create.apply(this, arguments), ch = r.chance; r.chance = function (p) { const v = ch.apply(this, arguments); if (p === pv) { C.reach++; if (v) C.hit++; } return v; }; return r; };
const steal = B3.ball.steal;
B3.ball.steal = function (g, b) { const s = steal.apply(this, arguments); if (s) { C.made++; C['from' + b]++; if (B3.tune.STEAL.handed && g.handed && g.handed.early && b === 1) C.early++; } return s; };
const probs = [];
for (let n = 0; n < games; n++) {
  const opts = Object.assign(ratedPair(B3.rng.create('teams:' + seed + ':' + n)), { type: 'regular' }, { rng: B3.rng.create(seed + ':' + n) });
  const g = B3.game.sim(opts);
  const c = check(g, B3);
  if (c.problems.length) { C.problems += c.problems.length; if (probs.length < 8) probs.push(seed + ':' + n + ' ' + c.problems[0]); }
  let lines = null;
  for (let i = 0; i < g.log.length; i++) {
    const e = g.log[i];
    if (e.e === 'sb') C.sb++;
    if (e.e !== 'sbe') continue;
    C.sbe++;
    const k = e.bs.indexOf(e.r), on3 = k === 1 && e.bs[2] ? 1 : 0, n0 = e.n === undefined ? 'old' : e.n;
    const key = 'k' + k + ' on3:' + on3 + ' n:' + n0 + ' sc:' + e.sc.length; C.k[key] = (C.k[key] || 0) + 1;
    C.pos[(e.pos || 'C') + '@k' + k] = (C.pos[(e.pos || 'C') + '@k' + k] || 0) + 1;
    // a trailing runner (behind the runner thrown at) on base
    const tr = e.bs.some((id, m) => id && m < k); if (tr) { C.trail++; if (e.bs.some((id, m) => id && m < k && e.to[m] !== id)) C.trailOn++; }
    // double steal: two sb events just before
    let j = i - 1, nsb = 0; while (j >= 0 && g.log[j].e === 'sb') { nsb++; j--; } if (nsb > 1) C.dbl++;
    if (e.n === 0 && g.result && g.result.reason === 'walkoff' && i >= g.log.length - 3) C.walkoffN0++;
  }
  if (process.env.TEXT) {
    lines = B3.box.plays(g);
    for (const l of lines) { if (/throwing error/.test(l)) { const t = l.replace(/[A-Z][\w'.-]+(?: [A-Z][\w'.-]+)*/g, 'N').replace(/\d+/g, '#'); C.text[t] = (C.text[t] || 0) + 1; if (/\b(he|him|his|He|His)\b/.test(l)) C.pron++; } }
  }
}
console.log(JSON.stringify({ seed, games, p: pv, C, probs }));
