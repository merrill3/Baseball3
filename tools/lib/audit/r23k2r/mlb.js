'use strict';
// R2.3k2r (state.md 365; phase2-r23.md 6.3 item 1w, "k2r's fixes" (1)-(7)), step 1: MLB's tunnel residuals on the engine's own measure.
// Measuring only. Usage: node mlb.js --cache=DIR [--json=FILE] [--boot=1000]
// ---- PRE-REGISTRATION (Claude's defaults, written and committed before any number of this packet was computed) ----
// THE MEASURE (fix 2; k4d's engine.js -> k4/engine.js tunnel(), k2b's judge.js), applied to MLB's pitches unchanged:
//   pairs: consecutive pitches of one PA, both typed; DIFFERENT-type pairs are classed matched (<= 5.213 in) or unmatched (> 8.747 in) by the
//   early path's distance; the middle group and the same-type group are read beside. Only CHASE and WASTE second pitches (attack zone
//   band 3 or 4, k4o's lib.js bands on each pitch's own sz_top / sz_bot, the engine's fixed box on its side). Residual = swing less its
//   TYPE x COUNT (balls * 3 + strikes) x ATTACK-ZONE (chase / waste) stratum's mean, the mean taken over EVERY typed chase-or-waste pitch
//   of the sample itself (first pitches too), in points. The sample = one season (strata inside it); the pooled value = strata over the
//   three seasons pooled. Early-path definitions, all three read: 'formH3' (the packet's text: the engine's flight formula on H3's
//   definition), 'form30' (what the engine's judged measure actually reads: K4.tunnel uses form30; a finding, said in the report) and
//   'h3' (MLB's real path, k1's benchmark, +4.27 / -4.23, for reference). The target the rule restates = the pooled three-season value on
//   the measure the judge reads (form30) unless formH3 differs from it by more than the tolerance, in which case both are reported and
//   the reach check is run on both (a stop on either measure's wide reading is a stop).
// THE TOLERANCE (fix 3): max(1.0, the pitcher bootstrap's 95 % half-width) (1,000 draws of the 2024-26 pitchers, pooled sample, all of a
//   pitcher's pitches resampled together, the strata recomputed in each draw). The three seasons' range is reported, NOT part of the width.
// THE REACH CHECK (fix 1): the engine's floor on the matched side with tunnelHit at its floor of 0 is +5.05 (seed 2) to +5.58 (seed 1) at
//   an unmatched residual of -4.2 (state.md 330: seeds 1-2; a lower unmatched target lowers the floor: +5.19 at unmatched -3.51, +5.40
//   at -4.19, +2.98 at no tunnel term and -1.35). STOP if the matched target + its tolerance sits under +5.05 (the lowest floor read);
//   'borderline' (reported to the architect, still step-2-eligible only if the architect says so) if it sits in 5.05-5.58.
// FIX (7): STOP if the matched target is within 0.5 of +4.27 AND the unmatched within 0.5 of -4.23 ("about MLB's real-path values").
const fs = require('fs');
const cache = require('../cache');
const C = require('../r23k1b/common');
const L = require('../r23k4o/lib');

function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }
const COLS = ['game_pk', 'at_bat_number', 'pitch_number', 'pitcher', 'p_throws', 'stand', 'balls', 'strikes', 'pitch_type', 'description', 'release_speed', 'release_extension', 'release_pos_x', 'release_pos_z',
  'pfx_x', 'pfx_z', 'plate_x', 'plate_z', 'sz_top', 'sz_bot', 'vx0', 'vy0', 'vz0', 'ax', 'ay', 'az'];
