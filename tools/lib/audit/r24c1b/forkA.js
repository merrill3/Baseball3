// R2.4c1b part A's 91-93 batch and fork (fork.md 4.4; second use of 91-93), and A's read-beside tables (R1-18).
//   node forkA.js PROTO_ARM [KEY_ARM]   -> out/forkA.json, out/forkA.md
'use strict';
const fs = require('fs'), path = require('path');
const X = require('./lib');
const bl = require('./balls');
const PA = require('./partA');
const S = [73, 74, 75], F = [91, 92, 93];
const [proto, keyArm] = process.argv.slice(2);
const HD = JSON.parse(fs.readFileSync(path.join(X.OUT, 'head.json'), 'utf8'));
const A = JSON.parse(fs.readFileSync(path.join(X.OUT, 'partA.json'), 'utf8'));
const SE = A.SE;
const TGT = ['ev_95_105', 'ev_110p', 'gb_ev_95_105'];
const HELD = PA.HELD;
const RB = ['ev_mean', 'hard_pct', 'barrel_pct', 'sq_pct', 'maxev_mean', 'mis_mean', 'mis30', 'foul_ev', 'foul_95', 'weakfb_hit', 'bloop_hit',
  'lg_soft_gb', 'lg_hard_gb', 'lg_liners', 'lg_hard_fb', 'hr_la_lt20', 'hr_la_20_25', 'hr_la_25_30', 'hr_la_30_35', 'hr_la_35p', 'babip', 'avg', 'slg',
  'babip_ld', 'opp_fb_hr', 'pitches_per_pa', 'ifh_level', 'ifh_slope', 'seconds'];
