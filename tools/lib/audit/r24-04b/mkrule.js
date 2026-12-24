// Writes rule.json from fork.md 4 to 6, out/mlb.json, bands.json and step 4's rule (its lines word for word but for the changes fork.md 5 names).   node mkrule.js
'use strict';
const fs = require('fs'), path = require('path'), rd = (f) => JSON.parse(fs.readFileSync(path.join(__dirname, f))), M = rd('out/mlb.json'), B = rd('bands.json'), R4 = rd('../r24-04/rule.json'), D = 'tools/lib/audit/r24-04b', D3 = 'tools/lib/audit/r24-03', D4 = 'tools/lib/audit/r24-04', lines = [];
const Z = 'CPU.pitch.zone', r2 = (x) => +x.toFixed(2);
lines.push({ id: '1 counts', kind: 'gate', what: 'zone % by count: the miss from MLB\'s without its sign, points, weighted by MLB\'s pitches in the count, on the pooled pitches', read: 'reader', seasons: 'judge', band: [0, B.gate1], lever: Z, mlb: { value: 0, seasons: M.late, interval: [0, r2(M.target.reduce((s, t, i) => s + M.weight[i] * 1.96 * t.se, 0))] }, off: r2(2 * B.gate1) });
M.target.forEach((t, i) => { const w = t.count === '3-0' ? 2.5 : 1.5; lines.push({ id: '2 ' + t.count, kind: 'gate', what: 'zone % at ' + t.count, read: 'count/zone/' + i, seasons: 'judge', band: [r2(t.value - w), r2(t.value + w)], lever: Z, mlb: { value: r2(t.value), seasons: t.seasons, interval: t.interval.map(r2) }, off: 2 * w }); });
for (const l0 of R4.lines) {
  const l = JSON.parse(JSON.stringify(l0)); if (l.script) continue;
  if (l.kind === 'gate') { l.kind = 'guard'; l.id = 'g4 ' + l.id; delete l.off; delete l.lever; }
  if (l.id.startsWith('g4 3 ')) { l.read = l.read.replace('/last/', '/whiff/'); l.what = l.what.replace('last season\'s whiffs (the head\'s season of the same league)', 'the season\'s own whiffs'); }
  if (l.id === 'g BB%') l.band = [7.79, 9.19];
  if (l.id === 'g use RP FF') l.band = R4.lines.find((x) => x.id === l.id).band; // 476a: step 4's own form (was the brief's fixed [29.54, 31.8])
  if (l.kind === 'guard') delete l.lever;
  lines.push(l);
}
lines.push({ id: 'g first pitch', kind: 'guard', what: 'first-pitch strikes: % of 0-0 pitches that aren\'t balls', read: 'count/fps', seasons: 'judge', band: { mlb: +((M.line[2024].fps + M.line[2025].fps) / 2).toFixed(2), no_farther: B.fps.width } });
lines.push({ id: 'g walk spread', kind: 'guard', what: 'the spread of BB % between pitchers of 100+ batters, chance taken out', read: 'count/bb_sd', seasons: 'judge', band: { head: +B.bb_sd.width.toPrecision(4) } });
const s = (id, what, script, smoke, o) => lines.push(Object.assign({ id, kind: 'guard', what, script, smoke }, o)), was = (id) => R4.lines.find((l) => l.id === id);
s('g worth', was('g worth').what, was('g worth').script, was('g worth').smoke);
s('g ladders', 'both ladders on seed 58 against step 4\'s base (r24-04/base-r24c.json), --skip-time: at most 1 % of the values outside', was('g ladders').script, was('g ladders').smoke);
s('g time', was('g time').what, was('g time').script, was('g time').smoke); s('g save', 'an old save opens, its pitchers unchanged, and plays on (its size is not read)', was('g save').script, was('g save').smoke);
for (const id of ['g tests', 'g gametest', 'g seasontest', 'g boot-check']) lines.push(was(id));
const rule = { schema: 'b3-rule/1', step: 'r24-04b', title: 'Strikes by count: zone % in each count as MLB\'s', note: 'fork.md is the plan it was written from. $HEAD is a kept copy of today\'s engine (step 4 merged), commit 025d8d2. The script guards aren\'t in chance. Skipped, out of the table\'s reach: step 3\'s arsenal gates, pitcher generation, the save\'s size.', levers: { [Z]: 'the chance of aiming in the zone, by count' },
  seeds: { fit: '110-121', judge: '209-232', reserved: '79-90, 97-99' }, seasons: { dir: D + '/out/seasons', fit: { head: 'head', build: 'build' }, judge: { head: 'jhead', build: 'jbuild' } }, reader: `python3 ${D}/reader.py`, sums: R4.sums, lines };
fs.writeFileSync(path.join(__dirname, 'rule.json'), require('../rule/rule').format(rule)); console.log(lines.length, 'lines');
