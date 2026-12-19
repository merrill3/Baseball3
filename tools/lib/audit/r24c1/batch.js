// R2.4c1: runs a list of jobs, up to P at once (fork.md section 6). A job is 'season ARM SEED' (run.js, then runledger.js against
// cache v2, then measure.js's raw read, kept as out/arms/<ARM>/s<SEED>.{line,ledger,raw}.json; the season's pitch files are then
// deleted) or 'speed ARM SEED' (speed.js, 1,000 games a Speed, out/arms/<ARM>/speed-s<SEED>.json). A job whose outputs exist is
// skipped, so a stopped batch can be re-run.   node batch.js P JOBFILE   (one job a line)
'use strict';
const fs = require('fs'), path = require('path'), cp = require('child_process'), zlib = require('zlib');
const ROOT = path.resolve(__dirname, '../../../..');
const MLB = process.env.C1_MLB || path.join(process.env.HOME, 'b3-audit/cache-v2');
const WORK = process.env.C1_WORK || '/root/c1/work';
const OUT = path.join(__dirname, 'out/arms');
const [P, jobFile] = process.argv.slice(2);
const jobs = fs.readFileSync(jobFile, 'utf8').split('\n').map((s) => s.trim()).filter((s) => s && !s.startsWith('#')).map((s) => s.split(/\s+/));
const sh = (cmd) => new Promise((res, rej) => cp.exec(cmd, { cwd: ROOT, maxBuffer: 1 << 26 }, (e, so, se) => (e ? rej(new Error(cmd + '\n' + se)) : res(so))));
async function season(arm, seed) {
  const dir = path.join(OUT, arm), base = path.join(dir, 's' + seed);
  if (fs.existsSync(base + '.raw.json.gz')) return 'skip';
  fs.mkdirSync(dir, { recursive: true });
  const w = path.join(WORK, arm.replace(/[^A-Za-z0-9@.+-]/g, '_') + '-' + seed);
  fs.rmSync(w, { recursive: true, force: true });
  await sh(`node tools/lib/audit/r24c1/run.js '${arm}' ${seed} ${w}`);
  await sh(`node tools/runledger.js --mlb=${MLB} --engine=${w} --json=${base}.ledger.json`);
  const { readCache } = require('./measure');
  const R = await readCache(w);
  fs.copyFileSync(path.join(w, 'line.json'), base + '.line.json');
  fs.writeFileSync(base + '.raw.json.gz', zlib.gzipSync(JSON.stringify(R)));
  fs.rmSync(w, { recursive: true, force: true });
  return 'done';
}
async function speed(arm, seed) {
  const dir = path.join(OUT, arm), f = path.join(dir, 'speed-s' + seed + '.json');
  if (fs.existsSync(f)) return 'skip';
  fs.mkdirSync(dir, { recursive: true });
  await sh(`node tools/lib/audit/r24c1/speed.js '${arm}' ${seed} 1000 ${f}`);
  return 'done';
}
(async () => {
  let i = 0; const t0 = Date.now();
  const worker = async () => {
    while (i < jobs.length) {
      const [kind, arm, seed] = jobs[i++];
      const t = Date.now();
      try { const r = await (kind === 'season' ? season(arm, seed) : speed(arm, seed)); console.log(kind, arm, seed, r, ((Date.now() - t) / 1000).toFixed(0) + 's', 'elapsed', ((Date.now() - t0) / 60000).toFixed(1) + 'min'); } catch (e) { console.log('FAIL', kind, arm, seed, e.message.slice(0, 500)); }
    }
  };
  await Promise.all(Array.from({ length: +P }, worker));
  console.log('batch done', ((Date.now() - t0) / 60000).toFixed(1) + 'min');
})();
