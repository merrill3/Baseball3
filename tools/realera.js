// MLB starters' ERA spread and the league's level, 2022-2026 (the owner's ERA recalibration, Session 64): builds
// tools/lib/realera.js from saved pages. Numbers only, no names (as tools/lib/real.js).
// Usage: node tools/realera.js DIR
//   DIR holds, for each season Y of 2022-2026 (third-party data: keep it outside the repo):
//     pY.html  https://www.baseball-reference.com/leagues/majors/Y-standard-pitching.shtml
//     bY.html  https://www.baseball-reference.com/leagues/majors/Y-standard-batting.shtml
//     sY.html  https://www.baseball-reference.com/leagues/majors/Y-starter-pitching.shtml
//     fg_sta_Y.json, fg_rel_Y.json  https://www.fangraphs.com/api/leaders/major-league/data?pos=all&stats=sta (or rel)
//       &lg=all&qual=0&season=Y&season1=Y&ind=0&team=0,ss&pageitems=30&type=0  (the league's starters and relievers)
// Qualified: 1 inning a team game (162). A traded pitcher counts once, by his season's combined line. ERA+ is
// Baseball-Reference's (park-adjusted, as B3.stats'). Runs no game code and needs no network. Checks nothing.
'use strict';
const fs = require('fs'), path = require('path');
const DIR = process.argv[2];
if (!DIR) { console.log('Usage: node tools/realera.js DIR'); process.exit(1); }
const SEASONS = [2022, 2023, 2024, 2025, 2026];

function page(f) { return fs.readFileSync(path.join(DIR, f), 'utf8').replace(/<!--/g, '').replace(/-->/g, ''); }
function table(html, id) {
  const i = html.indexOf('id="' + id + '"');
  if (i < 0) throw new Error('no table ' + id);
  return html.slice(i, html.indexOf('</table>', i));
}
function cells(tr) {
  const o = {}, re = /<t[dh]([^>]*)data-stat="([^"]*)"([^>]*)>([\s\S]*?)<\/t[dh]>/g;
  let m;
  while ((m = re.exec(tr))) {
    o[m[2]] = m[4].replace(/<[^>]*>/g, '').replace(/&nbsp;/g, ' ').trim();
    const id = /data-append-csv="([^"]*)"/.exec(m[1] + m[3]);
    if (id) o._id = id[1];
  }
  return o;
}
function body(tbl) {
  const b = tbl.slice(tbl.indexOf('<tbody'), tbl.indexOf('</tbody>'));
  return (b.match(/<tr[^>]*>[\s\S]*?<\/tr>/g) || []).filter((tr) => tr.indexOf('class="thead') < 0).map(cells);
}
function foot(tbl) { const m = /<tfoot>([\s\S]*?)<\/tfoot>/.exec(tbl); return cells(m[1]); }
const ip = (s) => { const [w, f] = String(s).split('.'); return +w + (f ? +f / 3 : 0); };
// One row a pitcher: a traded pitcher's combined row (team "2TM", "3TM" ...), else his only row.
function perPlayer(rows, teamKey) {
  const by = {};
  for (const r of rows) {
    if (!r._id) continue;
    const tot = /^\dTM$/.test(r[teamKey] || '');
    if (!by[r._id] || tot) by[r._id] = r;
  }
  return Object.values(by);
}
function pct(xs, p) { const s = xs.slice().sort((a, b) => a - b), i = (s.length - 1) * p, lo = Math.floor(i); return s[lo] + (s[Math.min(lo + 1, s.length - 1)] - s[lo]) * (i - lo); }
const r2 = (x) => Math.round(x * 100) / 100, r1 = (x) => Math.round(x * 10) / 10, r3 = (x) => Math.round(x * 1000) / 1000;
function spread(xs, dec) {
  const f = dec === 0 ? Math.round : dec === 3 ? (x) => Math.round(x * 1000) / 1000 : r2;
  return { n: xs.length, best: null, p10: f(pct(xs, 0.1)), p25: f(pct(xs, 0.25)), p50: f(pct(xs, 0.5)), p75: f(pct(xs, 0.75)), p90: f(pct(xs, 0.9)),
    min: f(Math.min.apply(null, xs)), max: f(Math.max.apply(null, xs)), mean: f(xs.reduce((a, b) => a + b, 0) / xs.length) };
}
const ERA_BANDS = [['under 3', (e) => e < 3], ['3-4', (e) => e >= 3 && e < 4], ['4-5', (e) => e >= 4 && e < 5], ['5+', (e) => e >= 5]];
const PLUS_BANDS = [['140+', (e) => e >= 140], ['115-139', (e) => e >= 115 && e < 140], ['85-114', (e) => e >= 85 && e < 115], ['under 85', (e) => e < 85]];
function bands(xs, B) { const o = {}; for (const [k, f] of B) o[k] = xs.filter(f).length; return o; }

