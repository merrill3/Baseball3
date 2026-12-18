// A mishit slows the batter out of the box, fitted (R2.3f5; docs/overhaul/phase2-r23.md section 2, the owner's idea in state.md
// 219b). It changes no file under js/: it plays every 2024-2026 ball in play in audit-cache-v2 (Denver's home games out) through
// tools/replay.js's field part (each ball with its batter's side, average fielders, bases empty, no carry draws, common random
// numbers) at each size of BALL.mishitBox, and reads in the same run:
//   - the center tappers under 70 mph (tools/infield.js --part=tappers's cut): hits per ball, real and engine (bar .089 +- .03);
//   - the soft grounders' part of the in-park hits gap (tools/replay.js's groupGaps; bar +-.003), the other groups' parts;
//   - the other slow rollers under 70 mph (pulled, opposite) and the 70-90 mph grounders by spray, as side effects.
// A replayed ball has no swing, so its mishit loss is mapped from its exit speed (B3.ball.mishitOf: 1 - ev / BALL.mishitTop).
// It also prints the real ground balls' mean mapped loss (the value BALL.mishitMid takes, so the average grounder keeps
// BALL.batterBox). Infield hits a team-game (the third bar) need a season: tools/infieldhits.js --seed=S --lever=mishitAt:K.
// Usage: node tools/mishitfit.js --cache=V2 [--box=0.5,1,1.5] [--pow=1,2] [--mid=M] [--procs=4] [--json=FILE]
'use strict';
const fs = require('fs');
const os = require('os');
const path = require('path');
const { fork } = require('child_process');
const { loadCore } = require('./lib/load');
const R = require('./replay');

const TB = { single: 1, double: 2, triple: 3, home_run: 4 }, CODE_TB = { '1B': 1, '2B': 2, '3B': 3, HR: 4 };
const ROLL = ['opposite', 'center', 'pulled'], BANDS = ['<70', '70-80', '80-90'];

// The real ground balls' (under 10 degrees) mean mapped loss at BALL.mishitTop.
function realMid(B3, real) {
  let n = 0, s = 0;
  for (const b of real) if (b.la < 10) { n++; s += B3.ball.mishitOf({ ev: b.ev }); }
  return s / n;
}

// One point: every ball once with common random numbers.
function runPoint(job, real) {
  const B3 = loadCore();
  B3.tune.BALL.live = 1;
  if (job.mid !== null) B3.tune.BALL.mishitMid = job.mid;
  if (job.k !== null) B3.tune.BALL.mishitBox = job.k;
  const cells = BANDS.map(() => ROLL.map(() => ({ n: 0, rh: 0, eh: 0 })));
  // --pow=P (a shape tried, not shipped): the loss as mid x m^P / (the real ground balls' mean m^P), so the average grounder
  // still keeps batterBox and the worst mishits carry more of the delay.
  let mis = null;
  if (job.pow && job.pow !== 1) {
    let n = 0, s = 0;
    for (const b of real) if (b.la < 10) { n++; s += Math.pow(B3.ball.mishitOf({ ev: b.ev }), job.pow); }
    const norm = B3.tune.BALL.mishitMid / (s / n);
    mis = (b) => norm * Math.pow(B3.ball.mishitOf({ ev: b.ev }), job.pow);
  }
  const F = R.field(B3, real, 1, { side: 'batter', crn: true, mis: mis, onPlay: (b, play) => {
    if (!(b.ev < 90 && b.la < 10)) return;
    const ps = b.stand === 'L' ? b.sp : -b.sp, x = cells[b.ev < 70 ? 0 : b.ev < 80 ? 1 : 2][ps < -15 ? 0 : ps < 15 ? 1 : 2];
    x.n++; x.rh += TB[b.res] ? 1 : 0; x.eh += CODE_TB[play.code] ? 1 : 0;
  } });
  const gg = R.groupGaps(F), ip = R.inPark(F.t);
  return { job: job, pow: job.pow || 1, box: B3.tune.BALL.mishitBox, mid: B3.tune.BALL.mishitMid, top: B3.tune.BALL.mishitTop,
    cells: cells, gaps: gg.map((x) => ({ name: x.name, dh: x.dh, dtb: x.dtb })), soft: gg[0].dh, all: ip.eh - ip.rh, allTB: ip.etb - ip.rtb };
}

const r3 = (x) => x.toFixed(3), s4 = (x) => (x >= 0 ? '+' : '') + x.toFixed(4);

