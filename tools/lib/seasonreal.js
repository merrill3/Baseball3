// A season's realism (M2 step 2.2, Session 38), for tools/seasontest.js and tools/seasonpage.js: DESIGN.md section 7's
// per-league targets (the older table: batting champion, .300 hitters, standouts), section 8's workloads, and the MLB
// leader ranges (Claude's rough reading of 2021-2025 seasons: general knowledge, not research). Checks nothing.
//   rows(B3, L, S) -> [{ league, group, measure, value, text, target, lo, hi, status: 'in' | 'near' | 'off' | 'info' }]
'use strict';

function rows(B3, L, S) {
  const C = B3.stats.constants(L, S);
  const hit = B3.stats.players(L, S, 'bat', C), pit = B3.stats.players(L, S, 'pit', C);
  const out = [];
  const f3 = (x) => x.toFixed(3).replace(/^0/, ''), f2 = (x) => x.toFixed(2), f1 = (x) => x.toFixed(1), f0 = (x) => String(Math.round(x));
  // near: within a fifth of the band's width (at least 5% of the value) outside it.
  const add = (league, group, measure, value, fmt, target, lo, hi) => {
    let status = 'info';
    if (lo !== null || hi !== null) {
      const L0 = lo === null ? -Infinity : lo, H0 = hi === null ? Infinity : hi;
      const slack = Math.max(Math.abs(value) * 0.05, isFinite(H0 - L0) ? (H0 - L0) * 0.2 : 0);
      status = value >= L0 && value <= H0 ? 'in' : (value >= L0 - slack && value <= H0 + slack ? 'near' : 'off');
    }
    out.push({ league: league, group: group, measure: measure, value: value, text: fmt(value), target: target, lo: lo, hi: hi, status: status });
  };
  const g = Object.keys(S.results).length * 2;
  add('both', 'League', 'Runs a team-game', C.bat.R / g, f2, '4.6-4.7', 4.6, 4.7);
  add('both', 'League', 'AVG', C.bat.H / C.bat.AB, f3, '.250-.255', 0.25, 0.255);
  add('both', 'League', 'OBP (with hit batters)', C.OBP, f3, '.318-.325', 0.318, 0.325);
  add('both', 'League', 'SLG', C.SLG, f3, '.415-.425', 0.415, 0.425);
  const wins = Object.keys(S.teams).map((id) => S.teams[id].W);
  const mw = wins.reduce((a, b) => a + b, 0) / wins.length;
  add('both', 'League', 'Team wins, standard deviation', Math.sqrt(wins.reduce((a, b) => a + (b - mw) * (b - mw), 0) / wins.length), f1, 'MLB 2015-2025 about 12', 10, 14);
  for (const lg of ['UL', 'DL']) {
    const q = hit.filter((r) => r.league === lg && r.qualified), qp = pit.filter((r) => r.league === lg && r.qualified);
    const all = hit.filter((r) => r.league === lg), allp = pit.filter((r) => r.league === lg);
    const sp = allp.filter((r) => r.line.GS > 0), rp = allp.filter((r) => r.line.GS === 0);
    const qsp = qp.filter((r) => r.line.GS >= 10);
    const maxBy = (rows0, f) => Math.max.apply(null, rows0.map(f));
    const minBy = (rows0, f) => Math.min.apply(null, rows0.map(f));
    add(lg, 'Hitters', 'Qualified hitters', q.length, f0, 'MLB about 65 a league (regulars rest)', 55, 75);
    add(lg, 'Hitters', 'Batting champion', maxBy(q, (r) => r.rate.AVG), f3, '.330-.350 (section 7)', 0.33, 0.35);
    add(lg, 'Hitters', '.300 hitters', q.filter((r) => r.rate.AVG >= 0.2995).length, f0, '5-10 (section 7)', 5, 10);
    add(lg, 'Hitters', 'Regulars under .240 (more than at .300)', q.filter((r) => r.rate.AVG < 0.2395).length, f0, 'more than the .300 hitters', q.filter((r) => r.rate.AVG >= 0.2995).length + 1, null);
    add(lg, 'Hitters', '.600 SLG hitters', q.filter((r) => r.rate.SLG >= 0.5995).length, f0, '1-2, maybe 3-4 (section 7)', 1, 4);
    add(lg, 'Hitters', 'Home run leader', maxBy(all, (r) => r.line.HR), f0, 'MLB 45-60', 45, 60);
    add(lg, 'Hitters', 'RBI leader', maxBy(all, (r) => r.line.RBI), f0, 'MLB 120-145', 120, 145);
    add(lg, 'Hitters', 'Runs leader', maxBy(all, (r) => r.line.R), f0, 'MLB 115-135', 115, 135);
    add(lg, 'Hitters', 'Hits leader', maxBy(all, (r) => r.line.H), f0, 'MLB 190-215', 190, 215);
    add(lg, 'Hitters', 'Stolen base leader', maxBy(all, (r) => r.line.SB), f0, 'MLB 45-70', 45, 70);
    add(lg, 'Pitchers', 'Starters with K% 28+ (qualified, 10+ starts)', qsp.filter((r) => r.rate.Kp >= 28).length, f0, '1-2, maybe 3-4 (section 7)', 1, 4);
    add(lg, 'Pitchers', 'ERA leader (qualified starters)', minBy(qsp, (r) => r.rate.ERA), f2, 'MLB 2.0-2.8', 2.0, 2.8);
    add(lg, 'Pitchers', 'K-BB% leader (qualified starters)', maxBy(qsp, (r) => r.rate.KBBp), f1, 'MLB about 22-28', 22, 28);
    add(lg, 'Pitchers', 'Wins leader', maxBy(allp, (r) => r.line.W), f0, 'MLB 16-20', 16, 20);
    add(lg, 'Pitchers', 'Strikeout leader', maxBy(allp, (r) => r.line.K), f0, 'MLB 230-290', 230, 290);
    add(lg, 'Pitchers', 'Saves leader', maxBy(allp, (r) => r.line.SV), f0, 'MLB 38-50', 38, 50);
    add(lg, 'Pitchers', 'Holds leader', maxBy(allp, (r) => r.line.HLD), f0, 'MLB 30-40', 30, 40);
    add(lg, 'Workload', 'Top starter\'s innings', maxBy(sp, (r) => r.rate.ip), f1, 'under about 210 (section 8)', null, 210);
    add(lg, 'Workload', 'Busiest reliever\'s innings', maxBy(rp, (r) => r.rate.ip), f1, '60-80 (section 8; rest comes in step 2.3)', 60, 80);
    add(lg, 'Workload', 'Most games by a reliever', maxBy(rp, (r) => r.line.G), f0, 'at most about 75 (section 8; step 2.3)', null, 75);
  }
  return out;
}

module.exports = { rows };
