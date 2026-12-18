'use strict';
// R2.3s2 re-run (state.md 257, the architect's ruling): pop-ups by pitch type. For each cache (MLB's cache v2 or an engine cache
// from audit.js engine-cache), every ball in play with bb_type popup, by pitch_type: pop-up outs a team-game, and pop-ups per
// 100 balls in play on that type. Team-games = 2 x the games.
//   node tools/lib/audit/r23s2/popups.js NAME=CACHE [NAME=CACHE ...] [--years=2024,2025,2026] [--json=FILE]
const fs = require('fs');
const cache = require('../cache');
const a = process.argv.slice(2);
const opt = (k) => { const x = a.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : null; };
const TYPES = ['FF', 'SI', 'FC', 'SL', 'CU', 'CH', 'FS'];
const HIT = { single: 1, double: 1, triple: 1, home_run: 1 };
async function read(dir, years) {
  const games = new Set(), bip = {}, pu = {}, puOut = {};
  await cache.each(dir, (r) => {
    games.add(r.game_pk);
    if (r.type !== 'X') return;
    const t = TYPES.includes(r.pitch_type) ? r.pitch_type : 'other';
    bip[t] = (bip[t] || 0) + 1;
    if (r.bb_type !== 'popup') return;
    pu[t] = (pu[t] || 0) + 1;
    if (!HIT[r.events] && r.events !== 'field_error') puOut[t] = (puOut[t] || 0) + 1;
  }, Object.assign({ cols: ['game_pk', 'type', 'pitch_type', 'bb_type', 'events'] }, years ? { years } : {}));
  const tg = 2 * games.size, out = { teamGames: tg, types: {} };
  let all = 0;
  for (const t of TYPES.concat('other')) {
    out.types[t] = { puOut_tg: (puOut[t] || 0) / tg, pu_per100bip: 100 * (pu[t] || 0) / (bip[t] || 1), bip: bip[t] || 0 };
    all += puOut[t] || 0;
  }
  out.puOut_tg = all / tg;
  return out;
}
(async () => {
  const years = opt('years') ? opt('years').split(',').map(Number) : null;
  const res = {};
  for (const s of a.filter((x) => !x.startsWith('--'))) {
    const [name, dir] = s.split('=');
    res[name] = await read(dir, name === 'MLB' ? years : null);
  }
  const names = Object.keys(res);
  console.log('pop-up outs a team-game (pop-ups per 100 balls in play on the type)');
  console.log('type   ' + names.map((n) => n.padEnd(16)).join(''));
  for (const t of TYPES.concat('other', 'all')) {
    console.log(t.padEnd(7) + names.map((n) => (t === 'all' ? res[n].puOut_tg.toFixed(3) : res[n].types[t].puOut_tg.toFixed(3) + ' (' + res[n].types[t].pu_per100bip.toFixed(1) + ')').padEnd(16)).join(''));
  }
  if (opt('json')) fs.writeFileSync(opt('json'), JSON.stringify(res, null, 1) + '\n');
})();