const SWING = new Set(['swinging_strike', 'swinging_strike_blocked', 'foul', 'foul_tip', 'foul_bunt', 'hit_into_play', 'missed_bunt', 'bunt_foul_tip', 'foul_pitchout', 'swinging_pitchout']);
const fin = (...v) => v.every((x) => x !== null && Number.isFinite(x));
function tAt(r, y) { const disc = r.vy0 * r.vy0 - 2 * r.ay * (50 - y); if (disc < 0 || r.ay === 0) return null; return (-r.vy0 - Math.sqrt(disc)) / r.ay; }
function h3(r) { const t = tAt(r, 30); if (t === null) return null; return [r.release_pos_x + r.vx0 * t + 0.5 * r.ax * t * t, r.release_pos_z + r.vz0 * t + 0.5 * r.az * t * t]; }
const DEFS = ['h3', 'formH3', 'form30'], NS = 8 * 12 * 2, GN = ['same', 'matched', 'middle', 'unmatched'];
const NP = 4000, sk = (t, cc, band) => (t * 12 + cc) * 2 + (band - 3);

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
// per-pitcher aggregates of one season: all[p][s] = [n, swings] over every chase/waste pitch; grp[def][p][g][s] = [n, swings] over the pairs
function aggregate(S, X, P) {
  const all = new Float64Array(NP * NS * 2), grp = {};
  for (let i = 0; i < S.n; i++) { if (X.band[i] < 3 || X.sw[i] < 0) continue; const o = (S.pit[i] * NS + sk(S.t[i], S.cc[i], X.band[i])) * 2; all[o]++; all[o + 1] += X.sw[i]; }
  for (const d of DEFS) {
    const a = new Float64Array(NP * 4 * NS * 2);
    for (const i of P) {
      if (X.band[i] < 3 || X.sw[i] < 0) continue; const dd = C.dist(S, d, i, i - 1); if (!Number.isFinite(dd)) continue;
      const g = S.t[i] === S.t[i - 1] ? 0 : dd <= C.CUT[0] ? 1 : dd > C.CUT[1] ? 3 : 2, o = ((S.pit[i] * 4 + g) * NS + sk(S.t[i], S.cc[i], X.band[i])) * 2;
      a[o]++; a[o + 1] += X.sw[i];
    }
    grp[d] = a;
  }
  return { all, grp };
}
// residuals (points) and counts by group from summed arrays over the pitcher list idx (repeats allowed); `pools` = [aggregates of the seasons in the sample]
function measure(pools, idx, d) {
  const A = new Float64Array(NS * 2), G = new Float64Array(4 * NS * 2);
  for (const p of idx) for (const Q of pools) {
    for (let j = 0; j < NS * 2; j++) A[j] += Q.all[p * NS * 2 + j];
    const gg = Q.grp[d], o = p * 4 * NS * 2; for (let j = 0; j < 4 * NS * 2; j++) G[j] += gg[o + j];
  }
  const out = { n: [0, 0, 0, 0], res: [0, 0, 0, 0] };
  for (let g = 0; g < 4; g++) {
    let n = 0, r = 0;
    for (let s = 0; s < NS; s++) { const gn = G[(g * NS + s) * 2], gs = G[(g * NS + s) * 2 + 1], an = A[s * 2]; if (gn) { n += gn; r += gs - gn * A[s * 2 + 1] / an; } }
    out.n[g] = n; out.res[g] = n ? 100 * r / n : NaN;
  }
  return out;
}
async function main() {
  const dir = arg('cache'), BOOT = Number(arg('boot', 1000)), years = [2024, 2025, 2026], t0 = Date.now(), pits = new Map(), res = { years: {}, defs: DEFS };
  const agg = {}; const mixAll = {};
  for (const y of years) {
    const { S, X, skipped } = await season(dir, y, pits), P = C.pairs(S); agg[y] = aggregate(S, X, P);
    console.error(y, S.n, 'pitches', skipped, 'skipped', Math.round((Date.now() - t0) / 1000) + ' s');
    res.years[y] = { pitches: S.n, skipped, pairs: P.length };
  }
  const idxAll = Array.from({ length: pits.size }, (_, i) => i);
  res.pitchers = pits.size;
  for (const d of DEFS) {
    res.years[d] = {}; for (const y of years) { const m = measure([agg[y]], idxAll, d); res.years[d][y] = m; }
    const m = measure(years.map((y) => agg[y]), idxAll, d); res[d] = { pooledStrata: m };
    // pooled across seasons with each season's own strata (pair-count weighted mean of the seasons' residuals)
    const w = years.map((y) => res.years[d][y]); res[d].seasonStrata = GN.map((_, g) => w.reduce((s, q) => s + q.res[g] * q.n[g], 0) / w.reduce((s, q) => s + q.n[g], 0));
    // mix: group shares of chase/waste second pitches (all pairs) and of the different-type ones
    const nn = m.n, tot = nn.reduce((a, b) => a + b, 0), diff = nn[1] + nn[2] + nn[3];
    res[d].mix = { share_all: nn.map((x) => 100 * x / tot), share_diff: [NaN, 100 * nn[1] / diff, 100 * nn[2] / diff, 100 * nn[3] / diff] };
    // the pitcher bootstrap on the pooled sample (strata recomputed in each draw)
    let s = 20261219; const rnd = (n) => { s = (Math.imul(s, 1664525) + 1013904223) >>> 0; return Math.floor((s / 4294967296) * n); };
    const used = idxAll.filter((p) => years.some((y) => agg[y].all.slice(p * NS * 2, (p + 1) * NS * 2).some((v) => v > 0))), draws = [[], [], [], []];
    for (let b = 0; b < BOOT; b++) { const idx = new Array(used.length); for (let j = 0; j < used.length; j++) idx[j] = used[rnd(used.length)]; const r = measure(years.map((y) => agg[y]), idx, d).res; for (let g = 0; g < 4; g++) draws[g].push(r[g]); }
    res[d].boot = draws.map((v) => { v = v.filter(Number.isFinite).sort((a, b) => a - b); return [v[Math.floor(0.025 * (v.length - 1))], v[Math.ceil(0.975 * (v.length - 1))]]; });
    console.error(d, 'done', Math.round((Date.now() - t0) / 1000) + ' s');
  }
  res.runtime_s = Math.round((Date.now() - t0) / 1000);
  if (arg('json')) fs.writeFileSync(arg('json'), JSON.stringify(res, null, 1));
  for (const d of DEFS) { const r = res[d]; console.log(d, 'pooled', JSON.stringify(r.pooledStrata.res.map((x) => +x.toFixed(2))), 'seasonStrata', JSON.stringify(r.seasonStrata.map((x) => +x.toFixed(2))), 'boot', JSON.stringify(r.boot.map((b) => b.map((x) => +x.toFixed(2)))), 'mix', JSON.stringify(r.mix.share_all.map((x) => +x.toFixed(1))), JSON.stringify(r.mix.share_diff.map((x) => +x.toFixed(1)))); for (const y of years) console.log('  ', y, JSON.stringify(res.years[d][y].res.map((x) => +x.toFixed(2))), JSON.stringify(res.years[d][y].n)); }
}
main();
