// R2.4c1: the report's tables from out/ (sweep.json, head.json, bands.json, solve.json). -> out/tables.md
'use strict';
const fs = require('fs'), path = require('path');
const { OUT, TARGETS, HELD } = require('./lib');
const J = (f) => JSON.parse(fs.readFileSync(path.join(OUT, f), 'utf8'));
const SW = J('sweep.json'), H = J('head.json'), B = J('bands.json'), SO = J('solve.json');
const f = (x, d) => (Number.isFinite(x) ? (x >= 0 ? '+' : '') + x.toFixed(d) : '·');
const dp = (id) => (/^(hr_la|lg_|hr$|gidp|triples|doubles|runs|ifh_slope|bloop|weakfb|babip|obp|slg|avg|earned|errors|roe|dp$|ifh_dp)/.test(id) ? 3 : 2);
let md = '## Top levers per target (change from the low arm to the high arm, in the target\'s unit, ± SE; three largest by |change| / half-width)\n\n| target | head (SE) | band | top levers |\n|---|---|---|---|\n';
for (const id of TARGETS.concat(HELD)) {
  const b = B[id], h = H.fit[id], d = H.decidability[id]; if (!b || !h) continue;
  const L = Object.entries(SW.levers).filter(([, L]) => Number.isFinite(L.std[id])).sort((x, y) => Math.abs(y[1].std[id]) - Math.abs(x[1].std[id])).slice(0, 3);
  md += '| `' + id + '`' + (d && !d.powered ? ' (u)' : '') + ' | ' + h.mean.toFixed(dp(id)) + ' (' + (d ? d.se.toFixed(dp(id) + 1) : '') + ') | ' + b.lo.toFixed(dp(id)) + '–' + b.hi.toFixed(dp(id)) + ' | ' +
    L.map(([lv, x]) => lv + ' ' + x.lo + '→' + x.hi + ': ' + f(x.perUnit[id] * (x.hi - x.lo), dp(id)) + ' ± ' + (x.se[id] * Math.abs(x.hi - x.lo)).toFixed(dp(id))).join('; ') + ' |\n';
}
const READ = ['errors', 'roe', 'dp', 'babip', 'pitches_per_pa', 'foul_share', 'mix_gb', 'mix_ld', 'mix_fb', 'mix_pu', 'babip_gb', 'obp_same', 'obp_opp', 'slg_same', 'slg_opp', 'earned_share', 'seconds'];
md += '\n## Read beside: each lever\'s change, low arm → high arm (the head\'s value in the header)\n\n| lever | ' + READ.map((r) => '`' + r + '` ' + (H.fit[r] ? H.fit[r].mean.toFixed(dp(r)) : '')).join(' | ') + ' |\n|' + '---|'.repeat(READ.length + 1) + '\n';
for (const lv in SW.levers) { const x = SW.levers[lv]; md += '| `' + lv + '` | ' + READ.map((r) => f(x.perUnit[r] * (x.hi - x.lo), dp(r)) + (SW.pooled[r] && Math.abs(x.perUnit[r] * (x.hi - x.lo)) < 2 * Math.SQRT2 * SW.pooled[r].se3 ? '*' : '')).join(' | ') + ' |\n'; }
md += '\n`*` = within 2 SE of zero (pooled paired SE).\n';
fs.writeFileSync(path.join(OUT, 'tables.md'), md);
console.log(md);
