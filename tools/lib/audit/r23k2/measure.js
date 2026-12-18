'use strict';
// R2.3k2 (docs/overhaul/phase2-r23.md 6.3 item 3b): measures the tunnel term, Craftiness and Game Calling on the engine. Measuring
// only. Tune overrides on the command line (--tunnel= --choice= --pay= --call=) are set on B3.tune in memory.
// Usage: node tools/lib/audit/r23k2/measure.js MODE [--games=2000] [--seed=1] [--json=FILE] [overrides]
//   grad    games between average teams; the second+ pitches of each PA by the early-path distance (thrown, as MLB's Statcast) to
//           the previous pitch: same type / matched (<= 5.213 in, MLB's tercile cut) / middle / unmatched (> 8.747 in); each group's
//           chase (a swing at R2.3k1's attack zones chase and waste) less its expected from the type x count x attack-zone stratum, in
//           points (MLB 2024: +1.12 / +4.27 / +0.84 / -4.23; r23k1/out/mlb.json).
//   league  as grad on a season of a generated league (--seed: the league's), its own players' ratings.
//   excess  the choice excess at each Craftiness (--levels=20,35,50,65,80; every pitcher there, catchers at --gc=50, or at each level
//           of --gclevels with pitchers at --craft): the matched share of second pitches less that of the same pitches after a
//           random previous pitch of the same pitcher (shuffled), points; the slope per z (12.2 points) is the spread of a league
//           drawn N(50, 12.2) (MLB true SD: pitchers 2.38, catchers 0.80).
//   worth   paired replays (tools/lib/value.js): Craftiness +10 for every pitcher, and Game Calling +10 for every catcher, each
//           against the same staff; the staffs' Craftiness spread as a league's (50 + 12.2 x a z from the player's id; Claude's
//           default), catchers' Game Calling likewise. Runs a team-game per +10 (the pitching side's gain, plus), with the SE.
const fs = require('fs');
const { loadCore } = require('../../load');
const V = require('../../value');
const Z = require('../zones');

function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }
const sig = (x) => (Number.isFinite(x) ? Number(x.toPrecision(4)) : null);
const TY = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'], ZN = { heart: 0, shadowIn: 1, shadowOut: 2, chase: 3, waste: 4 };
const CUTS = [5.213, 8.747], pad = 1.45 / 12;

function setup(B3) {
  const P = B3.tune.PITCH, K = B3.tune.RATE.craft;
  if (arg('tunnel')) P.tunnel = Number(arg('tunnel'));
  if (arg('choice')) K.choice = Number(arg('choice'));
  if (arg('pay')) K.pay = Number(arg('pay'));
  if (arg('call')) K.call = Number(arg('call'));
  return { tunnel: P.tunnel, choice: K.choice, pay: K.pay, call: K.call };
}

// Logs every pitch: { pid, t, cc, d (inches to the previous, -1 none), same, zone, sw, ep, pt (previous type) }.
function logger(B3, log) {
  const throw0 = B3.pitch.throw, resolve0 = B3.pitch.resolve;
  B3.pitch.throw = function (g, a) {
    const pv = g.balls === 0 && g.strikes === 0 ? null : g.tun, cc = g.balls * 3 + g.strikes;
    const out = throw0(g, a);
    const w = B3.pitch.who(g);
    g.__rec = { pid: (1 - g.half) + ':' + g.teams[1 - g.half].pitcher, t: TY.indexOf(a.type), cc, ep: out.ep, d: pv ? 12 * Math.hypot(out.ep[0] - pv.ep[0], out.ep[1] - pv.ep[1]) : -1, same: pv ? (pv.type === a.type ? 1 : 0) : -1 };
    return out;
  };
  B3.pitch.resolve = function (g, pitch, swing) {
    const r = resolve0(g, pitch, swing), rec = g.__rec;
    if (rec) { rec.zone = ZN[Z.attack(pitch.x, pitch.z, 3.5 - pad, 1.6 + pad)]; rec.sw = swing.swing ? 1 : 0; log.push(rec); g.__rec = null; }
    return r;
  };
}

function play(B3, games, seed, set) {
  for (let n = 0; n < games; n++) {
    const g = B3.game.create(Object.assign(V.teams(set), { type: 'regular', rng: B3.rng.create('k2:' + seed + ':' + n) }));
    const cpu = B3.manager.cpu;
    B3.game.play(g, [cpu, cpu]);
  }
}

function grad(log) {
  const L = log.filter((r) => r.d >= 0 && r.t >= 0), grp = (r) => (r.same ? 0 : r.d <= CUTS[0] ? 1 : r.d > CUTS[1] ? 3 : 2), st = (r) => (r.t * 12 + r.cc) * 5 + r.zone;
  const S = new Map(); for (const r of L) if (r.zone >= 3) { const k = st(r); const a = S.get(k) || [0, 0]; a[0]++; a[1] += r.sw; S.set(k, a); }
  const G = [0, 1, 2, 3].map(() => [0, 0, 0, 0]);
  for (const r of L) { const g = G[grp(r)]; g[3]++; if (r.zone >= 3) { const a = S.get(st(r)); g[0] += r.sw; g[1] += a[1] / a[0]; g[2]++; } }
  const out = {}; ['same', 'matched', 'middle', 'unmatched'].forEach((n, i) => { const g = G[i]; out[n] = { share: sig(g[3] / L.length), chase_pct: sig(100 * g[0] / g[2]), chase_pts: sig(100 * (g[0] - g[1]) / g[2]) }; });
  return out;
}

