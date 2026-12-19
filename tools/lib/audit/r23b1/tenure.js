'use strict';
// R2.3b1 (report 327), added after the sweep (said so in the report): why ranks 6-8 pitch more than MLB's. Usage:
//   node tools/lib/audit/r23b1/tenure.js CACHE [--seeds=1,2,3] [--json=tools/lib/audit/r23b1/out/tenure.json]
// METHOD (written before this tool's numbers were read; Claude's defaults): for each team-season's relievers at ranks 1-8 and 9+
// (measures.js's ranking), the TENURE = days from the pitcher's first to last appearance with that team-season, as a share of the
// team-season's own first-to-last day; the share of rank's relievers whose tenure covers 80%+ of the season (a full-season arm);
// innings per 30 days of tenure (the rate while on hand). The engine adds the share of each rank that is a reserve (not on the
// opening-day active roster) and its day roles. Same appearance lists as mlb.js and engine.js (the head, no tweak).
const fs = require('fs');
const path = require('path');
const M = require(path.join(__dirname, 'measures'));
const MLB = require(path.join(__dirname, 'mlb'));
const E = require(path.join(__dirname, 'engine'));
function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }

function tenure(apps) {
  const T = M.teams(apps), rows = [];
  for (let r = 0; r <= 8; r++) rows.push({ rank: r < 8 ? String(r + 1) : '9+', n: 0, share: [], full: 0, rate: [], reserve: 0, roles: {} });
  for (const k in T) {
    const t = T[k], d0 = t.apps[0].day, d1 = t.apps[t.apps.length - 1].day, span = Math.max(1, d1 - d0);
    const first = {}, last = {};
    for (const a of t.apps) { if (a.start) continue; if (!(a.id in first)) first[a.id] = a.day; last[a.id] = a.day; }
    t.ranked.forEach((p, i) => {
      const o = rows[Math.min(i, 8)], s = (last[p.id] - first[p.id]) / span;
      o.n++; o.share.push(s); if (s >= 0.8) o.full++; o.rate.push(p.outs / 3 / Math.max(1, last[p.id] - first[p.id] + 1) * 30);
    });
    for (const a of t.apps) {
      if (a.start) continue;
      const o = rows[Math.min(t.rank[a.id], 8)];
      if (a.reserve !== undefined) o.hasRes = true;
      if (a.reserve) o.reserve++;
      if (a.role) o.roles[a.role] = (o.roles[a.role] || 0) + 1;
      o.apps = (o.apps || 0) + 1;
    }
  }
  return rows.map((o) => {
    const roles = {}; for (const x in o.roles) roles[x] = +(100 * o.roles[x] / o.apps).toFixed(1);
    return { rank: o.rank, relievers: o.n, tenure_share: +M.mean(o.share).toFixed(3), full_season_pct: +(100 * o.full / o.n).toFixed(1),
      ip_per_30_days_on_hand: +M.mean(o.rate).toFixed(1), reserve_apps_pct: o.apps && o.hasRes ? +(100 * o.reserve / o.apps).toFixed(1) : null,
      day_role_pct: Object.keys(roles).length ? roles : null };
  });
}

async function main() {
  const dir = process.argv[2];
  const mlb = MLB.build(await MLB.load(dir)).apps;
  const out = { mlb: tenure(mlb), engine: {} };
  for (const s of arg('seeds', '1,2,3').split(',')) out.engine['s' + s] = tenure(E.run(s).apps);
  if (arg('json')) fs.writeFileSync(arg('json'), JSON.stringify(out, null, 1));
  const f = (rows) => rows.map((r) => r.rank + ': ten ' + r.tenure_share + ' full ' + r.full_season_pct + '% rate ' + r.ip_per_30_days_on_hand + (r.reserve_apps_pct !== null ? ' res ' + r.reserve_apps_pct + '%' : '') + (r.day_role_pct ? ' ' + JSON.stringify(r.day_role_pct) : '')).join('\n  ');
  console.log('MLB\n  ' + f(out.mlb));
  for (const k in out.engine) console.log('engine ' + k + '\n  ' + f(out.engine[k]));
}
if (require.main === module) main().catch((e) => { console.error(e); process.exit(1); });
