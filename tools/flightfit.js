// The flight fit (R2.3c1 steps 2-3; docs/overhaul/phase2-r23.md section 2, R2.3c step 2): every 2024-2026 air ball in
// audit-cache-v2 through the engine's flight (B3.ball.flight, as tools/replay.js's flight part), and the flight constants
// that bring its distances and home runs to Statcast's. It proposes constants; it changes no file under js/.
// Usage: node tools/flightfit.js --cache=V2 [--sample=30000] [--evals=600] [--polish=250] [--json=FILE] [--quick]
//   --cache: audit-cache-v2 (needs hit_distance_sc; runbook.md, v2). --sample: train balls the first search runs on (then a
//   polish on every train ball). --json: the whole result (constants, metrics, tables). --quick: a small run for a smoke test.
// The balls (the plan): fair balls in play, not bunts, launch angle 6-70 degrees, exit speed 70+ mph, |spray| <= 45 degrees,
//   hit_distance_sc present, Denver's home games (home_team COL) left out. Spray as replay.js (ballOf). Every fifth game
//   (game_pk % 5 == 0) is held out of the fit and reported on its own (Claude's default for "every fifth game by game_pk").
// The constants: drag, dragPow, lift, liftFull, sliceLift, hookLift, hookFrom, hookTo (dragRef held at 140).
// The objective: the cells' rms distance gap (each cell's mean engine-minus-real distance, every cell with 30+ balls weighted
//   equally) squared, plus (100 x the home runs' relative gap) squared, so 1% more or fewer home runs than the real ones costs
//   as much as 1 ft of cell rms (Claude's default). Cells: exit speed 70 / 85 / 95 / 100 / 105+ mph x launch angle 6 / 10 /
//   20 / 25 / 30 / 35 / 40 / 50-70 degrees x spray pulled (15+ degrees toward the pull side) / center / opposite (15+ the other
//   way); Claude's defaults, replay.js's cells with a 6-10 degree column added.
// Stages: (1) the shape: all eight on all three seasons' train balls (Nelder-Mead on a sample, then a polish on every train
//   ball); (2) drag alone on 2024's train balls with the shape held, so BALL.live 1 stays 2024's ball (plan check 6);
//   (3) drag alone on 2025's and on 2026's, reported as factors of 2024's (info only); (4) the report through B3.ball.flight
//   itself, before (tune.js today) and after (the proposed constants, rounded as tune.js would hold them).
// The search uses airFlight, a copy of B3.ball.flight's first flight to the first landing (the same steps in the same order,
//   at the league's mean park); tools/tests/flightfit.test.js checks it against B3.ball.flight ball by ball.
// Retired with the flight it fits (R2.4 04jb packet 2, state.md 513): js/ now flies the joint build's ball (spin from how the bat met it),
// fitted by tools/lib/audit/r24-04jb/. The old flight and its constants (R2.3c3's, OLD below) stay here for the tools that compare with
// it; tools/tests/flightfit.test.js holds it to what the old engine gave. Run on its own, this tool stops (its search and report are in git, before 513).
'use strict';
const fs = require('fs');
const path = require('path');
const { loadCore } = require('./lib/load');
const cache = require('./lib/audit/cache');
const { ballOf } = require('./replay');

const KEYS = ['drag', 'dragPow', 'lift', 'liftFull', 'sliceLift', 'hookLift', 'hookFrom', 'hookTo'];
const ADD = { hookFrom: 1 }; // searched in degrees added; the rest as factors (log)
const EVC = [70, 85, 95, 100, 105, Infinity], LAC = [6, 10, 20, 25, 30, 35, 40, 50, 70], SPRAY = ['pulled', 'center', 'opposite'];
const MIN_N = 30, HR_W = 100;
const MPH = 5280 / 3600, G = 32.174, D2R = Math.PI / 180;
const COLS = ['game_pk', 'game_date', 'home_team', 'description', 'bunt', 'events', 'stand', 'launch_speed', 'launch_angle', 'hc_x', 'hc_y', 'hit_distance_sc'];

