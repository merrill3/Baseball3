// R2.4c1 step 5 (fork.md section 10): the confirm arm against the linear prediction, and the fork, read on the fresh seeds 91-93
// (the fit seeds 73-75 beside).   node fork.js ARM  -> out/fork.json, out/fork.md
'use strict';
const fs = require('fs'), path = require('path');
const { OUT, TARGETS, HELD, READ, has, armSeed, mean } = require('./lib');
const SW = JSON.parse(fs.readFileSync(path.join(OUT, 'sweep.json'), 'utf8'));
const SO = JSON.parse(fs.readFileSync(path.join(OUT, 'solve.json'), 'utf8'));
const BANDS = JSON.parse(fs.readFileSync(path.join(OUT, 'bands.json'), 'utf8'));
const HEAD = JSON.parse(fs.readFileSync(path.join(OUT, 'head.json'), 'utf8'));
const arm = process.argv[2] || SO.arm;
const sets = { fit: [73, 74, 75], fresh: [91, 92, 93] };
const res = { arm, sets: {} };
for (const k in sets) {
  const ss = sets[k]; if (!ss.every((s) => has(arm, s, 'season'))) continue;
  const A = ss.map((s) => armSeed(arm, s, HEAD.cut)), H = ss.map((s) => armSeed('head', s, HEAD.cut)), o = {};
  for (const id of TARGETS.concat(HELD, READ)) {
    const a = A.map((x) => x[id]), h = H.map((x) => x[id]); if (!a.every(Number.isFinite) || !h.every(Number.isFinite)) continue;
    const head = mean(h), conf = mean(a), dMeas = conf - head;
    const row = SO.rows[id], dPred = row ? row.pred - row.head : null, se = SW.pooled[id] ? SW.pooled[id].se3 : null, b = BANDS[id];
    o[id] = { head, confirm: conf, dMeas, dPred, se, z: dPred !== null && se ? (dMeas - dPred) / se : null,
      inside: b ? conf >= b.lo && conf <= b.hi : null, effect: b ? (conf - head) / (b.centre - head) : null,
      powered: HEAD.decidability[id] ? HEAD.decidability[id].powered : null };
  }
  res.sets[k] = o;
}
// the fork, in order (fork.md 10), on 91-93
const T = TARGETS.filter((id) => SO.rows[id]);
const unreach = T.filter((id) => HEAD.decidability[id] && HEAD.decidability[id].powered && !SO.rows[id].inside);
const F = res.sets.fresh || {};
const misses = T.filter((id) => F[id] && F[id].z !== null && Math.abs(F[id].z) > 2);
const poweredOut = T.filter((id) => F[id] && F[id].powered && !F[id].inside);
res.unreachableAtSolve = unreach; res.predictionMisses = misses; res.poweredOutAtConfirm = poweredOut;
res.branch = unreach.length ? '(ii) by (a)' : misses.length >= 2 ? '(iii)' : poweredOut.length === 0 ? '(i)' : '(ii) by (b)';
res.alsoIii = misses.length >= 2; // reported beside (a)
fs.writeFileSync(path.join(OUT, 'fork.json'), JSON.stringify(res, null, 1) + '\n');
const f = (x, d) => (Number.isFinite(x) ? x.toFixed(d) : '-');
let md = '# R2.4c1 the confirm arm and the fork\n\nArm: `' + arm + '`\n\nBranch: **' + res.branch + '**. Unreachable at the solve (powered): ' + (unreach.join(', ') || 'none') + '. Prediction misses > 2 SE on 91-93: ' + (misses.join(', ') || 'none') + ' (' + misses.length + '). Powered targets outside their bands on 91-93: ' + (poweredOut.join(', ') || 'none') + '.\n\n';
md += '| id | band | head 91-93 | confirm 91-93 | Δ measured | Δ predicted | SE | z | inside | effect | head 73-75 | confirm 73-75 | powered |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|\n';
for (const id of TARGETS.concat(HELD, READ)) {
  const a = F[id], c = (res.sets.fit || {})[id], b = BANDS[id]; if (!a && !c) continue;
  const x = a || {};
  md += '| `' + id + '` | ' + (b ? f(b.lo, 3) + '–' + f(b.hi, 3) : '') + ' | ' + f(x.head, 3) + ' | ' + f(x.confirm, 3) + ' | ' + f(x.dMeas, 3) + ' | ' + f(x.dPred, 3) + ' | ' + f(x.se, 3) + ' | ' + f(x.z, 1) + ' | ' + (x.inside === null || x.inside === undefined ? '' : x.inside ? 'yes' : 'no') + ' | ' + f(x.effect, 2) + ' | ' + f(c && c.head, 3) + ' | ' + f(c && c.confirm, 3) + ' | ' + (x.powered === null || x.powered === undefined ? '' : x.powered ? 'yes' : 'under') + ' |\n';
}
fs.writeFileSync(path.join(OUT, 'fork-result.md'), md);
console.log(md.slice(0, 1500));
