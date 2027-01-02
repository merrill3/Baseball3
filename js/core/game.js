// Game state and rules, played pitch by pitch through decision points. Logic file: no DOM.
//
// One engine for every game type (owner's choice). The engine stops at each choice and waits for an
// answer; in a simulated game the CPU (B3.manager.cpu) answers all of them, and in a game you play the
// UI answers your side's. The game is plain data plus its B3.rng, so it repeats exactly from a seed.
//
//   const g = B3.game.create({ type, innings, away, home, rng });
//   g.pending                   the decision waiting for an answer (null once g.over)
//   B3.game.answer(g, answer)   applies it and moves on to the next decision
//   B3.game.play(g, [awayController, homeController])   answers everything; a missing controller,
//                               or a missing kind in one, falls back to B3.manager.cpu
//   B3.game.sim(opts)           create + play with the CPU on both sides
//
// Decisions (pending.kind, who answers, the answer):
//   change  fielding side, before every pitch     null, or { pitcher: id } from pending.bullpen (or, once that is
//                                                 empty, from pending.resting: the tired arms, if any)
//   steal   batting side, before a pitch, only    null, or { runners: [base, ...] } from pending.runners
//           when a runner can go                  (1 = the runner on first; he can go only if second is
//                                                 open or its runner goes too)
//   pitch   fielding side                         { type, x, z }: a type from pending.pitches; the target
//                                                 in feet (B3.data.ZONE)
//   swing   batting side, with the pitch thrown   { swing: false }, or { swing: true, timing: ms }
//                                                 (ms from perfect timing: below 0 early, above 0 late)
//   tagup   batting side, after a catch, for      { go: true } or { go: false }
//           the lead runner (pending.dist: how deep the catch was, in feet)
//
// Bases are an array [first, second, third] of runners { id, resp, earned } (resp: the pitcher charged
// if he scores). Pitches and swings go through B3.pitch; balls in play, steals and tag-ups through
// B3.ball (step 1.2). After each ball in play, g.lastPlay holds its play script (not in the log).
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  // Extra innings and the mercy rule by game type (DESIGN.md section 2).
  const TYPES = {
    regular: { placedRunner: true, maxExtras: null, mercy: false },
    spring: { placedRunner: true, maxExtras: null, mercy: false },
    postseason: { placedRunner: false, maxExtras: null, mercy: false },
    quick: { placedRunner: false, maxExtras: 3, mercy: true } // no runner on second: Claude's default
  };
  const MERCY = { runs: 10, innings: 7, gameInnings: 9 };
  const MAX_INNINGS = 60; // a guard against a rules bug, never reached in play

  function fail(msg) { throw new Error('B3.game: ' + msg); }

  function rulesFor(type, innings) {
    const t = TYPES[type];
    if (!t) fail('unknown game type "' + type + '" (regular, spring, postseason or quick)');
    let n = 9;
    if (type === 'quick') {
      n = innings === undefined ? 9 : innings;
      if (n !== 1 && n !== 3 && n !== 9) fail('a Quick Game has 1, 3 or 9 innings');
    } else if (innings !== undefined && innings !== 9) {
      fail('league games have 9 innings');
    }
    return {
      type: type,
      innings: n,
      placedRunner: t.placedRunner,
      lastInning: t.maxExtras === null ? null : n + t.maxExtras, // tied after this inning: a tie
      mercy: t.mercy && n === MERCY.gameInnings ? { runs: MERCY.runs, innings: MERCY.innings } : null
    };
  }

  function has(obj, key) { return Object.prototype.hasOwnProperty.call(obj, key); }

  function checkHands(p, id, label) {
    const H = B3.data.HANDS;
    if (p.bats !== undefined && H.bats.indexOf(p.bats) < 0) fail(label + ': ' + id + ' bats ' + p.bats + ' (R, L or S)');
    if (p.throws !== undefined && H.throws.indexOf(p.throws) < 0) fail(label + ': ' + id + ' throws ' + p.throws + ' (R or L)');
  }

  function checkPitcher(players, id, label) {
    if (!has(players, id)) fail(label + ': pitcher ' + id + ' is not in players');
    const p = players[id].pitches;
    if (!Array.isArray(p) || p.length === 0 || !p.every((c) => has(B3.data.PITCH, c))) {
      fail(label + ': pitcher ' + id + ' needs a list of pitch types from B3.data.PITCHES');
    }
  }

  // A team as the engine keeps it. Input: { id, name, players: {id: {name, bats?, throws?, pitches?,
  // role?, ratings?, arsenal?, tendencies?, sim?}} (bats R, L or S and throws R or L, both R if missing;
  // ratings, arsenal and tendencies as in B3.ratings; sim overrides the rating hooks),
  // lineup: [{ id, pos }] x 9 in batting order, pitcher: id (the starter), bullpen: [id], roles?: { id: role } (the day's
  // bullpen roles, B3.staff, Session 39; else each player's own role), resting?: [id] (R2.4 step 4e: the pitchers who should rest today, the least tired first; they can
  // come in only once the bullpen is empty) }.
  function makeSide(t, label) {
    if (!t || typeof t !== 'object' || !t.players || !Array.isArray(t.lineup)) fail(label + ': a team needs players and a lineup');
    if (t.lineup.length !== 9) fail(label + ': the lineup needs 9 players');
    const lineup = [], pos = {}, byPos = {};
    for (const slot of t.lineup) {
      if (!slot || !has(t.players, slot.id)) fail(label + ': lineup player ' + (slot && slot.id) + ' is not in players');
      if (has(pos, slot.id)) fail(label + ': ' + slot.id + ' is in the lineup twice');
      if (B3.data.LINEUP_POS.indexOf(slot.pos) < 0) fail(label + ': bad lineup position ' + slot.pos);
      if (has(byPos, slot.pos)) fail(label + ': two players at ' + slot.pos);
      lineup.push(slot.id); pos[slot.id] = slot.pos; byPos[slot.pos] = slot.id;
    }
    checkPitcher(t.players, t.pitcher, label);
    if (has(pos, t.pitcher)) fail(label + ': the pitcher is in the lineup (the designated hitter bats for the pitcher)');
    const bullpen = Array.isArray(t.bullpen) ? t.bullpen.slice() : [];
    const seen = {};
    for (const id of bullpen) {
      checkPitcher(t.players, id, label);
      if (id === t.pitcher || has(pos, id) || has(seen, id)) fail(label + ': bullpen pitcher ' + id + ' is listed twice');
      seen[id] = true;
    }
    const resting = Array.isArray(t.resting) ? t.resting.slice() : [];
    for (const id of resting) {
      checkPitcher(t.players, id, label);
      if (id === t.pitcher || has(pos, id) || has(seen, id)) fail(label + ': resting pitcher ' + id + ' is listed twice');
      seen[id] = true;
    }
    const live = {};
    live[t.pitcher] = newLive();
    // The physics inputs (rating hooks) for everyone who can play: the lineup and the staff.
    const inp = {};
    for (const id of lineup.concat([t.pitcher], bullpen, resting)) {
      checkHands(t.players[id], id, label);
      inp[id] = B3.ratings.inputs(t.players[id]);
    }
    return {
      id: t.id, name: t.name || t.id, code: t.code || t.id,
      players: t.players,
      lineup: lineup, pos: pos, byPos: byPos,
      spot: 0, // index in lineup of the batter due up
      pitcher: t.pitcher, used: [t.pitcher], bullpen: bullpen, roles: t.roles || null,
      resting: resting, called: [], // the tired arms left, and those called in (step 4e)
      live: live, // per pitcher this game: { pitches, outs, runs, bf, seen: { batter id: times faced } }, for in-game choices
      inp: inp // per player: B3.ratings.inputs (bats, throws, bat, pit, fld, run)
    };
  }

  function newLive() { return { pitches: 0, outs: 0, runs: 0, bf: 0, seen: {} }; }

  function bat(g) { return g.teams[g.half]; }
  function fld(g) { return g.teams[1 - g.half]; }
  function batterId(g) { const b = bat(g); return b.lineup[b.spot]; }

  // Every log event starts with the inning (i) and half (h: 0 top, 1 bottom).
  function emit(g, e) {
    const out = { i: g.inning, h: g.half };
    for (const k in e) out[k] = e[k];
    if (g.er && (ER_EVENTS[out.e] || out.fe)) earnedStep(g.er, out, g.walkoff); // the earned-run rule sets each run's er flag (R2.3r5)
    g.log.push(out);
    return out;
  }

  function create(opts) {
    opts = opts || {};
    if (!B3.rng.is(opts.rng)) fail('create needs opts.rng, made by B3.rng.create (there is no default generator)');
    const rules = rulesFor(opts.type || 'regular', opts.innings);
    const g = {
      rules: rules,
      teams: [makeSide(opts.away, 'away'), makeSide(opts.home, 'home')],
      inning: 1, half: 0, outs: 0, balls: 0, strikes: 0,
      bases: [null, null, null],
      score: [0, 0],
      line: [[], []], // runs by inning, per team
      halfRuns: 0,
      halfPitches: 0, // pitches thrown this half-inning (0: it hasn't started; step 1.4)
      walkoff: false,
      log: [],
      over: false, result: null,
      pending: null,
      steal: null, // runners going on this pitch: [{ from: base index, runner }]
      pitch: null, // the pitch thrown, waiting on the swing decision
      play: null, // a caught ball waiting on the tag-up decision
      lastPlay: null, // the last ball in play: { i, h, b, res, script } (the script is for the field view)
      rng: opts.rng,
      park: opts.park || null // the home team's park (B3.teams; Session 31), or none for the standard park
    };
    if (g.teams[0].id === g.teams[1].id) fail('the two teams need different ids');
    // The day's air (R2.3c3, the architect's choice, state.md 202): one draw a game, at its start, for the batted ball's flight
    // only (density x (1 + BALL.airSd z); B3.pitch puts it in each contact). Pitches don't read it. Claude's default: drawn from
    // a side generator seeded by the game's own state at its start, so the game's stream isn't moved (the same game, pitch for
    // pitch, up to its first ball in play) and the draw still repeats from the seed.
    g.airZ = Math.round(B3.rng.create('air:' + g.rng.save().join(',')).normal(0, 1) * 1000) / 1000;
    startHalf(g);
    askChange(g);
    return g;
  }

  function startHalf(g) {
    g.outs = 0; g.balls = 0; g.strikes = 0; g.halfRuns = 0; g.halfPitches = 0;
    g.er = newEarned(); // the earned-run rule's reconstruction of this half (R2.3r5)
    g.bases = [null, null, null];
    if (g.rules.placedRunner && g.inning > g.rules.innings) {
      // The runner on second is the batter before this inning's leadoff hitter. His run is unearned.
      const b = bat(g);
      const id = b.lineup[(b.spot + 8) % 9];
      g.bases[1] = { id: id, resp: fld(g).pitcher, earned: false, placed: true };
      emit(g, { e: 'placed', r: id, base: 2 });
    }
  }

  // ---- Decisions ----

  function askChange(g) {
    const f = fld(g);
    g.pending = { kind: 'change', side: 1 - g.half, pitcher: f.pitcher, bullpen: f.bullpen.slice() };
    if (!f.bullpen.length && f.resting.length) g.pending.resting = f.resting.slice(); // the bullpen is empty: the tired arms (step 4e)
  }

  function stealOptions(g) {
    const b = g.bases, out = [];
    if (b[0] && (!b[1] || !b[2])) out.push(1); // second open, or its runner can go too
    if (b[1] && !b[2]) out.push(2); // no steal of home (Claude's default)
    return out;
  }

  // A start handed to the runner on first (STEAL.handed): null, or { feet: off the base at release, early: the catcher will hold the ball }. One number drawn.
  function handStart(g) {
    const ST = B3.tune.STEAL, f = fld(g), k = f.players[f.pitcher].throws === 'L' ? 1 : 0, u = g.rng.next(), e = ST.handed.early[k], b = ST.handed.big[k];
    if (u >= e + b) return null;
    const early = u < e, q = early ? ST.handedFeet.early : ST.handedFeet.big, x = (early ? u / e : (u - e) / b) * (q.length - 1), i = Math.min(Math.floor(x), q.length - 2);
    return { feet: q[i] + (x - i) * (q[i + 1] - q[i]), early: early };
  }

  function askStealOrPitch(g) {
    const runners = stealOptions(g);
    if (runners.length && B3.tune.STEAL.try) g.stealJump = g.rng.normal(0, 1); // step 7b2u6: this pitch's jump
    if (B3.tune.STEAL.handed) g.handed = runners.length === 1 && runners[0] === 1 ? handStart(g) : null; // step 7b2u13: a start handed to them
    if (runners.length) g.pending = { kind: 'steal', side: g.half, runners: runners };
    else askPitch(g);
  }

  function askPitch(g) {
    const f = fld(g);
    g.pending = {
      kind: 'pitch', side: 1 - g.half, pitcher: f.pitcher, batter: batterId(g),
      pitches: f.players[f.pitcher].pitches.slice(), balls: g.balls, strikes: g.strikes
    };
  }

  function askSwing(g) {
    const p = g.pitch;
    g.pending = {
      kind: 'swing', side: g.half, batter: batterId(g), balls: g.balls, strikes: g.strikes,
      pitch: { type: p.type, speed: p.speed, x: p.x, z: p.z, zone: p.zone, ms: p.ms }
    };
  }

  function isObj(a) { return a !== null && typeof a === 'object'; }

  function answer(g, a) {
    const d = g.pending;
    if (!d) fail('answer: no decision is waiting (the game is over)');
    switch (d.kind) {
      case 'change': {
        let id = null;
        if (a !== null && a !== undefined) {
          if (!isObj(a)) fail('change: answer null or { pitcher: id }');
          if (a.pitcher !== undefined && a.pitcher !== null) {
            if (d.bullpen.indexOf(a.pitcher) < 0 && !(d.resting && d.resting.indexOf(a.pitcher) >= 0)) fail('change: ' + a.pitcher + ' is not an available reliever');
            id = a.pitcher;
          }
        }
        g.pending = null;
        if (id !== null) bringIn(g, id);
        askStealOrPitch(g);
        break;
      }
      case 'steal': {
        let bases = [];
        if (a !== null && a !== undefined) {
          if (!isObj(a) || !Array.isArray(a.runners)) fail('steal: answer null or { runners: [base, ...] }');
          bases = a.runners;
        }
        for (const base of bases) if (d.runners.indexOf(base) < 0) fail('steal: no runner can go from base ' + base);
        if (bases.some((b, i) => bases.indexOf(b) !== i)) fail('steal: a runner is listed twice');
        if (bases.indexOf(1) >= 0 && g.bases[1] && bases.indexOf(2) < 0) fail('steal: the runner on first can go only if the runner on second goes too');
        g.pending = null;
        g.steal = bases.length ? bases.map((base) => ({ from: base - 1, runner: g.bases[base - 1] })) : null;
        askPitch(g);
        break;
      }
      case 'pitch': {
        if (!isObj(a) || d.pitches.indexOf(a.type) < 0) fail('pitch: the type must be one of ' + d.pitches.join(', '));
        if (!Number.isFinite(a.x) || !Number.isFinite(a.z)) fail('pitch: the target needs numbers x and z');
        g.pending = null;
        // His speed today (R2.1b, PITCH.daySd; B3.pitch's fastball): one draw a game, before his first pitch.
        const lv = fld(g).live[fld(g).pitcher], dsd = B3.tune.PITCH.daySd;
        if (lv && lv.day === undefined) lv.day = dsd ? Math.round(g.rng.normal(0, dsd) * 100) / 100 : 0;
        g.pitch = B3.pitch.throw(g, a);
        askSwing(g);
        break;
      }
      case 'swing': {
        if (!isObj(a) || typeof a.swing !== 'boolean') fail('swing: answer { swing: false } or { swing: true, timing: ms }');
        if (a.swing && !Number.isFinite(a.timing)) fail('swing: a swing needs a timing in ms');
        g.pending = null;
        // R2.3r6: catcher's interference, one chance a plate appearance (ERR.ci), at the batter's first swing of it: the bat
        // meets the catcher's glove, the batter is awarded first (an error on the catcher). Claude's default: a plate
        // appearance with no swing has none (Statcast logs the pitch as a foul, so the batter swung).
        if (a.swing && !g.paSwung) {
          g.paSwung = 1;
          const ci = B3.tune.ERR.ci;
          if (ci && g.rng.chance(ci)) { pitchDone(g, a, { r: 'I' }); if (!g.pending) settle(g); break; }
        }
        const out = B3.pitch.resolve(g, g.pitch, a);
        if (out.r === 'X') {
          const play = B3.ball.inPlay(g, out.contact, B3.ball.goers(g));
          if (play.foul) { out.r = 'F'; out.fe = play.err; g.lastPlay = { i: g.inning, h: g.half, b: batterId(g), res: 'F', script: play.script }; }
          else out.play = play;
        }
        pitchDone(g, a, out);
        if (!g.pending) settle(g);
        break;
      }
      case 'tagup': {
        if (!isObj(a) || typeof a.go !== 'boolean') fail('tagup: answer { go: true } or { go: false }');
        g.pending = null;
        const play = g.play;
        g.play = null;
        const tag = a.go ? { from: d.from - 1, ok: B3.ball.tagup(g, play, d.from) } : null;
        finishPlay(g, play, tag);
        settle(g);
        break;
      }
      default:
        fail('answer: unknown decision ' + d.kind);
    }
    if (!g.over && !g.pending) askChange(g);
    return g.pending;
  }

  function bringIn(g, id) {
    const f = fld(g);
    if (f.bullpen.indexOf(id) >= 0) f.bullpen.splice(f.bullpen.indexOf(id), 1);
    else { f.resting.splice(f.resting.indexOf(id), 1); f.called.push(id); }
    emit(g, { e: 'sub', side: 1 - g.half, out: f.pitcher, in: id });
    f.pitcher = id;
    f.used.push(id);
    f.live[id] = newLive();
    // A pitcher who comes in before the half's first pitch takes over the placed runner (review fix, step 1.4).
    if (g.halfPitches === 0) for (const r of g.bases) if (r && r.placed) r.resp = id;
  }

  // ---- Pitches ----

  function round2(x) { return Math.round(x * 100) / 100; }

  function pitchDone(g, a, out) {
    const f = fld(g), p = g.pitch;
    f.live[f.pitcher].pitches++;
    g.halfPitches++;
    const ev = { e: 'pitch', p: f.pitcher, b: batterId(g), t: p.type, v: p.speed, x: round2(p.x), z: round2(p.z), c: g.balls + '-' + g.strikes, r: out.r };
    if (a.swing) { ev.tm = a.timing; if (out.bat !== undefined) ev.bat = out.bat; }
    // Contact with a measured exit speed: every ball in play and every foul (from Session 33 also those fouled back or away).
    if (out.contact) { ev.ev = out.contact.ev; ev.la = out.contact.la; ev.sp = out.play && out.play.sp !== undefined ? out.play.sp : out.contact.sp; } // sp: where it was fielded; a foul's, off the bat
    else if (out.ev !== undefined) { ev.ev = out.ev; if (out.la !== undefined) ev.la = out.la; } // a foul back or away: exit speed (Session 33) and launch angle (520), no direction
    if (out.fe) ev.fe = out.fe; // a foul fly dropped: the fielder's error, the batter still up (state.md 517)
    emit(g, ev);
    g.pitch = null;
    const steal = g.steal;
    g.steal = null;
    // The plate appearance goes on after this pitch (R2.3r3: only then can a balk or pickoff throw come before the next one).
    const open = out.r === 'F' || (out.r === 'B' && g.balls < 3) || ((out.r === 'C' || out.r === 'S') && g.strikes < 2);
    switch (out.r) {
      case 'B': // ball
        g.balls++;
        if (g.balls === 4) walk(g, steal, p);
        else if (!wildPitch(g, p)) runSteal(g, steal, p); // a wild pitch or passed ball moves the runners instead (R2.3r3)
        break;
      case 'C': // called strike
      case 'S': // swinging strike
        g.strikes++;
        if (g.strikes === 3) { if (!droppedThird(g, p)) { strikeout(g); runSteal(g, steal, p); } } // R2.3r3: strike three in the dirt
        else if (!wildPitch(g, p)) runSteal(g, steal, p);
        break;
      case 'F': // foul: runners go back
        if (g.strikes < 2) g.strikes++;
        break;
      case 'X': // in play (runners who were stealing got their jump in B3.ball)
        inPlay(g, out.play);
        break;
      case 'H': // hit by the pitch (Session 37): the ball is dead, so runners who were stealing go back unless forced
        award(g, 'HBP');
        break;
      case 'I': // R2.3r6: catcher's interference: the ball is dead, the batter takes first, forced runners move up (as HBP)
        award(g, 'CI');
        break;
      default:
        fail('the pitch result must be B, C, S, F, X, H or I, not ' + out.r);
    }
    if (open) betweenPitches(g);
  }

  // ---- Wild pitches, passed balls, balks, pickoff-throw errors, the dropped third strike (R2.3r3; B3.tune.WP) ----

  function wpCell(p) {
    const W = B3.tune.WP;
    if (Math.abs(p.x) <= 1 && p.z >= 1.5 && p.z <= 3.5) return null; // the core: a pitch the catcher always holds
    const d = p.z - W.szBot, w = Math.abs(p.x) - B3.data.ZONE.halfWidth;
    let row = 0, col = 0;
    while (row < W.depth.length && d >= W.depth[row]) row++;
    while (col < W.wide.length && w >= W.wide[col]) col++;
    return [row, col];
  }

  function anyOn(g) { return !!(g.bases[0] || g.bases[1] || g.bases[2]); }

  // Every runner moves up one base, the runner on third scores (whether its run is earned is the earned-run rule's: earnedStep).
  function moveAll(g, ev) {
    const b = g.bases, sc = { sc: [] };
    ev.bs = b.map((r) => (r ? r.id : null));
    if (b[2]) scoreRun(g, sc, b[2]);
    b[2] = b[1]; b[1] = b[0]; b[0] = null;
    ev.to = b.map((r) => (r ? r.id : null));
    ev.sc = sc.sc;
    emit(g, ev);
  }

  // After a ball or a strike that doesn't end the plate appearance: a wild pitch or a passed ball, by where the pitch went.
  function wildPitch(g, p) {
    const W = B3.tune.WP;
    if (!W || !W.scale || !anyOn(g) || g.outs >= 3) return false;
    const cell = wpCell(p);
    if (!cell) return false;
    const chance = W.grid[cell[0]][cell[1]] * W.scale;
    if (!chance || !g.rng.chance(chance)) return false;
    const f = fld(g), pb = g.rng.chance(W.pbShare);
    moveAll(g, pb ? { e: 'pb', p: f.pitcher, c: f.byPos.C } : { e: 'wp', p: f.pitcher });
    return true;
  }

  // Between pitches of a plate appearance with runners on: a balk (earned) or a pickoff throw that gets away (E-1, unearned).
  function betweenPitches(g) {
    const W = B3.tune.WP;
    if (!W || !W.bk || !anyOn(g) || g.outs >= 3 || g.walkoff || g.over || g.pending) return;
    if (!g.rng.chance(W.bk)) return;
    const f = fld(g), balk = g.rng.chance(W.bkShare);
    moveAll(g, { e: balk ? 'bk' : 'poe', p: f.pitcher });
  }

  // Strike three in the dirt with first open or two out: it gets by the catcher and the batter takes first (forced runners
  // move up). A strikeout for the pitcher and the batter, no out. Claude's default: the dirt is the grid's two lowest rows.
  function droppedThird(g, p) {
    const W = B3.tune.WP;
    if (!W || !W.k3 || (g.bases[0] && g.outs < 2)) return false;
    if (p.z - W.szBot >= W.depth[1]) return false;
    if (!g.rng.chance(W.k3)) return false;
    const pa = newPA(g, 'K');
    pa.k3 = 1;
    const b = g.bases;
    if (b[0]) {
      if (b[1]) {
        if (b[2]) scoreRun(g, pa, b[2]);
        b[2] = b[1];
      }
      b[1] = b[0];
    }
    b[0] = { id: pa.b, resp: pa.p, earned: true };
    finishPA(g, pa);
    return true;
  }

  function newPA(g, res) {
    const f = fld(g);
    return { e: 'pa', b: batterId(g), p: f.pitcher, res: res, out: 0, rbi: 0, sc: [] };
  }

  // Ends a plate appearance: logs it, moves the lineup on, resets the count.
  function finishPA(g, pa) {
    const b = bat(g), f = fld(g);
    pa.o = g.outs;
    pa.bs = g.bases.map((r) => (r ? r.id : null));
    g.paSwung = 0; // R2.3r6: the next plate appearance's first swing can be catcher's interference
    emit(g, pa);
    const live = f.live[pa.p];
    live.bf++;
    live.seen[pa.b] = (live.seen[pa.b] || 0) + 1; // familiarity (B3.pitch): times this batter has faced him
    b.spot = (b.spot + 1) % 9;
    g.balls = 0; g.strikes = 0;
  }

  function addOuts(g, n) {
    g.outs += n;
    const f = fld(g);
    f.live[f.pitcher].outs += n;
  }

  // A run scores. Its er flag (earned) is set when the event is logged, by the earned-run rule below (earnedStep).
  function scoreRun(g, pa, runner) {
    g.score[g.half]++;
    g.halfRuns++;
    pa.sc.push({ r: runner.id, p: runner.resp, er: 0, te: 0 });
    fld(g).live[runner.resp].runs++;
    if (g.half === 1 && g.inning >= g.rules.innings && g.score[1] > g.score[0]) g.walkoff = true;
  }

  // ---- The earned-run rule (MLB's Official Scoring Rule 9.16; rebuilt in R2.3r5, state.md 321) ----
  // The scorer replays the half-inning without the errors and passed balls (the reconstruction, "R"), giving the pitcher the
  // benefit of the doubt, and a run is earned only if R scores it before R's third out. It reads only the logged events of
  // the half (pa, wp, pb, bk, poe, sb, cs, adv, placed, sub), so it repeats from the log; it is checked against an independent
  // re-scorer, tools/lib/audit/r23r4/rescore.js (the packet's answer key), whose conventions it follows:
  //  - Each runner in R has a base there: the real base minus the bases an error, a passed ball or a pickoff throw that got
  //    away gave the runner (9.16(c): a run helped on by one is unearned unless R scores it anyway). Hits, walks, outs,
  //    steals, wild pitches and balks move R's runners as they moved the real ones. Two runners can't share a base in R: a
  //    runner caught up from behind pushes the one ahead (who may score in R).
  //  - A batter who reaches on a fielding error or on catcher's interference is out in R (counted toward R's third out) and
  //    is not in it (9.16(b)): that plate appearance's run is never earned (a batter up again in the half starts afresh).
  //    R2.3r6, the strict reading (the architect's ruling, state.md 335 ruling 1; Claude's default to keep it flat, with no
  //    "certain advance" exception): on that play the other runners hold their bases in R, since the batter is out in
  //    errorless play and nothing forces them (9.16's benefit of the doubt to the pitcher). The placed runner of extra
  //    innings is not in R either (9.16(g)), and an out made on a runner outside R isn't an out in R.
  //  - A batter whose time at bat a dropped foul fly prolonged ('fe' on the pitch, state.md 517) is an out in R (9.16(b)): reaching base
  //    any way at all, the batter is outside R and the other runners hold there, as on an error.
  //  - A batter who reaches on a dropped third strike is in R (a wild pitch's: the pitcher's responsibility).
  //  - Once R has three outs, every later run of the half is unearned. On the play that makes R's third out, its runs are
  //    unearned if that out is the batter's or a force (a fielder's choice, a double play), or a runner's on an out.
  //  - A play's earned runs are as many as R scores on it, capped at the real runs; they go first to the scorers R scored.
  //    Claude's defaults where the rule's text and the answer key part (state.md 321, for the architect's ruling): a runner
  //    who reached on an error or was placed never gets one (9.16(a)(3), (g)); on a walk-off the runners left on base aren't
  //    outs; the trailing runner who moves up when the lead runner is caught stealing ('adv') moves up in R too.
  //  - 9.16(i), kept from Session 64: a reliever gets no benefit from the errors made before entering. For a run charged to a
  //    reliever, R's outs count without the batters who reached on errors before the reliever came in.
  //  - R2.3r6: each run also gets a team-level flag (te), the same reconstruction without 9.16(i)'s reliever clause: the
  //    team's earned runs as Baseball-Reference counts them (its team ER isn't the pitchers' sum: state.md 337, fix (h)).
  //    A steal throw that gets away ('sbe') helps like a pickoff throw that gets away.
  const ER_EVENTS = { pa: 1, wp: 1, pb: 1, bk: 1, poe: 1, sbe: 1, sb: 1, cs: 1, adv: 1, placed: 1, sub: 1 };
  const ROE_RES = { E: 1, CI: 1 }; // R2.3r6: the batter is out in R, the play's other runners hold
  const R_OUT_RES = { GO: 1, FO: 1, LO: 1, PO: 1, SF: 1, SH: 1, DP: 1, K: 1 };
  const NOT_VOID_RES = { '1B': 1, '2B': 1, '3B': 1, HR: 1, BB: 1, HBP: 1 };

  function newEarned() {
    // act: real bases before the next event (ids); rp: each runner in R and its base there (1-3); out: runners outside R
    // ('placed' | 'roe'); ab: real base after the last event (4 scored on it, 0 gone), R's order between equal bases;
    // outs: R's outs; eOuts: the batters who reached on errors (R's outs they took away); eIn: eOuts when each reliever came in.
    return { act: [null, null, null], rp: {}, out: {}, ab: {}, outs: 0, eOuts: 0, eIn: {}, muff: null };
  }

  // R's runners in base order, lead first (ties: the real base after the event, then the order they joined R).
  function rOrder(E) {
    return Object.keys(E.rp).sort((x, y) => (E.rp[y] - E.rp[x]) || ((E.ab[y] || 0) - (E.ab[x] || 0)));
  }

  // Runners caught up from behind push the runner ahead; R's runners at 4 score in R (added to scored when given).
  function rSettle(E, scored) {
    const ids = rOrder(E);
    for (let k = ids.length - 1; k >= 1; k--) if (E.rp[ids[k]] >= E.rp[ids[k - 1]]) E.rp[ids[k - 1]] = E.rp[ids[k]] + 1;
    for (const id of rOrder(E)) if (E.rp[id] >= 4) { if (scored) scored[id] = 1; delete E.rp[id]; }
  }

  function setAb(E, after, scored) {
    for (const id in E.ab) E.ab[id] = scored[id] ? 4 : 0;
    after.forEach((id, k) => { if (id) E.ab[id] = k + 1; });
  }

  // Replays one half-inning's logged events through the rule (tests and tools): a copy of each event with its runs' er
  // flags set as the rule sets them. walkoff: the half ended the game on its last plate appearance.
  function earnedHalf(events, walkoff) {
    const E = newEarned(), out = [];
    events.forEach((e, n) => {
      const c = JSON.parse(JSON.stringify(e));
      if (ER_EVENTS[c.e] || c.fe) earnedStep(E, c, !!walkoff && n === events.length - 1);
      out.push(c);
    });
    return out;
  }

  // The bases an error gave one runner: that runner's own (err.n, ERR.onHit, step 7b2y3b), or the one number for all.
  function errBases(err, id) { return err.n ? err.n[err.r.indexOf(id)] : err.bases || 1; }
  function earnedStep(E, e, walkoff) {
    if (e.e === 'pitch') { E.muff = e.b; return; } // a dropped foul fly: this batter should be out
    if (e.e === 'sub') { E.eIn[e.in] = E.eOuts; return; } // 9.16(i): the errors before the reliever came in
    if (e.e === 'placed') { E.act[e.base - 1] = e.r; E.out[e.r] = 'placed'; E.ab[e.r] = e.base; return; }
    if (e.e === 'sb' || e.e === 'adv') {
      const from = e.from, to = e.e === 'sb' ? from + 1 : e.to;
      if (E.rp[e.r] !== undefined) E.rp[e.r] = Math.min(3, E.rp[e.r] + (to - from));
      E.act[from - 1] = null;
      if (to <= 3) { E.act[to - 1] = e.r; E.ab[e.r] = to; } else E.ab[e.r] = 4;
      rSettle(E, null);
      return;
    }
    if (e.e === 'cs') {
      if (E.rp[e.r] !== undefined) { delete E.rp[e.r]; E.outs++; }
      E.act[e.from - 1] = null; E.ab[e.r] = 0;
      return;
    }
    const between = e.e !== 'pa';
    if (!between) { delete E.out[e.b]; delete E.rp[e.b]; } // a batter up again in the same half starts afresh
    const before = between ? e.bs : E.act.slice(), after = between ? e.to : e.bs, sc = e.sc || [];
    const scored = {};
    for (const s of sc) scored[s.r] = 1;
    const walkoffLeft = {}; // a walk-off clears the bases in the log: the runners left on aren't out
    if (!between && walkoff) for (let k = 0; k < 3; k++) if (before[k] && !scored[before[k]] && after.indexOf(before[k]) < 0) walkoffLeft[before[k]] = 1;
    const dest = (id) => (scored[id] ? 4 : after.indexOf(id) >= 0 ? after.indexOf(id) + 1 : walkoffLeft[id] ? -1 : 0);
    const outsBefore = E.outs;
    // out in R: on an error or interference, or reaching at all after a foul fly was dropped
    const muffed = !between && E.muff === e.b && !(dest(e.b) === 0 && R_OUT_RES[e.res]), roe = !between && (!!ROE_RES[e.res] || muffed);
    if (!between) E.muff = null;
    // the help each runner got (bases): an error's extra base, a passed ball's or a pickoff error's whole move
    const aid = {};
    if (e.e === 'pb' || e.e === 'poe' || e.e === 'sbe') for (let k = 0; k < 3; k++) { const id = before[k]; if (id) aid[id] = dest(id) - (k + 1); }
    if (roe) for (let k = 0; k < 3; k++) { const id = before[k]; if (id && dest(id) > 0) aid[id] = dest(id) - (k + 1); } // the strict reading
    if (e.err && !roe) for (const id of e.err.r || []) if (id !== e.b) aid[id] = (aid[id] || 0) + errBases(e.err, id);
    let runnerOuts = 0;
    for (let k = 0; k < 3; k++) {
      const id = before[k];
      if (!id || E.rp[id] === undefined) continue;
      const d = dest(id);
      if (d === -1) continue; // left on base by a walk-off
      if (d === 0) { delete E.rp[id]; runnerOuts++; continue; }
      let np = E.rp[id] + (d - (k + 1)) - (aid[id] || 0);
      if (e.res === 'HR' && !roe) np = 4; // a home run scores every runner
      E.rp[id] = Math.max(1, np);
    }
    let batterOut = false;
    if (!between) {
      const bd = dest(e.b);
      if (roe) { batterOut = true; E.out[e.b] = 'roe'; E.eOuts++; }
      else if (bd === 0 && R_OUT_RES[e.res]) batterOut = true;
      else if (bd <= 0) E.rp[e.b] = 1; // a walk-off hit: the log leaves the batter off the bases
      else E.rp[e.b] = Math.max(1, bd - ((e.err && (e.err.r || []).indexOf(e.b) >= 0) ? errBases(e.err, e.b) : 0));
    }
    const playOuts = muffed ? Math.max(1, runnerOuts) : runnerOuts + (batterOut ? 1 : 0); // a runner forced after the drop: the batter's out instead
    const voids = !between && outsBefore + playOuts >= 3 &&
      (batterOut || e.res === 'DP' || e.res === 'FC' || (runnerOuts > 0 && !NOT_VOID_RES[e.res]));
    E.outs += playOuts;
    const sR = {};
    setAb(E, after, scored);
    rSettle(E, sR);
    if (sc.length) {
      // as many earned runs as R scored, to R's own scorers first, never to a runner outside R
      const own = (s) => !E.out[s.r] && (s.r === e.b || before.indexOf(s.r) >= 0);
      const order = sc.map((s, n) => n).sort((a, b) => (sR[sc[a].r] && own(sc[a]) ? 0 : 1) - (sR[sc[b].r] && own(sc[b]) ? 0 : 1));
      const nR = Object.keys(sR).length;
      // R's outs before the play, for the pitcher charged with the run (9.16(i): a reliever doesn't count earlier errors)
      const doneFor = (p) => {
        const lost = E.eIn[p] === undefined ? 0 : Math.min(E.eIn[p], outsBefore);
        return outsBefore - lost >= 3 || (voids && outsBefore - lost + playOuts >= 3);
      };
      const doneTeam = outsBefore >= 3 || (voids && outsBefore + playOuts >= 3); // R2.3r6: the team-level count, no 9.16(i)
      let n = 0, nt = 0;
      for (const s of sc) { s.er = 0; s.te = 0; }
      for (const k of order) {
        const s = sc[k];
        if (!own(s)) continue;
        if (n < Math.min(nR, sc.length) && !doneFor(s.p)) { s.er = 1; n++; }
        if (nt < Math.min(nR, sc.length) && !doneTeam) { s.te = 1; nt++; }
      }
    }
    E.act = after.slice();
  }

  function strikeout(g) {
    const pa = newPA(g, 'K');
    pa.out = 1;
    addOuts(g, 1);
    finishPA(g, pa);
  }

  function walk(g, steal, pitch) {
    award(g, 'BB');
    runSteal(g, steal, pitch); // a runner who wasn't forced can still be thrown out
  }

  // A walk (BB) or a hit batter (HBP, Session 37): the batter takes first and forced runners move up. R2.3r6: catcher's
  // interference (CI) the same way: a plate appearance with no at-bat, an error on the catcher (fl 'C'), never ROE's branch.
  function award(g, res) {
    const pa = newPA(g, res);
    if (res === 'CI') pa.fl = 'C';
    const b = g.bases;
    if (b[0]) {
      if (b[1]) {
        if (b[2]) { scoreRun(g, pa, b[2]); pa.rbi++; }
        b[2] = b[1];
      }
      b[1] = b[0];
    }
    b[0] = { id: pa.b, resp: pa.p, earned: true };
    finishPA(g, pa);
  }

  // Steals of the runners still on the base they left. In a double steal the catcher throws to the lead
  // runner; if he is out, the trailing runner moves up without a stolen base (the scoring rule).
  function runSteal(g, steal, pitch) {
    if (!steal || g.outs >= 3 || g.walkoff || g.over) return;
    const going = steal.filter((s) => g.bases[s.from] === s.runner).sort((a, b) => b.from - a.from);
    if (!going.length) return;
    const f = fld(g), lead = going[0];
    const safe = B3.ball.steal(g, lead.from + 1, pitch);
    if (safe) {
      for (const s of going) {
        g.bases[s.from] = null;
        g.bases[s.from + 1] = s.runner;
        emit(g, { e: 'sb', r: s.runner.id, from: s.from + 1, p: f.pitcher });
      }
      // R2.3r6: the catcher's throw on a steal that was safe gets away (ERR.stealThrow a throw; caught stealing unchanged)
      const SE = B3.tune.ERR.steal, st = SE ? SE.p[lead.from === 1 ? 2 : g.bases[2] ? 1 : 0] : B3.tune.ERR.stealThrow; // ERR.steal: step 7b2y3d2, a chance of each made steal
      if (st && !(B3.tune.STEAL.handed && g.handed && g.handed.early && lead.from === 0) && g.outs < 3 && !g.walkoff && g.rng.chance(st)) { if (SE) stealAway(g, SE, lead.runner); else stealError(g, lead.runner); }
    } else {
      g.bases[lead.from] = null;
      addOuts(g, 1);
      emit(g, { e: 'cs', r: lead.runner.id, from: lead.from + 1, p: f.pitcher, o: g.outs });
      if (g.outs < 3) {
        for (const s of going.slice(1)) {
          g.bases[s.from] = null;
          g.bases[s.from + 1] = s.runner;
          emit(g, { e: 'adv', r: s.runner.id, from: s.from + 1, to: s.from + 2 });
        }
      }
    }
  }

  // R2.3r6: the throw on a stolen base gets away (E-2): the runner thrown at takes one more base (third scores), and a runner
  // on the base it takes moves up one ahead of it (Claude's default: nobody else moves). Logged as 'sbe' with the bases before
  // and after (bs, to) and its runs, like a pickoff throw that gets away; its help is the earned-run rule's (a run on it is
  // unearned unless the reconstruction scores the runner anyway).
  function stealError(g, runner) {
    const b = g.bases, k = b.indexOf(runner);
    if (k < 0) return;
    const f = fld(g), ev = { e: 'sbe', r: runner.id, p: f.pitcher, c: f.byPos.C }, sc = { sc: [] };
    ev.bs = b.map((r) => (r ? r.id : null));
    let j = k;
    while (j + 1 <= 2 && b[j + 1]) j++; // the run of occupied bases ahead of the runner, each pushed one base
    for (let m = j; m >= k; m--) {
      if (m === 2) scoreRun(g, sc, b[2]); else b[m + 1] = b[m];
      b[m] = null;
    }
    ev.to = b.map((r) => (r ? r.id : null));
    ev.sc = sc.sc;
    emit(g, ev);
  }

  // Step 7b2y3d2 (ERR.steal, state.md 747): the same with MLB's own bases and charged fielder. The runner thrown at takes n more bases (none only when a
  // runner on third scores on it); a runner on third always scores; nobody else moves. The event also has n and pos, the fielder charged (c is their id).
  function stealAway(g, W, runner) {
    const b = g.bases, k = b.indexOf(runner);
    if (k < 1) return;
    const pick = (list) => { const u = g.rng.next(); let s = 0; for (let i = 0; i < list.length - 1; i++) { s += list[i]; if (u < s) return i; } return list.length - 1; };
    const f = fld(g), by = W.who[k - 1], who = Object.keys(by), pos = who[pick(who.map((p) => by[p]))], sc = { sc: [] };
    let n = k === 2 ? 1 : b[2] ? pick(W.third) : 1 + pick(W.alone);
    const ev = { e: 'sbe', r: runner.id, p: f.pitcher, c: pos === 'P' ? f.pitcher : f.byPos[pos], pos: pos, n: n, bs: b.map((r) => (r ? r.id : null)) };
    if (k === 1 && b[2]) { scoreRun(g, sc, b[2]); b[2] = null; if (g.walkoff) ev.n = n = 0; } // the game ends on that run: nothing more counts
    if (n) {
      b[k] = null;
      if (k + n >= 3) scoreRun(g, sc, runner); else b[k + n] = runner;
    }
    ev.to = b.map((r) => (r ? r.id : null));
    ev.sc = sc.sc;
    emit(g, ev);
  }

  // ---- Balls in play ----
  // A play from the resolver: { code, bb, fielder, caught, batter, runners, runsCount? }
  //   code     1B 2B 3B HR (hits), GO FO LO PO (outs: ground, fly, line, pop), DP (grounded into a double
  //            play), FC (fielder's choice), E (reached on an error, charged to fielder)
  //   batter   where the batter ends: 0 out, 1-3 a base, 4 scored
  //   runners  [first, second, third]: where each runner on base ends (same numbers), null for no runner
  //   caught   caught in the air, so the lead runner may tag up
  //   runsCount  only for plays that end the inning: true when the runs scored before the third out

  const HITS = { '1B': 1, '2B': 2, '3B': 3, HR: 4 };
  const CODES = ['1B', '2B', '3B', 'HR', 'GO', 'FO', 'LO', 'PO', 'DP', 'FC', 'E'];

  function checkPlay(g, play) {
    if (!isObj(play) || CODES.indexOf(play.code) < 0) fail('bad play code ' + (play && play.code));
    if (!Array.isArray(play.runners) || play.runners.length !== 3) fail('a play needs runners [first, second, third]');
    const ok = (d) => Number.isInteger(d) && d >= 0 && d <= 4;
    if (!ok(play.batter)) fail('bad batter destination ' + play.batter);
    let outs = play.batter === 0 ? 1 : 0;
    const safe = play.batter === 0 ? [] : [{ from: 0, to: play.batter }]; // runners who end safe or score
    for (let i = 0; i < 3; i++) {
      const d = play.runners[i];
      if ((d === null) !== (g.bases[i] === null)) fail('the play moves a runner who is not on base ' + (i + 1) + ', or misses one');
      if (d === null) continue;
      if (!ok(d) || (d !== 0 && d < i + 1)) fail('bad destination ' + d + ' for the runner on base ' + (i + 1));
      if (d === 0) outs++; else safe.push({ from: i + 1, to: d });
    }
    // Runners keep their order: one behind another ends behind him, unless both score.
    for (const a of safe) {
      for (const b of safe) {
        if (a.from < b.from && !(a.to === 4 && b.to === 4) && a.to >= b.to) fail('a runner passes or meets the runner ahead');
      }
    }
    if (g.outs + outs > 3) fail('the play makes more than 3 outs');
    const reached = play.batter >= 1;
    if (HITS[play.code] && !reached) fail(play.code + ' needs the batter safe');
    if (play.code === 'HR' && play.batter !== 4) fail('a home run scores the batter');
    if (['GO', 'FO', 'LO', 'PO'].indexOf(play.code) >= 0 && reached) fail(play.code + ' needs the batter out');
    if (play.code === 'DP' && outs < 2) fail('a double play needs 2 outs');
    if (play.code === 'FC' && (!reached || (outs < 1 && !play.noOut))) fail('a fielder\'s choice needs the batter safe and a runner out');
    if (play.code === 'E' && !reached) fail('an error play needs the batter safe');
    return outs;
  }

  function inPlay(g, play) {
    const outs = checkPlay(g, play);
    if (play.caught && g.outs + outs < 3) {
      let lead = -1;
      for (let i = 2; i >= 0; i--) if (g.bases[i] && play.runners[i] === i + 1) { lead = i; break; }
      if (lead >= 0) {
        g.play = play;
        B3.ball.cleanCatch(g, play, lead + 1);
        g.pending = { kind: 'tagup', side: g.half, runner: g.bases[lead].id, from: lead + 1, code: play.code, fielder: play.fielder,
          dist: play.meta ? play.meta.dist : null }; // dist: feet from home plate where the ball was caught
        return;
      }
    }
    finishPlay(g, play, null);
  }

  function finishPlay(g, play, tag) {
    const pa = newPA(g, play.code);
    pa.bb = play.bb;
    pa.fl = play.fielder;
    const before = g.bases.slice();
    const dest = play.runners.slice();
    if (tag) {
      dest[tag.from] = tag.ok ? tag.from + 2 : 0;
      pa.tag = { r: before[tag.from].id, from: tag.from + 1, ok: tag.ok ? 1 : 0 };
    }
    let outs = play.batter === 0 ? 1 : 0;
    for (let i = 0; i < 3; i++) if (dest[i] === 0) outs++;
    const runsCount = g.outs + outs < 3 || play.runsCount === true;
    // The batter-runner. On a fielder's choice he takes over the charge of the runner put out.
    let br = null;
    if (play.batter > 0) {
      br = { id: pa.b, resp: pa.p, earned: play.code !== 'E' };
      if (play.code === 'FC') {
        for (let i = 0; i < 3; i++) if (before[i] && dest[i] === 0) { br.resp = before[i].resp; break; }
      }
    }
    pa.out = outs;
    addOuts(g, outs);
    g.bases = [null, null, null];
    // Runs, lead runner first. On a walk-off only the runs needed to win count, unless it's a home run.
    let winFrom = null; // the base the winning run started from (0 for the batter)
    const scorers = [];
    for (let i = 2; i >= 0; i--) if (before[i] && dest[i] === 4) scorers.push({ runner: before[i], from: i + 1 });
    if (br && play.batter === 4) scorers.push({ runner: br, from: 0 });
    // R2.3r2 (state.md 300): an error that only gives the runners an extra base (play.err, on a hit or a force play's relay)
    // keeps the play's code. A run that scores only by the error's base drives in no one; whether it is earned is the
    // earned-run rule's (earnedStep, R2.3r5: the error's base is help the reconstruction takes away).
    const byErr = (from) => !!(play.err && play.err.scored.indexOf(from) >= 0);
    let errRuns = 0;
    if (runsCount) {
      for (const s of scorers) {
        if (g.walkoff && play.code !== 'HR') break;
        scoreRun(g, pa, s.runner);
        if (byErr(s.from)) errRuns++;
        if (g.walkoff && winFrom === null) winFrom = s.from;
      }
    }
    // RBI on every run except on a double play or an error (Claude's default for errors).
    if (play.code !== 'DP' && play.code !== 'E') pa.rbi = pa.sc.length - errRuns;
    if (play.err) {
      const ids = play.err.adv.map((from) => (from === 0 ? pa.b : before[from - 1].id));
      pa.err = { pos: play.err.pos, bases: play.err.bases, r: ids };
      if (play.err.n) { pa.err.n = play.err.n; pa.err.k = play.err.k; } // each one's own bases, and a misplay or a throw (ERR.onHit)
    }
    // Sac fly: a runner tags from third and scores on a fly or a line drive to the outfield.
    if (tag && tag.ok && tag.from === 2 && runsCount &&
        (play.code === 'FO' || (play.code === 'LO' && B3.data.OUTFIELD.indexOf(play.fielder) >= 0))) pa.res = 'SF';
    // A walk-off hit counts only as many bases as the winning runner moved (the scoring rule).
    if (g.walkoff && winFrom !== null && HITS[play.code] && play.code !== 'HR') {
      const bases = Math.min(HITS[play.code], 4 - winFrom);
      pa.res = ['', '1B', '2B', '3B'][bases];
    }
    if (!g.walkoff) {
      for (let i = 0; i < 3; i++) if (before[i] && dest[i] >= 1 && dest[i] <= 3) g.bases[dest[i] - 1] = before[i];
      if (br && play.batter <= 3) g.bases[play.batter - 1] = br;
    }
    credit(pa, play);
    finishPA(g, pa);
    g.lastPlay = { i: pa.i, h: pa.h, b: pa.b, res: pa.res, script: play.script || null };
  }

  // Fielding credits (Session 38, for the season's fielding lines), from the play script's events in time order: a catch
  // in the air is the catcher's putout; an out at a base is the putout of the fielder who makes it (its event's `by`) and
  // an assist for each other fielder who threw on the play since the last out. With ERR.catch on (step 7b2y3c2), a throw in
  // time that the fielder covering doesn't hold (`miss`, or `feed` to second) is an assist too. pa.po and pa.a list positions; only set
  // when the play makes an out or has an assist.
  function credit(pa, play) {
    const S = play.script;
    if (!S || !S.events) return;
    const po = [], as = [];
    let throwers = [];
    for (const ev of S.events) {
      if (ev.e === 'throw') { if (throwers.indexOf(ev.pos) < 0) throwers.push(ev.pos); }
      else if (ev.e === 'catch') { po.push(ev.pos); throwers = []; }
      else if (ev.e === 'error' && (ev.miss || ev.feed)) { for (const q of throwers) if (q !== ev.pos) as.push(q); throwers = []; }
      else if (ev.e === 'out' && ev.by) {
        po.push(ev.by);
        for (const t of throwers) if (t !== ev.by) as.push(t);
        throwers = [];
      }
    }
    if (po.length) pa.po = po;
    if (as.length) pa.a = as;
  }

  // ---- Innings and the end of the game ----

  function settle(g) {
    if (g.over) return;
    if (g.walkoff) return endGame(g, 'walkoff', true);
    const m = g.rules.mercy;
    if (m && g.half === 1 && g.inning >= m.innings && g.score[1] - g.score[0] >= m.runs) return endGame(g, 'mercy', true);
    if (g.outs >= 3) endHalf(g);
  }

  function closeHalf(g) {
    let lob = 0;
    for (const r of g.bases) if (r) lob++;
    emit(g, { e: 'half', runs: g.halfRuns, outs: g.outs, lob: lob });
    g.line[g.half].push(g.halfRuns);
  }

  // The mercy rule: a 10-run lead once the trailing team has batted 7 times (Claude's reading).
  function mercyAfterHalf(g) {
    const m = g.rules.mercy;
    if (!m) return false;
    const awayDone = g.inning, homeDone = g.half === 0 ? g.inning - 1 : g.inning;
    const lead = g.score[0] - g.score[1];
    if (lead >= m.runs) return homeDone >= m.innings;
    if (-lead >= m.runs) return awayDone >= m.innings;
    return false;
  }

  function endHalf(g) {
    closeHalf(g);
    const s = g.score, r = g.rules, i = g.inning;
    if (g.half === 0) {
      if (i >= r.innings && s[1] > s[0]) return endGame(g, 'final', false); // home doesn't need to bat
      if (mercyAfterHalf(g)) return endGame(g, 'mercy', false);
      g.half = 1;
    } else {
      if (i >= r.innings && s[0] !== s[1]) return endGame(g, 'final', false);
      if (mercyAfterHalf(g)) return endGame(g, 'mercy', false);
      if (r.lastInning !== null && i >= r.lastInning) return endGame(g, 'tie', false);
      g.inning++;
      g.half = 0;
      if (g.inning > MAX_INNINGS) fail('the game passed ' + MAX_INNINGS + ' innings');
    }
    startHalf(g);
  }

  function endGame(g, reason, closeOpenHalf) {
    if (closeOpenHalf) closeHalf(g);
    g.over = true;
    g.pending = null; g.pitch = null; g.play = null; g.steal = null;
    const s = g.score;
    g.result = { winner: s[0] > s[1] ? 0 : s[1] > s[0] ? 1 : null, reason: reason, score: s.slice(), innings: g.inning };
    emit(g, { e: 'end', reason: reason, score: s.slice() });
  }

  // ---- Playing a whole game ----

  function play(g, controllers) {
    controllers = controllers || [];
    const cpu = B3.manager.cpu;
    let guard = 0;
    while (!g.over) {
      const d = g.pending;
      const c = controllers[d.side];
      const fn = c && typeof c[d.kind] === 'function' ? c : cpu;
      answer(g, fn[d.kind](d, g));
      if (++guard > 200000) fail('play: the game did not end');
    }
    return g;
  }

  B3.game = {
    TYPES: Object.keys(TYPES),
    rules: rulesFor,
    create: create,
    answer: answer,
    play: play,
    sim: function (opts) { return play(create(opts)); },
    earnedHalf: earnedHalf,
    batter: batterId
  };
})(typeof globalThis !== 'undefined' ? globalThis : this);
