'use strict';
// R2.3e1 (measure only; docs/overhaul/phase2-r23.md section 2): the pull spread and the strikeouts, read off one seeded season's
// game logs. No core change: a sweep's point comes in through B3_TWEAK (tools/lib/load.js).
//   node tools/lib/audit/r23-ideas/e1diag.js [--seed=1] [--json=FILE]
// Hitters: batter-seasons with 250+ PA (B1's and R2.2e k's population). Pull: spray > 15 deg to the pull side over fair balls in
// play (B1's definition; the engine writes its launch spray, tables.js). Claude's defaults, all of it.
const fs = require('fs');
const path = require('path');
const { loadCore } = require('../../load');
const LL = require('../../leagueline');

const a = process.argv.slice(2);
const opt = (k, d) => { const x = a.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
const seed = opt('seed', '1'), jsonOut = opt('json', null);
const OFF = new Set(['CH', 'FS', 'FO', 'SC']), BRK = new Set(['SL', 'ST', 'SV', 'CU', 'KC', 'CS']);

const t0 = Date.now();
const B3 = loadCore();
const bats = {}; // id -> the batter's in-game inputs, first seen
const res = B3.pitch.resolve;
B3.pitch.resolve = function (g) {
  const side = g.teams[g.half], id = side.lineup[side.spot];
  if (!bats[id]) { const b = side.inp[id].bat; bats[id] = { path: b.swingPath || 0, noise: b.sprayNoise, lean: b.timingLean || 0, cons: b.timingCons || 1 }; }
  return res.apply(this, arguments);
};
const H = {}, lg = { sw: 0, wh: 0, foul: 0, ip: 0, pit: 0, called: 0, ball: 0, sw2: 0, wh2: 0, sw0: 0, wh0: 0, pit2: 0, foul2: 0, ip2: 0,
  offSw: 0, offWh: 0, brkSw: 0, brkWh: 0, fbSw: 0, fbWh: 0, airFoul: 0, glance: 0, gbFoul: 0, gbFoulPull: 0, gbFair: 0, gbFairPull: 0 };
const hOf = (id) => (H[id] = H[id] || { pa: 0, ab: 0, h: 0, k: 0, bb: 0, ip: 0, pull: 0, oppo: 0, gfPull: 0, gfOpp: 0, sw: 0, wh: 0,
  hr: 0, sf: 0, gb: 0, gbPull: 0, ld: 0, ldPull: 0, fb: 0, fbPull: 0, pu: 0, puPull: 0, spS: 0, offSw: 0, offWh: 0 });
const sim = B3.game.sim;
B3.game.sim = function (o) {
  const g = sim.apply(this, arguments);
  if (o.type !== 'regular') return g;
  const P = (id) => g.teams[0].players[id] || g.teams[1].players[id];
  for (const e of g.log) {
    if (e.e === 'pitch') {
      const h = hOf(e.b), s = +e.c.split('-')[1], sw = e.r === 'S' || e.r === 'F' || e.r === 'X';
      lg.pit++; if (s === 2) lg.pit2++;
      if (e.r === 'C') lg.called++; if (e.r === 'B') lg.ball++;
      if (sw) {
        lg.sw++; h.sw++; if (s === 2) lg.sw2++; else lg.sw0++;
        const cls = OFF.has(e.t) ? 'off' : BRK.has(e.t) ? 'brk' : 'fb'; lg[cls + 'Sw']++; if (cls === 'off') h.offSw++;
        const ty = (lg.ty = lg.ty || {})[e.t] = lg.ty[e.t] || { sw: 0, wh: 0 }; ty.sw++; if (e.r === 'S') ty.wh++;
        if (e.r === 'S') { lg.wh++; h.wh++; lg[cls + 'Wh']++; if (cls === 'off') h.offWh++; if (s === 2) lg.wh2++; else lg.wh0++; }
        if (e.r === 'F') { lg.foul++; if (s === 2) lg.foul2++; }
        if (e.r === 'X') { lg.ip++; if (s === 2) lg.ip2++; }
      }
      if (e.r === 'F' && (e.sp === undefined || e.la === undefined)) lg.glance++; // fouled back or away (no direction)
      if (e.r === 'F' && e.la !== undefined && e.la >= 10) lg.airFoul++; // an air ball outside the lines, not caught
      if (e.sp === undefined || e.la === undefined) continue;
      // pull side positive: the engine's sp is the field angle (plus toward right field); a righty pulls to the left (minus)
      const bp = P(e.b), pp = P(e.p), stand = bp.bats === 'S' ? (pp.throws === 'R' ? 'L' : 'R') : bp.bats;
      const pull = stand === 'L' ? e.sp : -e.sp, isPull = pull > 15, isOpp = pull < -15;
      if (e.r === 'F' && e.la < 10) { // a grounder outside the lines (pitch.js: |sp| > foulLine)
        lg.gbFoul++; if (isPull) { lg.gbFoulPull++; h.gfPull++; } else h.gfOpp++;
      }
      if (e.r !== 'X') continue;
      h.ip++; h.spS += pull; if (isPull) h.pull++; if (isOpp) h.oppo++;
      const t = e.la < 10 ? 'gb' : e.la < 25 ? 'ld' : e.la < 50 ? 'fb' : 'pu';
      h[t]++; if (isPull) h[t + 'Pull']++;
      if (t === 'gb') { lg.gbFair++; if (isPull) lg.gbFairPull++; }
    } else if (e.e === 'pa') {
      const h = hOf(e.b); h.pa++;
      if (e.res === 'K') h.k++;
      if (e.res === 'BB') h.bb++;
      if (!['BB', 'HBP', 'SF', 'SH', 'CI'].includes(e.res)) h.ab++;
      if (['1B', '2B', '3B', 'HR'].includes(e.res)) h.h++;
      if (e.res === 'HR') h.hr++; if (e.res === 'SF') h.sf++;
    }
  }
  return g;
};
const L = B3.league.create(seed);
const S = B3.season.create(L, { user: null });
const w = LL.watch(B3);
B3.season.sim(L, S);
w.stop();
const line = LL.line(B3, L, S, w, Date.now() - t0, 0);

// ---- reading ----
const q = (xs, p) => { const s = xs.slice().sort((x, y) => x - y); const i = (s.length - 1) * p / 100, lo = Math.floor(i); return s[lo] + (s[Math.min(lo + 1, s.length - 1)] - s[lo]) * (i - lo); };
const mean = (xs) => xs.reduce((s, x) => s + x, 0) / xs.length;
const vr = (xs) => { const m = mean(xs); return xs.reduce((s, x) => s + (x - m) * (x - m), 0) / (xs.length - 1); };
const corr = (x, y) => { const mx = mean(x), my = mean(y); let sxy = 0, sxx = 0, syy = 0; for (let i = 0; i < x.length; i++) { sxy += (x[i] - mx) * (y[i] - my); sxx += (x[i] - mx) ** 2; syy += (y[i] - my) ** 2; } return sxy / Math.sqrt(sxx * syy); };
const ids = Object.keys(H).filter((id) => H[id].pa >= 250 && H[id].ip >= 30 && bats[id]);
const hs = ids.map((id) => Object.assign({ id }, H[id], bats[id]));
const pullP = hs.map((h) => 100 * h.pull / h.ip);
const pctl = (xs) => ({ p5: q(xs, 5), p25: q(xs, 25), p50: q(xs, 50), p75: q(xs, 75), p95: q(xs, 95), width: q(xs, 95) - q(xs, 5), mean: mean(xs) });
// the binomial part of the spread: mean p(1-p)/n; the rest is the hitters' own (true) spread
const binom = mean(hs.map((h) => { const p = h.pull / h.ip; return 1e4 * p * (1 - p) / h.ip; }));
const vObs = vr(pullP);
// pulled grounders put back: the foul grounders counted as balls in play, pulled when pulled
const pullFix = hs.map((h) => 100 * (h.pull + h.gfPull) / (h.ip + h.gfPull + h.gfOpp));
const byType = {};
for (const t of ['gb', 'ld', 'fb', 'pu']) {
  const sub = hs.filter((h) => h[t] >= 20);
  byType[t] = { share: 100 * hs.reduce((s, h) => s + h[t + 'Pull'], 0) / hs.reduce((s, h) => s + h[t], 0), sd: Math.sqrt(vr(sub.map((h) => 100 * h[t + 'Pull'] / h[t]))) };
}
// slopes of the pull share on each hitter trait (least squares, one at a time), overall and inside each batted-ball type
const slope = (ys, xs) => { const mx = mean(xs), my = mean(ys); let a = 0, b = 0; for (let i = 0; i < xs.length; i++) { a += (xs[i] - mx) * (ys[i] - my); b += (xs[i] - mx) ** 2; } return a / b; };
const traits = { path: (h) => h.path, lean: (h) => h.lean, noise: (h) => h.noise };
const slopes = {};
for (const k in traits) {
  slopes[k] = { sd: Math.sqrt(vr(hs.map(traits[k]))), all: slope(pullP, hs.map(traits[k])), gbShare: slope(hs.map((h) => 100 * h.gb / h.ip), hs.map(traits[k])) };
  for (const t of ['gb', 'ld', 'fb']) { const sub = hs.filter((h) => h[t] >= 20); slopes[k][t] = slope(sub.map((h) => 100 * h[t + 'Pull'] / h[t]), sub.map(traits[k])); }
}
const kP = hs.map((h) => 100 * h.k / h.pa), bbP = hs.map((h) => 100 * h.bb / h.pa);
const out = {
  seed, tweak: process.env.B3_TWEAK || null, seconds: (Date.now() - t0) / 1000, n: hs.length,
  league: { runs: line['league.runs'], avg: line['league.avg'], obp: line['league.obp'], slg: line['league.slg'], hr: line['league.hr'],
    k: line['league.k_pct'], bb: line['league.bb_pct'], ppa: line['league.pitches_per_pa'],
    ba300: (line['real.DL .300 hitters'] + line['real.UL .300 hitters']) / 2,
    whiffSw: 100 * lg.wh / lg.sw, swing: 100 * lg.sw / lg.pit, foulSw: 100 * lg.foul / lg.sw, ipSw: 100 * lg.ip / lg.sw, called: 100 * lg.called / lg.pit,
    whiff2: 100 * lg.wh2 / lg.sw2, whiff01: 100 * lg.wh0 / lg.sw0, foul2: 100 * lg.foul2 / lg.sw2, swing2: 100 * lg.sw2 / lg.pit2,
    offWh: 100 * lg.offWh / lg.offSw, brkWh: 100 * lg.brkWh / lg.brkSw, fbWh: 100 * lg.fbWh / lg.fbSw,
    glanceSw: 100 * lg.glance / lg.sw, gbFoulSw: 100 * lg.gbFoul / lg.sw, airFoulSw: 100 * lg.airFoul / lg.sw,
    whiffByType: Object.fromEntries(Object.entries(lg.ty).map(([t, v]) => [t, { whiff: 100 * v.wh / v.sw, miss: B3.tune.TYPE[t] ? B3.tune.TYPE[t].miss : null, sw: v.sw }])),
    gbFoulShare: 100 * lg.gbFoul / (lg.gbFoul + lg.gbFair), gbFoulPulled: 100 * lg.gbFoulPull / Math.max(1, lg.gbFoul), gbFairPull: 100 * lg.gbFairPull / lg.gbFair },
  pull: Object.assign(pctl(pullP), { sdObs: Math.sqrt(vObs), sdBinom: Math.sqrt(binom), sdTrue: Math.sqrt(Math.max(0, vObs - binom)), meanIp: mean(hs.map((h) => h.ip)) }),
  pullFix: pctl(pullFix),
  pullAngleSd: Math.sqrt(vr(hs.map((h) => h.spS / h.ip))),
  r: { path: corr(pullP, hs.map((h) => h.path)), noise: corr(pullP, hs.map((h) => h.noise)), lean: corr(pullP, hs.map((h) => h.lean)),
    gbShare: corr(pullP, hs.map((h) => h.gb / h.ip)) },
  byType, slopes,
  k: pctl(kP), bb: pctl(bbP),
  avg: pctl(hs.map((h) => h.h / h.ab)), babip: pctl(hs.map((h) => (h.h - h.hr) / (h.ab - h.k - h.hr + h.sf))),
  avg502: pctl(hs.filter((h) => h.pa >= 502).map((h) => h.h / h.ab)),
  offWhiff: pctl(hs.filter((h) => h.offSw >= 30).map((h) => 100 * h.offWh / h.offSw)),
  whiff: pctl(hs.map((h) => 100 * h.wh / h.sw)),
};
const txt = JSON.stringify(out, (k, v) => (typeof v === 'number' ? Math.round(v * 1000) / 1000 : v), 1);
if (jsonOut) fs.writeFileSync(jsonOut, txt + '\n'); else console.log(txt);
