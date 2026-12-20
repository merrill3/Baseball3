// R2.4c1b part B's reading (fork.md 5.2-5.3): the map's arm against its base (A's chosen arm) on 73-75 (the fit) and, with --fork,
// on 91-93 (second use of 91-93).   node forkB.js BASE ARM [--fork]   -> out/partB.json / out/forkB.json and .md
'use strict';
const fs = require('fs'), path = require('path'), zlib = require('zlib');
const X = require('./lib');
const PA = require('./partA');
const [base, arm, flag] = process.argv.slice(2);
const FORK = flag === '--fork', SEEDS = FORK ? [91, 92, 93] : [73, 74, 75];
const HD = JSON.parse(fs.readFileSync(path.join(X.OUT, 'head.json'), 'utf8'));
const A = JSON.parse(fs.readFileSync(path.join(X.OUT, 'partA.json'), 'utf8'));
const cellsB = HD.cells.B;
const RB = (m) => cellsB.reduce((s, c) => s + ((m[c.id] - c.centre) / c.w) ** 2, 0);
const TGT = ['gb_pull', 'gb_ctr', 'gb_opp'], HELD = PA.HELD;
const READ = ['babip_gb', 'runs', 'dp', 'gidp', 'pitches_per_pa', 'foul_share', 'k_pct', 'errors', 'roe', 'ifh_level', 'ifh_slope', 'lg_soft_gb', 'lg_hard_gb', 'mix_gb', 'gb_ev_95_105', 'babip'];
// pooled SE for B's numbers: over the A single arms (the same seeds' pairs); the gb shares and R_B cells included
const singles = []; for (const [k, , lo, hi] of PA.KEYS) for (const v of [lo, hi]) if (v !== null) singles.push(k + '@' + v);
for (const v of [0.8, 0.85, 0.9, 0.95]) singles.push('pA@' + v); for (const v of [100, 105, 110, 102.5]) singles.push('pAcap@' + v);
const SE = {}; for (const k of TGT.concat(HELD, READ)) SE[k] = X.pooledSE(singles, 'head', [73, 74, 75], k).se;
const KEEP = process.env.C1B_KEEP || '/root/c1b/keep';
function foulGB(a, seeds) { // grounders (LA < 10) with a contact: share foul by the line (|sp| > 45)
  let n = 0, f = 0;
  for (const s of seeds) { const L = zlib.gunzipSync(fs.readFileSync(path.join(KEEP, X.safe(a), 's' + s + '.contacts.tsv.gz'))).toString().split('\n');
    for (let i = 1; i < L.length; i++) { if (!L[i]) continue; const v = L[i].split('\t'); if (v[2] === '' || +v[2] >= 10) continue; n++; if (Math.abs(+v[3]) > 45) f++; } }
  return 100 * f / n;
}
const b = X.armMean(base, SEEDS).mean, m = X.armMean(arm, SEEDS).mean, h = X.armMean('head', SEEDS).mean;
const out = { base, arm, seeds: SEEDS, RB: { head: RB(h), base: RB(b), arm: RB(m) }, tgt: {}, held: {}, read: {}, foulGB: { head: foulGB('head', SEEDS), base: foulGB(base, SEEDS), arm: foulGB(arm, SEEDS) } };
for (const k of TGT) { const bd = X.band(k), r = HD.targets[k]; out.tgt[k] = { head: h[k], base: b[k], v: m[k], se: SE[k], in: m[k] >= bd.lo && m[k] <= bd.hi, eff: (m[k] - b[k]) / (bd.centre - b[k]), under: r.under, band: [bd.lo, bd.hi] }; }
for (const k of HELD) {
  const bd = X.band(k), v = m[k], hv = b[k]; let broken = false;
  if (!(v >= bd.lo && v <= bd.hi)) broken = hv >= bd.lo && hv <= bd.hi ? Math.min(Math.abs(v - bd.lo), Math.abs(v - bd.hi)) > 2 * SE[k] : Math.abs(v - bd.centre) - Math.abs(hv - bd.centre) > 2 * SE[k];
  out.held[k] = { base: hv, v, broken };
}
for (const k of READ) out.read[k] = { head: h[k], base: b[k], v: m[k] };
out.bins = { pull: Array.from({ length: 13 }, (_, i) => [b['gbP_' + i], m['gbP_' + i]]), opp: Array.from({ length: 13 }, (_, i) => [b['gbO_' + i], m['gbO_' + i]]), ctr: Array.from({ length: 13 }, (_, i) => [b['gbC_' + i], m['gbC_' + i]]) };
const ok = (k) => (out.tgt[k].under ? out.tgt[k].eff >= 0.8 : out.tgt[k].in);
out.reach = TGT.every(ok) && out.RB.arm <= 0.5 * out.RB.base && !Object.values(out.held).some((x) => x.broken);
const name = FORK ? 'forkB' : 'partB';
fs.writeFileSync(path.join(X.OUT, name + '.json'), JSON.stringify(out, null, 1) + '\n');
const f = (x, d) => (X.fin(x) ? x.toFixed(d) : '—');
const M = X.mlb().pooled;
let md = `# R2.4c1b part B: \`${arm}\` against its base \`${base}\` on ${SEEDS.join('–').replace(/–\d+–/, '–')}${FORK ? ' (second use of 91–93)' : ' (fit)'}\n\n`;
md += `R_B: head ${f(out.RB.head, 0)}, base ${f(out.RB.base, 0)}, arm ${f(out.RB.arm, 0)}. Reaches: ${out.reach ? '**yes**' : 'no'}.\n\n| target | band | head | base | arm | effect from the base |\n|---|---|---|---|---|---|\n`;
for (const k of TGT) { const t = out.tgt[k]; md += `| \`${k}\` | ${f(t.band[0], 2)}–${f(t.band[1], 2)} | ${f(t.head, 2)} | ${f(t.base, 2)} | ${f(t.v, 2)} | ${f(t.eff, 2)}${t.under ? ' (under-powered)' : ''} |\n`; }
md += '\nHeld (base → arm): ' + HELD.map((k) => `${k} ${f(out.held[k].base, 3)} → ${f(out.held[k].v, 3)}${out.held[k].broken ? ' **broken**' : ''}`).join(', ') + '\n\n';
md += 'Read beside (head / base / arm): ' + READ.map((k) => `${k} ${f(out.read[k].head, 3)} / ${f(out.read[k].base, 3)} / ${f(out.read[k].v, 3)}`).join('; ') + `; grounders foul by the line ${f(out.foulGB.head, 2)} / ${f(out.foulGB.base, 2)} / ${f(out.foulGB.arm, 2)} %.\n\n`;
const GL = ['<55'].concat([55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105].map((e) => e + '–' + (e + 5)), ['110+']);
md += '| mph | MLB pull / ctr / opp | base | arm |\n|---|---|---|---|\n';
for (let i = 0; i < 13; i++) md += `| ${GL[i]} | ${f(M.gbP[i], 1)} / ${f(M.gbC[i], 1)} / ${f(M.gbO[i], 1)} | ${f(out.bins.pull[i][0], 1)} / ${f(out.bins.ctr[i][0], 1)} / ${f(out.bins.opp[i][0], 1)} | ${f(out.bins.pull[i][1], 1)} / ${f(out.bins.ctr[i][1], 1)} / ${f(out.bins.opp[i][1], 1)} |\n`;
fs.writeFileSync(path.join(X.OUT, name + '.md'), md); console.log(md);
