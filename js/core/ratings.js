// Ratings into the physics' inputs (the rating hooks). Logic file: no DOM.
//
//   B3.ratings.inputs(player)     the player's physics inputs: B3.tune.inputs with his ratings mapped in
//   B3.ratings.hooks(player)      just the mapped part, { bat, pit, fld, run } (for tests and tools)
//   B3.ratings.effective(player)  each live rating after the top-end curve and the combination cap
//   B3.ratings.curve(r)           one rating through the top-end curve, alone (no cap)
//   B3.ratings.steps(k, points)   steps from the average (AVG) for table k at these points (its table in RATE.steps)
//   B3.ratings.stamina(r)         pitches before fatigue for a Stamina rating
//   B3.ratings.bucket(v)          a continuous tendency (1-99) as the old three buckets' word: -1, 0 or 1 (R2.0b; from R2.2e
//                                 the engine reads the tendencies continuously, so only tools and tests use it)
//   B3.ratings.timingOf(player)   his hidden timing draws (R2.2c): { l, c } normal z's from his id, never saved (0s without one)
//   B3.ratings.drawId(player)     the text his hidden draws hang on: his id, after his league's tag (player.deal) if he has one
//   B3.ratings.idZ(player, tag)   a fixed normal z from the player's id and a tag (R2.3k2a: Game Calling's draw), 0 without an id
//   B3.ratings.AVG, MIN, MAX      the scale: an average big-leaguer's rating (50; it was 60 until the ratings overhaul's
//                                 R2.0a, Dec 11, 2026) and the bounds, 1-99 (owner's choice, Dec 11: 20-99 until R2.0b; big
//                                 leaguers are drawn at 50 +- 12.2, so 20 is about the worst; B3.players, B3.league and
//                                 B3.overall clip to them). Stamina is on the same scale from R2.0b (an average starter 50,
//                                 relievers about 10-20; it kept its own, an average starter 60, through R2.0a)
//   B3.ratings.HIT, PIT, DEF      the live ratings by group (each has hooks); INERT the stored ratings with no hook yet;
//   ALL, TENDENCIES               every stored rating; the tendencies (HITTER_TEND, PITCHER_TEND by who carries them)
//
// The key reset (the ratings overhaul's R2.0b, Dec 11, 2026; docs/overhaul/phase2-r20.md and spec.md sections 2-3): Contact
// and Timing became Barrel (owner's choice, spec 6.1), Recognition Vision, a pitch's grade its Mastery; Deception, the Aim
// tendency and the five pair synergies are gone (owner's choices, spec 6.2 and section 3), their hooks at today's neutral
// (pit.deception 1; pit.soft pinned at 0.89, B3.tune.PIT) until R2.3 gives their jobs to the physics; Aim's pit.aim is set from the
// hidden tendency Zone Intent from R2.3m (continuous, RATE.zoneK). Spin, Extension and Arm Slot are live since R2.1.
// R2.3k2a (owner's choice, Dec 18: the catcher's game calling is its own shown catcher rating): Game Calling (catchers only, like
// Framing) is stored and inert until R2.3k2 gives it its work.
// R2.3k3 (owner's choice, Dec 18; state.md 274): Craftiness is scratched as a rating (MLB shows a sequencing style but no payoff);
// the key is gone from every list here, and B3.save.STEPS[3] takes it out of older saves.
// R2.2s (owner's choice, Dec 12: the Contact / Barrel split, amending spec 6.1): Barrel splits in two stored ratings. Contact (bat to
// ball) keeps the spatial *where* error (contactSd), Barrel's share of the timing spread (timingSd) and handling velocity (timingTop);
// Barrel (quality of contact) keeps squaring up (square). With Barrel = Contact a player plays exactly as one Barrel did before.
//
// A player can carry (every part optional; anything missing is average, AVG):
//   ratings     { contact, barrel, launch, rawPower, vision, discipline,            hitting,
//                 velocity, command, stamina, spin, extension,                      pitching,
//                 range, hands, arm, framing, gameCalling, speed, baserunning }    defense and running (gameCalling inert)
//                                                                                  (DESIGN.md section 10), 1-99
//   arsenal     { FF: { mastery, shape, gap }, ... }   a mastery (1-99) and a shape (-1 fly-ball tilt to +1
//                                               ground-ball tilt) for each of his pitch types
//   tendencies  hitters { aggressiveness, swingPath }, pitchers { armSlot, zoneIntent }: each 1-99, 50 the middle
//               (Balanced, Level; armSlot low is sidearm). Aggressiveness and Swing Path reach the engine continuously
//               (R2.2e: SDs from 50, tendZ below; R2.0b-R2.2d read them through three buckets, bucket below). Extension and Arm Slot set the release point (R2.1b, B3.tune.releaseOf); Zone Intent sets pit.aim (R2.3m, RATE.zoneK).
// Each rating sets the inputs for its one job and nothing else; the scales are B3.tune.RATE. Range and
// Arm are graded against the fielder's position: at the average he has his position's first step and arm
// (B3.tune.POS); Range multiplies the first step (fld.first) and Arm adds mph (fld.armPlus). Framing
// matters only for a catcher. Speed sets run.speed, which is also his speed to a ball in the field.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  // The one hitting list (R2.2s, plan check item 3): every other js/ file reads B3.ratings.HIT (a test guards it). Order Claude's
  // default: Contact, Barrel, Launch, Raw Power, Vision, Discipline.
  const HIT = ['contact', 'barrel', 'launch', 'rawPower', 'vision', 'discipline'];
  // Contact and Barrel were one rating (Barrel) until R2.2s: their worth's shares of it (MLB's zone contact about 0.16 runs per +10,
  // squared-up 0.41; spec's G-SQ values), the Overall's split of Barrel's old table until R2.4 re-prices them, and their weights in
  // the hitting cap (capped below: the two share one entry, so a player with both equal plays and rates as before; Claude's default).
  const JOINT = { contact: 0.16 / 0.57, barrel: 0.41 / 0.57 };
  const PIT = ['velocity', 'command'];
  const DEF = ['range', 'hands', 'arm', 'framing', 'speed', 'baserunning'];
  // The physical ratings (R2.1b-c): live, but outside the groups and the cap until R2.4 prices them (Extension sets the release
  // distance, B3.tune.releaseOf; Spin his rpm and the Spin part of every pitch's break, B3.tune.MOVE). Read as rated (no curve).
  const PHYS = ['extension', 'spin'];
  // Stored with no hook yet (R2.0b): outside the groups and the cap, so they can't move anything until their step. Game Calling
  // (R2.3k2a) is a catcher's rating, kept here and not in DEF, so it stays out of the defense cap until R2.3k2 (Claude's default).
  const INERT = ['gameCalling'];
  const ALL = HIT.concat(PIT, ['stamina'], PHYS, INERT, DEF);
  const HITTER_TEND = ['aggressiveness', 'swingPath'];
  const PITCHER_TEND = ['armSlot', 'zoneIntent'];
  const TENDENCIES = HITTER_TEND.concat(PITCHER_TEND);

  // The scale (R2.0a, Claude's default: one constant wherever code means "the average rating"). R2.0b: the floor 1 (owner's
  // choice, Dec 11, so prospects have room below the big leagues), and Stamina relabelled by 10 like the others (Claude's
  // default; R2.0a had kept it on its own scale, an average starter 60, because its relievers would have fallen under 20).
  const AVG = 50, MIN = 1, MAX = 99;

  function R() { return B3.tune.RATE; }
  function lo() { return B3.ratings.MIN; }
  function hi() { return B3.ratings.MAX; }
  function fail(msg) { throw new Error('B3.ratings: ' + msg); }
  function has(o, k) { return o && Object.prototype.hasOwnProperty.call(o, k); }

  function check(r, what) {
    const a = lo(), b = hi();
    if (typeof r !== 'number' || !Number.isFinite(r) || r < a || r > b) fail(what + ' must be a number from ' + a + ' to ' + b + ', not ' + r);
    return r;
  }

  // The steep extra past `from`, in rating points.
  function extra(r) {
    const t = R().top;
    return r > t.from ? t.k * (r - t.from) * (r - t.from) : 0;
  }

  function curve(r) { return r + extra(r); }

  // One group's ratings after the curve, with the combination cap: the biggest curve extra counts in full, the others at
  // top.others, and all of it together adds at most top.cap points (scaled down alike when over). (The pair synergies that
  // added here until R2.0b are retired, owner's choice, spec 6.2.)
  function capped(items) {
    const t = R().top;
    let ex = items.map((it) => ({ it: it, x: extra(it.r) }));
    // R2.2s: Contact and Barrel count as one entry (Barrel's place in the list), its extra their extras weighted by JOINT (exactly
    // their common extra when equal); afterwards each keeps its own extra x the entry's final share of it.
    const ia = ex.findIndex((e) => e.it.k === 'contact'), ib = ex.findIndex((e) => e.it.k === 'barrel');
    let pair = null;
    if (ia >= 0 && ib >= 0) {
      const a = ex[ia], b = ex[ib];
      pair = { a: a, b: b, e: { it: { k: '', r: 0 }, x: a.x === b.x ? a.x : JOINT.contact * a.x + JOINT.barrel * b.x } };
      pair.raw = pair.e.x;
      ex = ex.filter((e) => e !== a && e !== b);
      ex.splice(Math.min(ia, ib), 0, pair.e);
    }
    let best = -1;
    ex.forEach((e, i) => { if (e.x > 0 && (best < 0 || e.x > ex[best].x)) best = i; });
    let total = 0;
    ex.forEach((e, i) => { e.x = i === best ? e.x : e.x * t.others; total += e.x; });
    const scale = total > t.cap ? t.cap / total : 1;
    const out = {};
    for (const e of ex) if (!pair || e !== pair.e) out[e.it.k] = e.it.r + e.x * scale;
    if (pair) {
      const fx = pair.e.x * scale, same = pair.a.x === pair.b.x;
      for (const p of [pair.a, pair.b]) out[p.it.k] = p.it.r + (same ? fx : pair.raw > 0 ? p.x * fx / pair.raw : 0);
    }
    return out;
  }

  // Unknown keys are refused, not played as 50 (R2.0c: a player with `contact: 20` is a mistake, not an average).
  const ARSENAL_KEYS = ['mastery', 'shape', 'gap'];
  function known(player) {
    const who = player.id || 'player';
    for (const k in player.ratings || {}) if (ALL.indexOf(k) < 0) fail(who + ' has an unknown rating "' + k + '"');
    for (const k in player.tendencies || {}) if (TENDENCIES.indexOf(k) < 0) fail(who + ' has an unknown tendency "' + k + '"');
    for (const t in player.arsenal || {}) {
      for (const k in player.arsenal[t] || {}) if (ARSENAL_KEYS.indexOf(k) < 0) fail(who + ' ' + t + ' has an unknown arsenal key "' + k + '"');
    }
  }

  function ratingOf(player, k) {
    const rt = player.ratings || {};
    return has(rt, k) ? check(rt[k], (player.id || 'player') + ' ' + k) : AVG;
  }

  // His spot on the rubber, as a normal z (R2.1b, Claude's default: release side varies more than the arm angle explains): a
  // fixed draw from his id (FNV-1a hash, Box-Muller), 0 without an id, so it needs no stored key and no draw from a game's rng.
  // mix (R2.1f): finish both hashes with murmur3's fmix32, so strings that differ only near the end (his id with a key) give
  // independent draws; plain FNV-1a left R2.1c's own ivb and rpm draws correlated -0.80 across players.
  // The mixed draws are kept (state.md 532a): the same string always gives the same number, and a pitcher's hidden draws were worked out
  // again on nearly every pitch, a quarter of a game's time. Emptied when full, so a long franchise can't fill the memory.
  // Whose hidden draws they are (step 7b2p2, state.md 555): his id, after his league's own tag (player.deal) if he has one. Ids are the same in
  // every league, so without the tag every league deals the same hidden traits. The tag comes from the league's seed when the player is
  // made (B3.players.dealOf, RATE.deal) and stays on him, saved with him: a player made without one keeps the plain id's draws for good.
  function drawId(player) { return player.deal === undefined ? player.id : player.deal + '-' + player.id; }

  const drawn = new Map(), DRAWN_MAX = 200000;
  function rubberZ(player, mix) {
    const id = drawId(player);
    if (player.id === undefined || player.id === null) return 0;
    const s = String(id);
    if (player.deal !== undefined) mix = true; // with a league's tag the plain hash isn't even enough (555)
    if (mix) {
      let z = drawn.get(s);
      if (z === undefined) {
        z = drawZ(s, true);
        if (drawn.size >= DRAWN_MAX) drawn.clear();
        drawn.set(s, z);
      }
      return z;
    }
    return drawZ(s, false);
  }
  function drawZ(s, mix) {
    let h = 2166136261, k = 374761393;
    for (let i = 0; i < s.length; i++) { h = Math.imul(h ^ s.charCodeAt(i), 16777619) >>> 0; k = Math.imul(k ^ s.charCodeAt(i), 2246822519) >>> 0; }
    if (mix) { h = fmix(h); k = fmix(k ^ h); }
    const u = (h + 0.5) / 4294967296, v = (k + 0.5) / 4294967296;
    return Math.max(-3, Math.min(3, Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v)));
  }

  function fmix(h) { h ^= h >>> 16; h = Math.imul(h, 0x85ebca6b); h ^= h >>> 13; h = Math.imul(h, 0xc2b2ae35); h ^= h >>> 16; return h >>> 0; }

  // The pitcher's own draws for one pitch type (R2.1c, Claude's default, as rubberZ: from the id, never saved): { v, h, s, spd, e } normal
  // z's for the break's look (ivb, hb), the pitch's own rpm, its own speed and (R2.1f) its own spin efficiency (B3.tune.MOVE.effP), and
  // (R2.4 step 3) u, the liking for the pitch (CPU.pitch.liking); likingOf gives u alone (the overall needs no more).
  // All 0 without an id (e too: the type's median efficiency).
  function typeZ(id, type, k) { return rubberZ({ id: String(id) + '|' + type + '|' + k }, true); }
  function residOf(player, type) {
    if (player.id === undefined || player.id === null) return { v: 0, h: 0, s: 0, spd: 0, e: 0, u: 0 };
    const id = drawId(player);
    const out = {};
    for (const k of ['v', 'h', 's', 'spd', 'e', 'u']) out[k] = typeZ(id, type, k);
    return out;
  }
  function likingOf(player, type) { return player.id === undefined || player.id === null ? 0 : typeZ(drawId(player), type, 'u'); }

  // His hidden timing (R2.2c, spec 6.1, owner's choice; Claude's default, as residOf: from his id, never saved, not in the overall,
  // not shown): { l, c } independent normal z's for his early / late lean and his timing consistency (B3.tune.TIMING.lean, cons).
  // Both 0 without an id.
  function timingOf(player) {
    if (player.id === undefined || player.id === null) return { l: 0, c: 0 };
    const id = drawId(player);
    return { l: rubberZ({ id: String(id) + '|timing|lean' }, true), c: rubberZ({ id: String(id) + '|timing|cons' }, true) };
  }

  // A fixed draw from the player's id and a tag (R2.3k2a, Claude's default, as timingOf): a normal z within +-3, 0 without an id.
  // Game Calling is drawn with it (B3.players.gameCallingOf), so new and old leagues alike get it without the league's rng.
  function idZ(player, tag) {
    if (player.id === undefined || player.id === null) return 0;
    return rubberZ({ id: String(drawId(player)) + '|' + tag }, true);
  }

  // The same for a hitter's hidden ways of hitting (hooks), its id apart so that a loose league can salt it (tools/lib/audit/rule/season.js).
  function ownOf(player, tag) { return [idZ(player, 'aim|side|' + tag), idZ(player, 'aim|up|' + tag)]; } // R2.4 step 4b10b: side, height
  function hiddenZ(id, tag) { return id === undefined || id === null ? 0 : idZ({ id: String(id) }, tag); }

  function masteryOf(player, type) {
    const a = player.arsenal || {};
    if (!has(a, type)) return AVG;
    return has(a[type], 'mastery') ? check(a[type].mastery, (player.id || 'player') + ' ' + type + ' mastery') : AVG;
  }

  // The three groups as rated: { hit, pit, def } lists of { k, r }, and the put-away type. Three groups share a cap each:
  // hitting; pitching with the pitches' Mastery; defense and running.
  function groups(player) {
    known(player);
    const pitches = Array.isArray(player.pitches) ? player.pitches : [];
    // The put-away pitch (his best Mastery as rated) comes first, so on a tie it keeps the full extra.
    const raw = {};
    for (const type of pitches) raw[type] = masteryOf(player, type);
    const pa = pitches.length ? putAway(pitches, raw) : null;
    const order = pa ? [pa].concat(pitches.filter((t) => t !== pa)) : [];
    return {
      pitches: pitches, pa: pa,
      hit: HIT.map((k) => ({ k: k, r: ratingOf(player, k) })),
      pit: order.map((type) => ({ k: 'mastery:' + type, r: raw[type] })).concat(PIT.map((k) => ({ k: k, r: ratingOf(player, k) }))),
      def: DEF.map((k) => ({ k: k, r: ratingOf(player, k) }))
    };
  }

  // Every live rating after the curve and the cap: { contact, barrel, ..., stamina, range, ..., mastery: { type: points }, putAway }.
  function effective(player) {
    const g = groups(player), pitches = g.pitches;
    const hit = capped(g.hit), pit = capped(g.pit), def = capped(g.def);
    const out = { mastery: {} };
    for (const k of HIT) out[k] = hit[k];
    for (const k of PIT) out[k] = pit[k];
    for (const k of DEF) out[k] = def[k];
    for (const type of pitches) out.mastery[type] = pit['mastery:' + type];
    // Outside the cap: Stamina is outside the equal-value rule.
    const st = ratingOf(player, 'stamina');
    out.stamina = st + extra(st);
    out.putAway = g.pa;
    // The release and inert ratings are checked (a bad one is refused); outside the cap.
    for (const k of PHYS.concat(INERT)) ratingOf(player, k);
    return out;
  }

  function u(points) { return (points - AVG) / 10; }

  // Steps from the average (AVG) for a rating's points (after the curve), from its table in RATE.steps (step 1.4: set by
  // calibration so that +10 points are worth the same runs everywhere, tools/calibrate.js --part=fit);
  // straight lines between the table's rows and past its ends. Without a table: tens of points from AVG.
  function steps(k, points) {
    const t = R().steps && R().steps[k];
    if (!t || t.length < 2) return u(points);
    let i = 1;
    while (i < t.length - 1 && points > t[i][0]) i++;
    const a = t[i - 1], b = t[i];
    if (points === b[0]) return b[1];
    return a[1] + (b[1] - a[1]) * (points - a[0]) / (b[0] - a[0]);
  }

  // rule: [rating, 'mul' | 'up' | 'add', size per step, scale]: the scale is the rating's own step table when left out, 'tens' for
  // tens of points from AVG, or the name of another table in RATE.steps (Session 33: a job moved from one rating to another keeps
  // its own ladder, read on the new rating's points; R2.0b: Barrel's hooks keep Contact's and Timing's tables).
  function hook(base, rule, points) {
    const x = rule[3] === 'tens' ? u(points) : steps(rule[3] || rule[0], points);
    if (rule[1] === 'mul') return base * Math.pow(rule[2], x);
    if (rule[1] === 'up') return 1 - (1 - base) * Math.pow(rule[2], x); // a share that nears 1, never reaching it
    return base + rule[2] * x;
  }

  // Pitches before fatigue for a Stamina rating (after the curve), along RATE.stamina's lines.
  function stamina(points) {
    const s = R().stamina;
    if (points <= s[0][0]) return s[0][1];
    for (let i = 1; i < s.length; i++) {
      if (points <= s[i][0] || i === s.length - 1) {
        const a = s[i - 1], b = s[i];
        return a[1] + (b[1] - a[1]) * (points - a[0]) / (b[0] - a[0]);
      }
    }
    return s[s.length - 1][1];
  }

  // A continuous tendency through today's buckets (R2.0b, Claude's default; RATE.bucket): at or under `low` -1 (Patient,
  // Ground-ball), at or over `high` 1 (Aggressive, Lift), else 0. The cut-offs give the old 1 : 2 : 1 mix for draws at 50 +- 12.2.
  function bucket(v) {
    const b = R().bucket;
    return v <= b.low ? -1 : v >= b.high ? 1 : 0;
  }

  // A continuous tendency as the engine reads it (R2.2e): SDs of the draw from 50 (RATE.tend.sd), so 50 is 0, 62.2 is +1.
  function tendZ(v) { return (v - AVG) / R().tend.sd; }

  function tendencyOf(player, k) {
    const td = player.tendencies || {};
    if (!has(td, k)) return AVG;
    return check(td[k], (player.id || 'player') + ' ' + k);
  }

  // The inputs his ratings set: { bat, pit, fld, run }, in the hooks' own names and units.
  function hooks(player) {
    const T = B3.tune, rate = R(), e = effective(player);
    const bat = {}, pit = {}, fld = {}, run = {};
    for (const k in rate.bat) bat[k] = hook(T.BAT[k], rate.bat[k], e[rate.bat[k][0]]);
    for (const k in rate.pit) pit[k] = hook(T.PIT[k], rate.pit[k], e[rate.pit[k][0]]);
    for (const k in rate.fld) fld[k] = hook(T.FLD[k], rate.fld[k], e[rate.fld[k][0]]);
    for (const k in rate.run) run[k] = hook(T.RUN[k], rate.run[k], e[rate.run[k][0]]);
    // R2.2c: his hidden timing (from his id; outside the ratings, so no rating moves it).
    const tz = timingOf(player);
    bat.timingLean = T.TIMING.lean * tz.l;
    bat.timingCons = Math.exp(T.TIMING.cons * tz.c);
    // Hidden ways of hitting (R2.4 steps 4b14, 4b18b and 4b19; as his timing, from his id): how much his swings vary, whether he lofts the
    // ball, whether he is a high-ball or a low-ball hitter (B3.tune.BAT and SWING).
    for (const k of ['steady', 'loft', 'highLow']) bat[k] = hiddenZ(drawId(player), k);
    // Daring (owner's choice, Dec 29, 2026): a hidden runner trait, his own lean to go or to stay, apart from Speed and Baserunning. A normal z.
    if (T.BALL.second) run.daring = hiddenZ(drawId(player), 'daring');
    // Hold (owner's choice, Dec 29, 2026; step 7b2u8, state.md 670): a hidden pitcher rating, a normal z, with STEAL.hold on.
    if (T.STEAL.hold) pit.hold = hiddenZ(drawId(player), 'hold');
    // How often they try to steal beyond what their legs say (step 7b2u4, state.md 662): a hidden normal z of its own, with CPU.steal.habit on.
    if (T.CPU.steal.habit !== null) run.stealHabit = hiddenZ(drawId(player), 'stealHabit');
    bat.aggressiveness = tendZ(tendencyOf(player, 'aggressiveness'));
    bat.swingPath = tendZ(tendencyOf(player, 'swingPath'));
    for (const k of PITCHER_TEND) tendencyOf(player, k); // checked
    // Zone Intent (R2.3m): the CPU's aim, continuous: below 0 he nibbles, above 0 he attacks (B3.tune.CPU.pitch.place.intent).
    pit.aim = (tendencyOf(player, 'zoneIntent') - AVG) / 50 * rate.zoneK;
    // The release point (R2.1b): Extension and Arm Slot, and his spot on the rubber (from his id; derived, never saved).
    Object.assign(pit, T.releaseOf(ratingOf(player, 'extension'), tendencyOf(player, 'armSlot'), rubberZ(player)));
    if (has(player.ratings, 'stamina')) pit.stamina = stamina(e.stamina);
    // Hidden (R2.4 step 4b10b; as his timing, from his id, never saved): normal z's for where he aims
    // (ownOf): all his pitches, by the batter's side, type and count; and how long and how wide his miss is beyond Command.
    pit.own = { all: ownOf(player, ''), bat: [ownOf(player, 'bat|same'), ownOf(player, 'bat|other')], miss: [idZ(player, 'miss|along'), idZ(player, 'miss|across')], type: {} };
    // His Spin (R2.1c): a z, the share of every type's rpm spread that is his (B3.tune.MOVE).
    pit.spin = (ratingOf(player, 'spin') - AVG) / T.MOVE.spinPoints;
    // The arsenal: each pitch's movement against its type's norm (inches on its quality line: Mastery's and Spin's), his own draws,
    // extra drop per type, and the put-away pitch.
    const pitches = Array.isArray(player.pitches) ? player.pitches : [];
    if (pitches.length) {
      pit.q = {}; pit.resid = {}; pit.shapes = {}; pit.gaps = {}; pit.scat = {};
      const arsenal = player.arsenal || {};
      for (const type of pitches) {
        pit.q[type] = masteryQ(type, e.mastery[type]) + spinQ(type, pit.spin);
        pit.resid[type] = residOf(player, type);
        pit.own.type[type] = { place: ownOf(player, type), side: [ownOf(player, type + '|same'), ownOf(player, type + '|other')],
          count: [0, 1, 2, 3, 4].map((k) => ownOf(player, type + '|count' + k)), ahead: ownOf(player, type + '|ahead'), miss: [idZ(player, 'miss|along|' + type), idZ(player, 'miss|across|' + type)] };
        pit.scat[type] = T.scatterOf(type, steps('mastery', e.mastery[type])); // R2.1f: Mastery tightens each throw's scatter
        const shape = has(arsenal, type) && has(arsenal[type], 'shape') ? arsenal[type].shape : 0;
        if (typeof shape !== 'number' || !(shape >= -1 && shape <= 1)) fail((player.id || 'player') + ' ' + type + ' shape must be from -1 to 1, not ' + shape);
        pit.shapes[type] = rate.shape * shape;
        // A change-up's speed gap under his fastball, mph (Session 34, step 2.1e item 8); without one it throws at its type's share.
        if (has(arsenal, type) && has(arsenal[type], 'gap')) {
          const gap = arsenal[type].gap;
          if (typeof gap !== 'number' || !(gap >= 0 && gap <= 25)) fail((player.id || 'player') + ' ' + type + ' gap must be from 0 to 25 mph, not ' + gap);
          pit.gaps[type] = T.gapOf(gap); // as thrown (step 7b2p, MOVE.gap; off: as drawn)
        }
      }
      pit.relief = !!player.role && player.role !== 'SP';
      pit.putAway = e.putAway; // chosen from the Mastery as rated (before the curve and the cap)
      if (T.TIMING.off) { // 7b2g1n: his usual fastball, mph: his four-seamer and sinker, as often as he throws each
        const mix = usualMix(pitches, pit.relief, pitches.map((x) => usePull(x, T.moveExpect(x, pit.q[x] || 0, pit.spin, pit.resid[x]), pit.resid[x] && pit.resid[x].u)), pit.putAway);
        let s = 0, v = 0;
        pitches.forEach((x, n) => { if (x === 'FF' || x === 'SI') { s += mix[n]; v += mix[n] * (pit.velo * T.shareOf(x) + T.ownSpeed(x, pit.resid[x])); } });
        pit.usual = s ? v / s : pit.velo;
      }
    }
    return { bat: bat, pit: pit, fld: fld, run: run };
  }

  // A pitch's Mastery as inches against its type's norm on the type's quality line (R2.1c; was masteryMult, the grade): the steps
  // from the Mastery table (points after the curve) x the type's inches a step (B3.tune.MOVE, its step). Spin's part, a z of his
  // Spin x the type's spinQ. q / the type's step turns inches back into Mastery steps (masterySteps).
  function masteryQ(type, points) { return B3.tune.moveType(type).step * steps('mastery', points); }
  function spinQ(type, z) { return B3.tune.moveType(type).spinQ * (z || 0); }
  function masterySteps(type, q) {
    const st = B3.tune.moveType(type).step;
    return st ? (q || 0) / st : 0;
  }
  // How much more (or less) often a pitch q inches off its type's norm is thrown than its type's usual share (B3.tune.CPU.pitch.moveUse,
  // a Mastery step's worth of inches; Session 34: [below an average pitch, above it]; R2.1c: the same numbers as the grade's at Spin 50).
  // z (R2.4 step 3): the pitcher's own liking for the pitch, a hidden normal from the id (residOf's u), CPU.pitch.liking.
  function usePull(type, q, z) {
    const L = B3.tune.CPU.pitch.liking;
    const u = masterySteps(type, q), gu = B3.tune.CPU.pitch.moveUse;
    return Math.exp((Array.isArray(gu) ? gu[u < 0 ? 0 : 1] : gu) * u + L[0] * Math.min(L[1], z || 0));
  }

  // How often a pitch is thrown (R2.4 step 4): the one place a pitch's weight is worked out. pull: usePull's number; best: is it the put-away
  // pitch; side: 0 a batter on the pitcher's own side, 1 the other; count: balls x 3 + strikes; fb: the moment's factor on fastballs.
  function pitchWeight(type, relief, pull, best, side, count, fb) {
    const P = B3.tune.CPU.pitch, m = P.mix[type];
    let x = (P.use[type] || 1) * (relief ? P.relief[type] || 1 : 1) * pull * (m ? m[side][count] : 1);
    if (best) x *= P.putAway[count % 3 === 2 ? 1 : 0];
    if (type === 'FF' || type === 'SI' || type === 'FC') x *= fb;
    return x;
  }
  // A pitcher's usual mix over the league's sides, counts and moments (B3.tune.CPU.pitch.moments), adding to 1. pulls: usePull's numbers in
  // the pitches' order; twoStrike: how much a pitch with two strikes counts (default 1).
  function usualMix(pitches, relief, pulls, best, twoStrike) {
    const M = B3.tune.CPU.pitch.moments, ti = B3.tune.CPU.pitch.times, out = pitches.map(() => 0), w = pitches.map(() => 0), n = pitches.length;
    const fb = (1 + M.runners * (B3.tune.CPU.pitch.runners - 1)) * (relief ? 1 : M.times[0] * ti[0] + M.times[1] * ti[1] + M.times[2] * ti[2]);
    let all = 0;
    for (let side = 0; side < 2; side++) for (let c = 0; c < 12; c++) {
      const k = M.counts[side][c] * (c % 3 === 2 && twoStrike !== undefined ? twoStrike : 1);
      let s = 0;
      for (let i = 0; i < n; i++) s += w[i] = pitchWeight(pitches[i], relief, pulls[i], pitches[i] === best, side, c, fb);
      for (let i = 0; i < n; i++) out[i] += k * w[i] / s;
      all += k;
    }
    return out.map((x) => x / all);
  }

  // The put-away pitch: his best type by Mastery. On a tie, the type that misses the most bats in MLB (B3.tune.TYPE's miss;
  // step 1.5 task 4: it was the type's bite, which tuning moves).
  function putAway(pitches, mastery) {
    const TYPE = B3.tune.TYPE;
    let best = null;
    for (const type of pitches) {
      if (best === null || mastery[type] > mastery[best] || (mastery[type] === mastery[best] && TYPE[type].miss > TYPE[best].miss)) best = type;
    }
    return best;
  }

  // Bat Control (R2.2f): a display rollup of Contact, Barrel and Launch (RATE.batControl's weights), on the 1-99 scale, rounded.
  // Not stored, not in the overall, no hook: it only sums up the three for the player page.
  function batControl(player) {
    const w = R().batControl;
    let sum = 0, tot = 0;
    for (const k in w) { sum += w[k] * ratingOf(player, k); tot += w[k]; }
    return Math.max(MIN, Math.min(MAX, Math.round(sum / tot)));
  }

  function inputs(player) { return B3.tune.inputs(player, hooks(player)); }

  B3.ratings = {
    HIT: HIT, JOINT: JOINT, PIT: PIT, DEF: DEF, PHYS: PHYS, INERT: INERT, ALL: ALL, TENDENCIES: TENDENCIES, HITTER_TEND: HITTER_TEND, PITCHER_TEND: PITCHER_TEND,
    AVG: AVG, MIN: MIN, MAX: MAX,
    inputs: inputs,
    hooks: hooks,
    effective: effective,
    curve: curve,
    steps: steps,
    stamina: stamina,
    bucket: bucket,
    batControl: batControl,
    masteryQ: masteryQ,
    spinQ: spinQ,
    masterySteps: masterySteps,
    residOf: residOf,
    timingOf: timingOf,
    idZ: idZ,
    drawId: drawId,
    usePull: usePull, likingOf: likingOf, pitchWeight: pitchWeight, usualMix: usualMix,
    putAway: putAway
  };
})(typeof globalThis !== 'undefined' ? globalThis : this);
