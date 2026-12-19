'use strict';
// R2.3k4d (state.md 310): MLB's zone % and BB % by count group, the two zone scales' targets. Usage:
//   node tools/lib/audit/r23k4d/mlb-count.js --cache=DIR [--years=2024] [--json=FILE]
// PRE-SET (Claude's defaults, before any number was read): "the same zone definition" = the engine's zone box (B3.data.inZone,
// js/core/data.js: |plate_x| <= 0.83 ft, 1.6 <= plate_z <= 3.5 ft) on Statcast's plate_x / plate_z; Savant's attack zone (heart + shadowIn, the batter's own sz, tools/lib/audit/zones.js) is
// printed beside it as information only. Count groups as r23k4d/engine.js: even-ahead = balls <= strikes, behind = balls > strikes.
// Pitches: every pitch with a plate location, pitchouts and intentional balls out. BB % in a group: walks (events 'walk') / PAs
// with at least one pitch in the group (intentional walks out).
const fs = require('fs');
const cache = require('../cache');
const Z = require('../zones');
function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }
const box = (x, z) => Math.abs(x) <= 0.83 && z >= 1.6 && z <= 3.5;

async function main() {
  const dir = arg('cache'), years = arg('years', '2024').split(',').map(Number), res = {};
  for (const y of years) {
    const n = [0, 0], zb = [0, 0], zs = [0, 0], pas = new Map();
    await cache.each(dir, (r) => {
      if (r.pitch_type === 'PO' || r.pitch_type === 'IN' || r.balls === null || r.strikes === null) return;
      const k = r.balls > r.strikes ? 1 : 0, key = r.game_pk * 1000 + r.at_bat_number;
      let p = pas.get(key); if (!p) { p = [0, 0, 0]; pas.set(key, p); }
      p[k] = 1; if (r.events) p[2] = r.events === 'walk' ? 1 : r.events === 'intent_walk' ? -1 : 2;
      if (!Number.isFinite(r.plate_x) || !Number.isFinite(r.plate_z)) return;
      n[k]++; if (box(r.plate_x, r.plate_z)) zb[k]++; const a = Z.attack(r.plate_x, r.plate_z, r.sz_top, r.sz_bot); if (a === 'heart' || a === 'shadowIn') zs[k]++;
    }, { years: [y], cols: ['game_pk', 'at_bat_number', 'pitch_type', 'balls', 'strikes', 'plate_x', 'plate_z', 'sz_top', 'sz_bot', 'events'] });
    const pa = [0, 0], bb = [0, 0]; let PA = 0, BB = 0;
    for (const p of pas.values()) { if (p[2] <= 0 && p[2] !== 1) { if (p[2] === -1 || p[2] === 0) continue; } PA++; if (p[2] === 1) BB++; for (let k = 0; k < 2; k++) if (p[k]) { pa[k]++; if (p[2] === 1) bb[k]++; } }
    const G = ['even-ahead', 'behind'], o = { all: { pitches: n[0] + n[1], zone_pct: 100 * (zb[0] + zb[1]) / (n[0] + n[1]), attack_zone_pct: 100 * (zs[0] + zs[1]) / (n[0] + n[1]), pa: PA, bb_pct: 100 * BB / PA } };
    for (let k = 0; k < 2; k++) o[G[k]] = { pitches: n[k], zone_pct: 100 * zb[k] / n[k], attack_zone_pct: 100 * zs[k] / n[k], pa: pa[k], bb_pct: 100 * bb[k] / pa[k] };
    res[y] = o;
  }
  if (arg('json')) fs.writeFileSync(arg('json'), JSON.stringify(res, null, 1));
  console.log(JSON.stringify(res, null, 1));
}
main();
