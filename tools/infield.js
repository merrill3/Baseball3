// Infield hits and liner doubles, measured (R2.3f1; docs/overhaul/phase2-r23.md section 2, state.md 208 (b) and 210). It
// changes no file under js/ and proposes nothing: it measures, through tools/replay.js's field part (each ball with its
// batter's side, average fielders, bases empty, no carry draws), on every 2024-2026 ball in play in audit-cache-v2 (Denver's
// home games out).
// Usage: node tools/infield.js --cache=V2 [--part=race,tappers,sweep,liners] [--procs=4] [--json=FILE] [--only=lever,...] [--sample=N]
//        [--lever=name:factor[+name:factor]] (levers on the race and liners parts) [--jobs=spec,spec] (sweep these points instead)
// race    the race to first on slow rollers (under 90 mph, under 10 degrees): hits per ball, engine against MLB, by exit speed x
//         spray (toward the batter's pull side), and where the engine's time goes on its plays at first (fielded, catch-to-throw,
//         throw, against the batter's time to first).
// sweep   each candidate lever alone, x0.8 and x1.2 (Claude's default for the liner levers' sizes: below), every ball, with
//         common random numbers (each ball's play from its own generator, tools/replay.js --crn), so each lever's effect is the
//         difference from the base run: in-park hits and total bases overall and by R2.3c4's groups (soft grounders, hard
//         grounders, liners, bloops, other air balls).
// tappers the center tappers under 70 mph (R2.3f3): who fields them, and where each fielder's time goes on the play at first.
// liners  the liners at 10-25 degrees: where they land (the engine's flight of each real ball, and Statcast's hit_distance_sc)
//         against the outfielders' spots (B3.data.FIELD.pos, shaded), and the hits and doubles by that depth, engine against MLB.
'use strict';
const fs = require('fs');
const os = require('os');
const path = require('path');
const { fork } = require('child_process');
const { loadCore } = require('./lib/load');
const R = require('./replay');

const INF = ['P', 'C', '1B', '2B', '3B', 'SS'], OUTF = ['LF', 'CF', 'RF'];
const TB = { single: 1, double: 2, triple: 3, home_run: 4 }, CODE_TB = { '1B': 1, '2B': 2, '3B': 3, HR: 4 };

