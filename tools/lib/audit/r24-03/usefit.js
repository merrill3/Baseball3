// `use` (and, with --liking, the liking's size) on generated leagues 131-160: the expected mix by role, each pitcher alike, to MLB 2024-26's.
// node usefit.js COPY [--liking=X | --fit-liking] [--levers=JSON --season=DIR:ARM:SEEDS]
// With --season: corrects the aim by what the last round's seasons gave against what this model says of them (the workloads and counts it leaves out).
'use strict';
const fs = require('fs'), path = require('path'), a = process.argv.slice(2), op = (k) => { const x = a.find((y) => y.startsWith('--' + k + '=')); return x && x.slice(k.length + 3); };
const T = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'], B3 = require(path.resolve(a[0], 'tools/lib/load.js')).loadCore(), R = B3.ratings, C = B3.tune.CPU.pitch, K = B3.overall.ARSENAL.kinds, card = JSON.parse(fs.readFileSync(path.join(__dirname, '../rule/mlb-card.json'))).seasons;
const mean = (v) => v.reduce((x, y) => x + y, 0) / v.length, ROLE = ['SP', 'RP'], MLB = {}, RANK = { SP: [38.9, 25.3, 17.1], RP: [46.0, 29.4, 15.1] };
for (const r of ROLE) { MLB[r] = T.map((t) => mean(['2024', '2025', '2026'].map((y) => card[y][t + '|' + r].usage))); const s = MLB[r].reduce((x, y) => x + y); MLB[r] = MLB[r].map((x) => 100 * x / s); }
if (op('levers')) { const v = JSON.parse(op('levers')); for (const t of T) C.use[t] = v['CPU.pitch.use.' + t]; if (v['CPU.pitch.liking'].length) C.liking = v['CPU.pitch.liking']; else C.liking = [v['CPU.pitch.liking'], 9]; } // what the seasons were played with
const P = { SP: [], RP: [] };
for (let s = 131; s <= 146; s++) { B3.SALT = s + '-'; for (const t of B3.league.create(s).teams) for (const p of [...t.org.starters, ...t.org.relievers]) { const pit = R.hooks(p).pit;
  P[p.role === 'SP' ? 'SP' : 'RP'].push(p.pitches.map((c) => ({ i: T.indexOf(c), m: Math.log(R.usePull(c, B3.tune.moveExpect(c, pit.q[c], pit.spin, pit.resid[c]), 0)), u: Math.min(C.liking[1], pit.resid[c].u), f: /^(FF|SI|FC)$/.test(c), pa: c === pit.putAway }))); } }
function model(use, lk) { const o = {}; for (const r of ROLE) { const u = Array(8).fill(0), rk = Array(6).fill(0), n = P[r].length;
  for (const l of P[r]) { const sh = l.map(() => 0); for (let k = 0; k < 3; k++) { const w = l.map((x) => use[x.i] * Math.exp(x.m + lk * x.u) * (k === 1 && x.f ? C.behind : 1) * (k === 2 && x.pa ? C.putAway : 1)), m = w.reduce((x, y) => x + y); w.forEach((x, i) => { sh[i] += 100 * K[k] * x / m; }); } l.forEach((x, i) => { u[x.i] += sh[i] / n; }); sh.sort((x, y) => y - x).forEach((x, i) => { rk[i] += x / n; }); }
  o[r] = { u, rk }; } return o; }
let use = T.map((t) => C.use[t]), lk = C.liking[0]; const wt = { SP: 0.56, RP: 0.44 }, off = { SP: Array(8).fill(0), RP: Array(8).fill(0) }, offR = { SP: [0, 0, 0], RP: [0, 0, 0] };
if (op('season')) { const [d, arm, sd] = op('season').split(':'), L = require('../rule/lib.js'), J = L.loadSeasons(d, arm, L.seeds(sd)), m = model(use, lk); wt.SP = mean(J.map((j) => j.types['all|SP'].n / j.types.all.n)); wt.RP = 1 - wt.SP;
  for (const r of ROLE) { off[r] = T.map((t, i) => mean(J.map((j) => j.types[t + '|' + r].usage)) - m[r].u[i]); offR[r] = [0, 1, 2].map((k) => mean(J.map((j) => j.arsenal[r].rank[k])) - m[r].rk[k]); }
  console.log('starters throw', (100 * wt.SP).toFixed(1), '% of pitches; seasons less model: SP', off.SP.map((x) => x.toFixed(1)).join(' '), 'RP', off.RP.map((x) => x.toFixed(1)).join(' '), 'rank SP', offR.SP.map((x) => x.toFixed(1)).join(' '), 'RP', offR.RP.map((x) => x.toFixed(1)).join(' ')); }