function test(arm, seeds, base) {
  const h = X.armMean(base, seeds).mean, m = X.armMean(arm, seeds).mean;
  const R0 = PA.RA(h), R = PA.RA(m);
  const tgt = {}; for (const k of TGT) { const b = X.band(k), r = HD.targets[k]; tgt[k] = { v: m[k], head: h[k], d: m[k] - h[k], se: SE[k], in: m[k] >= b.lo && m[k] <= b.hi, eff: (m[k] - h[k]) / (b.centre - h[k]), under: r.under }; }
  const held = {}; for (const k of HELD) {
    const b = X.band(k), v = m[k], hv = h[k], se = SE[k]; let broken = false;
    if (!(v >= b.lo && v <= b.hi)) broken = hv >= b.lo && hv <= b.hi ? Math.min(Math.abs(v - b.lo), Math.abs(v - b.hi)) > 2 * se : Math.abs(v - b.centre) - Math.abs(hv - b.centre) > 2 * se;
    held[k] = { v, head: hv, d: v - hv, broken };
  }
  const ok = (k) => (tgt[k].under ? tgt[k].eff >= 0.8 : tgt[k].in);
  const reach = ok('ev_95_105') && ok('ev_110p') && R <= 0.5 * R0 && !Object.values(held).some((x) => x.broken);
  const read = {}; for (const k of RB) read[k] = { v: m[k], head: h[k] };
  return { arm, seeds, R0, R, tgt, held, reach, read };
}
const out = { proto: test(proto, F, 'head'), protoFit: test(proto, S, 'head') };
if (keyArm) { out.key = test(keyArm, F, 'head'); out.keyFit = test(keyArm, S, 'head'); }
out.branch = out.key && out.key.reach ? 'i' : out.proto.reach ? 'ii' : 'iii';
fs.writeFileSync(path.join(X.OUT, 'forkA.json'), JSON.stringify(out, null, 1) + '\n');
const f = (x, d) => (X.fin(x) ? x.toFixed(d) : '—');
let md = `# R2.4c1b part A: the 91–93 batch (second use of 91–93) and the fork\n\nBatch: the head, \`${proto}\`${keyArm ? ', `' + keyArm + '`' : ' (no key reached on 73–75)'}.\n\n`;
for (const [lab, T] of [['73–75 (fit)', out.protoFit], ['91–93 (second use)', out.proto]].concat(out.key ? [['key 73–75', out.keyFit], ['key 91–93 (second use)', out.key]] : [])) {
  md += `### \`${T.arm}\` on ${lab}: R_A ${f(T.R0, 0)} → ${f(T.R, 0)}; reaches: ${T.reach ? '**yes**' : 'no'}\n\n| target | head → arm | Δ (SE) | in band | effect |\n|---|---|---|---|---|\n`;
  for (const k of TGT) { const t = T.tgt[k]; md += `| \`${k}\` | ${f(t.head, 2)} → ${f(t.v, 2)} | ${f(t.d, 2)} (${f(t.se, 2)}) | ${t.in ? 'yes' : 'no'} | ${f(t.eff, 2)} |\n`; }
  md += '\nHeld: ' + HELD.map((k) => { const x = T.held[k]; return `${k} ${f(x.head, 3)} → ${f(x.v, 3)}${x.broken ? ' **broken**' : ''}`; }).join(', ') + '\n\n';
  md += 'Read beside: ' + RB.map((k) => `${k} ${f(T.read[k].head, 3)} → ${f(T.read[k].v, 3)}`).join('; ') + '\n\n';
}
md += `**A's branch: (${out.branch})**\n\n`;
// read-beside tables (R1-18): terciles, the swing-level table, EV by pitch type (MLB, the head, the prototype; 73-75)
const M = X.mlb();
const sum = (arm) => { const Bs = X.armMean(arm, S).B; return Bs; };
const tercile = (Bs) => [0, 1, 2].map((i) => { const n = Bs.reduce((a, B) => a + B.terciles[i].n, 0); return { n, sh: [0, 1, 2, 3, 4].map((j) => Bs.reduce((a, B) => a + B.terciles[i].sh[j] * B.terciles[i].n / 100, 0) / n * 100) }; });
const TL = ['<80', '80–95', '95–105', '105–110', '110+'];
md += `## Exit speed by the hitter's bat-speed tercile (cut points MLB's: ${f(M.ter[0], 2)} / ${f(M.ter[1], 2)} mph), % of the tercile's balls in play\n\n| tercile | MLB | head | ${proto} |\n|---|---|---|---|\n`;
const th = tercile(sum('head')), tp = tercile(sum(proto));
for (let i = 0; i < 3; i++) md += `| ${['low', 'mid', 'high'][i]} | ${M.pooled.terciles[i].sh.map((x) => f(x, 1)).join(' / ')} | ${th[i].sh.map((x) => f(x, 1)).join(' / ')} | ${tp[i].sh.map((x) => f(x, 1)).join(' / ')} |\n`;
md += `\n(bins ${TL.join(' / ')}; hitters per tercile, balls: MLB ${M.pooled.terciles.map((t) => t.n).join(' / ')}, head ${th.map((t) => t.n).join(' / ')}.)\n\n`;
const swing = (Bs) => { const t = {}; for (const B of Bs) for (const r of B.swingTable) { const o = t[r.bat] = t[r.bat] || { n: 0, ev: 0, e95: 0, e110: 0 }; o.n += r.n; o.ev += r.ev * r.n; o.e95 += r.e95 * r.n; o.e110 += r.e110 * r.n; } return t; };
const sh = swing(sum('head')), sp = swing(sum(proto)), sm = {}; for (const r of M.pooled.swingTable) sm[r.bat] = r;
md += '## Exit speed on contact by the swing\'s bat speed (2 mph bins, competitive swings with a ball in play): mean EV / % 95–105 / % 110+\n\n| bat mph | MLB n | MLB | head n | head | ' + proto + ' |\n|---|---|---|---|---|---|\n';
for (let b = 56; b <= 86; b += 2) { const m = sm[b], h = sh[b], p = sp[b]; if (!m && !h) continue;
  const fm = (o, n) => (o ? `${f(o.ev / (n ? o.n : 1), 1)} / ${f(o.e95 / (n ? o.n : 1), 1)} / ${f(o.e110 / (n ? o.n : 1), 1)}` : '—');
  md += `| ${b}–${b + 2} | ${m ? m.n : 0} | ${m ? `${f(m.ev, 1)} / ${f(m.e95, 1)} / ${f(m.e110, 1)}` : '—'} | ${h ? h.n : 0} | ${fm(h, true)} | ${fm(p, true)} |\n`; }
const ptH = X.armMean('head', S).mean, ptP = X.armMean(proto, S).mean;
md += '\n## Mean exit speed by pitch type (balls in play)\n\n| type | MLB | head | ' + proto + ' |\n|---|---|---|---|\n';
for (const t of bl.PT) if (M.pooled.pt[t] || ptH['pt_' + t]) md += `| ${t} | ${f(M.pooled.pt[t], 1)} | ${f(ptH['pt_' + t], 1)} | ${f(ptP['pt_' + t], 1)} |\n`;
md += `\nMLB read-beside: mean EV ${f(M.pooled.ev_mean, 2)}, hard-hit ${f(M.pooled.hard_pct, 1)} %, barrel ${f(M.pooled.barrel_pct, 1)} %, squared-up ${f(M.pooled.sq_pct, 1)} %, max EV a hitter-season ${f(M.pooled.maxev_mean, 1)}, fouls' EV ${f(M.pooled.foul_ev, 1)} (95+ ${f(M.pooled.foul_95, 1)} %), competitive swings 75+ mph ${f(M.pooled.fast75, 1)} %.\n`;
fs.writeFileSync(path.join(X.OUT, 'forkA.md'), md); console.log(md);
