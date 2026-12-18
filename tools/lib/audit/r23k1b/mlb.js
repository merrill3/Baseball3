'use strict';
// R2.3k1b, MLB side (cache v2). Usage: node tools/lib/audit/r23k1b/mlb.js --cache=DIR [--years=2024] [--json=FILE]
// Builds the pitch store (common.js) for each season: H3's early path (the benchmark), the real y = 30 ft position, and the engine's
// formula on MLB's own inputs (release, plate spot, pfx, speed, extension), and prints the groups' shares per definition, the type
// pairs, the release by type within a pitcher, and the sequence (the pair mix; the shuffled-previous arsenal-only share).
// Pre-registration: common.js's header (written before any number was computed).
const fs = require('fs');
const path = require('path');
const cache = require('../cache');
const C = require('./common');

function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }
const COLS = ['game_pk', 'at_bat_number', 'pitch_number', 'pitcher', 'p_throws', 'stand', 'balls', 'strikes', 'pitch_type', 'release_speed', 'release_extension', 'release_pos_x', 'release_pos_z',
  'pfx_x', 'pfx_z', 'plate_x', 'plate_z', 'vx0', 'vy0', 'vz0', 'ax', 'ay', 'az'];
const fin = (...v) => v.every((x) => x !== null && Number.isFinite(x));

// Position at y (ft) from Statcast's fit at y = 50 (t = 0), offset from p50.
function tAt(r, y) { const disc = r.vy0 * r.vy0 - 2 * r.ay * (50 - y); if (disc < 0 || r.ay === 0) return null; return (-r.vy0 - Math.sqrt(disc)) / r.ay; }
function eps(r) {
  const t30 = tAt(r, 30), tp = tAt(r, 17 / 12); if (t30 === null || tp === null) return null;
  const mv = (t) => [r.vx0 * t + 0.5 * r.ax * t * t, r.vz0 * t + 0.5 * r.az * t * t];
  const a = mv(t30), b = mv(tp), p50 = [r.plate_x - b[0], r.plate_z - b[1]];
  return { h3: [r.release_pos_x + a[0], r.release_pos_z + a[1]], true30: [p50[0] + a[0], p50[1] + a[1]] };
}

async function season(dir, year) {
  const S = C.store(800000, ['h3', 'true30', 'formH3', 'form30']), games = new Map(), pits = new Map();
  let skipped = 0;
  await cache.each(dir, (r) => {
    let g = games.get(r.game_pk); if (g === undefined) { g = games.size; games.set(r.game_pk, g); }
    const t = C.typeIndex(r.pitch_type);
    if (t < 0 || !fin(r.release_speed, r.release_extension, r.release_pos_x, r.release_pos_z, r.pfx_x, r.pfx_z, r.plate_x, r.plate_z, r.vx0, r.vy0, r.vz0, r.ax, r.ay, r.az)) { skipped++; return; }
    const e = eps(r); if (!e) { skipped++; return; }
    let p = pits.get(r.pitcher); if (p === undefined) { p = pits.size; pits.set(r.pitcher, p); }
    C.add(S, C.FLIGHT, { pit: p, pa: g * 1000 + r.at_bat_number, num: r.pitch_number, t, m: r.p_throws === 'L' ? -1 : 1, spd: r.release_speed, ext: r.release_extension,
      rx: r.release_pos_x, rz: r.release_pos_z, px: r.plate_x, pz: r.plate_z, hx: 12 * r.pfx_x, ivb: 12 * r.pfx_z, cc: r.balls * 3 + r.strikes, ep: e });
  }, { years: [year], cols: COLS });
  return { S, skipped };
}

const { releaseByType, shuffled, sequence } = require('./mlb-lib');

async function main() {
  const dir = arg('cache'), years = arg('years', '2024').split(',').map(Number), out = arg('json', null), t0 = Date.now(), res = { years: {} };
  for (const y of years) {
    const { S, skipped } = await season(dir, y), P = C.pairs(S), R = { pitches: S.n, skipped, pairs: P.length, groups: {} };
    for (const d of S.defs) R.groups[d] = C.groups(S, P, d);
    if (y === years[0]) {
      R.byPair = C.byPair(S, P, 'h3');
      R.byPairForm = C.byPair(S, P, 'formH3');
      R.release = releaseByType(S);
      R.shuffled = { h3: shuffled(S, P, 'h3', 7), formH3: shuffled(S, P, 'formH3', 7) };
      R.sequence = sequence(S, P);
      // The residual of the formula against H3's (in), MLB only: mean and SD of |h3 - formH3|.
      let n = 0, sx = 0, sz = 0, q = 0; for (let i = 0; i < S.n; i++) { const dx = 12 * (S.ep.h3[0][i] - S.ep.formH3[0][i]), dz = 12 * (S.ep.h3[1][i] - S.ep.formH3[1][i]); if (!Number.isFinite(dx + dz)) continue; n++; sx += dx; sz += dz; q += dx * dx + dz * dz; }
      R.formula_residual_in = { mean_x: C.sig(sx / n), mean_z: C.sig(sz / n), rms: C.sig(Math.sqrt(q / n)) };
      const tab = C.pairTable(S, P); R.pairMix = {}; for (const k of tab.keys) R.pairMix[k] = (R.pairMix[k] || 0) + 1;
      if (arg('table')) fs.writeFileSync(arg('table'), JSON.stringify({ keys: tab.keys, G: tab.G.map((g) => g.map((v) => Math.round(v * 1000) / 1000)) }));
    }
    res.years[y] = R;
    console.error(y, S.n, 'pitches', Math.round((Date.now() - t0) / 1000) + ' s');
  }
  res.runtime_s = Math.round((Date.now() - t0) / 1000);
  if (out) fs.writeFileSync(out, JSON.stringify(res, null, 1));
  const y0 = res.years[years[0]];
  console.log(JSON.stringify({ groups: Object.fromEntries(Object.entries(res.years).map(([y, r]) => [y, r.groups])), release: y0.release, shuffled: y0.shuffled, residual: y0.formula_residual_in, same: y0.sequence.same_share }, null, 1));
}
main();
