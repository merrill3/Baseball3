// The fielders on real balls (R2.3c4; docs/overhaul/phase2-r23.md section 2, state.md 206): every 2024-2026 ball in play
// in audit-cache-v2 through the engine's fielding (B3.ball.inPlay, as tools/replay.js's field part: average fielders,
// bases empty, a right-handed batter, a left-handed batter's ball mirrored, no carry draws), and the fielding constants
// BALL.reach, glove, catchAt and bounceFric that bring its hits and total bases on balls kept in the park to Statcast's.
// It proposes constants; it changes no file under js/.
// Usage: node tools/fieldfit.js --cache=V2 [--sample=80000] [--evals=90] [--polish=40] [--procs=4] [--json=FILE]
//        [--at=reach,glove,catchAt,bounceFric] [--obj=cells|level] [--quick]
//   --at: only evaluate these constants (no search) and print the tables. --quick: a small run for a smoke test.
// The balls (the plan): every ball in play of 2024-2026, as replay.js's readCache keeps them (not bunts; exit speed, launch
//   angle and hit coordinates present), Denver's home games (home_team COL) left out. Every fifth game (game_pk % 5 == 0) is
//   held out of the fit and reported on its own (Claude's default, as tools/flightfit.js).
// Kept in the park: a ball that isn't a home run, on each side apart (the real ball by its event, the engine's by its play),
//   so the home runs (the flight's, R2.3c) stay out of the fielders' score (state.md 204's clarified bar).
// The objective: over replay.js's exit speed x launch angle cells with 50+ real balls kept in the park, each cell weighted
//   equally, the mean of (engine - real hits per in-park ball)^2 + (engine - real total bases per in-park ball)^2; its square
//   root is reported as the cell rms (Claude's defaults: hits and total bases weighted alike).
// Each ball's play draws from its own generator (seeded by the ball's index), so every evaluation sees the same random
//   numbers (common random numbers) and the search isn't chasing noise. replay.js's own field part (one generator for all)
//   gives the shipping numbers.
// Search: Nelder-Mead on a sample of the train balls, then a polish on every train ball (Claude's defaults).
'use strict';
const fs = require('fs');
const path = require('path');
const os = require('os');
const { fork } = require('child_process');
const { loadCore } = require('./lib/load');
const { averagePair } = require('./lib/testteams');
const cache = require('./lib/audit/cache');
const { ballOf, cellOf } = require('./replay');

const KEYS = ['reach', 'glove', 'catchAt', 'bounceFric'];
const STEP = { reach: 0.6, glove: 0.5, catchAt: 0.03, bounceFric: 0.15 };
const LOW = { reach: 5, glove: 2, catchAt: -0.3, bounceFric: 0 };
const ROUND = { reach: 10, glove: 10, catchAt: 1000, bounceFric: 100 }; // as tune.js holds them
const NC = 6 * 10, MIN_N = 50;
const TB = { single: 1, double: 2, triple: 3, home_run: 4 };
const CODE_TB = { '1B': 1, '2B': 2, '3B': 3, HR: 4 };
const COLS = ['game_pk', 'game_date', 'home_team', 'description', 'bunt', 'events', 'stand', 'launch_speed', 'launch_angle', 'hc_x', 'hc_y', 'hit_distance_sc'];

// The balls, as flat numbers: [ev, la, sp (right-handed view), real total bases 0-4, held 0/1, cell].
async function readBalls(dir, years, skip) {
  const out = [];
  await cache.each(dir, (r) => {
    if (r.description !== 'hit_into_play' || r.bunt || /bunt/.test(r.events || '')) return;
    if (r.launch_speed === null || r.launch_angle === null || r.hc_x === null) return;
    if (!years.includes(Number(String(r.game_date).slice(0, 4))) || skip.includes(r.home_team)) return;
    const b = ballOf(r.launch_speed, r.launch_angle, r.hc_x, r.hc_y, r.stand, r.events, r.hit_distance_sc);
    const [i, j] = cellOf(b.ev, b.la);
    out.push([b.ev, b.la, b.stand === 'L' ? -b.sp : b.sp, TB[b.res] || 0, r.game_pk % 5 === 0 ? 1 : 0, i * 10 + j]);
  }, { years: years, cols: COLS });
  return out;
}

