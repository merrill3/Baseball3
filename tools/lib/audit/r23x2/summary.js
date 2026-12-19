// R2.3x2: the six seeds' league line against MLB's and seeds 1-3's (state.md 379). Reads the kit's season JSON, league.sh's
// m*.json / b*.json and mlb.json. Usage: node summary.js KIT_DIR LEAGUE_DIR [--json=FILE]
'use strict';
const fs = require('fs'), path = require('path');
const [kit, lg] = process.argv.slice(2), jf = (process.argv.find((a) => a.startsWith('--json=')) || '').slice(7);
const rd = (f) => JSON.parse(fs.readFileSync(f, 'utf8'));
const seedsA = [58, 59, 60, 61, 62, 63], seedsB = [1, 2, 3];
const seasonFile = (s) => (s >= 58 ? path.join(kit, 'season-s' + s + '.json') : path.join(lg, '../x2h/season-s' + s + '.json'));
const mlb = rd(path.join(lg, 'mlb.json')).seasons, ys = Object.keys(mlb);
const mm = (k) => ys.reduce((a, y) => a + mlb[y][k], 0) / ys.length;
const get = (s) => {
  const L = rd(seasonFile(s)).line, m = rd(path.join(lg, 'm' + s + '.json')).seasons[0], b = rd(path.join(lg, 'b' + s + '.json')).seasons['s' + s];
  return { runs: L['league.runs'], hr: L['league.hr'], k: L['league.k_pct'], bb: L['league.bb_pct'], avg: L['league.avg'], obp: L['league.obp'], slg: L['league.slg'],
    d2: L['league.doubles'], d3: L['league.triples'], err: m.errors_tg, earned: m.earned_share_team, gidp: b.gidp, sb: L['league.sb'], att: L['league.sb'] + L['league.cs'], sbPct: 100 * L['league.sb'] / (L['league.sb'] + L['league.cs']) };
};
const ROWS = [['runs', 'runs a team-game', 3, '4.28-4.62 (MLB 2022-26)'], ['hr', 'HR', 3, '1.07-1.21'], ['k', 'K %', 2, mm('kPct').toFixed(2) + ' (cache v2, mean of 2024-26)'],
  ['bb', 'BB %', 2, 'about 8 (owner)'], ['avg', 'AVG', 4, '.243-.248'], ['obp', 'OBP', 4, '.312-.320'], ['slg', 'SLG', 4, '.395-.414'],
  ['d2', 'doubles', 3, mm('doubles').toFixed(3) + ' (cache v2)'], ['d3', 'triples', 3, mm('triples').toFixed(3) + ' (cache v2)'], ['err', 'errors', 3, '0.41-0.46'],
  ['earned', 'earned share (team)', 4, '.905-.925'], ['gidp', 'GIDP', 3, mm('gidp').toFixed(3) + ' (cache v2)'], ['sb', 'SB', 3, 'attempts about 0.9, 78% safe (DESIGN 7)'], ['att', 'SB + CS', 3, 'about 0.9'], ['sbPct', 'SB %', 1, 'about 78']];
const A = seedsA.map(get), B = seedsB.map(get);
const mean = (a) => a.reduce((x, y) => x + y, 0) / a.length, sd = (a) => { const m = mean(a); return Math.sqrt(a.reduce((x, y) => x + (y - m) * (y - m), 0) / (a.length - 1)); };
const out = {}, L = [];
L.push('| measure | ' + seedsA.join(' | ') + ' | mean 58-63 | SD | seeds 1-3 mean | gap (58-63 less 1-3) | in SDs | MLB / target |', '|---|' + '---|'.repeat(seedsA.length + 6));
for (const [k, name, d, ref] of ROWS) {
  const a = A.map((r) => r[k]), b = B.map((r) => r[k]), ma = mean(a), mb = mean(b), s = sd(a);
  out[k] = { six: a, mean: ma, sd: s, seeds13: b, mean13: mb, gap: ma - mb, gapSD: s > 0 ? (ma - mb) / s : null, ref };
  L.push('| ' + name + ' | ' + a.map((v) => v.toFixed(d)).join(' | ') + ' | **' + ma.toFixed(d) + '** | ' + s.toFixed(d) + ' | ' + mb.toFixed(d) + ' | ' + (ma - mb >= 0 ? '+' : '') + (ma - mb).toFixed(d) + ' | ' + (s > 0 ? ((ma - mb) / s).toFixed(1) : '-') + ' | ' + ref + ' |');
}
console.log(L.join('\n'));
if (jf) fs.writeFileSync(jf, JSON.stringify(out, null, 1));
