// R2.4b, gate 7 (fork.md 3): who holds a sweeper on 30 generated leagues (101-130, no games), and its spread over leagues.
// [GEN='{"SP":{...},"RP":{...}}'] node gen30.js ROOT [quiet]   GEN: changes to GEN.sweeper
'use strict';
const path = require('path'), { loadCore } = require(path.resolve(process.argv[2], 'tools/lib/load.js')), B3 = loadCore();
const W = B3.players.GEN.sweeper, G = process.env.GEN ? JSON.parse(process.env.GEN) : {};
for (const k in G) Object.assign(W[k], G[k]);
const T = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'], rows = [];
for (let s = 101; s <= 130; s++) for (const t of B3.league.create(s).teams) for (const p of [...t.org.starters, ...t.org.relievers, ...t.org.reserves]) if (p.pitches) {
  const a = B3.tune.releaseOf(p.ratings.extension, p.tendencies.armSlot, 0).armAngle;
  rows.push({ s, r: p.role === 'SP' ? 'SP' : 'RP', h: p.throws, a: a < 25 ? 'under 25' : a < 35 ? '25-35' : a < 45 ? '35-45' : '45+', p: p.pitches, m: p.arsenal.ST && p.arsenal.ST.mastery, o: B3.overall.of(p) });
}
const pc = (l, f) => 100 * l.filter(f).length / l.length, has = (t) => (x) => x.p.includes(t), both = (x) => has('SL')(x) && has('ST')(x);
const f1 = (x) => x.toFixed(1), by = (r) => rows.filter((x) => x.r === r), S = Array.from({ length: 30 }, (_, i) => 101 + i);
const sd = (f, l) => { const v = S.map((s) => pc(l.filter((x) => x.s === s), f)), m = v.reduce((a, b) => a + b) / 30; return f1(Math.sqrt(v.reduce((a, b) => a + (b - m) ** 2, 0) / 29)); };
for (const r of ['SP', 'RP']) {
  const l = by(r);
  console.log(r, 'n', l.length, 'ST', f1(pc(l, has('ST'))), '(SD over leagues', sd(has('ST'), l) + ')', 'SL', f1(pc(l, has('SL'))), 'both', f1(pc(l, both)), 'size', (l.reduce((t, x) => t + x.p.length, 0) / l.length).toFixed(2));
  if (process.argv[3]) continue;
  console.log('  has', T.map((t) => t + ' ' + f1(pc(l, has(t)))).join(' '), '| ST by hand', ['L', 'R'].map((h) => h + ' ' + f1(pc(l.filter((x) => x.h === h), has('ST')))).join(' '));
}
console.log('slider too, of all pitchers', f1(pc(rows, both)), '(SD', sd(both, rows) + ')');
if (!process.argv[3]) {
  console.log('ST by arm angle', ['under 25', '25-35', '35-45', '45+'].map((a) => a + ' ' + f1(pc(rows.filter((x) => x.a === a), has('ST')))).join(', '));
  const st = rows.filter((x) => x.m !== undefined), av = (l, k) => l.reduce((t, x) => t + x[k], 0) / l.length;
  console.log('sweeper Mastery, mean', f1(av(st, 'm')), 'overall SP', f1(av(by('SP'), 'o')), 'RP', f1(av(by('RP'), 'o')));
}
