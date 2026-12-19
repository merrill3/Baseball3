'use strict';
// R2.3k4o (state.md 358), MLB side. Usage: node tools/lib/audit/r23k4o/mlb.js --cache=DIR [--years=2024,2025,2026] [--json=FILE] [--boot=1000]
// cache v2. Reads the shared pre-registration in lib.js (bands, distances off the edge, count groups, pairs) over every typed pitch with a
// finite plate spot, sz_top / sz_bot and the early path's columns (the k4m / k4b filter, plus sz_top and sz_bot). Per season and pooled:
// (a) band shares by count group and cell and by type, the distance off the edge (median, quartiles), the sides; (b) the heart share
// by group; (c) the pair splits.
// ---- THE FORK (fix 6; written before any number was read) ----
// MLB's interval for a statistic = the union of (i) the 2.5 and 97.5 percentiles of a pitcher bootstrap (BOOT = 1,000 draws of the 2024-26
// pitchers, all of a pitcher's pitches resampled together; fixed LCG seed) and (ii) the three seasons' own values (their min and max).
//   FARTHER OUT: the build's behind-group waste share OR its behind-group median distance off the edge is above MLB's upper bound, by the
//   build's mean over seeds 31-36 AND at least 5 of the 6 seeds; the all-counts and the other groups are printed beside (the fork reads the
//   behind group first: the hypothesis is "most of all when behind").
//   Branch (i)   farther out AND the probe (e) takes both the behind zone % and the chase-and-waste second pitches' unmatched share at least
//                halfway from the build's value to MLB's, at one point, beyond twice the build's seed SD (seeds 31-36).
//   Branch (ii)  farther out AND at one point only one of the two reaches halfway (that one is built in step 2; the other stays logged).
//   Branch (ii-0) (a case the fork did not name; Claude's default): farther out AND neither reaches halfway at any point: logged, no lever.
//   Branch (iii-a) not farther out AND the chase-and-waste unmatched share is inside MLB's interval or under it: refuted; both stay logged.
//   Branch (iii-b) not farther out but the chase-and-waste unmatched share is over MLB's upper bound: the bands sit on MLB's and the type
//                spots are off (k1b's root): logged for the pitch-location pass.
const fs = require('fs');
const cache = require('../cache');
const C = require('../r23k1b/common');
const L = require('./lib');

function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }
const COLS = ['game_pk', 'at_bat_number', 'pitch_number', 'pitcher', 'p_throws', 'stand', 'balls', 'strikes', 'pitch_type', 'description', 'release_speed', 'release_extension', 'release_pos_x', 'release_pos_z',
  'pfx_x', 'pfx_z', 'plate_x', 'plate_z', 'sz_top', 'sz_bot', 'vx0', 'vy0', 'vz0', 'ax', 'ay', 'az'];
const SWING = new Set(['swinging_strike', 'swinging_strike_blocked', 'foul', 'foul_tip', 'foul_bunt', 'hit_into_play', 'missed_bunt', 'bunt_foul_tip', 'foul_pitchout', 'swinging_pitchout']);
const fin = (...v) => v.every((x) => x !== null && Number.isFinite(x));
function tAt(r, y) { const disc = r.vy0 * r.vy0 - 2 * r.ay * (50 - y); if (disc < 0 || r.ay === 0) return null; return (-r.vy0 - Math.sqrt(disc)) / r.ay; }
function h3(r) { const t = tAt(r, 30); if (t === null) return null; return [r.release_pos_x + r.vx0 * t + 0.5 * r.ax * t * t, r.release_pos_z + r.vz0 * t + 0.5 * r.az * t * t]; }

