// R2.3j3t part (b), the engine's side: the same real balls through the engine's flight, fielders and runner. Measuring only.
//   cd <scratch worktree: closest point or head, each with scratch-hook.patch> &&
//   node tools/lib/audit/r23j3t/b-engine.js CACHE LBDIR OUT.json [--reps=6] [--part=i/n]   (the report: b-compare.js, two OUT files)
//
// METHOD (written before any number of this packet was read):
//   The balls: every real ball in play of cache v2 2024-2026 (lib.js; no bunts), each through B3.ball.inPlay as replay.js's field()
//   does it: average test teams (tools/lib/testteams.js), bases empty, nobody out, a batter of the ball's own side
//   (BALL.lefty's quicker start and the fielders' shade), the ball's own exit speed, launch angle and spray, no carry draws (spinZ, airZ
//   0), BALL.live 1 (2024's ball, as replay.js). Different from replay.js: the batter's sprint speed is the real one (Savant's
//   leaderboard for the batter and season, ft/s, set as the batter's RUN speed; a batter with none runs RUN.speed 27.5), because the
//   triples are run-speed driven (part a). Every ball is played `reps` times (default 6), each rep from its own generator
//   ('j3t:' + the ball's index + ':' + rep), the same in every tree, so two trees see the same random numbers (common random numbers).
//   Per ball: the counts of each result (1B, 2B, 3B, HR, other: an out, a fielder's choice or an error), and, for the reps that went
//   through the outfield-hit code (hit() in ball.js, read by the scratch hook, which draws nothing), the means of what the
//   batter-runner's stretch is made of: the fielder (pos), where the ball was picked up (feet from home), the seconds from contact to
//   pickup (tp), the pickup to the release (ready - tp: gather + transfer - charge), the throw to third (tB3 - ready), the batter's
//   arrival at third (bA3: box + the run + two turns) and second (bA2), the margin at third (tB3 + tag - bA3), whether a wall was
//   touched, the ball's landing and stopping distance, and the result base (bTo). The batter's rule: he goes to the next base when
//   margin > BALL.dare / 2 and margin + N(0, his judge) > BALL.dare.
//   AMENDMENT 1 (made after the first b run showed it; the first run's numbers are kept in out/b-unclamped.txt): the plain spray
//   formula gives angles past 45 degrees for real fair balls near the lines (Statcast's coordinates are approximate), and the engine
//   calls those foul: replay.js's field() drops them (5.7 % of balls, 43 % of 2025's real air triples hit past 30 degrees to
//   right). The balls here are all fair in MLB, so the spray is clamped to +-44.5 degrees (Claude's default); the foul replays that
//   remain are counted.
//   Output: a JSON of per-ball arrays (same order in every tree: the cache's own order), summarised by b-compare.js.
'use strict';
const fs = require('fs');
const path = require('path');
const { loadCore } = require('../../load');
const R = require('../../../replay');
const L = require('./lib');

(async () => {
  const argv = process.argv.slice(2);
  const [cacheDir, lbDir, outFile] = argv.filter((s) => !s.startsWith('--'));
  const opt = (k, d) => { const x = argv.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
  const reps = +opt('reps', '6');
  const [pi, pn] = opt('part', '0/1').split('/').map(Number);
  const B3 = loadCore();
  B3.tune.BALL.live = 1;
  const balls = await L.readBalls(cacheDir, [2024, 2025, 2026]);
  const sprint = L.readSprint(lbDir);
  const games = { R: R.gameAt(B3, 'R', 'replay'), L: R.gameAt(B3, 'L', 'replay-L') };
  const idOf = {}; for (const k of ['R', 'L']) { const g = games[k], bt = g.teams[g.half]; idOf[k] = bt.lineup[bt.spot]; }
  const TAG = B3.tune.BALL.tag;
  let cur = null;
  B3.ballDbg = (d) => { (cur = cur || []).push(d); };
  const CODE = { '1B': 0, '2B': 1, '3B': 2, HR: 3 };
  const N = balls.length, lo = Math.floor(N * pi / pn), hi = Math.floor(N * (pi + 1) / pn);
  const cnt = new Uint8Array(5 * (hi - lo)), diag = {};
  const t0 = Date.now();
  for (let bi = lo; bi < hi; bi++) {
    const b = balls[bi];
    const side = b.stand === 'L' ? 'L' : 'R';
    const g = games[side];
    const bt = g.teams[g.half];
    const spd = sprint.get(b.year + '|' + b.batter);
    bt.inp[idOf[side]].run.speed = spd !== undefined ? spd : B3.tune.RUN.speed;
    const sp = Math.max(-44.5, Math.min(44.5, b.sp));
    const contact = { ev: b.ev, la: b.la, sp: sp, pull: side === 'L' ? sp : -sp, spinZ: 0, airZ: 0 };
    let dg = null;
    for (let k = 0; k < reps; k++) {
      g.bases = [null, null, null]; g.outs = 0;
      g.rng = B3.rng.create('j3t:' + bi + ':' + k);
      cur = null;
      const play = B3.ball.inPlay(g, contact, null);
      if (play.foul) continue;
      const c = CODE[play.code];
      cnt[5 * (bi - lo) + (c === undefined ? 4 : c)]++;
      if (cur) {
        const d = cur[cur.length - 1];
        dg = dg || { n: 0, pos: d.pos, s: {} };
        dg.n++;
        const v = { tp: d.tp, pick: d.rP, land: d.landR, stop: d.stopR, wall: d.wallT === null ? 0 : 1, wallT: d.wallT === null ? 0 : d.wallT,
          rd: d.ready - d.tp, thr3: d.tB3 - d.ready, tB3: d.tB3, bA3: d.bA3, bA2: d.bA2, m3: d.tB3 + TAG - d.bA3, m2: d.tB2 + TAG - d.bA2,
          cv3: d.cv3, d3: d.d3, bTo: d.bTo, charged: d.charged ? 1 : 0, spd: d.speed, box: d.box };
        for (const key of Object.keys(v)) dg.s[key] = (dg.s[key] || 0) + (v[key] === null || v[key] === undefined ? 0 : v[key]);
      }
    }
    if (dg) diag[bi] = dg;
    if ((bi - lo) % 40000 === 0 && bi > lo) console.error((bi - lo) + ' balls, ' + ((Date.now() - t0) / 1000).toFixed(0) + ' s');
  }
  fs.writeFileSync(outFile, JSON.stringify({ lo: lo, hi: hi, reps: reps, N: N, cnt: Array.from(cnt), diag: diag,
    engine: B3.tune.BALL.ofDeep ? 'closest' : 'head', ofDeep: B3.tune.BALL.ofDeep || 0, grassOn: B3.tune.BALL.grassOn, tag: TAG }));
  console.error('done ' + (hi - lo) + ' balls in ' + ((Date.now() - t0) / 1000).toFixed(0) + ' s');
})();
