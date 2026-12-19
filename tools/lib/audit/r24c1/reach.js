// R2.4c1 step 5: the reach table (fork.md 9): for every target and held number, each lever's per-unit effect (+- SE), its effect
// over its arm range in band half-widths (std), the curvature, and the solve's range. -> out/reach.md
'use strict';
const fs = require('fs'), path = require('path');
const { OUT, TARGETS, HELD } = require('./lib');
const SW = JSON.parse(fs.readFileSync(path.join(OUT, 'sweep.json'), 'utf8'));
const BANDS = JSON.parse(fs.readFileSync(path.join(OUT, 'bands.json'), 'utf8'));
const HEAD = JSON.parse(fs.readFileSync(path.join(OUT, 'head.json'), 'utf8'));
const f = (x, d) => (Number.isFinite(x) ? (x >= 0 ? '+' : '') + x.toFixed(d) : '·');
let md = '# R2.4c1 the reach table\n\nPer lever: the arm range (low / high), the solve range (fitted keys narrowed, fork.md 5). Per target: the head (73-75), the band, the standardised miss; then each lever\'s change over its whole arm range in band half-widths (high arm minus low arm; ± its SE in the same unit; `·` = no arm on that measure). Large |value| = reach.\n\n';
md += '| lever | low | high | solve range | fitted number (head → low / high arm) |\n|---|---|---|---|---|\n';
for (const lv in SW.levers) { const L = SW.levers[lv]; md += '| `' + lv + '` | ' + L.lo + ' | ' + L.hi + ' | ' + L.solveLo.toPrecision(4) + '–' + L.solveHi.toPrecision(4) + ' | ' + (L.fitted ? '`' + L.fitted.number + '` ' + L.fitted.head.toFixed(3) + ' → ' + L.fitted.atLo.toFixed(3) + ' / ' + L.fitted.atHi.toFixed(3) + ' [band ' + L.fitted.band.map((x) => x.toFixed(3)).join('–') + ']' : 'free / table') + ' |\n'; }
const LV = Object.keys(SW.levers);
md += '\n| target | head | band | miss | ' + LV.map((l) => '`' + l + '`').join(' | ') + ' |\n|' + '---|'.repeat(4 + LV.length) + '\n';
for (const id of TARGETS.concat(HELD)) {
  const b = BANDS[id], h = HEAD.fit[id], d = HEAD.decidability[id]; if (!b || !h) continue;
  md += '| `' + id + '` | ' + h.mean.toFixed(3) + ' | ' + b.lo.toFixed(3) + '–' + b.hi.toFixed(3) + ' | ' + (d ? d.miss.toFixed(1) + (d.powered ? '' : ' (u)') : '') + ' | ' +
    LV.map((lv) => { const L = SW.levers[lv]; const s = L.std[id], se = L.se[id] * Math.abs(L.hi - L.lo) / b.half; return Number.isFinite(s) ? f(s, 1) + '±' + se.toFixed(1) : '·'; }).join(' | ') + ' |\n';
}
md += '\n(u) = under-powered (fork.md 4). Raw per-unit effects, SEs and curvatures: `sweep.json` (`levers.<lever>.perUnit`, `se`, `curv`).\n';
fs.writeFileSync(path.join(OUT, 'reach.md'), md);
console.log('reach.md written');