// The balls: { ev, la, sp, pull, stand, res, dist, year, pk, held, fence, wallH, cell, evi, lai }.
async function readBalls(dir, B3, opts) {
  opts = opts || {};
  if (!cache.manifest(dir).columns.some((c) => c.name === 'hit_distance_sc')) throw new Error(dir + ' has no hit_distance_sc: flightfit.js needs audit-cache-v2');
  const out = [], drop = { bunt: 0, la: 0, ev: 0, spray: 0, dist: 0, col: 0, missing: 0 };
  await cache.each(dir, (r) => {
    if (r.description !== 'hit_into_play') return;
    if (r.bunt || /bunt/.test(r.events || '')) { drop.bunt++; return; }
    if (r.launch_speed === null || r.launch_angle === null || r.hc_x === null || r.hc_y === null) { drop.missing++; return; }
    if (r.launch_angle < 6 || r.launch_angle >= 70) { drop.la++; return; }
    if (r.launch_speed < 70) { drop.ev++; return; }
    const b = ballOf(r.launch_speed, r.launch_angle, r.hc_x, r.hc_y, r.stand, r.events, r.hit_distance_sc);
    if (Math.abs(b.sp) > 45) { drop.spray++; return; }
    if (b.dist === null) { drop.dist++; return; }
    if (r.home_team === 'COL') { drop.col++; return; }
    b.pull = b.stand === 'R' ? -b.sp : b.sp;
    b.year = Number(String(r.game_date).slice(0, 4)); b.pk = r.game_pk; b.held = r.game_pk % 5 === 0; b.home = r.home_team;
    for (const c of opts.extra || []) b[c] = r[c]; // R2.3c2: more columns kept on the ball (tools/carrysplit.js: batter)
    b.fence = B3.data.fenceAt(b.sp); b.wallH = B3.data.wallAt(b.sp);
    let i = 0; while (b.ev >= EVC[i + 1]) i++;
    let j = 0; while (b.la >= LAC[j + 1]) j++;
    const k = b.pull > 15 ? 0 : b.pull < -15 ? 2 : 1;
    b.evi = i; b.lai = j; b.cell = (i * (LAC.length - 1) + j) * 3 + k;
    out.push(b);
  }, { years: opts.years, cols: COLS.concat(opts.extra || []) });
  return { balls: out, drop };
}

// B3.ball.flight's first flight at the mean park (air 1), to the first landing: { r, hr }. P: the BALL constants.
// R2.3c2 (tools/carryfit.js): air (default 1), the air's density against the mean park's (the per-game carry draw), and spin
// (default 1), a multiplier on the ball's lift (the per-ball carry draw); with both at 1 the flight is the same as before.
function airFlight(b, P, air, spin) {
  if (air === undefined) air = 1;
  if (spin === undefined) spin = 1;
  const v = b.ev * MPH, la = b.la * D2R;
  const side = b.pull;
  const back = Math.min(1, b.la / P.liftFull) * Math.max(0, 1 - P.sliceLift * Math.max(0, -side));
  const hook = (P.hookLift || 0) * Math.max(0, side + P.hookFrom) * Math.max(0, 1 - b.la / P.hookTo);
  const lift = b.la > 0 ? P.lift * air * spin * (back - hook) : 0;
  let vr = v * Math.cos(la), vh = v * Math.sin(la), r = 0, h = P.startHeight, t = 0, hr = false, wall = false;
  const dt = P.dt, base = P.drag * air * (P.live === undefined ? 1 : P.live);
  while (t < P.maxTime) {
    const s = Math.sqrt(vr * vr + vh * vh);
    const drag = base * Math.pow(P.dragRef / Math.max(s, 20), P.dragPow);
    vr += (-drag * s * vr - lift * s * vh) * dt;
    vh += (-drag * s * vh + lift * s * vr - G) * dt;
    r += vr * dt; h += vh * dt; t += dt;
    if (!hr && !wall && r >= b.fence) {
      if (h > b.wallH) hr = true;
      else { wall = true; r = b.fence; vr = -Math.abs(vr) * P.wallBack; vh = Math.min(vh, 0); }
    }
    if (h <= 0) return { r: r, hr: hr };
  }
  return { r: r, hr: hr };
}

// R2.3c3's constants, as tune.js held them, and today's BALL with them put back.
const OLD = { drag: 0.001706, dragPow: 0.542, lift: 0.001667, liftFull: 43.3, sliceLift: 0.0100, hookLift: 0.0161, hookFrom: 13, hookTo: 25.6, spinSd: 0.386 };
function oldBall(B3) { return Object.assign({}, B3.tune.BALL, OLD); }

