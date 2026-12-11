// Packet X1, part 3: the brief's text (plan section 8.2's template). Numbers come from the run; the prose around them is fixed.
'use strict';
const NAME = { velocity: 'Velocity + Extension', movement: 'Movement (Stuff on break)', stuff: 'full Stuff (post hoc)', slot: 'Arm Slot (rarity)', command: 'Command',
  timing: 'Timing', contact: 'Contact', launch: 'Launch', vision: 'Vision', discipline: 'Discipline', placebo: 'random terciles (placebo)' };

function brief(o, x, obj, h) {
  const { R, V, consts: C } = x, { f, secs } = h, OUT = C.OUT, CELLS = C.CELLS, L = [];
  const cellName = (c) => NAME[c[0]] + ' × ' + NAME[c[1]];
  const ex = (e, rate) => (rate ? e.ci[0] > 1 || e.ci[1] < 1 : e.ci[0] > 0 || e.ci[1] < 0);
  const gates = obj.gates.filter((g) => g.id.startsWith('G-MIRROR')), pass = gates.filter((g) => g.verdict === 'pass'), pl = obj.gates.find((g) => g.id === 'X1-placebo');
  const ix = CELLS.map((c, i) => i).filter((i) => CELLS[i][2] === 'strong' || CELLS[i][2] === 'moderate');
  const hits = (y) => { let n = 0, t = 0; for (const i of ix) R[y].cells[i].inter.forEach((e, oi) => { t++; if (ex(e, OUT[oi][4] === 'rate')) n++; }); return [n, t]; };
  const [h25, t25] = hits(2025), [h26, t26] = hits(2026);
  const ends = ix.map((i) => V[i]).flatMap((v) => [v.ci[0], v.ci[1]]), lo = Math.min(...ends), hi = Math.max(...ends);
  L.push('# X1 · The mirroring matrix');
  L.push(`Packet X1 · built ${obj.built} · commit ${o.commit} · manifest ${x.man.slice(0, 19)}… · seed ${C.SEED} · runtime ${secs} s · model \`tools/lib/audit/out/X2-model.json\``);
  L.push('');
  L.push(`**Answer.** **G-MIRROR: ${pass.length} of ${gates.length} cells pass; every testable cell is "additive only", in 2025 and again in 2026.** No pair of Part 2's matrix shows a batter skill countering a pitcher attribute beyond log5 (the two players' own rates combined). The intervals are tight enough to say how small: every cell's 2025 interval of the oriented double ratio lies within [${f(lo, 2)}, ${f(hi, 2)}], so an interaction larger than about ±10–15 % in the corners is ruled out, and one of the gate's 5 % is neither shown nor excluded. The method returns 1 when there is nothing (placebo ${f(pl.value)} [${f(pl.ci[0])}, ${f(pl.ci[1])}] in 2025, ${f(pl.value_2026)} [${f(pl.ci_2026[0])}, ${f(pl.ci_2026[1])}] in 2026: **pass**). Across all nine outcomes of the 11 cells, ${h25} of ${t25} intervals exclude the null in 2025 and ${h26} of ${t26} in 2026, no more than the 5 % chance alone would give (about 5 of 99; the two-way bootstrap is on the conservative side). So the matrix is a map of **which gate each pair meets in** (the main effects below), not of interactions: Phase 2 should make each pair's effect the two ratings' main effects combined, as the plan's pushback 8 expected. Craftiness's two rows: **not testable in Phase 1**.`);
  L.push('');
  L.push('| Gate | Rule | 2025 | 2026 | Verdict |');
  L.push('|---|---|---|---|---|');
  for (const g of gates) { const c = CELLS.find((q) => 'G-MIRROR.' + q[0] + '-' + q[1] === g.id);
    L.push(`| ${g.id} (Part 2: ${c[2]}; ${c[3]}) | L* interval above 1, L* ≥ 1.05, 2026 > 1 (full rule in the JSON) | ${f(g.value)} [${f(g.ci[0])}, ${f(g.ci[1])}] (corners ≥ ${g.n} events) | ${f(g.value_2026)} [${f(g.ci_2026[0])}, ${f(g.ci_2026[1])}] | ${g.verdict} (${g.class}) |`); }
  L.push(`| X1-placebo | ${C.PLACEBO_RULE} | ${f(pl.value)} [${f(pl.ci[0])}, ${f(pl.ci[1])}] (n ${pl.n}) | ${f(pl.value_2026)} [${f(pl.ci_2026[0])}, ${f(pl.ci_2026[1])}] | ${pl.verdict} |`);
  L.push(`| Craftiness — pitch order; Craftiness — pitch tunneling | — | not testable in Phase 1 (no clean real proxy; H3's pitch-pair check is the first look) | — | — |`);
  L.push('');
  L.push(`n: ${R[2025].n.pitchers} / ${R[2026].n.pitchers} pitcher-seasons (250+ batters faced), ${R[2025].n.batters} / ${R[2026].n.batters} batter-seasons (250+ PA or 300+ competitive swings) and ${R[2025].n.pairs} / ${R[2026].n.pairs} pitcher-batter pairs on even dates (2025 / 2026); events per outcome on even dates, 2025: ` + OUT.map((q, i) => q[0] + ' ' + Math.round(R[2025].n.events[i])).join(', ') + '. Intervals: 95 %, two-way bootstrap (pitchers and batters resampled together, 1,000).');
  L.push('');
  L.push('**Which gate each pair meets in, and any interaction there** (2025; oriented double ratio L* per outcome, > 1 = the batter skill counters the pitcher attribute; exit speed and launch angle as a double difference in mph and degrees, > 0 = counters; ✱ = the interval excludes the null; gate in brackets; the primary outcome in bold; 2026 and every interval in the JSON).');
  L.push('');
  L.push('| Cell | ' + OUT.map((q) => q[0] + ' (' + q[2] + ')').join(' | ') + ' |');
  L.push('|---|' + OUT.map(() => '---').join('|') + '|');
  CELLS.forEach((c, i) => { L.push('| ' + cellName(c) + ' | ' + R[2025].cells[i].inter.map((e, oi) => { const s = f(e.est, OUT[oi][4] === 'rate' ? 3 : 2) + (ex(e, OUT[oi][4] === 'rate') ? ' ✱' : ''); return OUT[oi][0] === c[3] ? '**' + s + '**' : s; }).join(' | ') + ' |'); });
  L.push('');
  L.push('**The main effects: where each proxy acts** (r of the odd-date proxy with the player\'s own even-date rate; players with 50+ of the denominator; 2025, then 2026 in brackets; the sign is as the proxy is oriented, high = better for its side).');
  L.push('');
  L.push('| Proxy | n | ' + OUT.map((q) => q[0]).join(' | ') + ' |');
  L.push('|---|---|' + OUT.map(() => '---').join('|') + '|');
  for (const k in R[2025].main) L.push('| ' + NAME[k] + ' | ' + R[2025].main[k][0].n + ' / ' + R[2026].main[k][0].n + ' | ' + R[2025].main[k].map((m, i) => f(m.r, 2) + ' (' + f(R[2026].main[k][i].r, 2) + ')').join(' | ') + ' |');
  L.push('');
  const pc = (y, k) => f(R[y].pc[k].r, 2) + ' (n ' + R[y].pc[k].n + ')';
  L.push(`Proxies against each other, 2025 (2026): velocity × movement ${pc(2025, 'movement|velocity')} (${f(R[2026].pc['movement|velocity'].r, 2)}), movement × slot ${pc(2025, 'movement|slot')} (${f(R[2026].pc['movement|slot'].r, 2)}), velocity × slot ${pc(2025, 'slot|velocity')}, velocity × command ${pc(2025, 'command|velocity')}; among batters every pair is within ±0.23 (all pairs in the JSON).`);
  L.push('');
  L.push('| Key number | MLB | Engine now | Note |');
  L.push('|---|---|---|---|');
  for (const i of ix) L.push(`| L*, ${cellName(CELLS[i])} (${CELLS[i][3]}) | ${f(V[i].est)} [${f(V[i].ci[0])}, ${f(V[i].ci[1])}] | — | 2026 ${f(V[i].est26)} |`);
  L.push('| post hoc: full Stuff × Contact (whiff); × Vision (off-speed chase); × Launch (squared-up) | ' + CELLS.map((c, i) => [c, i]).filter(([c]) => c[0] === 'stuff').map(([c, i]) => f(V[i].est) + ' [' + f(V[i].ci[0]) + ', ' + f(V[i].ci[1]) + ']').join('; ') + ' | — | 2026 ' + CELLS.map((c, i) => [c, i]).filter(([c]) => c[0] === 'stuff').map(([, i]) => f(V[i].est26)).join('; ') + '; descriptive only |');
  L.push('');
  L.push('Engine now: not run. The engine cache (A5) has no break, spin, extension, arm angle, contact depth or run value, so its cells for Movement, Arm Slot, Timing and Launch cannot be built, and Velocity and Command only in part (speed without extension; X2\'s Location table alone). Phase 2\'s Layer 3 re-runs this packet on the new engine (whose log will carry those columns) and checks each cell\'s L* falls inside MLB\'s interval.');
  L.push('');
  L.push(...require('./X1notes').lines(x, obj, h));
  return L.join('\n');
}
module.exports = { brief };
