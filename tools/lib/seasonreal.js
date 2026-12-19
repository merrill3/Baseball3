// A season's realism (M2 step 2.2, Session 38), for tools/seasontest.js and tools/seasonpage.js: DESIGN.md section 7's
// per-league targets (the older table: batting champion, .300 hitters, standouts), section 8's workloads and WAR (step 2.3:
// injuries, relievers used, WAR's leaders, the overall against WAR), and the MLB leader ranges (Claude's rough reading of 2021-2025 seasons: general knowledge, not research). Checks nothing.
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
  // Session 64 (owner's choice: MLB 2022-2026's run level; the bands Claude's default, MLB's five seasons in tools/lib/realera.js).
  add('both', 'League', 'Runs a team-game', C.bat.R / g, f2, '4.35-4.55 (MLB 2022-2026 4.28-4.62)', 4.35, 4.55);
  add('both', 'League', 'AVG', C.bat.H / C.bat.AB, f3, '.243-.248', 0.243, 0.248);
  add('both', 'League', 'OBP (with hit batters)', C.OBP, f3, '.312-.320', 0.312, 0.32);
  add('both', 'League', 'SLG', C.SLG, f3, '.395-.414', 0.395, 0.414);
  // Step 2.3 (Session 39): WAR (FanGraphs-style, B3.war) and the overall against it.
  const W = B3.war.season(L, S), games = Object.keys(S.results).length;
  add('both', 'League', 'WAR, all players', W.total.bat + W.total.pit, f0, 'about 1,000 a 2,430 games (section 8)', 990 * games / 2430, 1010 * games / 2430);
  add('both', 'League', 'Hitters\' share of WAR (%)', 100 * W.total.bat / (W.total.bat + W.total.pit), f0, 'about 57 (section 8)', 56, 58);
  const corr = (a, b) => { const n = a.length, ma = a.reduce((x, y) => x + y, 0) / n, mb = b.reduce((x, y) => x + y, 0) / n; let sab = 0, saa = 0, sbb = 0; for (let i = 0; i < n; i++) { sab += (a[i] - ma) * (b[i] - mb); saa += (a[i] - ma) * (a[i] - ma); sbb += (b[i] - mb) * (b[i] - mb); } return sab / Math.sqrt(saa * sbb); };
  const regs = Object.values(W.bat).filter((x) => x.PA >= 400), sps = Object.values(W.pit).filter((x) => S.pit[x.id].GS >= 20);
  const P = (id) => B3.staff.player(L, id);
  add('both', 'League', 'The overall against WAR, regulars (r)', corr(regs.map((x) => B3.overall.detail(P(x.id)).war * x.PA / 650), regs.map((x) => x.war)), f2, 'one season\'s luck included (MLB year to year about 0.5-0.6)', null, null);
  add('both', 'League', 'The overall against WAR, starters (r)', corr(sps.map((x) => B3.overall.detail(P(x.id), { role: 'SP' }).war * x.IP / 170), sps.map((x) => x.war)), f2, 'one season\'s luck included', null, null);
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
    // Session 64 (Claude's defaults): MLB 2022-2026's qualified pitchers (tools/lib/realera.js), halved for a league of 15 teams.
    add(lg, 'Pitchers', 'Qualified pitchers', qp.length, f0, '22-29 a league (MLB 2022-2026 44-58)', 22, 29);
    add(lg, 'Pitchers', 'Qualified, ERA under 3.00', qp.filter((r) => r.rate.ERA < 3).length, f0, '2-10 a league (MLB 5-19)', 2, 10);
    add(lg, 'Pitchers', 'Qualified, ERA 5.00 or more', qp.filter((r) => r.rate.ERA >= 5).length, f0, '0-3 a league (MLB 1-5)', 0, 3);
    add(lg, 'Pitchers', 'K-BB% leader (qualified starters)', maxBy(qsp, (r) => r.rate.KBBp), f1, 'MLB about 22-28', 22, 28);
    add(lg, 'Pitchers', 'Wins leader', maxBy(allp, (r) => r.line.W), f0, 'MLB 16-20', 16, 20);
    add(lg, 'Pitchers', 'Strikeout leader', maxBy(allp, (r) => r.line.K), f0, 'MLB 230-290', 230, 290);
    add(lg, 'Pitchers', 'Saves leader', maxBy(allp, (r) => r.line.SV), f0, 'MLB 38-50', 38, 50);
    add(lg, 'Pitchers', 'Holds leader', maxBy(allp, (r) => r.line.HLD), f0, 'MLB 30-40', 30, 40);
    add(lg, 'Workload', 'Top starter\'s innings', maxBy(sp, (r) => r.rate.ip), f1, 'under about 210 (section 8)', null, 210);
    add(lg, 'Workload', 'Busiest reliever\'s innings', maxBy(rp, (r) => r.rate.ip), f1, '84-96 (section 8; MLB 2024-26, owner\'s choice Dec 19)', 84, 96);
    add(lg, 'Workload', 'Most games by a reliever', maxBy(rp, (r) => r.line.G), f0, 'at most about 75 (section 8)', null, 75);
    const nT = L.teams.filter((t) => t.league === lg).length, mine = (id) => { const t = L.byId(S.pit[id] ? S.pit[id].team : S.bat[id] ? S.bat[id].team : null); return t && t.league === lg; };
    add(lg, 'Workload', 'Relievers used a team (5 or fewer starts)', rp.length / nT + allp.filter((r) => r.line.GS > 0 && r.line.GS <= 5 && r.line.G > r.line.GS).length / nT, f1, 'MLB about 20+ (with the minors)', null, null);
    // Injuries (B3.injury; Claude's in-season estimate for the 26: MLB's totals include the Opening Day list and depth players).
    const inj = S.injLog.filter((x) => { const t = L.byId(x.team); return t && t.league === lg; });
    const il = inj.filter((x) => x.list !== 'DTD');
    const daysIn = (x) => Math.max(0, Math.min(x.back, S.days) - (x.day + 1));
    add(lg, 'Injuries', 'Injured-list stints a team', il.length / nT, f1, 'about 17 (Claude\'s estimate for the 26; MLB about 27 all told)', 14, 20);
    add(lg, 'Injuries', 'Days on the injured lists a team', il.reduce((a, x) => a + daysIn(x), 0) / nT, f0, 'about 950 (Claude\'s estimate; MLB about 1,470 all told)', 750, 1150);
    add(lg, 'Injuries', 'Pitchers\' share of the stints (%)', 100 * il.filter((x) => B3.staff.player(L, x.id).pitches).length / Math.max(1, il.length), f0, 'MLB about 55-60', 50, 65);
    add(lg, 'Injuries', 'Day-to-day knocks a team', (inj.length - il.length) / nT, f1, 'no public counts (Claude\'s about 12)', null, null);
    // WAR.
    const wb = Object.values(W.bat).filter((x) => x.league === lg), wp = Object.values(W.pit).filter((x) => x.league === lg);
    add(lg, 'WAR', 'Best hitter\'s WAR', Math.max.apply(null, wb.map((x) => x.war)), f1, 'MVP about 8-10, nobody much past 11 (section 8)', 8, 11);
    add(lg, 'WAR', 'Best pitcher\'s WAR', Math.max.apply(null, wp.map((x) => x.war)), f1, 'MLB about 6-8 (Claude\'s rough reading)', 5.5, 8.5);
    const rg = wb.filter((x) => x.PA >= 400);
    add(lg, 'WAR', 'Regulars (400+ PA) at 5+ WAR (%)', 100 * rg.filter((x) => x.war >= 5).length / Math.max(1, rg.length), f1, 'MLB about 9 (section 10)', 6, 12);
    add(lg, 'WAR', 'Best reliever\'s WAR (no leverage yet)', Math.max.apply(null, wp.filter((x) => S.pit[x.id].GS === 0).map((x) => x.war)), f1, 'MLB about 2-3 with leverage', null, null);
  }
  return out;
}

module.exports = { rows };