const ncell = (EVC.length - 1) * (LAC.length - 1) * 3;
// The objective's parts on a set of balls under constants P: { J, cellRms, ballRms, hr, rhr, cells }.
function score(balls, P, fly) {
  fly = fly || airFlight;
  const n = new Float64Array(ncell), gap = new Float64Array(ncell);
  let hr = 0, rhr = 0, sq = 0;
  for (const b of balls) {
    const f = fly(b, P), d = f.r - b.dist;
    n[b.cell]++; gap[b.cell] += d; sq += d * d;
    if (f.hr) hr++; if (b.res === 'home_run') rhr++;
  }
  let cs = 0, cn = 0;
  for (let c = 0; c < ncell; c++) if (n[c] >= MIN_N) { const m = gap[c] / n[c]; cs += m * m; cn++; }
  const cellRms = Math.sqrt(cs / Math.max(1, cn)), hrGap = rhr ? hr / rhr - 1 : 0;
  return { J: cellRms * cellRms + (HR_W * hrGap) ** 2, cellRms, ballRms: Math.sqrt(sq / Math.max(1, balls.length)), hr, rhr, hrGap, cells: cn };
}

// Nelder-Mead on x (a plain minimizer; no package). -> { x, f, evals }
function nelderMead(f, x0, step, maxEvals) {
  const n = x0.length;
  let pts = [x0.slice()].concat(x0.map((_, i) => { const p = x0.slice(); p[i] += step[i]; return p; }));
  let vals = pts.map(f), evals = n + 1;
  while (evals < maxEvals) {
    const ord = vals.map((v, i) => i).sort((a, b) => vals[a] - vals[b]);
    pts = ord.map((i) => pts[i]); vals = ord.map((i) => vals[i]);
    if (Math.abs(vals[n] - vals[0]) < 1e-6 * (1 + Math.abs(vals[0]))) break;
    const c = new Array(n).fill(0);
    for (let i = 0; i < n; i++) for (let k = 0; k < n; k++) c[k] += pts[i][k] / n;
    const at = (a) => c.map((ck, k) => ck + a * (pts[n][k] - ck));
    const xr = at(-1), fr = f(xr); evals++;
    if (fr < vals[0]) {
      const xe = at(-2), fe = f(xe); evals++;
      if (fe < fr) { pts[n] = xe; vals[n] = fe; } else { pts[n] = xr; vals[n] = fr; }
    } else if (fr < vals[n - 1]) { pts[n] = xr; vals[n] = fr; }
    else {
      const xc = fr < vals[n] ? at(-0.5) : at(0.5), fc = f(xc); evals++;
      if (fc < Math.min(fr, vals[n])) { pts[n] = xc; vals[n] = fc; }
      else { for (let i = 1; i <= n; i++) { pts[i] = pts[i].map((x, k) => pts[0][k] + 0.5 * (x - pts[0][k])); vals[i] = f(pts[i]); evals++; } }
    }
  }
  const best = vals.indexOf(Math.min.apply(null, vals));
  return { x: pts[best], f: vals[best], evals };
}

// Golden-section search for one number on [lo, hi].
function golden(f, lo, hi, tol) {
  const g = (Math.sqrt(5) - 1) / 2;
  let a = lo, b = hi, c = b - g * (b - a), d = a + g * (b - a), fc = f(c), fd = f(d);
  while (b - a > tol) {
    if (fc < fd) { b = d; d = c; fd = fc; c = b - g * (b - a); fc = f(c); } else { a = c; c = d; fc = fd; d = a + g * (b - a); fd = f(d); }
  }
  return (a + b) / 2;
}

const toP = (base, x) => { const P = Object.assign({}, base); KEYS.forEach((k, i) => { P[k] = ADD[k] ? base[k] + x[i] : base[k] * Math.exp(x[i]); }); return P; };
// Rounded as tune.js holds such constants (Claude's default): drag and lift to 3 significant figures in 1e-5 steps, the
// shares to 4 decimals, the powers to 2 decimals, the degrees to 0.1.
function rounded(P) {
  const o = Object.assign({}, P);
  o.drag = +P.drag.toFixed(6); o.lift = +P.lift.toFixed(6); o.dragPow = +P.dragPow.toFixed(3); o.sliceLift = +P.sliceLift.toFixed(4);
  o.hookLift = +P.hookLift.toFixed(4); o.liftFull = +P.liftFull.toFixed(1); o.hookFrom = +P.hookFrom.toFixed(1); o.hookTo = +P.hookTo.toFixed(1);
  return o;
}

if (require.main === module) { console.error('flightfit.js is retired: js/ no longer flies the ball it fits (state.md 513). See tools/lib/audit/r24-04jb/.'); process.exit(2); }
module.exports = { OLD, oldBall, airFlight, score, nelderMead, golden, rounded, readBalls, KEYS };