// The levers (Claude's defaults: which tune.js key or input stands for each name in the plan's row).
//   The infield (the race to first): every infielder (P, C, 1B, 2B, 3B, SS) at once.
//   The batter: RUN.read is a baserunner's read; the batter leaves the box after BALL.batterBox instead (the read isn't used on
//   his run to first), so batterBox stands for "the runner's read" here. His speed is the batting team's input (the infield's
//   BALL.adapt makes up 70% of his edge over RUN.speed on plays at first, as in a game).
//   The outfielders' depth is swept x0.95 / x1.05 (about 15 ft; Claude's default: x0.8 would put the corners at 226 ft); the rest
//   x0.8 / x1.2. BALL.reach is in as information for the short liners (it moves every fielder).
const scalePos = (list, k) => (B3, f) => { for (const p of list) B3.tune.POS[p][k] *= f; };
const scaleBall = (k) => (B3, f) => { B3.tune.BALL[k] *= f; };
const inputs = (team, list, fn) => (g, f) => {
  const t = team === 'field' ? g.teams[1 - g.half] : g.teams[g.half];
  const ids = team === 'field' ? list.map((p) => (p === 'P' ? t.pitcher : t.byPos[p])) : t.lineup;
  for (const id of ids) fn(t.inp[id], f);
};
const LEVERS = {
  react: { what: "infielders' react (POS[pos][0])", tune: scalePos(INF, 0) },
  charge: { what: "infielders' speed to the ball (route input: the charge)", prep: inputs('field', INF, (x, f) => { x.fld.route *= f; }) },
  onRun: { what: 'BALL.onRun (catch-to-throw per foot run: the charge)', tune: scaleBall('onRun') },
  xfer: { what: "infielders' catch-to-throw (POS[pos][2])", tune: scalePos(INF, 2) },
  arm: { what: "infielders' throw speed (POS[pos][1])", tune: scalePos(INF, 1) },
  box: { what: 'BALL.batterBox (out of the box: the batter\'s read)', tune: scaleBall('batterBox') },
  speed: { what: "the batter's sprint speed (input; BALL.adapt on)", prep: inputs('bat', null, (x, f) => { x.run.speed *= f; }) },
  lefty: { what: 'BALL.lefty (a left-handed batter\'s head start)', tune: scaleBall('lefty') },
  adapt: { what: 'BALL.adapt (the infield plays the runner)', tune: scaleBall('adapt') },
  ofReact: { what: "outfielders' react (POS[pos][0])", tune: scalePos(OUTF, 0), liner: true },
  ofDepth: { what: "outfielders' depth (B3.data.FIELD.pos, x0.95 / x1.05)", fs: [0.95, 1.05], tune: (B3, f) => {
    for (const p of OUTF) { const a = B3.data.FIELD.pos[p]; a[0] *= f; a[1] *= f; } }, liner: true },
  ofSpeed: { what: "outfielders' speed to the ball (route input)", prep: inputs('field', OUTF, (x, f) => { x.fld.route *= f; }), liner: true },
  catchAt: { what: 'BALL.catchAt (margin for an even catch; x0.8/1.2 of 0.045 s)', tune: scaleBall('catchAt'), liner: true },
  gather: { what: 'BALL.gather (outfield pickup)', tune: scaleBall('gather'), liner: true },
  turn: { what: 'BALL.turn (rounding first: the stretch double)', tune: scaleBall('turn'), liner: true },
  reach: { what: 'BALL.reach (how high any fielder catches: the infielders on short liners)', tune: scaleBall('reach'), liner: true },
  // R2.3f3's two named levers (state.md 214): the free run before BALL.onRun charges, and the pitcher's own catch-to-throw.
  onRunFree: { what: 'BALL.onRunFree (feet run before BALL.onRun charges)', tune: scaleBall('onRunFree') },
  pXfer: { what: "the pitcher's catch-to-throw (POS.P[2])", tune: scalePos(['P'], 2) },
  // R2.3f4 (state.md 216): the capped cost, fitted jointly. These two SET the value (the number after the colon is the value,
  // not a factor): 'onRunAt:0.05+onRunCapAt:12' plays onRun 0.05 s a foot for at most 12 ft past onRunFree.
  onRunAt: { what: 'BALL.onRun set to the value given', tune: (B3, v) => { B3.tune.BALL.onRun = v; } },
  onRunCapAt: { what: 'BALL.onRunCap set to the value given (feet)', tune: (B3, v) => { B3.tune.BALL.onRunCap = v; } },
  // R2.3f5 (state.md 232): the mishit's delay out of the box, set (seconds per unit of mishit loss above BALL.mishitMid).
  mishitAt: { what: 'BALL.mishitBox set to the value given', tune: (B3, v) => { B3.tune.BALL.mishitBox = v; } }
};

function balls() { return JSON.parse(fs.readFileSync(process.env.INFIELD_BALLS, 'utf8')); }

// One run: the base (no lever) or a lever at factor f, every ball once with common random numbers.
function runOne(job, real) {
  const B3 = loadCore();
  B3.tune.BALL.live = 1;
  const prep = withLever(B3, job.spec ? parseSpec(job.spec) : job.lever ? { name: job.lever, f: job.f } : null);
  const F = R.field(B3, real, 1, { side: 'batter', crn: true, prep: prep });
  return { job: job, t: F.t, ip: R.inPark(F.t), groups: R.groupGaps(F).map((x) => ({ name: x.name, ip: x.ip, dh: x.dh, dtb: x.dtb, d2: x.d2, n: x.n })) };
}