if (op('liking') !== undefined) lk = +op('liking'); if (op('cap')) { C.liking = [lk, +op('cap')]; for (const r of ROLE) for (const l of P[r]) for (const x of l) x.u = Math.min(x.u, +op('cap')); }
const solve = (l) => { let u = use.slice(); for (let k = 0; k < 40; k++) { const m = model(u, l); u = u.map((x, i) => { const got = wt.SP * (m.SP.u[i] + off.SP[i]) + wt.RP * (m.RP.u[i] + off.RP[i]), aim = wt.SP * MLB.SP[i] + wt.RP * MLB.RP[i]; return x * Math.pow(aim / got, 0.8); }); const g = Math.exp(mean(u.map(Math.log)) - mean(use.map(Math.log))); u = u.map((x) => x / g); } return u; };
const miss = (m, r) => [0, 1, 2].map((k) => m[r].rk[k] + offR[r][k] - RANK[r][k]);
if (a.includes('--fit-liking')) { let best = null; for (let l = 0; l <= 0.8; l += 0.1) { const u = solve(l), m = model(u, l), e = [...miss(m, 'SP'), ...miss(m, 'RP')], q = e.reduce((s, x) => s + x * x, 0); console.log('liking', l.toFixed(1), 'rank misses SP', e.slice(0, 3).map((x) => x.toFixed(1)).join(' '), 'RP', e.slice(3).map((x) => x.toFixed(1)).join(' ')); if (!best || q < best[0]) best = [q, l]; } lk = best[1]; }
use = solve(lk); const m = model(use, lk);
for (const r of ROLE) console.log(r, 'use', T.map((t, i) => t + ' ' + (m[r].u[i] + off[r][i]).toFixed(1) + ' (' + MLB[r][i].toFixed(1) + ')').join(' '), '| rank misses', miss(m, r).map((x) => x.toFixed(1)).join(' '));
const o = {}; T.forEach((t, i) => { o['CPU.pitch.use.' + t] = +use[i].toPrecision(3); }); o['CPU.pitch.liking'] = [+lk.toFixed(2), C.liking[1]]; console.log(JSON.stringify(o));
if (a.includes('--by-role')) { // the NEW lever: each role's own numbers (`relief` = a reliever's factor on `use`)
  const by = {}; for (const r of ROLE) { let u = use.slice(); for (let k = 0; k < 60; k++) { const g = model(u, lk)[r].u; u = u.map((x, i) => x * Math.pow(MLB[r][i] / Math.max(0.3, g[i] + off[r][i]), 0.8)); } const q = Math.exp(mean(u.map(Math.log)) - mean(use.map(Math.log))); by[r] = u.map((x) => x / q); }
  const q = {}; for (const r of ROLE) { const m = model(by[r], lk); console.log('by role', r, T.map((t, i) => t + ' ' + (m[r].u[i] + off[r][i]).toFixed(1)).join(' '), '| rank misses', miss(m, r).map((x) => x.toFixed(1)).join(' ')); }
  T.forEach((t, i) => { q['CPU.pitch.use.' + t] = +by.SP[i].toPrecision(3); }); T.forEach((t, i) => { q['CPU.pitch.relief.' + t] = +(by.RP[i] / by.SP[i]).toPrecision(3); }); q['CPU.pitch.liking'] = [+lk.toFixed(2), C.liking[1]]; console.log(JSON.stringify(q)); }
