'use strict';
// R2.3k4 (docs/overhaul/phase2-r23.md 6.3 item 3d; state.md 281): CPU.pitch.typeSpot measured from cache v2, not fitted.
// Usage: node tools/lib/audit/r23k4/mlb-spot.js --cache=DIR [--years=2024,2025,2026] [--json=FILE]
//
// ---- PRE-REGISTRATION (Claude's defaults, written before any number was computed) ----
// - Types: the engine's eight (FF SI FC SL ST CU CH FS), MLB's folded as k1b's common.js (KC SV CS -> CU, FO SC -> FS).
// - A unit is a pitcher-season (pitcher x game_year). Its offset for type t: the mean plate spot (plate_x, plate_z, ft) of its t
//   pitches less the mean of its four-seamers (FF), both with x mirrored for a left-hander (x' = x for a right-hander, -x for a
//   left-hander: + is the pitcher's glove side; the catcher's view). FF's own offset is 0 by definition.
// - A unit counts with at least MIN (30) pitches of t and 30 four-seamers (k1b's floor).
// - The league offset: the mean of the units' offsets weighted by the unit's t pitches (Claude's default: the pitch-level effect,
//   as the engine applies it per pitch). Printed beside it: the unweighted mean, the SD across units, n units, and the same
//   split by the batter's side (same / opposite hand; info only: the spec is by pitcher hand, mirrored).
// - Seasons 2024-26 pooled (each season also printed). Pitches with a missing plate spot are dropped.
const fs = require('fs');
const cache = require('../cache');
const C = require('../r23k1b/common');

function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }
const COLS = ['game_date', 'pitcher', 'p_throws', 'stand', 'pitch_type', 'plate_x', 'plate_z'];
const MIN = 30;

async function main() {
  const dir = arg('cache'), years = arg('years', '2024,2025,2026').split(',').map(Number);
  // acc key: unit|side(0 all,1 same,2 opp)|t -> [n, sx, sz]
  const acc = new Map(); let rows = 0, dropped = 0;
  await cache.each(dir, (r) => {
    rows++;
    const t = C.typeIndex(r.pitch_type);
    if (t < 0 || r.plate_x === null || r.plate_z === null || !Number.isFinite(r.plate_x) || !Number.isFinite(r.plate_z)) { dropped++; return; }
    const y = Number(String(r.game_date).slice(0, 4)), m = r.p_throws === 'L' ? -1 : 1;
    const side = r.stand === r.p_throws ? 1 : 2;
    for (const s of [0, side]) {
      const k = y + ':' + r.pitcher + '|' + s + '|' + t; let o = acc.get(k); if (!o) { o = [0, 0, 0]; acc.set(k, o); }
      o[0]++; o[1] += m * r.plate_x; o[2] += r.plate_z;
    }
  }, { years, cols: COLS });
  const units = new Set(); for (const k of acc.keys()) units.add(k.split('|')[0]);
  function league(filterYear, side) {
    const out = {};
    for (let t = 0; t < 8; t++) {
      let w = 0, sx = 0, sz = 0, n = 0, ux = 0, uz = 0, qx = 0, qz = 0;
      for (const u of units) {
        if (filterYear && !u.startsWith(filterYear + ':')) continue;
        const a = acc.get(u + '|' + side + '|' + t), f = acc.get(u + '|' + side + '|0');
        if (!a || !f || a[0] < MIN || f[0] < MIN) continue;
        const dx = a[1] / a[0] - f[1] / f[0], dz = a[2] / a[0] - f[2] / f[0];
        w += a[0]; sx += a[0] * dx; sz += a[0] * dz; n++; ux += dx; uz += dz; qx += dx * dx; qz += dz * dz;
      }
      if (n) out[C.TY[t]] = { x: C.sig(sx / w), z: C.sig(sz / w), x_unw: C.sig(ux / n), z_unw: C.sig(uz / n), sd_x: C.sig(Math.sqrt(qx / n - (ux / n) ** 2)), sd_z: C.sig(Math.sqrt(qz / n - (uz / n) ** 2)), units: n, pitches: w };
    }
    return out;
  }
  const R = { years, rows, dropped, min: MIN, pooled: league(null, 0), bySide: { same: league(null, 1), opposite: league(null, 2) }, byYear: {} };
  for (const y of years) R.byYear[y] = league(y, 0);
  if (arg('json')) fs.writeFileSync(arg('json'), JSON.stringify(R, null, 1));
  console.log('type   x(ft,glove+)  z(ft)   [unweighted x z]  sd x z  units');
  for (const [t, o] of Object.entries(R.pooled)) console.log(t.padEnd(4), String(o.x).padStart(9), String(o.z).padStart(9), '  [' + o.x_unw + ', ' + o.z_unw + ']', o.sd_x, o.sd_z, o.units);
  for (const y of years) console.log(y, Object.entries(R.byYear[y]).map(([t, o]) => t + ' ' + o.x + '/' + o.z).join('  '));
  console.log('same', Object.entries(R.bySide.same).map(([t, o]) => t + ' ' + o.x + '/' + o.z).join('  '));
  console.log('opp ', Object.entries(R.bySide.opposite).map(([t, o]) => t + ' ' + o.x + '/' + o.z).join('  '));
}
main();