// ---- race: slow rollers by exit speed x spray, and the engine's time on its plays at first ----
const SPR = [-90, -15, 15, 90], SPN = ['opposite (<-15)', 'center', 'pulled (>15)'], EVR = [0, 70, 80, 90], EVN = ['<70', '70-80', '80-90'];
// A lever ({ name, f }) on a fresh core: its tune change, and its input change for field()'s prep.
// A list of levers ([{ name, f }]) applies them together (information points; the sweep's own jobs take one lever each).
function withLever(B3, lever) {
  const list = !lever ? [] : Array.isArray(lever) ? lever : [lever];
  const preps = [];
  for (const lv of list) {
    const L = LEVERS[lv.name];
    if (L.tune) L.tune(B3, lv.f);
    if (L.prep) preps.push((g) => L.prep(g, lv.f));
  }
  return preps.length ? (g) => preps.forEach((p) => p(g)) : null;
}
// 'onRun:2+xfer:1.2' -> [{ name: 'onRun', f: 2 }, { name: 'xfer', f: 1.2 }]
const parseSpec = (s) => s.split('+').map((x) => ({ name: x.split(':')[0], f: +x.split(':')[1] }));

function race(real, lever) {
  const B3 = loadCore();
  B3.tune.BALL.live = 1;
  const prep = withLever(B3, lever);
  const soft = real.filter((b) => b.ev < 90 && b.la < 10);
  const cell = () => ({ n: 0, rh: 0, eh: 0, ifh: 0, thru: 0, first: 0, T0: 0, xfer: 0, thr: 0, tb: 0, marg: 0, runFt: 0, err: 0 });
  const cells = EVN.map(() => SPN.map(cell)), all = cell(), byPos = {};
  const tbOf = (bats) => { // the average batter's time to first (BALL.batterBox, the run, BALL.lefty)
    const B = B3.tune.BALL, v = B3.tune.RUN.speed, a = B.accel, dAcc = v * v / (2 * a);
    return B.batterBox - (bats === 'L' ? B.lefty : 0) + v / a + (90 - dAcc) / v;
  };
  const pull = (b) => (b.stand === 'L' ? b.sp : -b.sp);
  R.field(B3, soft, 1, { side: 'batter', crn: true, prep: prep, onPlay: (b, play) => {
    let i = 0; while (b.ev >= EVR[i + 1]) i++;
    const ps = pull(b); let j = 0; while (j < 2 && ps >= SPR[j + 1]) j++;
    for (const x of [cells[i][j], all]) {
      const r = TB[b.res] || 0, e = CODE_TB[play.code] || 0;
      x.n++; x.rh += r ? 1 : 0; x.eh += e ? 1 : 0;
      if (play.code === 'E') x.err++;
      const ev = play.script.events, fe = ev.find((q) => q.e === 'field'), th = ev.find((q) => q.e === 'throw' && q.base === 1);
      const done = ev.find((q) => (q.e === 'out' || q.e === 'safe') && q.base === 1 && q.t >= (th ? th.t : 0));
      if (e && fe && B3.data.OUTFIELD.indexOf(fe.pos) < 0) x.ifh++;
      if (e && (!fe || B3.data.OUTFIELD.indexOf(fe.pos) >= 0)) x.thru++;
      if (fe && th && done && B3.data.OUTFIELD.indexOf(fe.pos) < 0) {
        const tr = play.script.fielders[fe.pos], at0 = tr[0], atF = tr.filter((q) => q[0] <= fe.t + 1e-9).pop() || at0;
        x.first++; x.T0 += fe.t; x.xfer += th.t - fe.t; x.thr += done.t - th.t; x.tb += tbOf(b.stand === 'L' ? 'L' : 'R');
        x.marg += tbOf(b.stand === 'L' ? 'L' : 'R') - done.t; x.runFt += Math.hypot(atF[1] - at0[1], atF[2] - at0[2]);
        if (x === all) { const p = byPos[fe.pos] || (byPos[fe.pos] = { n: 0, safe: 0 }); p.n++; if (e) p.safe++; }
      }
    }
  } });
  return { cells, all, byPos, tbR: tbOf('R'), tbL: tbOf('L'), n: soft.length };
}

