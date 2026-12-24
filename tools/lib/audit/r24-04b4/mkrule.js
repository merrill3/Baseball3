// Writes rule.json from plan.md, out/mlb.json and step 4b's rule (every season line as it stands, but for the two changes plan.md 3 names).   node mkrule.js
'use strict';
const fs = require('fs'), path = require('path'), rd = (f) => JSON.parse(fs.readFileSync(path.join(__dirname, f))), M = rd('out/mlb.json'), R = rd('../r24-04b/rule.json'), D = 'tools/lib/audit/r24-04b4', lines = [], r2 = (x) => +x.toFixed(2);
const U = ['PITCH.callRound', 'PITCH.callOut'], E = ['CPU.swing.eyeRound', 'CPU.swing.eyeOut', 'CPU.swing.takeAll'];
for (const g in M) {
  const m = M[g], v = [m.like[2024], m.like[2025]], half = Math.abs(v[0] - v[1]) / 2, w = r2(Math.max(2, half)), se = 1.96 * Math.sqrt(m.like_se[2024] ** 2 + m.like_se[2025] ** 2) / 2, seven = g[0] === '7';
  lines.push({ id: g, kind: 'gate', what: m.what + ': ours less MLB\'s at the same places' + (+g <= 3 ? '' : ', counts and types') + ', points', read: 'reader', seasons: 'judge', band: seven ? { mlb: 0, no_farther: 0, or_within: 0.5 } : [-w, w], lever: +g <= 3 ? U : E, mlb: { value: 0, seasons: [2024, 2025], interval: [-r2(se), r2(se)] }, off: seven ? 4 : r2(2 * w) });
}
for (const l0 of R.lines) {
  const l = JSON.parse(JSON.stringify(l0));
  if (l.kind === 'gate') { l.kind = 'guard'; l.id = 'g4b ' + l.id; delete l.off; delete l.lever; }
  if (l.id === 'g BB%') { l.what = 'walks, % of plate appearances, against MLB without intentional walks (479c)'; l.band = { mlb: 8.13, no_farther: 0.37 }; }
  lines.push(l);
  if (l.id === 'g BB%') lines.push({ id: 'g HBP%', kind: 'guard', what: 'hit batters, % of plate appearances', read: 'line/league.hbp_pct', seasons: 'judge', band: [0.97, 1.27] });
}
for (const [id, k] of [['r chase', 'chase'], ['r zone swing', 'zswing'], ['r called', 'cstake']]) lines.push({ id, kind: 'read', what: k + ' %, plain, printed only', read: 'types/all/' + k, seasons: 'judge', band: [null, null] });
const n = (s) => ({ new: true, for: s });
const rule = { schema: 'b3-rule/1', step: 'r24-04b4', title: 'The strike zone\'s round corners', note: 'plan.md is the plan it was written from. $HEAD is a kept copy of today\'s engine, 3c801410a96c. The script guards belong to the build and aren\'t in chance.',
  levers: { 'PITCH.callRound': n('the umpire\'s corner radius, feet'), 'PITCH.callOut': n('the umpire\'s edge, feet outward'), 'CPU.swing.eyeRound': n('the hitters\' corner radius, feet'), 'CPU.swing.eyeOut': n('how far off they swing, feet outward'), 'CPU.swing.takeAll': n('x the chance of taking all the way') },
  seeds: { fit: '110-121', judge: '233-256', reserved: '79-90, 97-99' }, seasons: { dir: D + '/out/seasons', fit: { head: 'today', build: 'point' }, judge: { head: 'jhead', build: 'jbuild' } }, reader: `python3 ${D}/reader.py`, sums: R.sums, lines };
fs.writeFileSync(path.join(__dirname, 'rule.json'), require('../rule/rule').format(rule)); console.log(lines.length, 'lines,', lines.filter((l) => l.kind === 'gate').length, 'gates');
