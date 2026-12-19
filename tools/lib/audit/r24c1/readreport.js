// R2.4c1 read and report (not gated): out/cells-mlb.json against out/cells-head.json (head seeds 73-75) -> out/readreport.md
'use strict';
const fs = require('fs'), path = require('path');
const OUT = path.join(__dirname, 'out');
const M = JSON.parse(fs.readFileSync(path.join(OUT, 'cells-mlb.json'))), H = JSON.parse(fs.readFileSync(path.join(OUT, 'cells-head.json')));
let md = '# R2.4c1 read and report (not gated): MLB 2024-26 against the head (seeds 73-75)\n\n';
for (const t of ['GB', 'FB']) {
  md += '## ' + (t === 'GB' ? 'Grounders (LA < 10)' : 'Fly balls (25 <= LA < 50)') + ' by exit speed: pull / center / opposite, % of the bin (MLB hc angle; the engine\'s fielded angle)\n\n| mph | MLB n | MLB pull / ctr / opp | head n | head pull / ctr / opp |\n|---|---|---|---|---|\n';
  for (let e = 50; e <= 110; e += 5) {
    const a = M.dir[t + '|' + e] || [0, 0, 0], b = H.dir[t + '|' + e] || [0, 0, 0], na = a[0] + a[1] + a[2], nb = b[0] + b[1] + b[2];
    const p = (x, n) => (n ? x.map((v) => (100 * v / n).toFixed(1)).join(' / ') : '-');
    md += '| ' + (e === 50 ? '<55' : e === 110 ? '110+' : e + '–' + (e + 5)) + ' | ' + na + ' | ' + p(a, na) + ' | ' + nb + ' | ' + p(b, nb) + ' |\n';
  }
  md += '\n';
}
// HR by LA x EV: HR a team-game in each cell, and the cell's HR %
const tgM = 2 * M.games, tgH = 2 * H.games;
md += '## Home runs by launch angle (5°) x exit speed (5 mph): HR a team-game (HR % of the cell\'s balls in play), cells with 0.005+ HR a team-game on either side\n\n| LA | EV | MLB HR/tg | MLB HR % | head HR/tg | head HR % |\n|---|---|---|---|---|---|\n';
const keys = new Set(Object.keys(M.hr).concat(Object.keys(H.hr)));
const rows = [...keys].map((k) => { const [la, ev] = k.split('|').map(Number); const a = M.hr[k] || [0, 0], b = H.hr[k] || [0, 0]; return { la, ev, mt: a[1] / tgM, mp: a[0] ? 100 * a[1] / a[0] : 0, ht: b[1] / tgH, hp: b[0] ? 100 * b[1] / b[0] : 0 }; })
  .filter((r) => r.mt >= 0.005 || r.ht >= 0.005).sort((x, y) => x.la - y.la || x.ev - y.ev);
for (const r of rows) md += '| ' + r.la + '–' + (r.la + 5) + ' | ' + r.ev + '–' + (r.ev + 5) + ' | ' + r.mt.toFixed(3) + ' | ' + r.mp.toFixed(1) + ' | ' + r.ht.toFixed(3) + ' | ' + r.hp.toFixed(1) + ' |\n';
// rolled up by LA band and EV band
const roll = (src, tg, fl, fe) => { let s = 0; for (const k in src.hr) { const [la, ev] = k.split('|').map(Number); if (fl(la) && fe(ev)) s += src.hr[k][1]; } return s / tg; };
md += '\n## Where the home runs come from (HR a team-game)\n\n| LA band | EV < 100 MLB / head | 100–105 | 105–110 | 110+ |\n|---|---|---|---|---|\n';
for (const [lo, hi] of [[-10, 20], [20, 25], [25, 30], [30, 35], [35, 90]]) {
  md += '| ' + lo + '–' + hi + ' |' + [[0, 100], [100, 105], [105, 110], [110, 200]].map(([e0, e1]) => ' ' + roll(M, tgM, (la) => la >= lo && la < hi, (ev) => ev >= e0 && ev < e1).toFixed(3) + ' / ' + roll(H, tgH, (la) => la >= lo && la < hi, (ev) => ev >= e0 && ev < e1).toFixed(3) + ' |').join('') + '\n';
}
fs.writeFileSync(path.join(OUT, 'readreport.md'), md);
console.log(md);