// ---- tappers: the center tappers under 70 mph (R2.3f3, state.md 214): who fields them and where the time goes ----
// A tapper is a slow roller (under 10 degrees) under 70 mph within 15 degrees of straightaway (race()'s center cell). Each of the
// engine's plays is split by the fielder who fields it: share, safe at first, and the race's parts (fielded at, the feet run,
// the catch-to-throw with its onRun part apart, the throw, the batter's time and the margin). Real balls give only the hit rate.
function tappers(real, lever) {
  const B3 = loadCore();
  B3.tune.BALL.live = 1;
  const prep = withLever(B3, lever);
  const B = B3.tune.BALL;
  const pull = (b) => (b.stand === 'L' ? b.sp : -b.sp);
  const tap = real.filter((b) => b.ev < 70 && b.la < 10 && Math.abs(pull(b)) < 15);
  const tbOf = (bats) => { const v = B3.tune.RUN.speed, a = B.accel, dAcc = v * v / (2 * a); return B.batterBox - (bats === 'L' ? B.lefty : 0) + v / a + (90 - dAcc) / v; };
  const all = { n: 0, rh: 0, eh: 0, ifh: 0, thru: 0, err: 0, foul: 0, out: 0 };
  const by = {};
  const cell = () => ({ n: 0, safe: 0, err: 0, first: 0, T0: 0, runFt: 0, ctt: 0, onRun: 0, thr: 0, tb: 0, marg: 0, dive: 0, close: 0 });
  R.field(B3, tap, 1, { side: 'batter', crn: true, prep: prep, onPlay: (b, play) => {
    const r = TB[b.res] || 0, e = CODE_TB[play.code] || 0;
    all.n++; all.rh += r ? 1 : 0; all.eh += e ? 1 : 0;
    const ev = play.script.events, fe = ev.find((q) => q.e === 'field');
    if (play.code === 'E') all.err++;
    if (!fe) { if (e) all.thru++; else if (play.code === 'F' || play.foul) all.foul++; else all.out++; return; }
    const inf = B3.data.OUTFIELD.indexOf(fe.pos) < 0;
    if (e) { if (inf) all.ifh++; else all.thru++; }
    const x = by[fe.pos] || (by[fe.pos] = cell());
    x.n++; if (e) x.safe++; if (play.code === 'E') x.err++; if (fe.dive) x.dive++;
    const th = ev.find((q) => q.e === 'throw' && q.base === 1);
    const done = ev.find((q) => (q.e === 'out' || q.e === 'safe') && q.base === 1 && q.t >= (th ? th.t : 0));
    if (inf && th && done) {
      const tr = play.script.fielders[fe.pos], at0 = tr[0], atF = tr.filter((q) => q[0] <= fe.t + 1e-9).pop() || at0;
      const ft = Math.hypot(atF[1] - at0[1], atF[2] - at0[2]), tb = tbOf(b.stand === 'L' ? 'L' : 'R');
      x.first++; x.T0 += fe.t; x.runFt += ft; x.ctt += th.t - fe.t; x.onRun += B.onRun * Math.min(B.onRunCap, Math.max(0, ft - B.onRunFree));
      x.thr += done.t - th.t; x.tb += tb; x.marg += tb - done.t; if (Math.abs(tb - done.t) < 0.15) x.close++;
    }
  } });
  return { all, by, n: tap.length, onRun: B.onRun, onRunFree: B.onRunFree, onRunCap: B.onRunCap, pXfer: B3.tune.POS.P[2] };
}

