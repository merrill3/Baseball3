// R2.3r4 (a): MLB's unearned runs per error, from Baseball-Reference's league page for each season (state.md 314; phase2-r23.md 6.3 item 1k).
// METHOD (written before reading any number): the page's three team tables are teams_standard_batting (R, G), teams_standard_pitching
// (ER; its R is runs allowed) and teams_standard_fielding (E). A team-season's unearned runs are the runs it ALLOWED minus the
// earned runs it allowed (pitching R - ER), and its errors are the fielding E (errors its fielders made). Team-season ratio u/E is
// (R_allowed - ER) / E. The league ratio is the sum over the 30 teams (the "League Average" and total rows are skipped).
// Reports by season: league R, ER, E, (R-ER)/E, unearned a team-game, earned share, and the spread over team-seasons (mean, SD,
// min, max, p10, p90 of the team-season ratio). Caveat noted in the report: an unearned run is not always caused by an error
// (passed balls, catcher's interference, the placed runner in extra innings count as unearned and are not in E; a PB is not an E),
// so (R-ER)/E overstates the yield per error. Games are the team's G in the batting table.
'use strict';
const fs = require('fs'), path = require('path');
const dir = path.join(__dirname, 'out', 'bref');
function table(html, id) {
  const m = html.match(new RegExp('<table[^>]*id="' + id + '"[\\s\\S]*?</table>'));
  if (!m) throw new Error('no table ' + id);
  const rows = [];
  for (const tr of m[0].match(/<tr[\s\S]*?<\/tr>/g)) {
    const row = {};
    for (const c of tr.matchAll(/<t[dh][^>]*data-stat="([^"]+)"[^>]*>([\s\S]*?)<\/t[dh]>/g)) row[c[1]] = c[2].replace(/<[^>]*>/g, '').trim();
    rows.push(row);
  }
  return rows;
}
const out = {};
for (const y of [2024, 2025, 2026]) {
  const html = fs.readFileSync(path.join(dir, 'm' + y + '.html'), 'utf8').replace(/<!--|-->/g, '');
  const bat = table(html, 'teams_standard_batting'), pit = table(html, 'teams_standard_pitching'), fld = table(html, 'teams_standard_fielding');
  const name = (r) => r.team_name || r.team_ID;
  const teams = bat.filter((r) => name(r) && name(r) !== "Tm" && name(r) !== "League Average" && r.G);
  const rows = [];
  for (const b of teams) {
    const p = pit.find((r) => name(r) === name(b)), f = fld.find((r) => name(r) === name(b));
    if (!p || !f) continue;
    rows.push({ team: name(b), G: +b.G, RS: +b.R, RA: +p.R, ER: +p.ER, E: +f.E_def });
  }
  out[y] = rows;
}
const stat = (a) => { a = a.slice().sort((x, y) => x - y); const n = a.length, m = a.reduce((s, x) => s + x, 0) / n, sd = Math.sqrt(a.reduce((s, x) => s + (x - m) ** 2, 0) / (n - 1)); return { n, mean: m, sd, min: a[0], max: a[n - 1], p10: a[Math.floor(.1 * (n - 1))], p90: a[Math.ceil(.9 * (n - 1))] }; };
const res = {};
for (const y of Object.keys(out)) {
  const r = out[y], G = r.reduce((s, x) => s + x.G, 0), RA = r.reduce((s, x) => s + x.RA, 0), ER = r.reduce((s, x) => s + x.ER, 0), E = r.reduce((s, x) => s + x.E, 0);
  res[y] = { teams: r.length, teamGames: G, RA, ER, E, unearned: RA - ER, perError: (RA - ER) / E, unearnedPerTG: (RA - ER) / G, errorsPerTG: E / G, runsPerTG: RA / G, earnedShare: ER / RA,
    spread: stat(r.map((x) => (x.RA - x.ER) / x.E)), spreadUnearnedPerTG: stat(r.map((x) => (x.RA - x.ER) / x.G)), spreadE: stat(r.map((x) => x.E / x.G)) };
}
const all = [].concat(...Object.values(out));
const G = all.reduce((s, x) => s + x.G, 0), U = all.reduce((s, x) => s + x.RA - x.ER, 0), E = all.reduce((s, x) => s + x.E, 0);
res.all = { teamSeasons: all.length, teamGames: G, perError: U / E, unearnedPerTG: U / G, errorsPerTG: E / G, spread: stat(all.map((x) => (x.RA - x.ER) / x.E)) };
fs.writeFileSync(path.join(__dirname, 'out', 'a_bref.json'), JSON.stringify({ res, out }, null, 1));
const f = (x, d = 3) => x.toFixed(d);
console.log('season | teams | team-games | RA | ER | unearned | E | (R-ER)/E | unearned/TG | E/TG | earned share | team-season ratio mean (SD, min-max, p10-p90)');
for (const y of ['2024', '2025', '2026', 'all']) { const s = res[y]; console.log([y, s.teams || s.teamSeasons, s.teamGames, s.RA ?? '', s.ER ?? '', s.unearned ?? '', s.E ?? '', f(s.perError), f(s.unearnedPerTG), f(s.errorsPerTG), s.earnedShare ? f(s.earnedShare, 4) : '', f(s.spread.mean) + ' (' + f(s.spread.sd) + ', ' + f(s.spread.min) + '-' + f(s.spread.max) + ', ' + f(s.spread.p10) + '-' + f(s.spread.p90) + ')'].join(' | ')); }
