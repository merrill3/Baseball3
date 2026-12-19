'use strict';
// R2.3b2 (phase2-r23.md 6.3 item 1s; state.md 349, 353; report 350): plays points, each as engine.js on the given seeds. Usage:
//   node tools/lib/audit/r23b2/sweep.js run NAME[,NAME...] [--seeds=25,26,27,28,29,30] [--jobs=4]
// NAME = 'head' or a point: a+b+c plays the files a, b, c of tweaks/ together (set.js, B3_TWEAK; B3B2_SET = the names). A point's
// results land in out/runs/NAME-sSEED.json (the appearances and the season's line); existing files are kept (delete to re-run).
// Nothing in js/ or tune.js changes. Seeds 25-30 are READ ONLY (fix (f)): no lever is fitted on them; b1's seeds 1-3 are run beside.
const fs = require('fs');
const path = require('path');
const { spawn } = require('child_process');
const OUT = path.join(__dirname, 'out', 'runs');
function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }

function runOne(name, seed) {
  return new Promise((res, rej) => {
    const f = path.join(OUT, name + '-s' + seed + '.json');
    if (fs.existsSync(f)) return res(f);
    const env = Object.assign({}, process.env);
    if (name !== 'head') { env.B3_TWEAK = path.join(__dirname, 'tweaks', 'set.js'); env.B3B2_SET = name.split('+').join(','); }
    else { delete env.B3_TWEAK; delete env.B3B2_SET; }
    const p = spawn(process.execPath, [path.join(__dirname, 'engine.js'), '--seed=' + seed, '--json=' + f], { env, stdio: ['ignore', 'pipe', 'inherit'] });
    let o = ''; p.stdout.on('data', (d) => { o += d; });
    p.on('close', (c) => (c === 0 ? (console.log(name + ' s' + seed + ' ' + o.trim().slice(0, 200)), res(f)) : rej(new Error(name + ' s' + seed + ' exit ' + c))));
  });
}

async function main() {
  const mode = process.argv[2];
  if (mode !== 'run') throw new Error('usage: sweep.js run NAMES [--seeds=..] [--jobs=4]');
  fs.mkdirSync(OUT, { recursive: true });
  const names = process.argv[3].split(',');
  const seeds = arg('seeds', '25,26,27,28,29,30').split(',');
  const q = [];
  for (const n of names) for (const s of seeds) q.push([n, s]);
  const work = async () => { while (q.length) { const [n, s] = q.shift(); await runOne(n, s); } };
  await Promise.all(Array.from({ length: Number(arg('jobs', '4')) }, work));
}
main().catch((e) => { console.error(e); process.exit(1); });