// Each ball through B3.ball.inPlay once, with the constants P; per cell [n, real in-park n, real hits, real TB,
// engine in-park n, engine hits, engine TB] (in-park hits and TB only), plus the totals in the last slot.
function makeEval(B3) {
  const g = B3.game.create(Object.assign(averagePair(), { type: 'regular', rng: B3.rng.create('fieldfit') }));
  let d = g.pending;
  while (!(d.kind === 'swing' && B3.pitch.who(g).bats === 'R')) d = B3.game.answer(g, d.kind === 'swing' ? { swing: false } : B3.manager.cpu[d.kind](d, g));
  return function (balls, P, ids) {
    Object.assign(B3.tune.BALL, P);
    const acc = new Float64Array((NC + 1) * 7);
    for (let k = 0; k < balls.length; k++) {
      const b = balls[k];
      g.bases = [null, null, null]; g.outs = 0;
      g.rng = B3.rng.create('ff:' + ids[k]);
      const play = B3.ball.inPlay(g, { ev: b[0], la: b[1], sp: b[2], pull: -b[2], spinZ: 0, airZ: 0 }, null);
      if (play.foul) continue;
      const e = CODE_TB[play.code] || 0, r = b[3];
      for (const o of [b[5] * 7, NC * 7]) {
        acc[o]++;
        if (r < 4) { acc[o + 1]++; acc[o + 2] += r ? 1 : 0; acc[o + 3] += r; }
        if (e < 4) { acc[o + 4]++; acc[o + 5] += e ? 1 : 0; acc[o + 6] += e; }
      }
    }
    return Array.from(acc);
  };
}

function score(acc) {
  let s = 0, m = 0;
  for (let c = 0; c < NC; c++) {
    const o = c * 7;
    if (acc[o + 1] < MIN_N || acc[o + 4] < 1) continue;
    const dh = acc[o + 5] / acc[o + 4] - acc[o + 2] / acc[o + 1], dt = acc[o + 6] / acc[o + 4] - acc[o + 3] / acc[o + 1];
    s += dh * dh + dt * dt; m++;
  }
  const o = NC * 7;
  return { rms: Math.sqrt(s / m), cells: m, n: acc[o],
    real: { h: acc[o + 2] / acc[o + 1], tb: acc[o + 3] / acc[o + 1], n: acc[o + 1] },
    eng: { h: acc[o + 5] / acc[o + 4], tb: acc[o + 6] / acc[o + 4], n: acc[o + 4] } };
}

// ---- Workers: each holds a slice of the balls and evaluates it on request.
if (process.argv[2] === '--worker') {
  const B3 = loadCore();
  B3.tune.BALL.live = 1; // as replay.js
  const ev = makeEval(B3);
  let sets = {};
  process.on('message', (m) => {
    if (m.load) { sets = JSON.parse(fs.readFileSync(m.load, 'utf8')); process.send({ ok: 1 }); return; }
    const s = sets[m.set];
    process.send({ acc: ev(s.balls, m.P, s.ids) });
  });
  return;
}

function pool(procs, slices) {
  const kids = [];
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'fieldfit-'));
  return {
    async start() {
      for (let w = 0; w < procs; w++) {
        const f = path.join(tmp, 'w' + w + '.json');
        const mine = {};
        for (const name in slices) {
          const sel = slices[name].filter((_, k) => k % procs === w);
          mine[name] = { balls: sel.map((x) => x.b), ids: sel.map((x) => x.id) };
        }
        fs.writeFileSync(f, JSON.stringify(mine));
        const c = fork(__filename, ['--worker']);
        kids.push(c);
        await new Promise((res) => { c.once('message', res); c.send({ load: f }); });
      }
    },
    async run(set, P) {
      const parts = await Promise.all(kids.map((c) => new Promise((res) => { c.once('message', (m) => res(m.acc)); c.send({ set: set, P: P }); })));
      const acc = parts[0].slice();
      for (let p = 1; p < parts.length; p++) for (let i = 0; i < acc.length; i++) acc[i] += parts[p][i];
      return acc;
    },
    stop() { kids.forEach((c) => c.kill()); fs.rmSync(tmp, { recursive: true, force: true }); }
  };
}

