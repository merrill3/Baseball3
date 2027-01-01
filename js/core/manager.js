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
  // CPU.steal.when: how much more (or less) often the lead runner goes, by the outs and the pitcher's hand (k 0 second, 1 third) and by their side's lead, before the 7th and from it on.
  function whenFactor(W, d, g, k) {
    const x = g.score[d.side] - g.score[1 - d.side], F = g.teams[1 - d.side];
    const s = x <= -4 ? 0 : x <= -2 ? 1 : x < 0 ? 2 : x === 0 ? 3 : x === 1 ? 4 : x <= 3 ? 5 : 6;
    return W.outs[k][g.outs] * (k && W.score3 ? W.score3[s] : W.score[g.inning >= 7 ? 1 : 0][s]) * W.hand[k][F.players[F.pitcher].throws === 'L' ? 1 : 0];
  }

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


  // Where he aims this pitch (R2.4 steps 4b10b, c and e; CPU.pitch.place): round one place for the type, the batter's side (0 same, 1 opposite)
  // and the count, feet to his arm side and up, with a small scatter on the miss's axis (B3.pitch.onAxis). The place moves with the pitcher:
  // his own draws, Zone Intent, and how far he misses (Command and his hidden part), in or out from the zone's middle.
  function placeOf(W, type, side, count, pit, who, r) {
    const Z = B3.data.ZONE, X = B3.tune.PITCH.miss, at = W.at[type][side], mid = (Z.bottom + Z.top) / 2, balls = Math.floor(count / 3), two = count % 3 === 2 && balls < 3;
    // The count's group: 0 the first pitch, 1 behind (1-0, 2-0, 2-1), 2 even or 0-1, 3 two strikes, 4 three balls.
    const k = balls === 3 ? 4 : two ? 3 : count === 0 ? 0 : count === 1 || count === 4 ? 2 : 1;
    // His own place against the league's (own: W.own's SDs x his hidden draws); a starter's narrowed by PITCH.miss.regular (B3.pitch.missSize).
    const o = pit.own && pit.own.type[type], N = W.own, reg = pit.relief ? 1 : X.regular.share, all = k === 4 ? N.three : 1;
    const mine = (i) => (o ? reg * (all * (N.all[i] * pit.own.all[i] + N.type[i] * o.place[i] + N.side[i] * o.side[side][i] + N.bat[i] * pit.own.bat[side][i]) +
      N.count[k][i] * o.count[k][i] + (k === 2 || k === 3 ? N.ahead[k - 2][i] * o.ahead[i] : 0)) : 0);
    let a = at[0][count] + mine(0), z = at[1][count] + mine(1);
    // Out from the middle of the zone x e^far: nearer in the wider he misses (room; MLB's: .6 ft nearer for a ft more of scatter, less with
    // three balls), farther out for a nibbler.
    const aim = balls === 3 ? 0 : pit.aim || 0, z0 = X.size[type], z1 = B3.pitch.missSize(X, type, pit, 0);
    const e = Math.exp(-W.room[k] * Math.log(z1[0] * z1[1] / (z0[0] * z0[1])) / 2 - W.intent * aim * reg);
    a *= e; z = mid + (z - mid) * e;
    const s = W.spread[type], q = B3.pitch.onAxis(pit, W.axis + (W.turn[type] || 0), r.normal(0, s[0][count]), r.normal(0, s[1][count])), x = a + q.arm;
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
      if (lead === 1 && g.handed) return { runners: [1] }; // step 7b2u13: handed a start, they go
      if (p < S.min[k]) return null;
      let go = S.rate[k] * Math.min(1, (p - S.min[k]) / (S.full[k] - S.min[k]));
      if (S.when) go *= whenFactor(S.when, d, g, k); // step 7b2u2 (state.md 659), a lever
      else if (g.outs === 2) go *= S.twoOut;
      go *= Math.exp(S.green * (run.speed - B3.tune.RUN.speed)); // the green light: fast runners are sent more often (Session 20)
      if (S.habit !== null) go *= Math.exp(S.habit * (run.stealHabit || 0)); // step 7b2u4, a lever
      if (!g.rng.chance(go)) return null;
      return { runners: lead === 2 && g.bases[0] ? [1, 2] : [lead] };
    },

    // The type: B3.ratings.pitchWeight (its usual share, its movement, the batter's side, the count, runners, the time through
    // the order). The target: placeOf.
    pitch: function (d, g) {
      const P = C().pitch, r = g.rng;
      const pit = g.teams[d.side].inp[d.pitcher].pit;
      const who = B3.pitch.who(g), side = who.bats === who.throws ? 0 : 1, count = d.balls * 3 + d.strikes; // R2.4 step 4: the batter's side, the count,
      // runners and the time through the order; the pitch's own pull by its movement (as the hooks read it at the norm's release and the mean park)
      const fb = (g.bases[1] || g.bases[2] ? P.runners : 1) * (g.teams[d.side].used[0] === d.pitcher ? P.times[Math.min(who.seen, 2)] : 1);
      const w = d.pitches.map((t) => B3.ratings.pitchWeight(t, pit.relief, B3.ratings.usePull(t, B3.tune.moveExpect(t, pit.q[t] || 0, pit.spin, pit.resid[t]), pit.resid[t] && pit.resid[t].u), t === pit.putAway, side, count, fb));
      const type = d.pitches[r.weighted(w)];
      return placeOf(P.place, type, side, count, pit, who, r);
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
    // pop-up, unless CPU.tagup.anyFly (state.md 550; off) and an outfielder caught it.
    tagup: function (d, g) {
      const high = d.code === 'PO' && !(C().tagup.anyFly && ['LF', 'CF', 'RF'].indexOf(d.fielder) >= 0);
      if (high || !g.play || !g.play.meta) return { go: false };
      const need = C().tagup.need[d.from];
      if (need === undefined) return { go: false };
      const run = g.teams[d.side].inp[d.runner].run;
      // With the runner's clock on (BALL.clock, state.md 575; off): his error is the clock's, and he goes if the chance he sees is at least the
      // one his ask in seconds is worth. need's own value isn't read then.
      if (B3.tune.BALL.clock) {
        const q = B3.ball.tagupAsk(g, d.from, run);
        return { go: B3.ball.tagupOdds(g, g.play, d.from, g.rng.normal(0, q.sd)) >= 1 / (1 + Math.exp(-q.ask / B3.tune.BALL.playSd)) };
      }
      return { go: B3.ball.tagupOdds(g, g.play, d.from, g.rng.normal(0, run.judge)) >= need };
    }
  };

  B3.manager = { cpu: cpu, load: load, hook: hook, done: done, past: past, placeOf: placeOf };
})(typeof globalThis !== 'undefined' ? globalThis : this);