function printTappers(o) {
  const a = o.all;
  console.log('Center tappers (under 70 mph, under 10 degrees, within 15 degrees of straightaway): ' + o.n + ' real balls; BALL.onRun ' + o.onRun +
    ', onRunFree ' + o.onRunFree + ' ft, onRunCap ' + o.onRunCap + ' ft, POS.P catch-to-throw ' + o.pXfer + ' s');
  console.log('  hits real ' + (a.rh / a.n).toFixed(3) + ', engine ' + (a.eh / a.n).toFixed(3) + ' (infield hits ' + (a.ifh / a.n).toFixed(3) + ', through ' + (a.thru / a.n).toFixed(3) +
    ', errors ' + (a.err / a.n).toFixed(3) + '; not fielded: foul ' + (a.foul / a.n).toFixed(3) + ', other ' + (a.out / a.n).toFixed(3) + ')');
  console.log('  by the fielder who fields it: share; safe; plays at first: fielded at (s), feet run, catch-to-throw (its onRun part), throw (net of the hurry), batter, margin; within 0.15 s; dives');
  const ks = Object.keys(o.by).sort((p, q) => o.by[q].n - o.by[p].n);
  for (const p of ks) {
    const x = o.by[p], f = x.first || 1;
    console.log('    ' + p.padEnd(3) + (pct(x.n, a.n) + '%').padStart(7) + '  safe ' + (pct(x.safe, x.n) + '%').padStart(6) + '  ' +
      (x.first ? 'fld ' + (x.T0 / f).toFixed(2) + ' (' + (x.runFt / f).toFixed(1) + ' ft)  ctt ' + (x.ctt / f).toFixed(2) + ' (onRun ' + (x.onRun / f).toFixed(2) + ')  thr ' +
        (x.thr / f).toFixed(2) + '  bat ' + (x.tb / f).toFixed(2) + '  m ' + (x.marg / f).toFixed(2) + '  close ' + pct(x.close, f) + '%  dive ' + pct(x.dive, x.n) + '%' : '-'));
  }
}

// ---- liners: where they land against the outfielders ----
const DB = [0, 150, 200, 240, 270, 300, 330, 1000], DBN = ['<150', '150-200', '200-240', '240-270', '270-300', '300-330', '330+'];
const RB = [-1000, -60, -30, 0, 30, 1000], RBN = ['60+ in front', '30-60 in front', '0-30 in front', '0-30 behind', '30+ behind'];
function liners(real, lever) {
  const B3 = loadCore();
  B3.tune.BALL.live = 1;
  const prep = withLever(B3, lever);
  const lin = real.filter((b) => b.la >= 10 && b.la < 25);
  const cell = () => ({ n: 0, rh: 0, eh: 0, r2: 0, e2: 0, rd: 0, ed: 0, dn: 0, cOF: 0, cIF: 0 });
  const byD = DBN.map(cell), byRel = RBN.map(cell), byRelE = RBN.map(cell), all = cell();
  const F = B3.data.FIELD;
  // The outfielders' spot for a batter of this side (shaded 2 degrees to the opposite field, B3.data.FIELD.shade).
  const ofSpot = (bats) => OUTF.map((p) => { const a = F.pos[p], r = Math.hypot(a[0], a[1]); const ang = Math.atan2(a[0], a[1]) * 180 / Math.PI + F.shade.outfield * (bats === 'L' ? 1 : -1); return [r, ang]; });
  // The depth of the nearest outfielder's spot along the ball's line (the spot whose angle is nearest the ball's).
  const depthAt = (sp, bats) => { let best = null; for (const s of ofSpot(bats)) if (!best || Math.abs(s[1] - sp) < Math.abs(best[1] - sp)) best = s; return best[0]; };
  R.field(B3, lin, 1, { side: 'batter', crn: true, prep: prep, onPlay: (b, play, c) => {
    const fl = B3.ball.flight(c);
    const r = TB[b.res] || 0, e = CODE_TB[play.code] || 0;
    if (r === 4 || e === 4) return; // in the park only
    const eR = fl.land ? fl.land.r : null, rR = b.dist;
    const add = (x, real, eng) => {
      if (real) { x.n++; x.rh += r ? 1 : 0; x.r2 += r === 2 ? 1 : 0; }
      if (eng) { x.eh += e ? 1 : 0; x.e2 += e === 2 ? 1 : 0; x.cOF += play.caught && OUTF.indexOf(play.fielder) >= 0 ? 1 : 0; x.cIF += play.caught && OUTF.indexOf(play.fielder) < 0 ? 1 : 0; }
      if (real && eng && rR !== null && eR !== null) { x.rd += rR; x.ed += eR; x.dn++; }
    };
    add(all, true, true);
    if (rR !== null) { let i = 0; while (i < DB.length - 2 && rR >= DB[i + 1]) i++; add(byD[i], true, true); }
    const dep = depthAt(b.sp, b.stand);
    // real and engine apart by their own landing distance against the same spot (the counts in each bin differ)
    if (rR !== null) { let i = 0; while (i < RB.length - 2 && rR - dep >= RB[i + 1]) i++; const x = byRel[i]; x.n++; x.rh += r ? 1 : 0; x.r2 += r === 2 ? 1 : 0; }
    if (eR !== null) { let i = 0; while (i < RB.length - 2 && eR - dep >= RB[i + 1]) i++; const x = byRelE[i]; x.n++; x.eh += e ? 1 : 0; x.e2 += e === 2 ? 1 : 0;
      x.cOF += play.caught && OUTF.indexOf(play.fielder) >= 0 ? 1 : 0; x.cIF += play.caught && OUTF.indexOf(play.fielder) < 0 ? 1 : 0; }
  } });
  return { all, byD, byRel, byRelE, n: lin.length, spots: ofSpot('R') };
}

