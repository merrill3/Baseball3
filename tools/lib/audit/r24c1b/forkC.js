// R2.4c1b part C's template choice on 73-75 and its 91-93 read (fork.md 6.3; second use of 91-93).
//   node forkC.js BASE [--fork ARM]   -> out/partC-templates.md (73-75), or with --fork: out/forkC.json / .md (91-93)
'use strict';
const fs = require('fs'), path = require('path');
const X = require('./lib');
const PA = require('./partA');
const args = process.argv.slice(2), BASE = args[0], FI = args.indexOf('--fork'), FORK = FI >= 0 ? args[FI + 1] : null;
const P = JSON.parse(fs.readFileSync(path.join(X.OUT, 'partC.json'), 'utf8'));
const SE = P.SE, HELD = PA.HELD, CO = ['lg_hard_fb', 'doubles'];
const READ = ['babip_ld', 'lg_liners', 'lg_hard_fb', 'doubles', 'triples', 'runs', 'hr', 'babip', 'babip_fb', 'weakfb_hit', 'bloop_hit', 'k_pct', 'gidp', 'earned_share'];
const bandLD = X.band('babip_ld');
function judge(arm, seeds) {
  const b = X.armMean(BASE, seeds).mean, m = X.armMean(arm, seeds).mean;
  const away = (q) => { const bd = X.band(q), d0 = Math.abs(b[q] - bd.centre) - bd.half, d1 = Math.abs(m[q] - bd.centre) - bd.half; return Math.max(0, d1) - Math.max(0, d0) > 2 * SE[q]; };
  const broken = HELD.filter((q) => q !== 'doubles' && away(q)), coAway = CO.filter(away);
  const inBand = m.babip_ld >= bandLD.lo && m.babip_ld <= bandLD.hi;
  return { arm, seeds, base: Object.fromEntries(READ.map((q) => [q, b[q]])), v: Object.fromEntries(READ.map((q) => [q, m[q]])), broken, coAway, inBand,
    reach: inBand && !broken.length && !coAway.length, dist: Math.abs(m.babip_ld - bandLD.centre), cost: HELD.reduce((s, q) => s + Math.abs(m[q] - b[q]) / X.band(q).half, 0) };
}
const f = (x, d) => (X.fin(x) ? x.toFixed(d) : '—');
const row = (J) => `| \`${J.arm.replace(BASE + '+', '')}\` | ${f(J.v.babip_ld, 3)} | ${f(J.v.lg_liners, 3)} | ${f(J.v.lg_hard_fb, 3)} | ${f(J.v.doubles, 3)} | ${f(J.v.triples, 3)} | ${f(J.v.runs, 3)} | ${f(J.v.hr, 3)} | ${J.inBand ? 'yes' : 'no'} | ${J.coAway.concat(J.broken).join(', ') || '—'} | ${J.reach ? '**yes**' : 'no'} |\n`;
const HEAD = '| arm | babip_ld | lg_liners | lg_hard_fb | doubles | triples | runs | HR | babip_ld in band | moved away | reaches |\n|---|---|---|---|---|---|---|---|---|---|---|\n';
if (!FORK) {
  const S = [73, 74, 75], arms = [];
  for (const t of ['tC_ofLD@0.6', 'tC_ofLD@0.8', 'tC_ofLD@0.9', 'tC_backLD@1.05', 'tC_backLD@1.1', 'tC_backLD@1.15']) { const a = BASE + '+' + t; if (S.every((s) => X.has(a, s))) arms.push(judge(a, S)); }
  // per template: the grid point nearest the band with nothing moved away; then one template (R1-20): one that reaches, smaller held cost
  const best = {};
  for (const J of arms) { const t = J.arm.split('+').pop().split('@')[0]; const ok = !J.broken.length && !J.coAway.length; if (ok && (!best[t] || J.dist < best[t].dist)) best[t] = J; }
  const reach = Object.values(best).filter((J) => J.reach).sort((a, b) => a.cost - b.cost);
  const out = { base: BASE, arms, best: Object.fromEntries(Object.entries(best).map(([k, J]) => [k, J.arm])), chosen: reach.length ? reach[0].arm : null };
  fs.writeFileSync(path.join(X.OUT, 'partC-templates.json'), JSON.stringify(out, null, 1) + '\n');
  const b = X.armMean(BASE, S).mean;
  let md = `# R2.4c1b part C's templates on \`${BASE}\` (73–75)\n\nBase: babip_ld ${f(b.babip_ld, 3)}, lg_liners ${f(b.lg_liners, 3)}, lg_hard_fb ${f(b.lg_hard_fb, 3)}, doubles ${f(b.doubles, 3)}, triples ${f(b.triples, 3)}, runs ${f(b.runs, 3)}; band ${f(bandLD.lo, 3)}–${f(bandLD.hi, 3)}.\n\n` + HEAD;
  for (const J of arms) md += row(J);
  md += `\nBest grid point per template (nothing moved away): ${Object.entries(out.best).map(([k, a]) => k + ' → `' + a.replace(BASE + '+', '') + '`').join(', ') || 'none'}. **Chosen (reaches): ${out.chosen ? '`' + out.chosen + '`' : 'none'}.**\n`;
  fs.writeFileSync(path.join(X.OUT, 'partC-templates.md'), md); console.log(md);
} else {
  const J = judge(FORK, [91, 92, 93]), Jf = judge(FORK, [73, 74, 75]);
  const out = { base: BASE, arm: FORK, fit: Jf, fork: J };
  fs.writeFileSync(path.join(X.OUT, 'forkC.json'), JSON.stringify(out, null, 1) + '\n');
  let md = `# R2.4c1b part C: \`${FORK}\` against \`${BASE}\`\n\n### 73–75 (fit)\n\n` + HEAD + row(Jf) + `\n### 91–93 (second use of 91–93)\n\nbase on 91–93: babip_ld ${f(J.base.babip_ld, 3)}, lg_liners ${f(J.base.lg_liners, 3)}, lg_hard_fb ${f(J.base.lg_hard_fb, 3)}, doubles ${f(J.base.doubles, 3)}\n\n` + HEAD + row(J);
  fs.writeFileSync(path.join(X.OUT, 'forkC.md'), md); console.log(md);
}
