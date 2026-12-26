// CPU choices at every decision point. Logic file: no DOM.
// Step 1.3 (task 10): the swing, pitch and pitching-change choices read the players' inputs from their
// ratings (B3.ratings); their numbers are B3.tune.CPU. Step 1.4: steals and tag-ups from the runner's
// odds (B3.ball.stealOdds, tagupOdds: Speed, Baserunning, the fielders' Arm and Hands). Each function gets the decision (g.pending) and the
// game, and returns an answer for B3.game.answer.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  // A pitcher's role this game: the day's (B3.staff's roles from the rested arms, Session 39) or his own.
  function role(team, id) { return (team.roles && team.roles[id]) || team.players[id].role || ''; }
  function C() { return B3.tune.CPU; }

  // The reliever to bring in: the closer in the 9th or later with a lead of 0-3 (DESIGN.md section 8, owner's choice; built
  // in Session 39, the code had 1-3), setup men late in close games, else middle relief.
  function pickReliever(g, team, lead) {
    const pen = team.bullpen;
    const find = (roles) => pen.find((id) => roles.indexOf(role(team, id)) >= 0);
    let id;
    if (g.inning >= 9 && lead >= 0 && lead <= 3) id = find(['CL']);
    if (!id && g.inning >= 7 && lead >= 0 && lead <= 3) id = find(['SU']);
    if (!id) id = find(['MR', 'LR']);
    return id || pen.find((x) => role(team, x) !== 'CL') || pen[0];
  }

  // How far into his Stamina a pitcher is this game: his pitches over his Stamina's (1 at his Stamina; B3.pitch.fade's x).
  function load(team, id) { return team.live[id].pitches / team.inp[id].pit.stamina; }

  // The starter's hook (Session 17, the owner's Session 16 choice: MLB-like): the chance he comes out before this batter.
  // It rises with his pitch count against his Stamina (so with his fade), is higher when the batter due up would face him a
  // fourth time, and in the middle of an inning needs more: trouble this inning (runs, runners on) or a high count. Total
  // runs, the score and the inning don't count (later, with the managers' styles in M2).
  function hook(g, team, id) {
    const H = C().pull.hook, live = team.live[id];
    const next = g.teams[1 - g.teams.indexOf(team)], due = next.lineup[next.spot];
    const x = load(team, id), on = g.bases.filter((b) => b).length;
    // Cruising (built Session 64, on in Session 67, the owner's choice: "Yes! Especially if they're veterans"): a starter who
    // has allowed fewer runs than the league's rate for his outs gets a longer leash, one who has allowed more a shorter one,
    // as MLB's managers do (MLB 2022-2026: starters with an ERA+ of 140+ throw 90-93 pitches a start, under 85 84-86). A
    // veteran's longer leash (only the longer one) grows up to H.vet more, from age vetFrom to vetFull (Claude's default).
    const age = team.players[id].age || 0, vet = 1 + H.vet * Math.max(0, Math.min(1, (age - H.vetFrom) / (H.vetFull - H.vetFrom)));
    const raw = H.cruise * (H.par * live.outs / 27 - live.runs);
    const lean = raw > 0 ? Math.min(H.cruiseMax * vet, raw * vet) : Math.max(-H.cruiseMax, raw);
    let z = g.halfPitches ? (x - H.midAt - lean) / H.midWidth + H.trouble * (g.halfRuns + H.onBase * on) : (x - H.at - lean) / H.width;
    if (live.seen && (live.seen[due] || 0) >= 3) z += H.fourth;
    return 1 / (1 + Math.exp(-z));
  }

  // A bullpen running low (R2.4 step 4e): no more arms left than innings after this one (in the last inning and after it, one).
  function low(g, team) { return team.bullpen.length <= Math.max(1, g.rules.innings - g.inning); }

  // Past the limit (step 4e): he comes out if anyone at all is left (cpu.change). A tired arm called in reaches it sooner.
  function past(team, id) {
    const P = C().pull.last, x = load(team, id);
    if (team.called.indexOf(id) >= 0) return x >= P.called;
    return x >= P.load || (id !== team.used[0] && team.live[id].pitches >= P.pitches);
  }

  // Is a reliever done? By his Stamina, runs and role (one-inning roles; a middle reliever's outs).
  function done(g, team, id) {
    const P = C().pull, live = team.live[id], x = load(team, id);
    const newInning = !g.halfPitches; // no pitch yet this half (in extra innings a runner is already on second)
    if (low(g, team)) return x >= P.low.load || live.runs >= P.low.runs || past(team, id);
    if (x >= P.reliever || live.runs >= P.relieverRuns) return true;
    if (P.oneInning.indexOf(role(team, id)) >= 0) return newInning && live.outs >= 3;
    if (role(team, id) === 'MR') return live.outs >= P.middleOuts || (newInning && live.outs >= 3 && live.pitches >= team.inp[id].pit.stamina - P.middleRest);
    return false;
  }


  // Where each type is aimed (R2.4 step 4b5, fitted in 4b2; CPU.pitch.spots): { arm, low, across, far } for this type, batter's side
  // and count: the chance of the pitcher's arm side of the plate, the chance low, the share of targets off the plate that miss past its side (the rest
  // over or under it), and the feet off it x far. A sum on the log odds: the type's own number by side, plus its family's with two strikes or on 0-1.
  function spotOf(W, type, side, d) {
    const f = W.family[type], k = d.strikes === 2 ? 0 : d.strikes > d.balls ? 1 : -1, p = (at, by) => 1 / (1 + Math.exp(-(at[type][side] + (k < 0 ? 0 : by[f][k]))));
    return { arm: p(W.arm, W.armBy), low: p(W.low, W.lowBy), across: W.across[type], far: W.far[type] };
  }

  // Where he aims this pitch (R2.4 step 4b10b, CPU.pitch.place; off without it): round one place for the type, the batter's side (0 same, 1
  // opposite) and the count, feet to his arm side and up, with a small scatter on the miss's axis (B3.pitch.onAxis), turned turn[type] degrees where a type's needs it (4b10c). The place moves with
  // the pitcher: his own draws (all his pitches, and each type), Zone Intent and Command (in or out from the zone's middle), and a share of the time he comes inside on purpose.
  function placeOf(W, type, side, count, pit, who, r) {
    const Z = B3.data.ZONE, at = W.at[type][side], mid = (Z.bottom + Z.top) / 2, balls = Math.floor(count / 3), two = count % 3 === 2 && balls < 3;
    const c = Math.log(pit.commandSd / B3.tune.PIT.commandSd) - W.commandAt; // his Command: 0 the league's average, below 0 sharper
    // His own place against the league's: parts for all his pitches, the type, the batter's side and the count group (2 with two strikes, 1 at 2-0, 3-0, 3-1 and 3-2, 0 else).
    const o = pit.own && pit.own.type[type], N = W.own, k = two ? 2 : count === 6 || balls === 3 ? 1 : 0;
    // Step 4b10e: with five rows in own.count the groups are the first pitch, behind (1-0, 2-0, 2-1), even or 0-1, two strikes and three balls;
    // own.ahead [even or 0-1, two strikes] is a draw those two share, own.bat one for all his types by the batter's side, own.three the share of the shared parts left with three balls. PITCH.miss.regular
    // narrows a starter's own parts (B3.pitch.missSize).
    const five = N.count.length === 5, q5 = !five ? k : balls === 3 ? 4 : two ? 3 : count === 0 ? 0 : count === 1 || count === 4 ? 2 : 1, X = B3.tune.PITCH.miss, reg = X && X.regular && !pit.relief ? X.regular.share : 1;
    const all = N.three !== undefined && q5 === 4 ? N.three : 1;
    const mine = (i) => (o ? reg * (all * (N.all[i] * pit.own.all[i] + N.type[i] * o.place[i] + N.side[i] * o.side[side][i] + (N.bat ? N.bat[i] * pit.own.bat[side][i] : 0)) +
      N.count[q5][i] * o.count[q5][i] + (N.ahead && (q5 === 2 || q5 === 3) ? N.ahead[q5 - 2][i] * o.ahead[i] : 0)) : 0);
    let a = at[0][count] + mine(0), z = at[1][count] + mine(1);
    // Out from the middle of the zone x exp(far): a sharp pitcher aims farther off in every count, as MLB's do; a nibbler too, and more so
    // with good Command (nibble); on the first pitch a sharp pitcher may come nearer (first), with two strikes farther still (bury).
    const aim = balls === 3 ? 0 : pit.aim || 0;
    let far = -W.command * c - W.intent * aim + (aim < 0 ? W.nibble * aim * c : 0);
    if (count === 0) far += W.first * c;
    if (two) far -= W.bury * c;
    // Step 4b10e, place.room (a row for each of the five groups), in place of command, first and bury: a pitcher aims as near the middle as the
    // size of the pitcher's own misses asks, Command's part and the hidden part alike (MLB's: .6 ft nearer for a ft more of scatter, less with three balls).
    if (W.room && X) { const z0 = X.size[type], z1 = B3.pitch.missSize(X, type, pit, 0); far = -W.room[q5] * Math.log(z1[0] * z1[1] / (z0[0] * z0[1])) / 2 - W.intent * aim * reg; }
    if (far) { const e = Math.exp(far); a *= e; z = mid + (z - mid) * e; }
    if (W.inside.share && r.chance(W.inside.share * W.inside.count[count % 3 > balls ? 1 : 0] * Math.exp(-W.inside.command * c))) {
      a = (side ? -1 : 1) * W.inside.at[0]; z = W.inside.at[1];
    }
    const s = W.spread[type], q = B3.pitch.onAxis(pit, W.axis + ((W.turn && W.turn[type]) || 0), r.normal(0, s[0][count]), r.normal(0, s[1][count])), x = a + q.arm;
    return { type: type, x: who.throws === 'L' ? x : -x, z: z + q.up };
  }

  const cpu = {
    // Changes only between batters: the starter by the hook, a reliever when tired, hit hard or done with his role, and
    // the closer for a save spot. With the bullpen empty (step 4e) the last pitcher goes on to the limit, then the least tired of the
    // resting arms (d.resting, B3.staff's) comes in; with none, the last one finishes.
    change: function (d, g) {
      if (g.balls || g.strikes || !(d.bullpen.length || d.resting)) return null;
      const team = g.teams[d.side];
      if (!d.bullpen.length) return past(team, d.pitcher) ? { pitcher: d.resting[0] } : null;
      const lead = g.score[d.side] - g.score[1 - d.side];
      const saveSpot = g.inning >= 9 && lead >= 0 && lead <= 3 && !g.halfPitches; // the closer's spot (section 8: a lead of 0-3)
      let out = past(team, d.pitcher) ? true : team.used[0] === d.pitcher ? g.rng.chance(hook(g, team, d.pitcher)) : done(g, team, d.pitcher);
      if (saveSpot && role(team, d.pitcher) !== 'CL' && team.bullpen.some((id) => role(team, id) === 'CL')) out = true;
      if (!out) return null;
      return { pitcher: pickReliever(g, team, lead) };
    },

    // Steals (step 1.4): the lead runner who can go judges his chance (B3.ball.stealOdds: his jump and
    // Speed against the delivery and the catcher), with an error from his Baserunning. Below CPU.steal.min he stays; above it he goes on
    // this pitch with a chance that rises to `rate` at `full`. With two outs he goes less often. A
    // runner on first goes with the runner on second (a double steal) or alone.
    steal: function (d, g) {
      const S = C().steal;
      const lead = d.runners.indexOf(2) >= 0 ? 2 : 1;
      const k = lead - 1;
      const run = g.teams[d.side].inp[g.bases[lead - 1].id].run;
      const p = B3.ball.stealOdds(g, lead, g.rng.normal(0, S.judge * run.judge)); // as he judges it (Baserunning)
      if (p < S.min[k]) return null;
      let go = S.rate[k] * Math.min(1, (p - S.min[k]) / (S.full[k] - S.min[k]));
      if (g.outs === 2) go *= S.twoOut;
      go *= Math.exp(S.green * (run.speed - B3.tune.RUN.speed)); // the green light: fast runners are sent more often (Session 20)
      if (!g.rng.chance(go)) return null;
      return { runners: lead === 2 && g.bases[0] ? [1, 2] : [lead] };
    },

    // The type: B3.ratings.pitchWeight (its usual share, its movement, the batter's side, the count, runners, the time through
    // the order). The target: in the zone by a chance set by the count and Aim (a nibbler throws fewer strikes when ahead or
    // even and works the corners, an attacker more and toward the middle), else off the plate; which side and how high by the type, the
    // batter's side and the count (spotOf; R2.4 step 4b5), and with two strikes sometimes buried well off it.
    pitch: function (d, g) {
      const P = C().pitch, r = g.rng, Z = B3.data.ZONE;
      const pit = g.teams[d.side].inp[d.pitcher].pit;
      const who = B3.pitch.who(g), side = who.bats === who.throws ? 0 : 1, count = d.balls * 3 + d.strikes; // R2.4 step 4: the batter's side, the count,
      // runners and the time through the order; the pitch's own pull by its movement (as the hooks read it at the norm's release and the mean park)
      const fb = (g.bases[1] || g.bases[2] ? P.runners : 1) * (g.teams[d.side].used[0] === d.pitcher ? P.times[Math.min(who.seen, 2)] : 1);
      const w = d.pitches.map((t) => B3.ratings.pitchWeight(t, pit.relief, B3.ratings.usePull(t, B3.tune.moveExpect(t, pit.q[t] || 0, pit.spin, pit.resid[t]), pit.resid[t] && pit.resid[t].u), t === pit.putAway, side, count, fb));
      const type = d.pitches[r.weighted(w)];
      if (P.place && P.place.at[type]) return placeOf(P.place, type, side, count, pit, who, r);
      // Aim (Session 16): a nibbler throws fewer strikes when ahead or even, an attacker more; with three balls both aim as
      // Balanced does (MLB 2024-2025: the zone % a pitcher's walks don't explain shows up ahead and even, not with three balls).
      // From R2.3m aim is continuous, from the hidden Zone Intent (B3.ratings, RATE.zoneK): aim -1 / 0 / 1 play exactly as the old
      // Nibbler / Balanced / Attacker, with straight lines between and past them (aimSide's Nibbler or Attacker column by the sign).
      const aim = d.balls === 3 ? 0 : pit.aim || 0;
      const lean = (rows, j) => (aim < 0 ? rows[1][j] * (1 + aim) - aim * rows[0][j] : rows[1][j] * (1 - aim) + aim * rows[2][j]);
      const sdr = pit.commandSd / B3.tune.PIT.commandSd;
      const aimBy = (q) => Math.min(q[2], Math.max(q[1], Math.pow(sdr, q[0])));
      // A nibbler's balls follow his Command (Session 34, step 2.1e item 1b, owner's choice: nibbling pays with good Command): his
      // targets off the plate are x (his scatter / the average's) to P.nibble as well, so at Command 60 he aims as before, a sharp
      // nibbler just off the edge (chased more, sometimes called a strike) and a wild one farther off (more balls). Built on the
      // targets off the plate only: on the targets in the zone too, the same payoff took the league's edge % farther past MLB's.
      // R2.3m: the payoff scales with how far he nibbles, the power x -aim (aim -1 is the old Nibbler's).
      const cm = aimBy(P.commandAim), co = aimBy(P.commandOff || P.commandAim) * (aim < 0 && P.nibble ? Math.pow(sdr, -aim * P.nibble) : 1);
      const away = B3.pitch.who(g).bats === 'L' ? -1 : 1; // the side of the plate away from the batter
      const W = P.spots ? spotOf(P.spots, type, side, d) : null, arm = who.throws === 'L' ? 1 : -1;
      const low = r.chance(W ? W.low : P.low[type]);
      // First-pitch strikes (Session 34, step 2.1e item 3, owner's choice: Command's new job): on 0-0 a sharp pitcher aims in the
      // zone more often (he trusts himself to hit a spot there), a wild one less, by P.first x (1 - his scatter / the average's).
      const first = d.balls === 0 && d.strikes === 0 ? (P.first || 0) * (1 - sdr) : 0;
      if (r.chance(P.zone[d.balls][d.strikes] + aim * P.aimSide[aim < 0 ? 0 : 2] * P.aimZone[d.balls][d.strikes] + (P.zoneType[type] || 0) + first)) {
        // His targets follow his Command (step 1.4): sharper command aims nearer the edges, inside and out.
        const inset = [lean(P.inset, 0) * cm, lean(P.inset, 1) * cm], gr = d.balls === 3 ? P.groove : 0;
        const side = W ? (r.chance(W.arm) ? arm : -arm) : r.chance(0.55) ? away : -away;
        const x = side * (Z.halfWidth - r.range(inset[0], inset[1]) - gr);
        const dz = r.range(inset[0], inset[1]) + gr;
        return { type: type, x: x, z: low ? Z.bottom + dz : Z.top - dz };
      }
      // With two strikes he sometimes buries the put-away pitch well off the plate (Session 18, bury and buryOff).
      const buried = d.strikes === 2 && r.chance(P.bury[d.balls]);
      // From Session 36 (step 2.1g item 5, C2, owner's choice) the buried pitch's distance follows his Command, x (his scatter / the
      // average's) to P.buryCommand: a sharp pitcher buries it in the chase band, a wild one far off (or, by his scatter, back over).
      const off = buried ? r.range(P.buryOff[0], P.buryOff[1]) * (P.buryCommand ? Math.pow(sdr, P.buryCommand) : 1) : r.range(P.chase[0], P.chase[1]) * co;
      // Inside, off the batter's side of the plate (Session 37, step 2.1h item 1, owner's choice C-b, hit batters; the sizes Claude's
      // defaults): a share of the targets off the plate that aren't buried, at any height, so MLB's spread of pitches inside reaches
      // the batter (12 Statcast days: 1.4% of pitches cross 1.6+ ft inside; the engine had 0.14%, all from scatter, so every hit
      // batter came from wildness). The share x (his scatter / the average's)^-insideCommand (a sharp pitcher pitches inside more
      // often, a wild one less, so hit batters follow walks only as weakly as MLB's do, r 0.10) x insideCount[ahead in the count ? 1 :
      // 0] (he comes inside mostly when ahead, where a ball seldom becomes a walk).
      const inside = P.inside ? P.inside * Math.pow(sdr, -(P.insideCommand || 0)) * (P.insideCount ? P.insideCount[d.strikes > d.balls ? 1 : 0] : 1) : 0;
      if (!buried && inside > 0 && r.chance(inside)) return { type: type, x: -away * (Z.halfWidth + r.range(P.insideOff[0], P.insideOff[1])), z: r.range(P.insideZ[0], P.insideZ[1]) };
      if (W) {
        const s = r.chance(W.arm) ? arm : -arm, o = off * W.far, mid = (Z.bottom + Z.top) / 2;
        if (r.chance(W.across)) return { type: type, x: s * (Z.halfWidth + o), z: low ? r.range(Z.bottom, mid) : r.range(mid, Z.top) };
        return { type: type, x: s * r.range(0, Z.halfWidth), z: low ? Z.bottom - o : Z.top + o };
      }
      if (low) return { type: type, x: away * r.range(-0.3, Z.halfWidth), z: Z.bottom - off };
      if (r.chance(0.5)) return { type: type, x: r.range(-0.5, 0.5), z: Z.top + off };
      return { type: type, x: away * (Z.halfWidth + off), z: r.range(Z.bottom + 0.2, Z.top - 0.2) };
    },

    // Swing or take: unless he is taking all the way, he swings when the pitch looks to cross inside his line for the count
    // (B3.pitch.look: Recognition, Deception, Discipline), moved out by Aggressiveness. The timing is
    // his own *when* error from the physics (B3.pitch.cpuTiming).
    swing: function (d, g) {
      const S = C().swing;
      const bat = g.teams[d.side].inp[d.batter].bat;
      const k = Math.min(d.strikes, 2), agg = bat.aggressiveness || 0;
      // Early in the count he sometimes takes whatever comes (to see a pitch, or sitting on one); an
      // aggressive hitter less often, a patient one more.
      // R2.4 step 4b8 (CPU.swing.type): hitters sit on some types and let others go by, so the odds of that take are x the type's own.
      const W = S.type && S.type[g.pitch.type];
      let take = S.take[d.balls][k] * S.takeAll * (1 - S.aggTake * agg);
      if (W) take = take * W.take / (1 - take + take * W.take);
      if (g.rng.chance(take)) return { swing: false };
      // Aggressiveness moves his line out (Patient: in) in step with his lean toward seeing balls as
      // strikes (Discipline): an undisciplined aggressive hitter chases a lot more, a disciplined one
      // mostly skips the blind takes. So Aggressive pays off with good Discipline, and Patient is the
      // safer style for poor Discipline (owner's choice).
      // The type moves it too (4b8): feet out for every count, and with two strikes another step (only a sinker's isn't 0).
      const line = S.line[d.balls][k] + agg * S.agg[k] * bat.judgeLean / B3.tune.BAT.judgeLean + (W ? W.lean + (k === 2 ? W.two : 0) : 0);
      if (B3.pitch.look(g, g.pitch).edge >= line) return { swing: false };
      return { swing: true, timing: B3.pitch.cpuTiming(g, g.pitch) };
    },

    // Tag-ups (step 1.4): the lead runner goes when his own judgment of his chance (B3.ball.tagupOdds,
    // with his Baserunning's error added to the margin) reaches CPU.tagup.need for his base. Never on a
    // pop-up.
    tagup: function (d, g) {
      if (d.code === 'PO' || !g.play || !g.play.meta) return { go: false };
      const need = C().tagup.need[d.from];
      if (need === undefined) return { go: false };
      const run = g.teams[d.side].inp[d.runner].run;
      return { go: B3.ball.tagupOdds(g, g.play, d.from, g.rng.normal(0, run.judge)) >= need };
    }
  };

  B3.manager = { cpu: cpu, load: load, hook: hook, done: done, past: past, placeOf: placeOf };
})(typeof globalThis !== 'undefined' ? globalThis : this);