const toP = (x) => Object.fromEntries(KEYS.map((k, i) => [k, Math.max(LOW[k], x[i])]));
const rounded = (P) => Object.fromEntries(KEYS.map((k) => [k, Math.round(P[k] * ROUND[k]) / ROUND[k]]));

async function nelder(f, x0, maxEvals, say) {
  const n = x0.length;
  let simplex = [x0.slice()];
  for (let i = 0; i < n; i++) { const x = x0.slice(); x[i] += STEP[KEYS[i]]; simplex.push(x); }
  let vals = [];
  for (const x of simplex) vals.push(await f(x));
  let evals = n + 1;
  while (evals < maxEvals) {
    const ord = vals.map((v, i) => i).sort((a, b) => vals[a] - vals[b]);
    simplex = ord.map((i) => simplex[i]); vals = ord.map((i) => vals[i]);
    const spread = Math.max(...KEYS.map((k, i) => Math.abs(simplex[n][i] - simplex[0][i]) / STEP[k]));
    if (spread < 0.02) break;
    const c = new Array(n).fill(0);
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) c[j] += simplex[i][j] / n;
    const at = (t) => c.map((cj, j) => cj + t * (simplex[n][j] - cj));
    const xr = at(-1), fr = await f(xr); evals++;
    if (fr < vals[0]) {
      const xe = at(-2), fe = await f(xe); evals++;
      if (fe < fr) { simplex[n] = xe; vals[n] = fe; } else { simplex[n] = xr; vals[n] = fr; }
    } else if (fr < vals[n - 1]) { simplex[n] = xr; vals[n] = fr; }
    else {
      const xc = fr < vals[n] ? at(-0.5) : at(0.5), fc = await f(xc); evals++;
      if (fc < Math.min(fr, vals[n])) { simplex[n] = xc; vals[n] = fc; }
      else {
        for (let i = 1; i <= n; i++) { simplex[i] = simplex[i].map((x, j) => simplex[0][j] + 0.5 * (x - simplex[0][j])); vals[i] = await f(simplex[i]); evals++; }
      }
    }
    if (evals % 10 < 2) say('  evals ' + evals + ': best ' + vals[0].toFixed(5) + ' at ' + JSON.stringify(toP(simplex[0])));
  }
  const best = vals.indexOf(Math.min(...vals));
  return { x: simplex[best], v: vals[best], evals: evals };
}

function table(acc, title) {
  const lines = [title + ': in-park hits per ball real/engine (top), total bases real/engine (below); rows exit speed from 0, 80, 90, 95, 100, 105 mph, columns launch angle from -90, -10, 0, 10, 20, 25, 30, 35, 40, 50'];
  const f3 = (x) => (Number.isFinite(x) ? x.toFixed(3).replace(/^0/, '') : '  - ');
  for (let i = 0; i < 6; i++) {
    const h = [], t = [];
    for (let j = 0; j < 10; j++) {
      const o = (i * 10 + j) * 7;
      h.push(f3(acc[o + 2] / acc[o + 1]) + '/' + f3(acc[o + 5] / acc[o + 4]));
      t.push(f3(acc[o + 3] / acc[o + 1]) + '/' + f3(acc[o + 6] / acc[o + 4]));
    }
    lines.push(String([0, 80, 90, 95, 100, 105][i]).padStart(5) + ' ' + h.join(' '));
    lines.push('      ' + t.join(' '));
  }
  return lines.join('\n');
}