// The choice excess, points: matched share of second+ pitches less after a shuffled previous pitch of the same pitcher.
function excess(log, seed) {
  const rng = require('../../load').loadCore().rng.create('k2x:' + seed), by = new Map();
  for (const r of log) { if (!by.has(r.pid)) by.set(r.pid, []); by.get(r.pid).push(r); }
  let n = 0, obs = 0, sh = 0;
  for (const rows of by.values()) {
    const prevs = []; for (let i = 1; i < rows.length; i++) if (rows[i].d >= 0) prevs.push(rows[i - 1]);
    for (let i = 1; i < rows.length; i++) {
      const r = rows[i]; if (r.d < 0) continue;
      n++; if (!r.same && r.d <= CUTS[0]) obs++;
      const p = prevs[Math.floor(rng.next() * prevs.length)];
      if (TY[p.t] !== TY[r.t] && 12 * Math.hypot(r.ep[0] - p.ep[0], r.ep[1] - p.ep[1]) <= CUTS[0]) sh++;
    }
  }
  return { n, matched_pct: sig(100 * obs / n), shuffled_pct: sig(100 * sh / n), excess_pts: sig(100 * (obs - sh) / n) };
}

function main() {
  const mode = process.argv[2], games = parseInt(arg('games', '2000'), 10), seed = arg('seed', '1'), out = arg('json', null), t0 = Date.now();
  const B3 = loadCore(), knobs = setup(B3), res = { mode, games, seed, knobs };
  if (mode === 'grad') {
    const log = []; logger(B3, log); play(B3, games, seed, null);
    res.pitches = log.length; res.groups = grad(log); res.excess = excess(log, seed);
  } else if (mode === 'league') {
    // A season of a generated league (seasontest's: B3.league.create, B3.season.sim), its pitchers' own Craftiness and catchers'.
    const log = []; logger(B3, log);
    const L = B3.league.create(seed), S = B3.season.create(L, {}); B3.season.sim(L, S);
    res.pitches = log.length; res.groups = grad(log); res.excess = excess(log, seed);
  } else if (mode === 'excess') {
    const log = []; logger(B3, log);
    const lv = arg('gclevels') ? arg('gclevels').split(',').map(Number) : arg('levels', '20,35,50,65,80').split(',').map(Number), gcMode = !!arg('gclevels');
    res.levels = [];
    for (const v of lv) {
      log.length = 0;
      const set = (p, kind, pos) => { if (kind === 'pitcher') p.ratings.craftiness = gcMode ? Number(arg('craft', '50')) : v; if (pos === 'C') p.ratings.gameCalling = gcMode ? v : Number(arg('gc', '50')); };
      play(B3, games, seed + ':' + v, set);
      res.levels.push(Object.assign({ level: v }, excess(log, seed), { groups: grad(log) }));
    }
    const xs = res.levels.map((l) => (l.level - 50) / 12.2), ys = res.levels.map((l) => l.excess_pts), mx = xs.reduce((a, b) => a + b) / xs.length, my = ys.reduce((a, b) => a + b) / ys.length;
    res.slope_pts_per_z = sig(xs.reduce((a, x, i) => a + (x - mx) * (ys[i] - my), 0) / xs.reduce((a, x) => a + (x - mx) ** 2, 0));
  } else if (mode === 'worth') {
    const id = (p, tag) => 50 + 12.2 * B3.ratings.idZ(p, tag);
    const staff = (dc, dg) => (p, kind, pos) => { if (kind === 'pitcher') p.ratings.craftiness = Math.round(id(p, 'craftiness') + dc); if (pos === 'C') p.ratings.gameCalling = Math.round(id(p, 'gameCalling') + dg); };
    // Central differences (Claude's default: the choice re-draws pitches, so pairs part often and +10 alone is noise-bound): every
    // pitcher's (catcher's) rating -delta and +delta against the same staff, per +10 = the run gap / (2 delta / 10).
    const D = Number(arg('delta', '15')), s = V.sample(B3, games, 'k2w:' + seed, staff(0, 0));
    const one = (lo, hi) => {
      const a = V.measure(B3, s, lo, { keep: true }), b = V.measure(B3, s, hi, { keep: true }), n = a.vals.length;
      let mean = 0, sd = 0; for (let i = 0; i < n; i++) mean += a.vals[i] - b.vals[i]; mean /= n; for (let i = 0; i < n; i++) sd += (a.vals[i] - b.vals[i] - mean) ** 2; sd = Math.sqrt(sd / (n - 1));
      const rate = (mm, x, y) => 100 * mm.counts[x] / mm.counts[y], f = 10 / (2 * D);
      return { per10: sig(V.runs(s, b, a) * f), se: sig(sd / Math.sqrt(n) * s.paPerTeamGame * f), n, dK_pts_per10: sig((rate(b, 'K', 'pa') - rate(a, 'K', 'pa')) * f), dBB_pts_per10: sig((rate(b, 'BB', 'pa') - rate(a, 'BB', 'pa')) * f), dChase_pts_per10: sig((rate(b, 'ozsw', 'oz') - rate(a, 'ozsw', 'oz')) * f) };
    };
    res.delta = D; res.craftiness = one(staff(-D, 0), staff(D, 0)); res.gameCalling = one(staff(0, -D), staff(0, D));
  } else throw new Error('mode: grad, excess or worth');
  res.runtime_s = Math.round((Date.now() - t0) / 1000);
  if (out) fs.writeFileSync(out, JSON.stringify(res, null, 1));
  console.log(JSON.stringify(res, null, 1));
}
main();
