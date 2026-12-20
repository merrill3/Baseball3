// R2.4c2 (fork.md 10): coupling rows. The only engine arm is the head (no lever moved, so no row); the reach check's transform points
// (fork.md 7, out/step1.json's grid) as POINT rows of two emulated levers on the EV-based numbers only, each marked approx (a transform on
// the head's logged balls on 73-75, not an engine arm).  node coupling-rows.js -> out/coupling-rows.json
'use strict';
const fs = require('fs'), path = require('path');
const OUT = path.join(__dirname, 'out');
const S = JSON.parse(fs.readFileSync(path.join(OUT, 'step1.json'), 'utf8'));
const C = JSON.parse(fs.readFileSync(path.join(__dirname, '../coupling/coupling.json'), 'utf8'));
const head = S.grid.find((p) => p.lam === 0 && p.c === null);
const NUMS = { ev_95_105: 'ev_95_105', ev_110p: 'ev_110p', hard_pct: 'hard_hit_pct' };
const pick = [];
for (const c of [100, 102.5, 105, 107.5, 110]) pick.push(['PROTO.c2.knee', S.grid.find((p) => p.lam === 0 && p.c === c), 'knee c ' + c]);
for (const lam of [0.25, 0.5, 0.75, 1]) pick.push(['PROTO.c2.effMLB', S.grid.find((p) => p.lam === lam && p.c === null), 'M2 lambda ' + lam]);
pick.push(['PROTO.c2.effMLB', S.bestAll, 'M2 lambda ' + S.bestAll.lam + ' + knee c ' + S.bestAll.c + ' (the grid\'s best joint point)']);
const rows = [];
for (const [lever, p, step] of pick) for (const k in NUMS) {
  const before = +head[k].toFixed(5), after = +p[k].toFixed(5);
  rows.push({ lever, number: NUMS[k], before, after, delta: +(after - before).toFixed(5), point: 'from the head', step, seeds: '73-75', approx: true,
    note: 'a transform on the head\'s logged balls (c2 fork.md 7), not an engine arm: no fielding or run moves', source: 'tools/lib/audit/r24c2/out/step1.json' });
}
const LEV = { 'PROTO.c2.knee': 'c2: c1b\'s knee on the final exit speed (EV above c halved), as a transform on logged balls', 'PROTO.c2.effMLB': 'c2: each pitch type\'s efficiency moved toward MLB\'s at fixed bat speed (lambda), as a transform on logged balls' };
const out = { sweep: { id: 'c2', report: '403', head: 'df9ea3d', checksum: '709832db', seeds: '73-75', base: 'the head (df9ea3d) on 73-75, c2\'s runner', source: 'tools/lib/audit/r24c2/out/' },
  new_levers: Object.entries(LEV).filter(([id]) => !C.levers[id]).map(([id, label]) => ({ id, label, kind: 'emulated', unit: '', owner_choice: false })), rows };
fs.writeFileSync(path.join(OUT, 'coupling-rows.json'), JSON.stringify(out, null, 1) + '\n');
console.log('rows', rows.length);
