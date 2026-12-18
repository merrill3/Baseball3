'use strict';
// R2.3s1 (measure only): MLB's pitches in the same cells as engine.js (cells.js), from cache v2 (runbook "Getting the cache").
//   node tools/lib/audit/r23s1/mlb.js CACHE [--years=2024,2025,2026] [--json=FILE]
// Types folded into the engine's seven (Claude's default): ST and SV with SL, KC and CS with CU, FO with FS; everything else
// left out. The zone is the batter's own, padded by the ball's radius on every side (as attackOnly). Bunts left out. A whiff is the
// cache's whiff flag (swinging strikes and foul tips), a swing its swing flag.
const fs = require('fs');
const cache = require('../cache');
const C = require('./cells');
const a = process.argv.slice(2);
const dir = a.find((s) => !s.startsWith('--'));
const opt = (k, d) => { const x = a.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
const years = opt('years', '2024,2025,2026').split(',').map(Number), jsonOut = opt('json', null);
const MAP = { FF: 'FF', SI: 'SI', FC: 'FC', SL: 'SL', ST: 'SL', SV: 'SL', CU: 'CU', KC: 'CU', CS: 'CU', CH: 'CH', FS: 'FS', FO: 'FS' };
const R = 1.45 / 12, hw = 17 / 24 + R;
const acc = {}, chk = { same: 0, n: 0 };
cache.each(dir, (r) => {
  const t = MAP[r.pitch_type];
  if (!t || r.bunt) return;
  if (![r.plate_x, r.plate_z, r.sz_top, r.sz_bot, r.balls, r.strikes].every(Number.isFinite) || !r.stand || !r.p_throws) return;
  if (r.balls > 3 || r.strikes > 2) return;
  const c = C.cell(r.plate_x, r.plate_z, hw, r.sz_bot - R, r.sz_top + R, r.stand);
  chk.n++; if (c.az === r.zone) chk.same++;
  const ks = C.keys(t, c, r.balls, r.strikes, r.stand === r.p_throws);
  for (const y of ['all', String(r.game_date).slice(0, 4)]) C.add(acc, ks.map((k) => y + '#' + k), !!r.swing, !!r.whiff);
}, { years, cols: ['game_date', 'stand', 'p_throws', 'balls', 'strikes', 'pitch_type', 'plate_x', 'plate_z', 'sz_top', 'sz_bot', 'zone', 'swing', 'whiff', 'bunt'] })
  .then((n) => {
    const out = { years, rows: n, zoneAgree: chk.same / chk.n, cells: acc };
    const txt = JSON.stringify(out);
    if (jsonOut) fs.writeFileSync(jsonOut, txt + '\n'); else console.log(txt.slice(0, 2000));
  });
