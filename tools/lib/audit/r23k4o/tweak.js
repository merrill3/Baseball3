'use strict';
// R2.3k4o (state.md 358), (e) the reach probe, a B3_TWEAK only (tools/lib/load.js); nothing in js/ or tune.js changes. Run it in the scratch worktree
// where tools/lib/audit/r23k4f/build.patch is applied (the build with every key off plays as the head). The probe is FITTED ON SEED 45 ONLY
// (fix 4; seeds 31-36 are read only).
//   B3_K4F   k4f's settings string (tools/lib/audit/r23k4f/tweak.js), applied first. THE BUILD READ (fix 1) = k4f's point e, the fit's last
//            point and the one its type-gap tables are read at: set=1,relc=1.35,cf=1,za=1.7,zb=3,m0=1.33,me=1.16,ma=0.79,mb=1.21,ss=1
//            (Claude's default; the head = B3_K4F empty).
//   B3_K4O   'name=value,...' (a value is one number for every group or four numbers a/b/c/d for [0-0, even, ahead, behind]):
//     ch   factor on CPU.pitch.chase (the chase band's targets, feet off the edge, 0.06-0.55)
//     bo   factor on CPU.pitch.buryOff (the two-strike put-away's distance, 1.1-1.7: the waste band starts about 0.8-0.95 ft)
//     io   factor on CPU.pitch.insideOff (the pitch inside, off the batter's side)
//     fix  1 = swap the build's typeSpotCount 'even' and 'ahead' columns (the swap in r23k4m/measure.js's labels, lib.js; Claude's default:
//          read beside the build as it is, never in its place)
// Count groups are the count the pitch is thrown in: 0-0, even (balls = strikes), ahead (strikes > balls), behind (balls > strikes).
const path = require('path');
const gi = (b, s) => (b === 0 && s === 0 ? 0 : b === s ? 1 : s > b ? 2 : 3);
module.exports = function (B3) {
  if (process.env.B3_K4F) require(path.join(__dirname, '../r23k4f/tweak.js'))(B3);
  const o = {}; for (const kv of (process.env.B3_K4O || '').split(',')) { if (!kv) continue; const [k, v] = kv.split('='); const a = v.split('/').map(Number); o[k] = a.length === 1 ? [a[0], a[0], a[0], a[0]] : a; }
  const P = B3.tune.CPU.pitch;
  if (o.fix && o.fix[0] === 1 && P.typeSpotCount) for (const t of Object.keys(P.typeSpotCount)) { const f = P.typeSpotCount[t]; P.typeSpotCount[t] = [f[0], f[2], f[1], f[3]]; }
  const knobs = [['ch', 'chase'], ['bo', 'buryOff'], ['io', 'insideOff']].filter(([k]) => o[k]);
  if (!knobs.length) return;
  const base = {}; for (const [, name] of knobs) base[name] = P[name].slice();
  const cpu = B3.manager.cpu, pitch0 = cpu.pitch;
  cpu.pitch = function (d, g) {
    const k = gi(d.balls, d.strikes);
    for (const [key, name] of knobs) P[name] = [base[name][0] * o[key][k], base[name][1] * o[key][k]];
    try { return pitch0.call(this, d, g); } finally { for (const [, name] of knobs) P[name] = base[name].slice(); }
  };
};