async function season(dir, year, pits) {
  const S = C.store(820000, ['h3', 'formH3', 'form30']), X = L.makeX(820000), games = new Map(); let skipped = 0;
  await cache.each(dir, (r) => {
    let g = games.get(r.game_pk); if (g === undefined) { g = games.size; games.set(r.game_pk, g); }
    const t = C.typeIndex(r.pitch_type);
    if (t < 0 || !fin(r.release_speed, r.release_extension, r.release_pos_x, r.release_pos_z, r.pfx_x, r.pfx_z, r.plate_x, r.plate_z, r.sz_top, r.sz_bot, r.vx0, r.vy0, r.vz0, r.ax, r.ay, r.az)) { skipped++; return; }
    const e = h3(r); if (!e) { skipped++; return; }
    let p = pits.get(r.pitcher); if (p === undefined) { p = pits.size; pits.set(r.pitcher, p); }
    const i = C.add(S, C.FLIGHT, { pit: p, pa: g * 1000 + r.at_bat_number, num: r.pitch_number, t, m: r.p_throws === 'L' ? -1 : 1, spd: r.release_speed, ext: r.release_extension,
      rx: r.release_pos_x, rz: r.release_pos_z, px: r.plate_x, pz: r.plate_z, hx: 12 * r.pfx_x, ivb: 12 * r.pfx_z, cc: r.balls * 3 + r.strikes, ep: { h3: e } });
    if (i >= 0) L.place(X, i, { x: r.plate_x, z: r.plate_z, zt: r.sz_top + L.R, zb: r.sz_bot - L.R, away: r.stand === 'L' ? -1 : 1, sw: SWING.has(r.description) ? 1 : 0 });
  }, { years: [year], cols: COLS });
  return { S, X, skipped };
}
const sum = (A, B) => { for (let i = 0; i < A.cnt.length; i++) A.cnt[i] += B.cnt[i]; for (let i = 0; i < A.hist.length; i++) A.hist[i] += B.hist[i]; };
async function main() {
  const dir = arg('cache'), years = arg('years', '2024,2025,2026').split(',').map(Number), BOOT = Number(arg('boot', 1000)), t0 = Date.now(), res = { years: {}, boot: BOOT };
  const pits = new Map(), NP = 4000, tot = { cnt: new Float64Array(NP * 5 * L.NC), hist: new Float32Array(NP * 5 * L.NB), nPit: NP };
  for (const y of years) {
    const { S, X, skipped } = await season(dir, y, pits), P = C.pairs(S), A = L.accumulate(S, X, P, NP);
    if (pits.size > NP) throw new Error('more pitchers than ' + NP);
    sum(tot, A);
    // information only: the same pair classes on MLB's real early path ('h3', k1's benchmark): unmatched / all pairs, all and second pitch chase or waste
    const hh = { n: 0, unm: 0, cw: 0, cwUnm: 0, matched: 0 };
    for (const i of P) { const d = C.dist(S, 'h3', i, i - 1); if (!Number.isFinite(d) || X.band[i] < 0) continue; hh.n++; const u = S.t[i] !== S.t[i - 1] && d > C.CUT[1]; if (u) hh.unm++; if (S.t[i] !== S.t[i - 1] && d <= C.CUT[0]) hh.matched++; if (X.band[i] >= 3) { hh.cw++; if (u) hh.cwUnm++; } }
    res.years[y] = { pitches: S.n, skipped, pairs: P.length, groups: L.pooled(A), detail: L.detail(S, X, P), h3: { unm: 100 * hh.unm / hh.n, cwUnm: 100 * hh.cwUnm / hh.cw, matched: 100 * hh.matched / hh.n } };
    console.error(y, S.n, 'pitches', Math.round((Date.now() - t0) / 1000) + ' s');
  }
  res.pooled = { groups: L.pooled(tot), pitchers: pits.size };
  const KEYS = ['zone', 'heart', 'shadowIn', 'shadowOut', 'chase', 'waste', 'split', 'med', 'q1', 'q3', 'cwUnm', 'unm', 'unmDiff', 'matched', 'chasePct'];
  res.interval = L.bootstrap(tot, KEYS, L.GA, BOOT); // 95 % pitcher-bootstrap; the seasons' min / max are added by fork.js
  res.runtime_s = Math.round((Date.now() - t0) / 1000);
  if (arg('json')) fs.writeFileSync(arg('json'), JSON.stringify(res, null, 1));
  const g = res.pooled.groups; for (const k of L.GA) console.log(k, JSON.stringify({ n: g[k].n, zone: +g[k].zone.toFixed(2), waste: +g[k].waste.toFixed(2), med: +g[k].med.toFixed(3), cwUnm: +g[k].cwUnm.toFixed(1), unm: +g[k].unm.toFixed(1) }));
}
main();
