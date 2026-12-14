// The capped on-the-run cost, fitted (R2.3f4; docs/overhaul/phase2-r23.md section 2, state.md 216). It changes no file under js/:
// it plays every 2024-2026 ball in play in audit-cache-v2 (Denver's home games out) through tools/replay.js's field part (each
// ball with its batter's side, average fielders, bases empty, no carry draws, common random numbers: each ball's play from its
// own generator) at each point of a grid of BALL.onRun x BALL.onRunCap (BALL.onRunFree held), and reads, in the same run:
//   - the center tappers under 70 mph (tools/infield.js --part=tappers's cut: under 10 degrees, within 15 degrees of
//     straightaway): hits per ball, real and engine (bar: real .089 +- .03);
//   - the soft grounders' part of the in-park hits gap (under 90 mph, under 10 degrees; tools/replay.js's groupGaps; bar +-.003);
//   - the hard grounders' part, and the other slow rollers under 70 mph (pulled, opposite), as side effects.
// Infield hits a team-game (the third bar) need a season: tools/infieldhits.js --seed=S --lever=onRunAt:K+onRunCapAt:C.
// Usage: node tools/onrunfit.js --cache=V2 [--onrun=0.036,0.05] [--cap=4,8,1000] [--procs=4] [--json=FILE]
//        (--points=K:C,K:C instead of the grid)
'use strict';
const fs = require('fs');
const os = require('os');
const path = require('path');
const { fork } = require('child_process');
const { loadCore } = require('./lib/load');
const R = require('./replay');

const TB = { single: 1, double: 2, triple: 3, home_run: 4 }, CODE_TB = { '1B': 1, '2B': 2, '3B': 3, HR: 4 };
const ROLL = ['opposite', 'center', 'pulled'];

// One point: every ball once with common random numbers.
function runPoint(job, real) {
  const B3 = loadCore();
  B3.tune.BALL.live = 1;
  if (job.k !== null) B3.tune.BALL.onRun = job.k;
  if (job.c !== null) B3.tune.BALL.onRunCap = job.c;
  const roll = ROLL.map(() => ({ n: 0, rh: 0, eh: 0 }));
  const F = R.field(B3, real, 1, { side: 'batter', crn: true, onPlay: (b, play) => {
    if (!(b.ev < 70 && b.la < 10)) return;
    const ps = b.stand === 'L' ? b.sp : -b.sp, x = roll[ps < -15 ? 0 : ps < 15 ? 1 : 2];
    x.n++; x.rh += TB[b.res] ? 1 : 0; x.eh += CODE_TB[play.code] ? 1 : 0;
  } });
  const gg = R.groupGaps(F), ip = R.inPark(F.t);
  return { job: job, onRun: B3.tune.BALL.onRun, cap: B3.tune.BALL.onRunCap, free: B3.tune.BALL.onRunFree,
    roll: roll, soft: gg[0].dh, hard: gg[1].dh, all: ip.eh - ip.rh, softName: gg[0].name };
}

const r3 = (x) => x.toFixed(3), s4 = (x) => (x >= 0 ? '+' : '') + x.toFixed(4);

function print(res) {
  const base = res.find((x) => x.job.base);
  console.log('Real center tappers under 70 mph: ' + base.roll[1].n + ' balls, hits ' + r3(base.roll[1].rh / base.roll[1].n) +
    '; pulled ' + r3(base.roll[2].rh / base.roll[2].n) + ', opposite ' + r3(base.roll[0].rh / base.roll[0].n) + ' (real)');
  console.log('onRun (s/ft)  cap (ft)  max cost (s) | center tappers <70  pulled <70  opposite <70 | soft gb gap  hard gb gap  all in-park gap | bars');
  for (const x of res) {
    const t = x.roll[1].eh / x.roll[1].n, ok1 = Math.abs(t - 0.089) <= 0.03, ok2 = Math.abs(x.soft) <= 0.003;
    console.log('  ' + String(x.onRun).padEnd(11) + String(x.cap).padStart(6) + (x.cap >= 1000 ? '      -     ' : (x.onRun * x.cap).toFixed(2).padStart(10) + '  ') + ' | ' +
      r3(t).padStart(12) + r3(x.roll[2].eh / x.roll[2].n).padStart(13) + r3(x.roll[0].eh / x.roll[0].n).padStart(13) + '   | ' +
      s4(x.soft).padStart(10) + s4(x.hard).padStart(13) + s4(x.all).padStart(14) + '    | ' + (ok1 ? 'T' : '.') + (ok2 ? 'S' : '.') + (x.job.base ? '  (base)' : ''));
  }
}

async function main() {
  const argv = process.argv.slice(2);
  const opt = (k, d) => { const x = argv.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
  const dir = opt('cache', null);
  if (!dir) { console.log('usage: node tools/onrunfit.js --cache=V2 [--onrun=..] [--cap=..] [--points=K:C,..] [--procs=4] [--json=FILE]'); process.exit(1); }
  const real = await R.readCache(dir, { years: [2024, 2025, 2026], skipPark: ['COL'] });
  console.log('Real balls in play: ' + real.length + ' (audit-cache-v2, 2024-2026, without Denver\'s home games); each with its batter\'s side');
  const jobs = [{ base: true, k: null, c: null }];
  const pts = opt('points', null);
  if (pts) for (const p of pts.split(',')) jobs.push({ k: +p.split(':')[0], c: +p.split(':')[1] });
  else for (const k of opt('onrun', '0.036').split(',')) for (const c of opt('cap', '1000').split(',')) jobs.push({ k: +k, c: +c });
  const tmp = path.join(os.tmpdir(), 'onrunfit-balls-' + process.pid + '.json');
  fs.writeFileSync(tmp, JSON.stringify(real));
  const procs = Math.min(+opt('procs', String(Math.max(1, os.cpus().length))), jobs.length);
  const res = [];
  await new Promise((done) => {
    let next = 0, live = procs;
    for (let p = 0; p < procs; p++) {
      const ch = fork(__filename, ['--child'], { env: Object.assign({}, process.env, { ONRUNFIT_BALLS: tmp }) });
      const give = () => { if (next < jobs.length) ch.send(jobs[next++]); else { ch.kill(); if (--live === 0) done(); } };
      ch.on('message', (m) => { res.push(m); process.stderr.write('  done ' + (m.job.base ? 'base' : m.job.k + ':' + m.job.c) + '\n'); give(); });
      give();
    }
  });
  fs.unlinkSync(tmp);
  res.sort((a, b) => (b.job.base ? 1 : 0) - (a.job.base ? 1 : 0) || a.onRun - b.onRun || a.cap - b.cap);
  print(res);
  const json = opt('json', null);
  if (json) fs.writeFileSync(json, JSON.stringify({ balls: real.length, built: new Date().toISOString().slice(0, 10), points: res }, null, 1) + '\n');
}

if (process.argv.includes('--child')) {
  const real = JSON.parse(fs.readFileSync(process.env.ONRUNFIT_BALLS, 'utf8'));
  process.on('message', (job) => process.send(runPoint(job, real)));
} else if (require.main === module) main();

module.exports = { runPoint };
