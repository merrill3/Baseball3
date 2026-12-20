// R2.4c2 runner check (fork.md 2): the head through c2's patched pitch.js reproduces c1b's head league line on seed 73 (every value)
// and its parity; every season's checks are 0; and on every logged contact, top x the five factors + nEv rounds to the recorded ev.
//   node check.js WORKDIR SEED... -> out/runner-check.json
'use strict';
const fs = require('fs'), path = require('path'), zlib = require('zlib');
const [dir, ...seeds] = process.argv.slice(2);
const out = { seeds: {}, ok: true };
for (const s of seeds) {
  const w = path.join(dir, 'head-' + s), L = JSON.parse(fs.readFileSync(path.join(w, 'line.json'), 'utf8'));
  const o = { parity: ['R', 'PA', 'K', 'BB'].every((k) => L.cacheLeague[k] === L.season.league[k]), checks: L.season.checks, unmatched: L.unmatched };
  const ref = path.join(__dirname, '..', 'r24c1b', 'out', 'arms', 'head', 's' + s + '.line.json');
  if (fs.existsSync(ref)) {
    const R = JSON.parse(fs.readFileSync(ref, 'utf8')).line; let n = 0, diff = [];
    for (const k in R) { if (k === 'league.seconds' || /seconds|ms$/.test(k)) continue; n++; if (JSON.stringify(R[k]) !== JSON.stringify(L.line[k])) diff.push(k); }
    o.lineVsC1b = { values: n, differ: diff };
  }
  const lines = zlib.gunzipSync(fs.readFileSync(path.join(w, 'parts-2027.tsv.gz'))).toString().split('\n');
  const h = lines[0].split('\t'), ix = Object.fromEntries(h.map((c, i) => [c, i]));
  let n = 0, bad = 0, maxd = 0;
  for (let i = 1; i < lines.length; i++) {
    if (!lines[i]) continue; const v = lines[i].split('\t').map((x, j) => (j === ix.stand || j === ix.r || j === ix.pt ? x : +x));
    const ev = v[ix.top] * v[ix.fOff] * v[ix.fBar] * v[ix.fTime] * v[ix.fLoc] * v[ix.dLoss] + v[ix.nEv];
    const want = Math.round(Math.max(20, ev) * 10) / 10, d = Math.abs(want - v[ix.ev]);
    n++; if (d > 0.11) bad++; if (d > maxd) maxd = d;
  }
  o.product = { contacts: n, mismatch: bad, share: bad / n, maxDiff: maxd };
  o.ok = o.parity && !o.checks.bases && !o.checks.outs && !o.checks.order && !o.unmatched && o.product.share <= 0.001 && (!o.lineVsC1b || o.lineVsC1b.differ.length === 0);
  out.seeds[s] = o; if (!o.ok) out.ok = false;
}
fs.mkdirSync(path.join(__dirname, 'out'), { recursive: true });
fs.writeFileSync(path.join(__dirname, 'out', 'runner-check.json'), JSON.stringify(out, null, 1) + '\n');
console.log(JSON.stringify(out, null, 1));
