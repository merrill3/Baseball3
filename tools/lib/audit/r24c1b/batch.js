// R2.4c1b: runs a list of jobs, up to P at once (fork.md 9). A job is 'season ARM SEED' (run.js; then runledger.js against cache v2;
// c1's measure.js raw read; balls.js's compact read with MLB's tercile cuts; kept as out/arms/<ARM>/s<SEED>.{line,ledger,raw,balls}.json
// and the contacts side file outside the repo for part B's fit; the season's pitch files are then deleted) or 'speed ARM SEED'
// (speed.js, 1,000 games a Speed). A job whose outputs exist is skipped, so a stopped batch can be re-run.
//   node batch.js P JOBFILE   (one job a line)
'use strict';
const fs = require('fs'), path = require('path'), cp = require('child_process'), zlib = require('zlib');
const ROOT = path.resolve(__dirname, '../../../..');
const MLB = process.env.C1B_MLB || path.join(process.env.HOME, 'b3-audit/cache');
const WORK = process.env.C1B_WORK || '/root/c1b/work';
const KEEP = process.env.C1B_KEEP || '/root/c1b/keep';
const OUT = path.join(__dirname, 'out/arms');
const [P, jobFile] = process.argv.slice(2);
const jobs = fs.readFileSync(jobFile, 'utf8').split('\n').map((s) => s.trim()).filter((s) => s && !s.startsWith('#')).map((s) => s.split(/\s+/));
const sh = (cmd) => new Promise((res, rej) => cp.exec(cmd, { cwd: ROOT, maxBuffer: 1 << 26 }, (e, so, se) => (e ? rej(new Error(cmd + '\n' + se)) : res(so))));
const safe = (arm) => arm.replace(/[^A-Za-z0-9@.,+_-]/g, '_');
async function season(arm, seed) {
  const dir = path.join(OUT, safe(arm)), base = path.join(dir, 's' + seed);
  if (fs.existsSync(base + '.balls.json.gz')) return 'skip';
  fs.mkdirSync(dir, { recursive: true });
  const w = path.join(WORK, safe(arm) + '-' + seed);
  fs.rmSync(w, { recursive: true, force: true });
  await sh(`node tools/lib/audit/r24c1b/run.js '${arm}' ${seed} ${w}`);
  await sh(`node tools/runledger.js --mlb=${MLB} --engine=${w} --json=${base}.ledger.json`);
  const c1 = require('../r24c1/measure'), bl = require('./balls');
  const ter = JSON.parse(fs.readFileSync(path.join(__dirname, 'out', 'mlb-ter.json'), 'utf8')).ter;
  const R = await c1.readCache(w);
  const B = await bl.compact(w, ter);
  fs.copyFileSync(path.join(w, 'line.json'), base + '.line.json');
  fs.writeFileSync(base + '.raw.json.gz', zlib.gzipSync(JSON.stringify(R)));
  fs.mkdirSync(path.join(KEEP, safe(arm)), { recursive: true });
  fs.copyFileSync(path.join(w, 'contacts-2027.tsv.gz'), path.join(KEEP, safe(arm), 's' + seed + '.contacts.tsv.gz'));
  fs.copyFileSync(path.join(w, 'balls-2027.tsv.gz'), path.join(KEEP, safe(arm), 's' + seed + '.balls.tsv.gz'));
  fs.writeFileSync(base + '.balls.json.gz', zlib.gzipSync(JSON.stringify(B)));
  fs.rmSync(w, { recursive: true, force: true });
  return 'done';
}
async function speed(arm, seed) {
  const dir = path.join(OUT, safe(arm)), f = path.join(dir, 'speed-s' + seed + '.json');
  if (fs.existsSync(f)) return 'skip';
  fs.mkdirSync(dir, { recursive: true });
  await sh(`node tools/lib/audit/r24c1b/speed.js '${arm}' ${seed} 1000 ${f}`);
  return 'done';
}
(async () => {
  let i = 0; const t0 = Date.now();
  const worker = async () => {
    while (i < jobs.length) {
      const [kind, arm, seed] = jobs[i++];
      const t = Date.now();
      try { const r = await (kind === 'season' ? season(arm, seed) : speed(arm, seed)); console.log(kind, arm, seed, r, ((Date.now() - t) / 1000).toFixed(0) + 's', 'elapsed', ((Date.now() - t0) / 60000).toFixed(1) + 'min'); } catch (e) { console.log('FAIL', kind, arm, seed, e.message.slice(0, 800)); }
    }
  };
  await Promise.all(Array.from({ length: +P }, worker));
  console.log('batch done', ((Date.now() - t0) / 60000).toFixed(1) + 'min');
})();