// ---- the parent ----
const pct = (a, b) => (b ? (100 * a / b).toFixed(1) : '-');
const f3 = (x) => (Number.isFinite(x) ? (x >= 0 ? '+' : '') + x.toFixed(4) : '-');

function printRace(o) {
  console.log('Race to first on slow rollers (under 90 mph, under 10 degrees): ' + o.n + ' real balls; the average batter reaches first in ' +
    o.tbR.toFixed(2) + ' s (right-handed), ' + o.tbL.toFixed(2) + ' s (left-handed)');
  console.log('  hits per ball real / engine (infield hits / through to the outfield), by exit speed x spray toward the pull side');
  console.log('  ' + 'mph'.padEnd(6) + SPN.map((s) => s.padEnd(34)).join(''));
  o.cells.forEach((row, i) => console.log('  ' + EVN[i].padEnd(6) + row.map((x) => ((x.n + ' ').padStart(7) + (x.rh / x.n).toFixed(3) + ' / ' + (x.eh / x.n).toFixed(3) +
    ' (' + (x.ifh / x.n).toFixed(3) + '/' + (x.thru / x.n).toFixed(3) + ')').padEnd(34)).join('')));
  const a = o.all;
  console.log('  all: real ' + (a.rh / a.n).toFixed(3) + ', engine ' + (a.eh / a.n).toFixed(3) + ' (infield hits ' + (a.ifh / a.n).toFixed(3) + ', through ' + (a.thru / a.n).toFixed(3) + ', errors ' + (a.err / a.n).toFixed(3) + ')');
  console.log("  the engine's plays at first (" + a.first + ', ' + pct(a.first, a.n) + '% of slow rollers): fielded at ' + (a.T0 / a.first).toFixed(2) + ' s after running ' + (a.runFt / a.first).toFixed(1) +
    ' ft, catch-to-throw ' + (a.xfer / a.first).toFixed(2) + ' s, throw ' + (a.thr / a.first).toFixed(2) + ' s; the batter ' + (a.tb / a.first).toFixed(2) + ' s; margin (batter minus ball) ' + (a.marg / a.first).toFixed(3) + ' s');
  o.cells.forEach((row, i) => console.log('    ' + EVN[i].padEnd(6) + row.map((x) => (x.first ? ('fld ' + (x.T0 / x.first).toFixed(2) + ' (' + (x.runFt / x.first).toFixed(0) + ' ft) +ctt ' + (x.xfer / x.first).toFixed(2) +
    ' +thr ' + (x.thr / x.first).toFixed(2) + ' m ' + (x.marg / x.first).toFixed(2)) : '-').padEnd(42)).join('')));
  console.log('  safe at first by fielder: ' + Object.keys(o.byPos).map((p) => p + ' ' + pct(o.byPos[p].safe, o.byPos[p].n) + '% of ' + o.byPos[p].n).join(', '));
}

