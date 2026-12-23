// R2.4b: r24b/season.js with BABIP, the league's whiff and the levers (tweak.js): one season of a copy of the repo: the league line and each pitch type's rates, by batter side and role.
// SALT=104- [LEVERS=...] node season.js COPY_ROOT SEED OUT.json   (a salted copy: tools/lib/audit/r24a2/salted.sh)
'use strict';
const fs = require('fs'), path = require('path');
const [root, seed, out] = [path.resolve(process.argv[2]), process.argv[3], process.argv[4]];
process.env.B3_TWEAK = path.join(__dirname, 'tweak.js');
const P = require(path.join(root, 'tools/pitchladder.js')), LL = require(path.join(root, 'tools/lib/leagueline.js'));
const RV = JSON.parse(fs.readFileSync(path.join(root, 'tools/lib/audit/r21f-targets.json'), 'utf8')).rv['2025'];
const { rows, bad } = P.play({ games: 2430, seed }), { B3, L, S } = globalThis.__r24b;
const line = LL.line(B3, L, S, null, 0, 0);
delete line['league.seconds']; delete line['league.save_mb'];
for (const k in line) if (k.startsWith('real.') || k.startsWith('league.hr_leader')) delete line[k];
const med = (a) => { a.sort((x, y) => x - y); return a.length ? (a[(a.length - 1) >> 1] + a[a.length >> 1]) / 2 : null; };
const pct = (a, b) => (b ? 100 * a / b : null), types = {}, total = {};
const add = (c, r) => {
  c.n++; c.sw += r.swing; c.wh += r.whiff; c.iz += r.zone === 1 ? 1 : 0;
  if (r.zone === 2) { c.oz++; c.ozsw += r.swing; } else c.izsw += r.swing;
  if (!r.swing) { c.take++; if (r.res === 'C') c.cs++; }
  const v = RV[r.c] ? RV[r.c][r.res] : NaN; if (Number.isFinite(v)) { c.rv += v; c.rvn++; }
  if (r.inplay && Number.isFinite(r.ev) && Number.isFinite(r.la)) { c.bip++; c.ev += r.ev; c.la += r.la; if (r.ev >= 95) c.hard++; if (r.la < 10) c.gb++; }
};
const blank = () => ({ n: 0, sw: 0, wh: 0, iz: 0, oz: 0, ozsw: 0, izsw: 0, take: 0, cs: 0, rv: 0, rvn: 0, bip: 0, ev: 0, la: 0, hard: 0, gb: 0 });
const rates = (c) => ({ n: c.n, whiff: pct(c.wh, c.sw), swing: pct(c.sw, c.n), chase: pct(c.ozsw, c.oz), zswing: pct(c.izsw, c.iz), zone: pct(c.iz, c.n),
  cstake: pct(c.cs, c.take), rv100: pct(c.rv, c.rvn), bip: c.bip, ev: c.bip ? c.ev / c.bip : null, la: c.bip ? c.la / c.bip : null, hard: pct(c.hard, c.bip), ground: pct(c.gb, c.bip) });
const U = {}, cells = {}, starter = {};
for (const r of rows) if (r.start) starter[r.g + '|' + r.pid] = 1; // r.start marks a starter's first pitch only
for (const r of rows) {
  const side = r.stand === r.throws ? 'same' : 'opp', role = starter[r.g + '|' + r.pid] ? 'SP' : 'RP';
  for (const k of [r.type, r.type + '|' + side, r.type + '|' + role, 'all', 'all|' + side, 'all|' + role]) add(cells[k] || (cells[k] = blank()), r);
  if (k0(r)) add(cells[k0(r)] || (cells[k0(r)] = blank()), r);
  const u = U[r.pid + '|' + r.type] || (U[r.pid + '|' + r.type] = { t: r.type, v: [], ivb: [], hb: [], n: 0, vs: 0, is: 0, hs: 0 });
  u.n++; u.vs += r.v; u.is += r.ivb; u.hs += r.hb;
}
function k0(r) { return r.type === 'SL' || r.type === 'ST' ? 'SL+ST' : null; }
for (const k in cells) types[k] = rates(cells[k]);
for (const k in cells) { const [t, x] = k.split('|'), d = x ? 'all|' + x : 'all'; types[k].usage = pct(cells[k].n, cells[d].n); }
const move = {};
for (const k in U) { const u = U[k]; if (u.n < 100) continue; const m = move[u.t] || (move[u.t] = { v: [], ivb: [], hb: [] }); m.v.push(u.vs / u.n); m.ivb.push(u.is / u.n); m.hb.push(u.hs / u.n); }
for (const t in move) { const m = move[t]; move[t] = { units: m.v.length, v: med(m.v), ivb: med(m.ivb), hb: med(m.hb) }; }
const b = B3.stats.constants(L, S).bat; line.babip = (b.H - b.HR) / (b.AB - b.K - b.HR + (b.SF || 0)); line.whiff = types.all.whiff;
fs.writeFileSync(out, JSON.stringify({ seed, align: bad.align, levers: process.env.LEVERS || null, line, types, move }));
console.log(out, 'align', bad.align, 'runs', line['league.runs'].toFixed(3));
