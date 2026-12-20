// R2.4c1b: the joint rule (fork.md 7) on an arm and its parts. prediction = head + dA + dB|A + dC|A, each d a part's paired effect on
// 73-75 (A: A - head; B: (A + B) - A; C: (A + C) - A); on 91-93 the head on 91-93 + those deltas. The joint's SE = the larger of the
// pooled paired SE and the arm's own three-seed SD of (joint - head) / sqrt(3). "Adds" if at most one target in six misses by > 2 SE and
// no held number breaks.   node joint.js JOINT A B C   -> out/joint.json, out/joint.md
'use strict';
const fs = require('fs'), path = require('path');
const X = require('./lib');
const PA = require('./partA');
const [J, A, AB, AC] = process.argv.slice(2);
const S = [73, 74, 75], F = [91, 92, 93];
const TGT = ['ev_95_105', 'ev_110p', 'gb_ev_95_105', 'gb_pull', 'gb_ctr', 'gb_opp', 'babip_ld', 'lg_liners', 'lg_hard_fb'], HELD = PA.HELD;
const READ = ['ifh_level', 'ifh_slope', 'pitches_per_pa', 'foul_share', 'babip', 'avg', 'slg', 'hr_la_lt20', 'hr_la_25_30', 'hr_la_35p', 'opp_fb_hr', 'weakfb_hit', 'bloop_hit', 'seconds'];
// pooled SE: every c1b single arm against its base (as partC.js)
const C = JSON.parse(fs.readFileSync(path.join(X.OUT, 'partC.json'), 'utf8'));
function pooled(k) {
  let ss = 0, df = 0;
  const add = (arm, base) => { if (!S.every((s) => X.has(arm, s) && X.has(base, s))) return; const d = X.paired(arm, base, S, k); if (d.some((x) => !X.fin(x))) return; const m = X.mean(d); ss += d.reduce((a, x) => a + (x - m) ** 2, 0); df += 2; };
  for (const [kk, , lo, hi] of PA.KEYS) for (const v of [lo, hi]) if (v !== null) add(kk + '@' + v, 'head');
  for (const v of [0.8, 0.85, 0.9, 0.95]) add('pA@' + v, 'head'); for (const v of [100, 105, 110, 102.5]) add('pAcap@' + v, 'head');
  for (const kv of ['ofReact@0.5', 'ofReact@1.5', 'route@0.83', 'route@1.0', 'catchAt@0.0225', 'catchAt@0.0675', 'ofDeep@0.5', 'ofDeep@1.5', 'catchSd@0.045', 'catchSd@0.135']) { add(kv, 'head'); add(A + '+' + kv, A); }
  return { se: df ? Math.sqrt(ss / df / 3) : NaN, df };
}
const m = (arm, seeds) => X.armMean(arm, seeds);
const h3 = m('head', S).mean, a3 = m(A, S).mean, ab3 = m(AB, S).mean, ac3 = m(AC, S).mean;
const delta = {}; for (const k of TGT.concat(HELD, READ)) delta[k] = { A: a3[k] - h3[k], B: ab3[k] - a3[k], C: ac3[k] - a3[k] };
function read(seeds) {
  const H = m('head', seeds), Jm = m(J, seeds), out = { seeds, t: {}, held: {}, read: {} };
  let miss = 0;
  for (const k of TGT) {
    const pred = H.mean[k] + delta[k].A + delta[k].B + delta[k].C, d = seeds.map((s, i) => Jm.per[k][i] - H.per[k][i]);
    const se = Math.max(pooled(k).se, X.sd(d) / Math.sqrt(3)), v = Jm.mean[k], z = (v - pred) / se;
    if (Math.abs(z) > 2) miss++;
    const b = X.band(k); out.t[k] = { head: H.mean[k], pred, v, se, z, inBand: v >= b.lo && v <= b.hi };
  }
  for (const k of HELD) {
    const b = X.band(k), v = Jm.mean[k], hv = H.mean[k], se = pooled(k).se; let broken = false;
    if (!(v >= b.lo && v <= b.hi)) broken = hv >= b.lo && hv <= b.hi ? Math.min(Math.abs(v - b.lo), Math.abs(v - b.hi)) > 2 * se : Math.abs(v - b.centre) - Math.abs(hv - b.centre) > 2 * se;
    out.held[k] = { head: hv, pred: hv + delta[k].A + delta[k].B + delta[k].C, v, broken };
  }
  for (const k of READ) out.read[k] = { head: H.mean[k], v: Jm.mean[k] };
  out.miss = miss; out.adds = miss <= Math.max(1, Math.floor(TGT.length / 6)) && !Object.values(out.held).some((x) => x.broken);
  return out;
}
const out = { joint: J, parts: { A, AB, AC }, delta, fit: read(S), fork: read(F) };
fs.writeFileSync(path.join(X.OUT, 'joint.json'), JSON.stringify(out, null, 1) + '\n');
const f = (x, d) => (X.fin(x) ? x.toFixed(d) : '—');
let md = `# R2.4c1b: the joint rule on \`${J}\`\n\nParts' paired effects on 73–75: A = \`${A}\` − head; B = \`${AB}\` − A; C = \`${AC}\` − A.\n\n`;
for (const [lab, R] of [['73–75 (fit)', out.fit], ['91–93 (second use of 91–93)', out.fork]]) {
  md += `## ${lab}: ${R.miss} of ${TGT.length} targets miss their prediction by > 2 SE; held broken: ${Object.entries(R.held).filter(([, x]) => x.broken).map(([k]) => k).join(', ') || 'none'}; **${R.adds ? 'adds' : 'does not add'}**\n\n| target | head | predicted | joint | SE | z | in band |\n|---|---|---|---|---|---|---|\n`;
  for (const k of TGT) { const t = R.t[k], d = /babip|lg_/.test(k) ? 3 : 2; md += `| \`${k}\` | ${f(t.head, d)} | ${f(t.pred, d)} | ${f(t.v, d)} | ${f(t.se, d + 1)} | ${f(t.z, 1)} | ${t.inBand ? 'yes' : 'no'} |\n`; }
  md += '\nHeld (head / predicted / joint): ' + HELD.map((k) => `${k} ${f(R.held[k].head, 3)} / ${f(R.held[k].pred, 3)} / ${f(R.held[k].v, 3)}${R.held[k].broken ? ' **broken**' : ''}`).join(', ') + '\n\n';
  md += 'Read beside (head → joint): ' + READ.map((k) => `${k} ${f(R.read[k].head, 3)} → ${f(R.read[k].v, 3)}`).join('; ') + '\n\n';
}
fs.writeFileSync(path.join(X.OUT, 'joint.md'), md); console.log(md);