const out = { built: new Date().toISOString().slice(0, 10), seasons: SEASONS,
  sources: 'Baseball-Reference (www.baseball-reference.com) league standard pitching, standard batting and starter pitching pages; FanGraphs (www.fangraphs.com) league starters and relievers. Usage of tools/realera.js lists the URLs.',
  note: 'Qualified: 162+ innings. Starters: 10+ starts and at least half their games starts. ERA+ is Baseball-Reference\'s (park-adjusted). A traded pitcher counts once (his combined line). Percentiles are within each season; "pooled" pools the five seasons.',
  league: {}, qualified: {}, starters: {}, selection: {}, workload: {}, hitters: {} };
const pool = { qE: [], qP: [], sE: [], sP: [] };
for (const y of SEASONS) {
  const P = page('p' + y + '.html'), Bt = page('b' + y + '.html'), St = page('s' + y + '.html');
  const pf = foot(table(P, 'teams_standard_pitching')), bf = foot(table(Bt, 'teams_standard_batting')), sf = foot(table(St, 'teams_starter_pitching'));
  const fg = (k) => { const d = JSON.parse(fs.readFileSync(path.join(DIR, 'fg_' + k + '_' + y + '.json'), 'utf8')); return (d.data || d)[0]; };
  const sta = fg('sta'), rel = fg('rel');
  const G = +bf.G, PA = +bf.PA;
  out.league[y] = { runs: +bf.runs_per_game, avg: +bf.batting_avg, obp: +bf.onbase_perc, slg: +bf.slugging_perc, hr: r2(+bf.HR / G),
    doubles: r2(+bf['2B'] / G), triples: r2(+bf['3B'] / G), sbAtt: r2((+bf.SB + +bf.CS) / G), sbPct: r1(100 * +bf.SB / (+bf.SB + +bf.CS)),
    kPct: r1(100 * +bf.SO / PA), bbPct: r1(100 * +bf.BB / PA), hbpPct: r2(100 * +bf.HBP / PA),
    era: +pf.earned_run_avg, fip: +pf.fip, paPerInning: r3(+pf.batters_faced / ip(pf.IP)), earnedShare: r3(+pf.ER / +pf.R),
    startersEra: r2(sta.ERA), relieversEra: r2(rel.ERA), startersIpShare: r3(sta.IP / (sta.IP + rel.IP)),
    startersKPct: r1(100 * sta.SO / sta.TBF), relieversKPct: r1(100 * rel.SO / rel.TBF), startersBbPct: r1(100 * sta.BB / sta.TBF),
    relieversBbPct: r1(100 * rel.BB / rel.TBF), startersPaPerInning: r3(sta.TBF / ip(sta.IP.toFixed(1))), startersPitchesPerPa: r2(sta.Pitches / sta.TBF),
    ipPerStart: +sf.innings_per_start, pitchesPerStart: +sf.pitches_per_start };
  // Qualified hitters (3.1 plate appearances a team game: 502): the tails of AVG and SLG, and the home-run leaders.
  const hr = perPlayer(body(table(Bt, 'players_standard_batting')), 'team_name_abbr').map((r) => ({ pa: +r.b_pa, avg: +r.b_batting_avg,
    slg: +r.b_slugging_perc, hr: +r.b_hr, sb: +r.b_sb }));
  const qh = hr.filter((r) => r.pa >= 502), top = (xs, k) => xs.slice().sort((a, b) => b - a)[k - 1];
  const hrs = hr.map((r) => r.hr), sbs = hr.map((r) => r.sb);
  out.hitters[y] = { n: qh.length, avg: spread(qh.map((r) => r.avg), 3), slg: spread(qh.map((r) => r.slg), 3),
    avgBest: r3(top(qh.map((r) => r.avg), 1)), avg300: qh.filter((r) => r.avg >= 0.2995).length, avgUnder240: qh.filter((r) => r.avg < 0.2395).length,
    slgBest: r3(top(qh.map((r) => r.slg), 1)), slg600: qh.filter((r) => r.slg >= 0.5995).length, slg550: qh.filter((r) => r.slg >= 0.5495).length,
    slg500: qh.filter((r) => r.slg >= 0.4995).length, hrBest: top(hrs, 1), hr5th: top(hrs, 5), hr40: hrs.filter((x) => x >= 40).length,
    hr30: hrs.filter((x) => x >= 30).length, sbBest: top(sbs, 1), sb30: sbs.filter((x) => x >= 30).length };
  for (const k of ['avg', 'slg']) delete out.hitters[y][k].best;
  // Starters' innings as starters (the starter page), for the selection.
  const sIp = {};
  const sP = {};
  for (const r of perPlayer(body(table(St, 'players_starter_pitching')), 'team_ID')) { sIp[r._id] = ip(r.IP); sP[r._id] = +r.pitches_per_start * +r.GS; }
  const rows = perPlayer(body(table(P, 'players_standard_pitching')), 'team_name_abbr').map((r) => ({ id: r._id, ip: ip(r.p_ip), g: +r.p_g, gs: +r.p_gs,
    era: +r.p_earned_run_avg, plus: +r.p_earned_run_avg_plus, er: +r.p_er }));
  const q = rows.filter((r) => r.ip >= 162);
  const st = rows.filter((r) => r.gs >= 10 && r.gs * 2 >= r.g && r.plus > 0);
  out.qualified[y] = { n: q.length, era: spread(q.map((r) => r.era)), eraPlus: spread(q.map((r) => r.plus), 0),
    eraBands: bands(q.map((r) => r.era), ERA_BANDS), plusBands: bands(q.map((r) => r.plus), PLUS_BANDS) };
  const stIp = st.reduce((a, r) => a + r.ip, 0);
  out.starters[y] = { n: st.length, era: spread(st.map((r) => r.era)), eraPlus: spread(st.map((r) => r.plus), 0),
    eraIpWeighted: r2(9 * st.reduce((a, r) => a + r.er, 0) / stIp) };
  // Selection: starters by ERA+ band, how many there are, the starters' innings they throw (as starters) and how many qualify.
  const totStartIp = Object.values(sIp).reduce((a, b) => a + b, 0), sel = {};
  for (const [k, f] of PLUS_BANDS) {
    const g = st.filter((r) => f(r.plus)), sip = g.reduce((a, r) => a + (sIp[r.id] || 0), 0);
    sel[k] = { n: g.length, startIpShare: r3(sip / totStartIp), meanIp: Math.round(g.reduce((a, r) => a + r.ip, 0) / Math.max(1, g.length)),
      qualified: g.filter((r) => r.ip >= 162).length, ipPerStart: r2(sip / g.reduce((a, r) => a + r.gs, 0)),
      pitchesPerStart: r1(g.reduce((a, r) => a + (sP[r.id] || 0), 0) / g.reduce((a, r) => a + r.gs, 0)), meanGs: r1(g.reduce((a, r) => a + r.gs, 0) / g.length) };
  }
  out.selection[y] = sel;
  // Workloads: how many starters make 30+ starts, reach 150 / 162 / 180 innings, and the innings a start of those with 28+.
  const w28 = st.filter((r) => r.gs >= 28);
  out.workload[y] = { gs30: st.filter((r) => r.gs >= 30).length, ip150: rows.filter((r) => r.ip >= 150).length, ip162: q.length,
    ip180: rows.filter((r) => r.ip >= 180).length, maxIp: Math.round(Math.max.apply(null, rows.map((r) => r.ip))), maxGs: Math.max.apply(null, rows.map((r) => r.gs)),
    gs28: w28.length, gs28IpPerStart: r2(w28.reduce((a, r) => a + (sIp[r.id] || 0), 0) / w28.reduce((a, r) => a + r.gs, 0)),
    gs28PitchesPerStart: r1(w28.reduce((a, r) => a + (sP[r.id] || 0), 0) / w28.reduce((a, r) => a + r.gs, 0)),
    shortStarterShare: r3(1 - st.reduce((a, r) => a + (sIp[r.id] || 0), 0) / totStartIp) };
  pool.qE.push(...q.map((r) => r.era)); pool.qP.push(...q.map((r) => r.plus)); pool.sE.push(...st.map((r) => r.era)); pool.sP.push(...st.map((r) => r.plus));
}
out.qualified.pooled = { n: pool.qE.length, era: spread(pool.qE), eraPlus: spread(pool.qP, 0) };
out.starters.pooled = { n: pool.sE.length, era: spread(pool.sE), eraPlus: spread(pool.sP, 0) };
for (const k of ['qualified', 'starters']) for (const y in out[k]) { delete out[k][y].era.best; delete out[k][y].eraPlus.best; }
const file = path.join(__dirname, 'lib', 'realera.js');
fs.writeFileSync(file, '// MLB starters\' ERA spread and the league\'s level, 2022-2026, built by `node tools/realera.js DIR`.\n// Generated: do not edit by hand. No player names.\n\'use strict\';\nmodule.exports = ' + JSON.stringify(out, null, 1) + ';\n');
console.log('wrote ' + file);
for (const y of SEASONS) {
  const L = out.league[y], Q = out.qualified[y], S = out.starters[y];
  console.log(y + ': runs ' + L.runs + ', ' + L.avg + '/' + L.obp + '/' + L.slg + ', HR ' + L.hr + ', K ' + L.kPct + '%, BB ' + L.bbPct + '%, ERA ' + L.era +
    ' (starters ' + L.startersEra + ', relievers ' + L.relieversEra + ', starters\' innings ' + L.startersIpShare + '), earned ' + L.earnedShare + ', IP/start ' + L.ipPerStart);
  console.log('  qualified ' + Q.n + ': ERA ' + [Q.era.min, Q.era.p10, Q.era.p25, Q.era.p50, Q.era.p75, Q.era.p90, Q.era.max].join(' / ') +
    '; ERA+ ' + [Q.eraPlus.max, Q.eraPlus.p90, Q.eraPlus.p75, Q.eraPlus.p50, Q.eraPlus.p25, Q.eraPlus.p10, Q.eraPlus.min].join(' / ') +
    '; ERA bands ' + JSON.stringify(Q.eraBands) + '; ERA+ bands ' + JSON.stringify(Q.plusBands));
  console.log('  starters ' + S.n + ': ERA median ' + S.era.p50 + ', mean ' + S.era.mean + ', innings-weighted ' + S.eraIpWeighted + '; ERA+ median ' + S.eraPlus.p50 +
    '; selection ' + JSON.stringify(out.selection[y]));
  console.log('  workload ' + JSON.stringify(out.workload[y]));
  console.log('  hitters ' + JSON.stringify(out.hitters[y]));
}
