// R2.3j3m (a), (d), (e): one arm, one seed, three lineups. Method, written before any number was read (phase2-r23.md 1y and "j3m's fixes").
//   node run.js REPO ARM SEED GAMES [OUT_DIR]   (REPO = the head's checkout or the scratch worktree with engine.patch; ARM from arms.js)
// Seed mapping (stated): SEED 55 / 56 / 57 -> game-rng strings 'j3m-s<SEED>-L<Speed>:<n>' (Speed 30 / 50 / 70). j3s used 'j3s-sa',
//   'j3s-sb' for its seeds 53-54, and 'ball contacts n' for mix.js; seeds 58+ are untouched (fresh for a later judge). The same seed
//   string is used in every arm and both engines (common random numbers).
// Lineups: the away team's batters (not pitchers) at Speed L (30 / 50 / 70), everything else average (speed.js, runningdefense.js);
//   only the AWAY batters' plate appearances are read (e.h === 0, as speed.js), the home team is the 50 control.
// Reads, per (arm, seed, L):
//   (e) bip_out = balls in play with HBP, CI out (speed.js: K, BB, HR, HBP, CI out; SF in), bip_in = with HBP and CI counted in (Session 20's
//       runningdefense.js yardstick); ifh = res 1B fielded by P C 1B 2B 3B SS; dp; the away lineup's runs per game.
//   (a) at L = 50 only, every away-batter contact (B3.ball.inPlay wrapper, as mix.js): fair = |sp| <= 45, grounder = la < 10.
//       Cells: exit speed 5 mph bins (<60 one bin, 60..110, 110+) x launch angle band (<-10, -10..0, 0..10) x direction. Direction:
//       spray angle sp (degrees, minus = left field, the engine's and Savant's own convention: atan2(hc_x - 125.42, 198.27 - hc_y)),
//       pull = sp < -15 for a right-handed batter, sp > +15 for a left-handed batter; opposite is the mirror; center |sp| <= 15.
//       The GBS factor (0.95 on grounders' recorded angles, replay.js) is applied to NEITHER side (stated). Counts are of all fair balls
//       so shares are of fair balls in play, MLB's by the same rule (balls in play with an exit speed, launch angle and hit coordinates).
//   (d) the same, through arms.js's tweaks. The band share = grounders at 70..90 mph / fair balls.
//   Non-gating fork (written now, from phase2-r23.md 1y's "fixes"): see tools/lib/audit/r23j3m/fork.md.
'use strict';
const fs = require('fs'), path = require('path');
const [repo, arm, seed, games, outDir] = process.argv.slice(2);
const R = path.resolve(repo);
const B3 = require(path.join(R, 'tools/lib/load')).loadCore();
const { averagePair } = require(path.join(R, 'tools/lib/testteams'));
require('./arms').apply(B3, arm);
const evBin = (ev) => (ev < 60 ? 'u60' : ev >= 110 ? '110+' : Math.floor(ev / 5) * 5 + '');
const laBin = (la) => (la < -10 ? 'a<-10' : la < 0 ? 'b-10..0' : 'c0..10');
const dirOf = (sp, bats) => { const s = bats === 'L' ? -sp : sp; return s < -15 ? 'pull' : s > 15 ? 'opp' : 'ctr'; };
let rec = null;
const ip = B3.ball.inPlay;
B3.ball.inPlay = function (g, c, st) {
  if (rec && g.half === 0 && c) { rec.contacts++; if (Math.abs(c.sp) <= 45) { rec.fair++; if (c.la < 10) { const w = B3.pitch.who(g); const k = evBin(c.ev) + '|' + laBin(c.la) + '|' + dirOf(c.sp, w.bats); rec.cells[k] = (rec.cells[k] || 0) + 1; } } }
  return ip(g, c, st);
};
const out = { arm, seed: +seed, games: +games, L: {} };
for (const L of [30, 50, 70]) {
  const c = { g: 0, bip_out: 0, bip_in: 0, ifh: 0, dp: 0, runs: 0, h: 0, contacts: 0, fair: 0, cells: {} };
  rec = L === 50 ? c : null;
  for (let n = 0; n < +games; n++) {
    const t = averagePair();
    for (const id in t.away.players) { const p = t.away.players[id]; if (!p.pitches) p.ratings.speed = L; }
    const g = B3.game.sim(Object.assign(t, { type: 'regular', rng: B3.rng.create('j3m-s' + seed + '-L' + L + ':' + n) }));
    c.g++;
    for (const e of g.log) {
      if (e.h !== 0 || e.e !== 'pa' || e.res === 'BB' || e.res === 'K' || e.res === 'HR') continue;
      const inOut = e.res !== 'HBP' && e.res !== 'CI';
      c.bip_in++; if (inOut) c.bip_out++;
      if (e.res === '1B' && ['P', 'C', '1B', '2B', '3B', 'SS'].indexOf(e.fl) >= 0) c.ifh++;
      if (e.res === 'DP') c.dp++;
    }
    c.runs += g.score ? g.score[0] : 0;
  }
  out.L[L] = c;
}
rec = null;
fs.mkdirSync(outDir || path.join(__dirname, 'out/runs'), { recursive: true });
fs.writeFileSync(path.join(outDir || path.join(__dirname, 'out/runs'), arm + '-' + seed + '.json'), JSON.stringify(out));
console.log(arm, seed, 'done');
