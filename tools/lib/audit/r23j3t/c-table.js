// R2.3j3t part (c): the sweep table and the named set's judge. Reads out/sweep/*.json (point.sh's measure.js output). Measuring only.
//   node tools/lib/audit/r23j3t/c-table.js [NAME...]    (all points by default; prints the table and each lever's reading)
//
// PRE-SET RULE (written before any sweep number of this packet was read; the base point's numbers are j3b2's, state.md 316):
//   The yardstick: j3b2's pre-set rule as written (phase2-r23.md 6.3 item 1l), on each of seeds 1-3 (one-season engine caches):
//     TARGET   triples 0.11-0.17 a team-game (MLB cache v2 2024-2026: 0.137; the packet's 0.13-0.15 is read beside).
//     HELD     doubles 1.54-1.69; runs 4.3-4.6; HR 1.07-1.21 (each seed); the low tercile's bloops' hit rate .669 +- .03, pooled over
//              the three seeds (.639-.699), and no seed under the widened floor .608 (j3b2's step 0).
//   Each lever is swept alone from the closest point (j3b2's, ofDeep 15 ft, grassOn 1.0, depthDeep 0.975) on the grid in sweep.sh:
//     L1 the outfield depth, corners (LF, RF) and CF apart: 0 / 7.5 / 15 ft each (nine points with the base);
//     L2 the wall bounce BALL.wallBack 0 / 0.1 / [0.2] / 0.4 / 0.6;
//     L3 the roll on the warning track BALL.rollDecelOF (scratch key: the deceleration of a ball rolling 150+ ft from home) 12 / [9] / 6 /
//        4.5 / 3 ft/s^2, and the whole BALL.rollDecel 6 beside it (every rolling ball: grounders too);
//     L4 the batter-runner's send rule for the next base BALL.dareBat (scratch key, BALL.dare 0.08 s when absent) 0 / -0.2 / -0.4 / -0.8,
//        BALL.turn 0.06 / 0 (0.12), RUN.judge 0.3 / 0.6 (0.14).
//   A point's reading: triples on each seed, and for each HELD part whether it stays inside its band on every seed. A lever WORKS ALONE
//   if at some grid value triples are 0.11-0.17 on every seed and every HELD part is inside its band.
//   The NAMED SET (the packet's answer) is picked by this order, not after looking:
//     1. a single lever that works alone, at the grid value nearest 0.137 triples; several: the one with the fewest new keys
//        (an existing key, then a scratch key), then the smaller move across its own range;
//     2. else the fewest levers whose alone-effects, added on triples (each lever's triples gain over the base at its grid value,
//        interpolated linearly between grid points), reach 0.137, with every HELD part's alone-shift added the same way staying
//        inside its band; the combination is then RUN ONCE on seeds 1-3 to verify, and adjusted ONCE by linear interpolation if
//        triples are outside 0.11-0.17 (so at most two runs of a combination); the verified one is read beside on seeds 4-6
//        (they run hotter: runs 4.63, HR 1.236 on seeds 4-9, 323; not judged);
//     3. a lever that moves a part off the packet's list (anything besides triples, doubles, bloops, runs, HR here) more than 0.05 on a
//        ledger part is flagged, not excluded (the ledger is read by the shipping packet).
//   AMENDMENT 1 (after L4's first numbers; the first sweep's results are unchanged and stay in the table): BALL.dareBat moves the stretch to
//   second as well as third (doubles rose with it), so a third-only variant, BALL.dareBat3 (scratch key), is swept alone on the same
//   grid -0.8 / -0.6 / -0.4 / -0.2 / 0, judged by the same rule. It is one more point on L4, not a new lever.
//   No lever is shipped; the set is named with its grid values and the verification run.
'use strict';
const fs = require('fs');
const path = require('path');
const dir = path.join(__dirname, 'out', 'sweep');
const names = process.argv.slice(2).length ? process.argv.slice(2) : fs.readdirSync(dir).filter((x) => x.endsWith('.json')).map((x) => x.slice(0, -5));
const f = (x, d) => (Number.isFinite(x) ? x.toFixed(d) : '-');
const BAND = { triples: [0.11, 0.17], doubles: [1.54, 1.69], runs: [4.3, 4.6], hr: [1.07, 1.21] };
const inb = (v, k) => v >= BAND[k][0] && v <= BAND[k][1];

function read(name) {
  const j = JSON.parse(fs.readFileSync(path.join(dir, name + '.json'), 'utf8'));
  const ss = Object.keys(j.seasons).sort().map((k) => j.seasons[k]);
  const bl = j.hitters.bloops;
  const vars = (fs.readFileSync(path.join(dir, name + '.txt'), 'utf8').match(/vars: (.*); seeds/) || [])[1] || '';
  const o = { name, vars, ss, bloops: Object.keys(bl).filter((k) => k !== 'all').sort().map((k) => bl[k]), bloopsAll: bl.all, pooled: j.pooled };
  o.ok = {
    triples: ss.every((s) => inb(s.triples, 'triples')), doubles: ss.every((s) => inb(s.doubles, 'doubles')),
    runs: ss.every((s) => inb(s.runs, 'runs')), hr: ss.every((s) => inb(s.hr, 'hr')),
    bloops: bl.all >= 0.639 && bl.all <= 0.699 && o.bloops.every((b) => b >= 0.608)
  };
  o.held = o.ok.doubles && o.ok.runs && o.ok.hr && o.ok.bloops;
  o.works = o.ok.triples && o.held;
  return o;
}
const pts = names.map(read);
console.log('R2.3j3t (c): each lever alone from the closest point, seeds ' + '1-3' + ' (one-season engine caches); bands: triples 0.11-0.17, doubles 1.54-1.69, runs 4.3-4.6, HR 1.07-1.21, bloops .639-.699 pooled (no seed under .608)');
console.log('point'.padEnd(11) + 'vars'.padEnd(26) + 'triples s1/s2/s3  (mean)'.padEnd(30) + 'doubles s1/s2/s3'.padEnd(24) + 'runs s1/s2/s3'.padEnd(21) + 'HR s1/s2/s3'.padEnd(21) + 'bloops s1/s2/s3 (all)'.padEnd(30) + 'held  works');
for (const p of pts) {
  const t = p.ss.map((s) => s.triples);
  console.log(p.name.padEnd(11) + p.vars.slice(0, 25).padEnd(26) + (t.map((x) => f(x, 3)).join('/') + '  (' + f(t.reduce((a, b) => a + b, 0) / t.length, 3) + ')').padEnd(30) +
    p.ss.map((s) => f(s.doubles, 2)).join('/').padEnd(24) + p.ss.map((s) => f(s.runs, 2)).join('/').padEnd(21) + p.ss.map((s) => f(s.hr, 2)).join('/').padEnd(21) +
    (p.bloops.map((b) => f(b, 3).replace(/^0/, '')).join('/') + ' (' + f(p.bloopsAll, 3).replace(/^0/, '') + ')').padEnd(30) +
    (p.held ? 'yes' : 'NO ' + Object.keys(p.ok).filter((k) => k !== 'triples' && !p.ok[k]).join(',')).padEnd(6) + (p.works ? 'WORKS' : ''));
}
