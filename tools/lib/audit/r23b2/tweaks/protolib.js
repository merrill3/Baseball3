'use strict';
// R2.3b2 (phase2-r23.md 6.3 item 1s fix (d); state.md 353): the MEASURE-ONLY PROTOTYPE, a leverage-ordered entry rule. It replaces
// B3.manager.cpu.change under B3_TWEAK only (js/ and tune.js are untouched). Never a build proposal: it is read for REACH (charter
// 5.9): can any entry rule of this kind move who pitches in which spot, and what does it cost the starters, the runs and the arms?
//
// METHOD (written before any number was read; Claude's defaults unless marked):
// - The head's `change` decides WHEN a pitcher is out: the starter by the hook, a reliever by done() (Stamina, runs, one-inning roles,
//   the middle man's outs), and the closer relieves anyone in the save spot. Kept as is, EXCEPT the save-spot clause, which the
//   leverage rule replaces. pickReliever (WHO enters) is replaced.
// - LEVERAGE NEED at each decision (the first batter, count 0-0): LI (we.js, the MLB table) of the state now. need 0 (top) when
//   LI >= hi, need 1 when LI >= mid, else need 2. An arm's tier is its day's label: CL 0, SU 1, MR / LR 2 (staff.js's daily roles
//   from the rested arms, unchanged). The entering arm is the first of that need's order that is in the pen: need 0: CL (only from
//   inning clFrom on), then SU (from suFrom), then the first MR / LR; need 1: SU (from suFrom), then MR / LR; need 2: MR / LR (the
//   head's else branch). Nothing found: the head's fallback (the first non-CL arm, else the first arm).
// - A SWITCH UPWARD: a reliever is replaced when need is a better tier than his own and an arm of that tier (or better) can enter
//   (as the head's closer takes over a save spot); a starter is replaced this way only for need 0 (as the head's saveSpot does).
//   Never downward: a rising arm stays until done() ends his outing.
// - A switch is made only at the start of a half-inning (as the head's save-spot swap) unless the point sets midInning (any batter).
// - Parameters per point: hi, mid, clFrom, suFrom, midInning (env or the point's file). The head's own rule is the case "by inning and lead":
//   CL from the 9th with a lead of 0-3, SU from the 7th with a lead of 0-3.
const fs = require('fs');
const path = require('path');
const W = require(path.join(__dirname, '..', 'we'));
const TABLE = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'out', 'we.json'), 'utf8'));

module.exports = function install(B3, P) {
  const cpu = B3.manager.cpu;
  const role = (team, id) => (team.roles && team.roles[id]) || team.players[id].role || '';
  const tier = (r) => (r === 'CL' ? 0 : r === 'SU' ? 1 : 2);
  const real = cpu.change;
  function pick(g, team, need) {
    const pen = team.bullpen;
    const find = (roles) => pen.find((id) => roles.indexOf(role(team, id)) >= 0);
    let id;
    if (need === 0 && g.inning >= P.clFrom) id = find(['CL']);
    if (!id && need <= 1 && g.inning >= P.suFrom) id = find(['SU']);
    if (!id) id = find(['MR', 'LR']);
    return id || pen.find((x) => role(team, x) !== 'CL') || pen[0];
  }
  cpu.change = function (d, g) {
    if (g.balls || g.strikes || !d.bullpen.length) return null;
    const team = g.teams[d.side];
    const bases = (g.bases[0] ? 1 : 0) | (g.bases[1] ? 2 : 0) | (g.bases[2] ? 4 : 0);
    const li = W.LI(TABLE, g.inning, g.half, g.outs, bases, g.score[1] - g.score[0]);
    const need = li >= P.hi ? 0 : li >= P.mid ? 1 : 2;
    const starter = team.used[0] === d.pitcher;
    let out = starter ? g.rng.chance(B3.manager.hook(g, team, d.pitcher)) : B3.manager.done(g, team, d.pitcher);
    if (!out && (P.midInning || !g.halfPitches)) {
      const cur = starter ? 2 : tier(role(team, d.pitcher));
      if (need < cur && (!starter || need === 0)) {
        const best = pick(g, team, need);
        if (best && tier(role(team, best)) <= need && best !== d.pitcher) out = true;
      }
    }
    if (!out) return null;
    return { pitcher: pick(g, team, need) };
  };
};