function print(res) {
  const base = res.find((x) => x.job.base);
  const c = base.cells;
  console.log('Real grounders under 90 mph, hits per ball (rows exit speed; opposite / center / pulled): ' +
    BANDS.map((b, i) => b + ' ' + c[i].map((x) => r3(x.rh / x.n)).join(' / ')).join('; '));
  console.log('mishitBox (s)  mid | tappers  pull<70 opp<70 | 70-80 opp/ctr/pull   80-90 opp/ctr/pull | soft gb  hard gb  liners  all hits / TB | bars');
  for (const x of res) {
    const t = x.cells[0][1].eh / x.cells[0][1].n, ok1 = Math.abs(t - 0.089) <= 0.03, ok2 = Math.abs(x.soft) <= 0.003;
    const row = (i) => x.cells[i].map((y) => r3(y.eh / y.n)).join('/');
    console.log('  ' + (x.pow !== 1 ? 'p' + x.pow + ' ' : '') + String(x.box).padEnd(x.pow !== 1 ? 9 - String(x.pow).length : 12) + r3(x.mid).padStart(5) + ' | ' + r3(t).padStart(6) + r3(x.cells[0][2].eh / x.cells[0][2].n).padStart(8) +
      r3(x.cells[0][0].eh / x.cells[0][0].n).padStart(7) + ' | ' + row(1).padStart(18) + '  ' + row(2).padStart(18) + '  | ' +
      s4(x.soft) + ' ' + s4(x.gaps[1].dh) + ' ' + s4(x.gaps[2].dh) + '  ' + s4(x.all) + ' / ' + s4(x.allTB) + ' | ' + (ok1 ? 'T' : '.') + (ok2 ? 'S' : '.') + (x.job.base ? '  (base)' : ''));
  }
}

async function main() {
  const argv = process.argv.slice(2);
  const opt = (k, d) => { const x = argv.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
  const dir = opt('cache', null);
  if (!dir) { console.log('usage: node tools/mishitfit.js --cache=V2 [--box=0.5,1] [--mid=M] [--procs=4] [--json=FILE]'); process.exit(1); }
  const real = await R.readCache(dir, { years: [2024, 2025, 2026], skipPark: ['COL'] });
  const B3 = loadCore();
  const mid = opt('mid', null) !== null ? +opt('mid') : realMid(B3, real);
  console.log('Real balls in play: ' + real.length + ' (audit-cache-v2, 2024-2026, without Denver\'s home games); each with its batter\'s side');
  console.log('Real ground balls\' mean mapped mishit loss at BALL.mishitTop ' + B3.tune.BALL.mishitTop + ': ' + realMid(B3, real).toFixed(4) + ' (mid used ' + mid.toFixed(4) + ')');
  const jobs = [{ base: true, k: null, mid: null }];
  for (const p of opt('pow', '1').split(',')) for (const k of opt('box', '0.5,1').split(',')) jobs.push({ k: +k, mid: mid, pow: +p });
  const tmp = path.join(os.tmpdir(), 'mishitfit-balls-' + process.pid + '.json');
  fs.writeFileSync(tmp, JSON.stringify(real));
  const procs = Math.min(+opt('procs', String(Math.max(1, os.cpus().length))), jobs.length);
  const res = [];
  await new Promise((done) => {
    let next = 0, live = procs;
    for (let p = 0; p < procs; p++) {
      const ch = fork(__filename, ['--child'], { env: Object.assign({}, process.env, { MISHITFIT_BALLS: tmp }) });
      const give = () => { if (next < jobs.length) ch.send(jobs[next++]); else { ch.kill(); if (--live === 0) done(); } };
      ch.on('message', (m) => { res.push(m); process.stderr.write('  done ' + (m.job.base ? 'base' : m.job.k) + '\n'); give(); });
      give();
    }
  });
  fs.unlinkSync(tmp);
  res.sort((a, b) => (b.job.base ? 1 : 0) - (a.job.base ? 1 : 0) || a.pow - b.pow || a.box - b.box);
  print(res);
  const json = opt('json', null);
  if (json) fs.writeFileSync(json, JSON.stringify({ balls: real.length, built: new Date().toISOString().slice(0, 10), points: res }, null, 1) + '\n');
}

if (process.argv.includes('--child')) {
  const real = JSON.parse(fs.readFileSync(process.env.MISHITFIT_BALLS, 'utf8'));
  process.on('message', (job) => process.send(runPoint(job, real)));
} else if (require.main === module) main();

module.exports = { runPoint, realMid };
