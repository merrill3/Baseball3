// Step 4e's recorder: one spent season of js/ (or of another tree), every pitcher's line in every team game, bullpens at the start, club totals, the DH against the bench each week.
//   node play.js SEED OUT.json [--root=DIR] [--enough=N] [--dh=N]     from the repo's root. It only reads: it wraps gameTeam, sim and startDay
'use strict';
const fs = require('fs'), path = require('path'), crypto = require('crypto'), [seed, out] = process.argv.slice(2), root = (process.argv.find((a) => a.startsWith('--root=')) || '--root=' + path.resolve(__dirname, '../../../..')).slice(7);
const B3 = require(path.join(root, 'tools/lib/load.js')).loadCore(), L = B3.league.create(seed), S = B3.season.create(L, { user: null }), F = B3.staff, isP = (id) => !!F.player(L, id).pitches;
for (const [k, o] of [['enough', F.MOVES.short], ['dh', F.MOVES]]) { const x = process.argv.find((a) => a.startsWith(`--${k}=`)); if (x) o[k] = +x.split('=')[1]; }
const G = [], D = [], h = crypto.createHash('sha256'); let q = [];
const gt = F.gameTeam; F.gameTeam = function (l, s, id, day) { const t = gt.apply(this, arguments); q.push({ id, day, pen: t.bullpen.length, spot: !!t.info.spot, sr: t.info.shortRest, spare: (t.resting || []).length }); return t; };
const sd = F.startDay; F.startDay = function (l, s, day) { const r = sd.apply(this, arguments); if (day % 7 === 0) for (const t of L.teams) { const o = S.org[t.id], dh = o.reg.DH, v = (id) => F.hitValue(L, F.player(L, id)), b = o.bench.filter((id) => !S.inj[id]).map(v); if (dh && b.length) D.push([day, t.id, v(dh), Math.max(...b)]); } return r; };
const sim = B3.game.sim; B3.game.sim = function () { const two = q.slice(-2); q = []; const g = sim.apply(this, arguments), box = B3.box.build(g); h.update(JSON.stringify(g.log)); g.teams.forEach((t, i) => { const b = box.teams[i], T = { HR: 0, BB: 0, K: 0, PA: 0, H: 0 }; for (const x of b.batting) for (const k in T) T[k] += x[k] || 0;
  G.push(Object.assign(two[i], { inn: g.inning, r: g.score[i], T, em: (t.called || []).length, p: b.pitching.map((x) => [x.P, x.BB, x.R, x.outs, x.SV || 0, x.HLD || 0, x.BS || 0, x.id]) })); }); return g; };
B3.season.sim(L, S, { to: S.days });
const jobs = S.moves.filter((m) => m.kind === 'job'); fs.writeFileSync(out, JSON.stringify({ seed, hash: h.digest('hex'), G, D, notes: S.notes, jobs: jobs.length, dhJobs: jobs.filter((m) => m.pos === 'DH').length, moves: S.moves.reduce((a, m) => (a[m.kind + (m.shuttle ? '*' : '')] = (a[m.kind + (m.shuttle ? '*' : '')] || 0) + 1, a), {}), inj: S.injLog.map((x) => [x.id, isP(x.id) ? 1 : 0, x.list, x.days]) }));
