'use strict';
// R2.3k4o (state.md 358), (e) the probe's fit, SEED 45 ONLY (fix 4). Usage: node probefit.js RESPONSE_DIR   (the dir holds build-s45.json and the
// response runs ch-F, bo-F, io-F, all3-F at common factors F on every group, all on the build: B3_K4F = point e).
// PRE-SET (Claude's defaults, written before any probe number was read): the fit's TARGET per count group is MLB's chase / waste split,
// waste / (chase + waste) of the pitches in those two bands, 2024-26 pooled (out/mlb.json), per group 0-0, even, ahead, behind (the packet's
// "swept so the engine's chase / waste split by count lands on MLB's"). Each knob is fitted ALONE (ch = CPU.pitch.chase's range, bo =
// buryOff, io = insideOff: fix 3), then 'all3' = the three knobs scaled together by ONE factor per group. A group's factor is read by
// linear interpolation (on the log of the factor) between the response runs' values of that group's split (each response run gives every
// group's response at once: a group's pitches are thrown by that group's factor only); outside the tested range it is clamped to the
// nearest tested factor and printed as 'clamped' (the knob can't reach the target). One refinement step is allowed: the fitted vector is run,
// and the groups still over 1 point of split off get a secant step from the fitted run and the nearest response run. The probe's judgement
// is fork.js's (halfway to MLB's behind zone % and chase-and-waste unmatched share on seed 45, beyond 2 SD of the build's seed spread).
const fs = require('fs'), path = require('path');
const L = require('./lib');
const dir = process.argv[2], M = JSON.parse(fs.readFileSync(path.join(__dirname, 'out/mlb.json'), 'utf8')), J = (n) => JSON.parse(fs.readFileSync(path.join(dir, n + '.json'), 'utf8'));
const target = L.G.map((g) => M.pooled.groups[g].split), base = J('build-s45');
const have = (n) => fs.existsSync(path.join(dir, n + '.json'));
const out = {};
for (const knob of ['ch', 'bo', 'io', 'all3']) {
  const pts = [[1, base]]; for (const n of fs.readdirSync(dir)) { const m = new RegExp('^' + knob + '-([0-9.]+)-s45\\.json$').exec(n); if (m) pts.push([Number(m[1]), J(n.replace('.json', ''))]); }
  pts.sort((a, b) => a[0] - b[0]);
  const fit = L.G.map((g, k) => {
    const xs = pts.map((p) => Math.log(p[0])), ys = pts.map((p) => p[1].groups[g].split), t = target[k], inc = ys[ys.length - 1] >= ys[0];
    for (let j = 0; j + 1 < xs.length; j++) { const a = ys[j], b = ys[j + 1]; if ((t - a) * (t - b) <= 0 && a !== b) return { f: Math.exp(xs[j] + (xs[j + 1] - xs[j]) * (t - a) / (b - a)), clamped: false }; }
    return { f: Math.exp(inc === (t > ys[ys.length - 1]) ? xs[xs.length - 1] : xs[0]), clamped: true };
  });
  out[knob] = { splits: L.G.map((g, k) => pts.map((p) => +p[1].groups[g].split.toFixed(2))), factors: pts.map((p) => p[0]), fit: fit.map((x) => +x.f.toFixed(3)), clamped: fit.map((x) => x.clamped) };
  console.log(knob, 'target', target.map((x) => x.toFixed(1)).join('/'), 'factors', pts.map((p) => p[0]).join(','), '\n  splits by group (rows 0-0,even,ahead,behind):', JSON.stringify(out[knob].splits), '\n  fit', out[knob].fit.join('/'), 'clamped', out[knob].clamped.join('/'), '\n  K4O=' + (knob === 'all3' ? 'ch=' + out[knob].fit.join('/') + ',bo=' + out[knob].fit.join('/') + ',io=' + out[knob].fit.join('/') : knob + '=' + out[knob].fit.join('/')));
}
fs.writeFileSync(path.join(dir, 'fit.json'), JSON.stringify(out, null, 1));
