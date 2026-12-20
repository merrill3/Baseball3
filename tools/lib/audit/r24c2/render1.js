// R2.4c2: out/step1.md and out/fork1.md from out/step1.json and out/step1-mlb.json (fork.md 8). Reads only.
'use strict';
const fs = require('fs'), path = require('path');
const OUT = path.join(__dirname, 'out');
const o = JSON.parse(fs.readFileSync(path.join(OUT, 'step1.json'), 'utf8'));
const M = JSON.parse(fs.readFileSync(path.join(OUT, 'step1-mlb.json'), 'utf8'));
const f = (x, d = 2) => (Number.isFinite(x) ? x.toFixed(d) : '—');
const T = ['FF', 'SI', 'FC', 'SL', 'CU', 'CH', 'FS'];
let md = '# R2.4c2 step 1: the decomposition (MLB cache v2 2024–26; the head on 73–75, c2\'s runner)\n\n';
md += `MLB written first (\`step1-mlb.json\`, ${M.written}): ${M.n} balls in play, ${M.comp} from competitive swings. The engine: ${o.engine.n} balls in play.\n\n`;
md += '## Exit speed by type at fixed bat speed (standardized to MLB\'s bat-speed mix, 2 mph bins 60–86; competitive balls in play)\n\n| type | MLB EV (SE) | head EV (SE) | MLB eff | head eff |\n|---|---|---|---|---|\n';
for (const t of T) md += `| ${t} | ${f(o.mlb.pt.stdEV[t])} (${f(o.mlb.se.stdEV[t], 2)}) | ${f(o.engine.pt.stdEV[t])} (${f(o.engine.se.stdEV[t], 2)}) | ${f(o.mlb.pt.stdEff[t], 4)} | ${f(o.engine.pt.stdEff[t], 4)} |\n`;
md += `\n**MLB's conditional order (written before the engine was read):** ${o.mlb.order.join(' > ')}. Criterion 3's pairs (MLB difference, SE, judged): ` + Object.entries(o.mlb.criterion3).map(([p, v]) => `${p} ${f(v.mlb)} (${f(v.se)}) ${v.judged ? 'judged' : 'not judged'}`).join('; ') + '.\n\n';
md += `**Slopes at fixed bat speed (T2):** EV on release speed, MLB ${f(o.mlb.pt.slopeEV, 3)} (SE ${f(o.mlb.se.slopeEV, 3)}), squared-up ${f(o.mlb.pt.slopeEVsq, 3)}; the head ${f(o.engine.pt.slopeEV, 3)} (SE ${f(o.engine.se.slopeEV, 3)}), squared-up ${f(o.engine.pt.slopeEVsq, 3)} (the formula's own term: collision × plateShare = 0.205). Efficiency on release speed within type: MLB ${f(o.mlb.pt.slopeEff, 5)} (SE ${f(o.mlb.se.slopeEff, 5)}), the head ${f(o.engine.pt.slopeEff, 5)} a mph.\n\n`;
md += '## H1, the ceiling (fork.md 4)\n\n';
const H1 = o.H1;
md += `- (a) noise-free 110+ share (nEv = 0 on the logged balls): **${f(H1.a.nf110)} %** (band 1.37–1.83; the head ${f(H1.a.head110)}); noise-free 95–105 ${f(H1.a.nf95)} (head ${f(H1.a.head95)}). ${H1.a.holds ? 'Holds.' : 'Does not hold.'}\n`;
md += `- (b) share of balls in play at ≥ 0.95 of the ceiling: the head (EV / top) **${f(H1.b.engine)} %** (SE ${f(H1.b.engineSE)}), MLB (EV / C) **${f(H1.b.mlb)} %** (SE ${f(H1.b.mlbSE)}); difference ${f(H1.b.diff)} against 2 SE = ${f(2 * H1.b.seDiff)}. ${H1.b.holds ? 'Holds.' : 'Does not hold.'} (The head's EV / C, beside: ${f(H1.b.engineEVoverC)} %.)\n`;
md += `- Beside: 110+ balls above the ceiling, MLB ${f(o.tables.mlb.t4.share110above, 1)} % (of ${o.tables.mlb.t4.n110}), the head ${f(o.tables.engine.t4.share110above, 1)} % above top (${f(o.tables.engineOverC.share110above, 1)} % above C); EV / ceiling p99 MLB ${f(o.tables.mlb.t4.p99, 3)}, the head ${f(o.tables.engine.t4.p99, 3)} (EV / C ${f(o.tables.engineOverC.p99, 3)}).\n`;
md += `- **H1 ${H1.holds ? 'holds' : 'does not hold'}.**\n\n`;
md += '## H2, the FF − CH attribution (fork.md 5)\n\n';
const H2 = o.H2;
md += `Standardized Δ log eff (FF − CH): MLB ${f(H2.mlbDLE, 4)} (SE ${f(H2.mlbDLEse, 4)}), the head ${f(H2.engDLE, 4)} (SE ${f(H2.engDLEse, 4)}); the gap G = ${f(H2.G, 4)}.\n\n| term | Δ (head, FF − CH) | share of G |\n|---|---|---|\n`;
for (const t in H2.attribution.terms) md += `| ${t} | ${f(H2.attribution.terms[t], 4)} | ${f(H2.shares[t], 3)} |\n`;
md += `| selection (bat-speed mix) | ${f(H2.attribution.selection, 4)} | |\n\n`;
md += `Dominant term: **${H2.dominant}** (share ${f(H2.domShare, 3)}). **H2 ${H2.holds ? 'holds' : 'does not hold'}** (one term ≥ 0.5); eligible for M2: ${H2.eligible ? 'yes' : 'no'}.\n\n`;
md += 'Beside (Δ by term, other pairs):\n\n| pair | total | ' + Object.keys(H2.attribution.terms).join(' | ') + ' |\n|---|---|' + Object.keys(H2.attribution.terms).map(() => '---').join('|') + '|\n';
for (const p in H2.beside) { const a = H2.beside[p]; md += `| ${p} | ${f(a.total, 4)} | ` + Object.values(a.terms).map((x) => f(x, 4)).join(' | ') + ' |\n'; }
md += '\n## The counterfactual reach check (fork.md 7)\n\n';
const row = (p) => p ? `λ ${p.lam}, c ${p.c === null ? 'none' : p.c}: ev_95_105 **${f(p.ev_95_105)}**, ev_110p ${f(p.ev_110p)}, maxev_mean ${f(p.maxev_mean, 1)}, R_A ${f(p.R_A, 0)}, hard-hit ${f(p.hard_pct, 1)}, barrel ${f(p.barrel_pct, 2)}, FF − CH ${f(p.ffch)}` : 'none qualifies';
md += `- **Buildable set:** ${o.buildable}. Best point of the buildable set: ${row(o.bestBuildable)}.\n- Best M1 alone (λ 0): ${row(o.bestM1)}.\n- Best of the whole grid (M1 × M2): ${row(o.bestAll)}.\n- M2 alone at λ 1: ${row(o.bestM2alone)}.\n- The head (λ 0, no knee): ${row(o.grid.find((p) => p.lam === 0 && p.c === null))}.\n\n`;
md += '### The grid: ev_95_105 / ev_110p by λ (rows) and knee c (columns)\n\n| λ | none | ' + [100, 102, 104, 105, 106, 107, 107.5, 108, 110, 112, 115].join(' | ') + ' |\n|---|---|' + Array(11).fill('---').join('|') + '|\n';
for (const lam of [0, 0.25, 0.5, 0.75, 1]) { md += `| ${lam} | `; md += [null, 100, 102, 104, 105, 106, 107, 107.5, 108, 110, 112, 115].map((c) => { const p = o.grid.find((q) => q.lam === lam && q.c === c); return `${f(p.ev_95_105, 1)} / ${f(p.ev_110p, 2)}`; }).join(' | ') + ' |\n'; }
md += `\n**The branch: ${o.branch}.**\n`;
md += '\n## T3: exit speed p99 and max by bat speed (competitive balls in play)\n\n| bat | MLB n | MLB mean | MLB p99 | MLB max | head n | head mean | head p99 | head max |\n|---|---|---|---|---|---|---|---|---|\n';
const hb = Object.fromEntries(o.tables.engine.t3.map((r) => [r.bat, r]));
for (const r of o.tables.mlb.t3) { if (r.bat < 56 || r.bat > 88) continue; const h = hb[r.bat] || {}; md += `| ${r.bat} | ${r.n} | ${f(r.mean, 1)} | ${f(r.p99, 1)} | ${f(r.max, 1)} | ${h.n || '—'} | ${f(h.mean, 1)} | ${f(h.p99, 1)} | ${f(h.max, 1)} |\n`; }
md += '\n## T1 (selected): mean EV by bat speed (rows) × release speed (columns), MLB / head, all competitive balls in play (n ≥ 30)\n\n| bat | ' + [80, 84, 88, 92, 96].join(' | ') + ' |\n|---|---|---|---|---|---|\n';
for (const b of [66, 70, 74, 78, 82]) md += `| ${b} | ` + [80, 84, 88, 92, 96].map((r) => { const m = o.tables.mlb.t1[b + '|' + r], h = o.tables.engine.t1[b + '|' + r]; return `${m ? f(m[1], 1) : '—'} / ${h ? f(h[1], 1) : '—'}`; }).join(' | ') + ' |\n';
fs.writeFileSync(path.join(OUT, 'step1.md'), md);
let fk = '# R2.4c2 step 1: the fork\'s answer (fork.md 8)\n\n';
fk += `- H1: ${H1.holds ? 'holds' : 'does not hold'} ((a) noise-free 110+ ${f(H1.a.nf110)} %, ${H1.a.holds ? 'in' : 'outside'} 1.37–1.83; (b) tail ≥ 0.95 of the ceiling ${f(H1.b.engine)} % against MLB's ${f(H1.b.mlb)} %, difference ${f(H1.b.diff)} against 2 SE ${f(2 * H1.b.seDiff)}).\n`;
fk += `- H2: ${H2.holds ? 'holds' : 'does not hold'} (dominant term ${H2.dominant}, ${f(H2.domShare, 3)} of the gap; the rule asks one term at ≥ 0.5).\n`;
fk += `- Buildable set: ${o.buildable}. Best point: ${row(o.bestBuildable)}.\n- The whole M1 × M2 grid's best: ${row(o.bestAll)}.\n`;
fk += `- **The branch: ${o.branch}.** No \`js/\` change follows.\n`;
fs.writeFileSync(path.join(OUT, 'fork1.md'), fk);
console.log(fk);