function printLiners(o) {
  console.log('\nLiners at 10-25 degrees kept in the park: ' + o.all.n + ' (of ' + o.n + '); hits real ' + (o.all.rh / o.all.n).toFixed(3) + ', engine ' + (o.all.eh / o.all.n).toFixed(3) +
    '; doubles ' + pct(o.all.r2, o.all.n) + ' / ' + pct(o.all.e2, o.all.n) + '%; caught by outfielders ' + pct(o.all.cOF, o.all.n) + '%, infielders ' + pct(o.all.cIF, o.all.n) + '% (engine)');
  console.log('  outfielders\' spots (right-handed batter): ' + o.spots.map((s, i) => OUTF[i] + ' ' + s[0].toFixed(0) + ' ft at ' + s[1].toFixed(0) + ' deg').join(', '));
  console.log('  by real landing distance (hit_distance_sc), the same balls: balls; distance real/engine (ft); hits real/engine; doubles % real/engine; caught by OF / IF % (engine)');
  o.byD.forEach((x, i) => console.log('    ' + DBN[i].padEnd(9) + String(x.n).padStart(7) + '  ' + (x.rd / x.dn).toFixed(0) + '/' + (x.ed / x.dn).toFixed(0) + '  ' + (x.rh / x.n).toFixed(3) + '/' + (x.eh / x.n).toFixed(3) +
    '  ' + pct(x.r2, x.n) + '/' + pct(x.e2, x.n) + '  ' + pct(x.cOF, x.n) + '/' + pct(x.cIF, x.n)));
  console.log("  by where each side's ball lands against the nearest outfielder's spot along its line (real by hit_distance_sc, engine by its flight; the bins hold different balls):");
  o.byRel.forEach((x, i) => { const y = o.byRelE[i]; console.log('    ' + RBN[i].padEnd(15) + ' real ' + String(x.n).padStart(6) + ' hits ' + (x.rh / x.n).toFixed(3) + ' 2B ' + pct(x.r2, x.n).padStart(5) +
    '% | engine ' + String(y.n).padStart(6) + ' hits ' + (y.eh / y.n).toFixed(3) + ' 2B ' + pct(y.e2, y.n).padStart(5) + '% caught OF ' + pct(y.cOF, y.n) + '%'); });
}

function printSweep(res) {
  const base = res.find((x) => !x.job.lever && !x.job.spec);
  console.log('\nSweep (every ball once, common random numbers; each lever alone). Base in-park hits real ' + base.ip.rh.toFixed(4) + ', engine ' + base.ip.eh.toFixed(4) +
    ' (gap ' + f3(base.ip.eh - base.ip.rh) + '); TB real ' + base.ip.rtb.toFixed(4) + ', engine ' + base.ip.etb.toFixed(4) + ' (gap ' + f3(base.ip.etb - base.ip.rtb) + ')');
  console.log('  base gap by group, hits / TB: ' + base.groups.map((g) => g.name.split(' (')[0] + ' ' + f3(g.dh) + ' / ' + f3(g.dtb)).join('; '));
  console.log('  each line: the move from the base in the in-park gap (hits / TB), all balls, then by group (each group\'s part of the gap)');
  const label = (j) => j.spec || j.lever + ' x' + j.f;
  const order = Object.keys(LEVERS).map((n) => res.filter((x) => x.job.lever === n)).concat([res.filter((x) => x.job.spec)]);
  for (const rows of order) {
    for (const r of rows) {
      const d = (k) => r.groups[k].dh - base.groups[k].dh, dt = (k) => r.groups[k].dtb - base.groups[k].dtb;
      console.log('  ' + label(r.job).padEnd(14) + ' all ' + f3(r.ip.eh - base.ip.eh) + ' / ' + f3(r.ip.etb - base.ip.etb) + ' | ' +
        ['soft gb', 'hard gb', 'liners', 'bloops', 'other'].map((n, k) => n + ' ' + f3(d(k)) + '/' + f3(dt(k))).join(' '));
    }
  }
}

