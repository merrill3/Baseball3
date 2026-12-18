'use strict';
// R2.3n1 (c) and (d): double plays and runners on grounders, MLB (cache v2, 2024-26) against an engine cache, by base-out state.
//   node tools/lib/audit/r23n1/states.js --mlb=CACHE --engine=ECACHE --ledger=ledger.json [--json=FILE]
// The ledger's JSON gives MLB's RE24 matrix (both sides are valued with it, as runledger.js does).
const fs = require('fs');
const P = require('./pas');
const args = Object.fromEntries(process.argv.slice(2).map((a) => { const m = a.match(/^--([^=]+)=?(.*)$/); return m ? [m[1], m[2]] : [a, true]; }));
const RE = JSON.parse(fs.readFileSync(args.ledger, 'utf8')).re_matrix.concat([0]);
const GBOUT = { field_out: 1, force_out: 1, fielders_choice_out: 1, fielders_choice: 1 };
const DP = { grounded_into_double_play: 1, double_play: 1, triple_play: 1 };
const BASES = ['---', '1--', '-2-', '12-', '--3', '1-3', '-23', '123'];
async function read(dir, years) {
  const X = { tg: 0, opp: 0, oppGB: 0, gidp: 0, ldOpp: 0, ldDP: 0, fbOpp: 0, fbDP: 0, puOpp: 0, puDP: 0,
    dir: [0, 1, 2].map(() => ({ n: 0, dp: 0 })), evb: [0, 1, 2, 3, 4].map(() => ({ n: 0, dp: 0 })), gbAll: [0, 1, 2].map(() => 0), gbN: 0,
    st: {}, adv: {} };
  const games = await P.each(dir, (p) => {
    if (p.home === 'COL' && args.skipcol) return;
    const o = p.s >> 3, b = p.s & 7, re24 = RE[p.s1] - RE[p.s] + p.runs;
    const bip = !p.bunt && p.bb && !/strikeout|walk|hit_by_pitch|catcher/.test(p.ev);
    const gb = bip && p.bb === 'ground_ball';
    const pull = p.sp === null ? null : (p.stand === 'L' ? p.sp : -p.sp);
    const dir3 = pull === null ? null : pull > 15 ? 0 : pull < -15 ? 2 : 1;
    if (gb && dir3 !== null) { X.gbAll[dir3]++; X.gbN++; }
    if (o < 2 && (b & 1)) {
      X.opp++;
      if (gb) {
        X.oppGB++; const isDP = !!DP[p.ev]; if (isDP) X.gidp++;
        if (dir3 !== null) { X.dir[dir3].n++; if (isDP) X.dir[dir3].dp++; }
        if (p.ls !== null && p.ls !== undefined) { const k = p.ls < 80 ? 0 : p.ls < 90 ? 1 : p.ls < 100 ? 2 : p.ls < 105 ? 3 : 4; X.evb[k].n++; if (isDP) X.evb[k].dp++; }
      }
    }
    if (o < 2 && b && bip) {
      const k = { line_drive: 'ld', fly_ball: 'fb', popup: 'pu' }[p.bb];
      if (k) { X[k + 'Opp']++; if (DP[p.ev] || p.ev === 'sac_fly_double_play') X[k + 'DP']++; }
    }
    // runners on grounders: GB outs (not DP), GB DP, GB singles, by state; the end state's distribution and the mean RE24
    if (gb && b) {
      const cls = DP[p.ev] ? 'DP' : GBOUT[p.ev] ? 'out' : p.ev === 'single' ? '1B' : null;
      if (cls) {
        const key = cls + ' ' + o + ' ' + BASES[b];
        const a = X.adv[key] || (X.adv[key] = { n: 0, v: 0, end: {} });
        a.n++; a.v += re24; const ek = (p.s1 === 24 ? '3 out' : (p.s1 >> 3) + ' ' + BASES[p.s1 & 7]) + ' +' + p.runs; a.end[ek] = (a.end[ek] || 0) + 1;
      }
    }
  }, { years });
  X.tg = games * 2;
  return X;
}
(async () => {
  const M = await read(args.mlb, [2024, 2025, 2026]), E = await read(args.engine, null);
  const f = (x, d) => x.toFixed(d === undefined ? 3 : d);
  const line = (name, m, e) => console.log('  ' + name.padEnd(52) + String(m).padStart(10) + String(e).padStart(10));
  console.log('(c) double plays            (team-games MLB ' + M.tg + ', engine ' + E.tg + ')                MLB    engine');
  line('opportunities (runner on 1st, < 2 out) a team-game', f(M.opp / M.tg), f(E.opp / E.tg));
  line('  ground balls per opportunity', f(M.oppGB / M.opp), f(E.oppGB / E.opp));
  line('  GIDP per ground ball', f(M.gidp / M.oppGB), f(E.gidp / E.oppGB));
  line('  GIDP a team-game', f(M.gidp / M.tg), f(E.gidp / E.tg));
  line('  grounders pulled / center / opposite (all GB)', M.gbAll.map((x) => f(100 * x / M.gbN, 1)).join('/'), E.gbAll.map((x) => f(100 * x / E.gbN, 1)).join('/'));
  line('  same, DP situations', M.dir.map((x) => f(100 * x.n / M.dir.reduce((s, y) => s + y.n, 0), 1)).join('/'), E.dir.map((x) => f(100 * x.n / E.dir.reduce((s, y) => s + y.n, 0), 1)).join('/'));
  line('  GIDP per GB by direction (pull/center/opp)', M.dir.map((x) => f(x.dp / x.n)).join('/'), E.dir.map((x) => f(x.dp / x.n)).join('/'));
  line('  GIDP per GB by EV <80/80-90/90-100/100-105/105+', M.evb.map((x) => f(x.dp / x.n, 2)).join('/'), E.evb.map((x) => f(x.dp / x.n, 2)).join('/'));
  line('  GB share by EV band in DP situations', M.evb.map((x) => f(100 * x.n / M.oppGB, 0)).join('/'), E.evb.map((x) => f(100 * x.n / E.oppGB, 0)).join('/'));
  for (const k of ['ld', 'fb', 'pu']) line(k.toUpperCase() + ' DP per ' + k.toUpperCase() + ' with men on, < 2 out', f(M[k + 'DP'] / M[k + 'Opp'], 4), f(E[k + 'DP'] / E[k + 'Opp'], 4));
  // decomposition of the GIDP gap a team-game: opportunities x GB share x DP rate (log shares)
  const lr = (a, b) => Math.log(a / b);
  const tot = lr(E.gidp / E.tg, M.gidp / M.tg);
  console.log('  GIDP gap (log): ' + f(tot) + ' = opportunities ' + f(lr(E.opp / E.tg, M.opp / M.tg)) + ' + GB share ' + f(lr(E.oppGB / E.opp, M.oppGB / M.opp)) + ' + DP per GB ' + f(lr(E.gidp / E.oppGB, M.gidp / M.oppGB)));
  console.log('\n(d) runners on grounders, by class x outs x bases: n a team-game MLB / engine; mean RE24 MLB / engine; advance part (engine n x gap, runs a team-game); top end states');
  const keys = Array.from(new Set(Object.keys(M.adv).concat(Object.keys(E.adv))));
  const rows = keys.map((k) => { const m = M.adv[k] || { n: 0, v: 0, end: {} }, e = E.adv[k] || { n: 0, v: 0, end: {} };
    return { k, mn: m.n / M.tg, en: e.n / E.tg, mv: m.n ? m.v / m.n : 0, evv: e.n ? e.v / e.n : 0, part: e.n / E.tg * ((e.n ? e.v / e.n : 0) - (m.n ? m.v / m.n : 0)), m, e }; });
  rows.sort((a, b) => Math.abs(b.part) - Math.abs(a.part));
  let sum = { out: 0, DP: 0, '1B': 0 };
  for (const r of rows) sum[r.k.split(' ')[0]] += r.part;
  console.log('  sums: GB out ' + f(sum.out) + ', GB DP ' + f(sum.DP) + ', GB 1B ' + f(sum['1B']));
  const top = (x) => Object.entries(x.end).sort((a, b) => b[1] - a[1]).slice(0, 4).map(([k, v]) => k + ' ' + f(100 * v / x.n, 0) + '%').join(', ');
  for (const r of rows.slice(0, 16)) console.log('  ' + r.k.padEnd(12) + f(r.mn).padStart(7) + ' /' + f(r.en).padStart(6) + '  ' + f(r.mv).padStart(7) + ' /' + f(r.evv).padStart(7) + '  ' + (r.part >= 0 ? '+' : '') + f(r.part) +
    '\n      MLB: ' + top(r.m) + '\n      eng: ' + top(r.e));
  if (args.json) fs.writeFileSync(args.json, JSON.stringify({ M: { ...M, adv: undefined }, E: { ...E, adv: undefined }, rows: rows.map((r) => ({ k: r.k, mn: r.mn, en: r.en, mv: r.mv, ev: r.evv, part: r.part, mEnd: r.m.end, eEnd: r.e.end })) }, null, 1));
})();
