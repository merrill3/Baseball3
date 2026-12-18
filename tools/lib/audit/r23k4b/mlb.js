'use strict';
// R2.3k4b (state.md 287), MLB side. Usage: node tools/lib/audit/r23k4b/mlb.js --cache=DIR [--years=2024,2025,2026] [--json=FILE]
// cache v2. Per season: k1b's pitch store (common.js: release, plate spot, break, the formH3 early path; Statcast's own 'h3' path
// beside it), then scatter.js's spreads. Pre-registration: scatter.js's header.
const fs = require('fs');
const cache = require('../cache');
const C = require('../r23k1b/common');
const SC = require('./scatter');

function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }
const COLS = ['game_pk', 'at_bat_number', 'pitch_number', 'pitcher', 'p_throws', 'balls', 'strikes', 'pitch_type', 'release_speed', 'release_extension', 'release_pos_x', 'release_pos_z',
  'pfx_x', 'pfx_z', 'plate_x', 'plate_z', 'vx0', 'vy0', 'vz0', 'ax', 'ay', 'az'];
const fin = (...v) => v.every((x) => x !== null && Number.isFinite(x));
function tAt(r, y) { const disc = r.vy0 * r.vy0 - 2 * r.ay * (50 - y); if (disc < 0 || r.ay === 0) return null; return (-r.vy0 - Math.sqrt(disc)) / r.ay; }
function h3(r) { const t = tAt(r, 30); if (t === null) return null; return [r.release_pos_x + r.vx0 * t + 0.5 * r.ax * t * t, r.release_pos_z + r.vz0 * t + 0.5 * r.az * t * t]; }

async function season(dir, year) {
  const S = C.store(820000, ['h3', 'formH3', 'form30']), games = new Map(), pits = new Map(); let skipped = 0;
  await cache.each(dir, (r) => {
    let g = games.get(r.game_pk); if (g === undefined) { g = games.size; games.set(r.game_pk, g); }
    const t = C.typeIndex(r.pitch_type);
    if (t < 0 || !fin(r.release_speed, r.release_extension, r.release_pos_x, r.release_pos_z, r.pfx_x, r.pfx_z, r.plate_x, r.plate_z, r.vx0, r.vy0, r.vz0, r.ax, r.ay, r.az)) { skipped++; return; }
    const e = h3(r); if (!e) { skipped++; return; }
    let p = pits.get(r.pitcher); if (p === undefined) { p = pits.size; pits.set(r.pitcher, p); }
    C.add(S, C.FLIGHT, { pit: p, pa: g * 1000 + r.at_bat_number, num: r.pitch_number, t, m: r.p_throws === 'L' ? -1 : 1, spd: r.release_speed, ext: r.release_extension,
      rx: r.release_pos_x, rz: r.release_pos_z, px: r.plate_x, pz: r.plate_z, hx: 12 * r.pfx_x, ivb: 12 * r.pfx_z, cc: r.balls * 3 + r.strikes, ep: { h3: e } });
  }, { years: [year], cols: COLS });
  return { S, skipped };
}

async function main() {
  const dir = arg('cache'), years = arg('years', '2024,2025,2026').split(',').map(Number), t0 = Date.now(), res = { years: {} };
  for (const y of years) {
    const { S, skipped } = await season(dir, y), P = C.pairs(S);
    const R = SC.measure(S, P); R.skipped = skipped; R.groups = C.groups(S, P, 'formH3');
    res.years[y] = R;
    console.error(y, S.n, 'pitches', Math.round((Date.now() - t0) / 1000) + ' s');
  }
  res.runtime_s = Math.round((Date.now() - t0) / 1000);
  if (arg('json')) fs.writeFileSync(arg('json'), JSON.stringify(res, null, 1));
  const y0 = res.years[years[0]];
  console.log(JSON.stringify({ groups: y0.groups, pairs: y0.pairs, FF: y0.types.FF && y0.types.FF.p2p }, null, 1));
}
main();