async function main() {
  const argv = process.argv.slice(2);
  const opt = (k, d) => { const x = argv.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
  const dir = opt('cache', null);
  if (!dir) { console.log('usage: node tools/infield.js --cache=V2 [--part=race,sweep,liners] [--procs=4] [--json=FILE] [--only=lever,...] [--sample=N]'); process.exit(1); }
  let real = await R.readCache(dir, { years: opt('years', '2024,2025,2026').split(',').map(Number), skipPark: ['COL'] }); // --years: the final review's 2026 holdout
  const sample = +opt('sample', '0');
  if (sample) real = real.filter((_, i) => i % Math.ceil(real.length / sample) === 0);
  const parts = opt('part', 'race,sweep,liners').split(',');
  const out = { balls: real.length, built: new Date().toISOString().slice(0, 10) };
  console.log('Real balls in play: ' + real.length + ' (audit-cache-v2, 2024-2026, without Denver\'s home games); each with its batter\'s side\n');
  // --lever=name:f applies one lever to the race and liners parts (the sweep sets its own).
  const lv = opt('lever', null), lever = lv ? parseSpec(lv) : null;
  if (lever) { out.lever = lv; console.log('Levers for race and liners: ' + lever.map((x) => x.name + ' x' + x.f + ' (' + LEVERS[x.name].what + ')').join(', ') + '\n'); }
  if (parts.includes('race')) { out.race = race(real, lever); printRace(out.race); }
  if (parts.includes('tappers')) { out.tappers = tappers(real, lever); printTappers(out.tappers); }
  if (parts.includes('liners')) { out.liners = liners(real, lever); printLiners(out.liners); }
  if (parts.includes('sweep')) {
    const only = opt('only', null);
    const jobs = [{ lever: null, f: 1 }];
    const specs = opt('jobs', null); // information points: --jobs=onRun:2,ofDepth:1.05+ofSpeed:1.1 (instead of the sweep's own)
    if (specs) for (const sp of specs.split(',')) jobs.push({ spec: sp });
    else for (const name of Object.keys(LEVERS)) if (!only || only.split(',').includes(name)) for (const f of LEVERS[name].fs || [0.8, 1.2]) jobs.push({ lever: name, f: f });
    const tmp = path.join(os.tmpdir(), 'infield-balls-' + process.pid + '.json');
    fs.writeFileSync(tmp, JSON.stringify(real));
    const procs = Math.min(+opt('procs', String(Math.max(1, os.cpus().length))), jobs.length);
    const res = [];
    await new Promise((done) => {
      let next = 0, live = procs;
      for (let p = 0; p < procs; p++) {
        const ch = fork(__filename, ['--child'], { env: Object.assign({}, process.env, { INFIELD_BALLS: tmp }) });
        const give = () => { if (next < jobs.length) ch.send(jobs[next++]); else { ch.kill(); if (--live === 0) done(); } };
        ch.on('message', (m) => { res.push(m); process.stderr.write('  done ' + (m.job.spec || (m.job.lever || 'base') + ' x' + m.job.f) + '\n'); give(); });
        give();
      }
    });
    fs.unlinkSync(tmp);
    out.sweep = res;
    printSweep(res);
  }
  const json = opt('json', null);
  if (json) fs.writeFileSync(json, JSON.stringify(out, null, 1) + '\n');
}

if (process.argv.includes('--child')) {
  const real = balls();
  process.on('message', (job) => process.send(runOne(job, real)));
} else if (require.main === module) main();

module.exports = { LEVERS, runOne, race, tappers, liners, withLever };