async function main() {
  const argv = process.argv.slice(2);
  const opt = (k, d) => { const x = argv.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
  const quick = argv.includes('--quick');
  const dir = opt('cache', null);
  if (!dir) { console.log('usage: node tools/fieldfit.js --cache=V2 [--sample=80000] [--evals=90] [--polish=40] [--procs=4] [--json=FILE] [--at=a,b,c,d] [--quick]'); process.exit(1); }
  const say = (s) => console.log(s);
  const B3 = loadCore();
  const P0 = Object.fromEntries(KEYS.map((k) => [k, B3.tune.BALL[k]]));
  let balls = await readBalls(dir, [2024, 2025, 2026], ['COL']);
  if (quick) balls = balls.filter((_, k) => k % 40 === 0);
  const all = balls.map((b, k) => ({ b: b, id: k }));
  const train = all.filter((x) => !x.b[4]), held = all.filter((x) => x.b[4]);
  const sampleN = Math.min(train.length, +opt('sample', quick ? 3000 : 80000));
  const every = train.length / sampleN;
  const sample = []; for (let k = 0; k < sampleN; k++) sample.push(train[Math.floor(k * every)]);
  say('balls in play ' + all.length + ' (train ' + train.length + ', held out ' + held.length + ', search sample ' + sample.length + '); today ' + JSON.stringify(P0));
  const W = pool(+opt('procs', quick ? 2 : 4), { sample: sample, train: train, held: held });
  await W.start();
  const at = opt('at', null);
  const out = { start: P0 };
  const report = async (P, label) => {
    const tr = await W.run('train', P), he = await W.run('held', P);
    const st = score(tr), sh = score(he);
    say(label + ' ' + JSON.stringify(P) + ': train cell rms ' + st.rms.toFixed(4) + ' (' + st.cells + ' cells), in-park hits ' +
      st.eng.h.toFixed(4) + ' [' + st.real.h.toFixed(4) + '], TB ' + st.eng.tb.toFixed(4) + ' [' + st.real.tb.toFixed(4) + ']; held out rms ' +
      sh.rms.toFixed(4) + ', hits ' + sh.eng.h.toFixed(4) + ' [' + sh.real.h.toFixed(4) + '], TB ' + sh.eng.tb.toFixed(4) + ' [' + sh.real.tb.toFixed(4) + ']');
    return { P: P, train: st, held: sh, trainAcc: tr, heldAcc: he };
  };
  if (at) {
    const v = at.split(',').map(Number);
    const r = await report(toP(v), 'at');
    say(table(r.trainAcc.map((x, i) => x + r.heldAcc[i]), 'all balls'));
    W.stop(); return;
  }
  out.before = await report(P0, 'before');
  // --obj=level (information, not the plan's objective): the overall in-park hits and TB gaps alone, to see whether these
  // four constants can reach the level at all.
  const level = opt('obj', 'cells') === 'level';
  const f = (set) => async (x) => { const s = score(await W.run(set, toP(x))); return level ? (s.eng.h - s.real.h) ** 2 + (s.eng.tb - s.real.tb) ** 2 : s.rms ** 2; };
  const x0 = KEYS.map((k) => P0[k]);
  say('stage 1: Nelder-Mead on the sample');
  const r1 = await nelder(f('sample'), x0, +opt('evals', quick ? 20 : 90), say);
  say('stage 1 best ' + JSON.stringify(toP(r1.x)) + ' objective^0.5 ' + Math.sqrt(r1.v).toFixed(4) + ' (' + r1.evals + ' evals)');
  say('stage 2: polish on every train ball');
  const r2 = await nelder(f('train'), r1.x, +opt('polish', quick ? 10 : 40), say);
  say('stage 2 best ' + JSON.stringify(toP(r2.x)) + ' objective^0.5 ' + Math.sqrt(r2.v).toFixed(4) + ' (' + r2.evals + ' evals)');
  out.fit = toP(r2.x);
  out.after = await report(rounded(out.fit), 'after (rounded)');
  say(table(out.before.trainAcc.map((x, i) => x + out.before.heldAcc[i]), 'before, all balls'));
  say(table(out.after.trainAcc.map((x, i) => x + out.after.heldAcc[i]), 'after, all balls'));
  out.rule = { cells: 'replay.js EVB x LAB', minN: MIN_N, held: 'game_pk % 5 == 0', sample: sample.length, evals: [r1.evals, r2.evals], balls: { all: all.length, train: train.length, held: held.length } };
  const json = opt('json', null);
  if (json) {
    const strip = (r) => ({ P: r.P, train: r.train, held: r.held });
    fs.writeFileSync(json, JSON.stringify(Object.assign({}, out, { before: strip(out.before), after: strip(out.after) }), null, 1) + '\n');
  }
  W.stop();
}

if (require.main === module) main();
module.exports = { readBalls, makeEval, score, KEYS };
