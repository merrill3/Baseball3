// Injuries (M2 step 2.3, Session 39; DESIGN.md section 5, docs/plan.md "Step 2.3"): who gets hurt in a game, what the injury is
// and how long it lasts, and the injured lists. Logic file: no DOM.
//
//   B3.injury.prone(seed, id)           a player's hidden injury-proneness (a multiplier, mean 1), fixed by the league's seed
//   B3.injury.roll(L, S, g, gm)         after a played game (before B3.staff.afterGame, which adds its outings): each player who played may get hurt (by the chances below);
//                                       returns the new injuries [{ id, team, ... }] and records them in S.inj and S.injLog
//   B3.injury.make(rng, p, day, kind)   one injury for player p hurt on day (kind 'dtd' or 'il'): { name, part, side, list,
//                                       days, day, back, season }
//   B3.injury.heal(S, day)              ends the injuries whose player can play again by day (returns their ids)
//   B3.injury.text(x)                   "Left hamstring strain (10-day IL, out 24 days)"
//   B3.injury.RATE, B3.injury.LIST, B3.injury.HIT, B3.injury.PIT, B3.injury.KNOCK
//
// The owner's choices (Session 39): a small chance in each game played, a little higher for older players and for pitchers,
// times a hidden injury-proneness and, for pitchers, their workload (high pitch counts and short rest raise it); injuries
// named and MLB-like: day-to-day knocks (the player stays on the roster and sits a few days), the 10-day injured list (15 for
// pitchers), the 60-day list, and some end the season. Everything else here is Claude's default:
// - The targets (MLB 2023-2025 by AP and Baseball Prospectus: about 27 placements and 1,470 days a team-season, pitchers about
//   60% of placements and 73% of the days; part of that is the Opening Day injured list and depth players outside a 40-man
//   core): in-season injuries to the 26 active players about 17 placements a team (10-11 pitchers, 6-7 hitters) and about 950
//   days, plus day-to-day knocks (no public counts; about 12 a team).
// - The chance: hitters by each game played, pitchers by each pitch (so a starter's outing carries more than a reliever's).
//   Age: + RATE.age a year past 30 (hitters) or past 29 (pitchers), - RATE.young a year under 26; catchers x RATE.catcher.
//   Workload (pitchers): x (1 + RATE.over x (his pitches over his Stamina's - 1)) past his Stamina, x RATE.backToBack when he
//   pitched the day before, x RATE.shortRest when a reliever pitches on less rest than DESIGN.md section 8 asks (an emergency; a starter on short
//   rest is counted as the bullpen game's starter, not here).
// - Proneness: e^(sd z - sd^2 / 2) (mean 1; sd RATE.proneSd 0.55: the most prone tenth of players about 4 times the chance of
//   the least prone tenth), drawn from the league's seed and his id (not stored on the player, so the league is unchanged).
// - Each injury from a table of named injuries (body part, kind, weight, median days and spread; hitters and pitchers apart,
//   from the body regions MLB's injured lists show: pitchers mostly shoulder and elbow, hitters mostly legs, the core and the
//   hands), its length drawn log-normally around the median; the list by its length: day-to-day knocks from their own table
//   (1-5 days); otherwise the 10-day list for hitters and the 15-day list for pitchers (he stays at least that long), the
//   60-day list from 60 days. "Out for the season" for the season-ending kinds, or when 30 or more of his days run past the
//   regular season's end; the days left stay with him (the offseason, M6, heals them). He finishes the game he was hurt in (no in-game substitutions yet).
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  const RATE = {
    hitIL: 0.0056,     // a hitter's chance of an injured-list injury a game played (before age, position and proneness)
    hitKnock: 0.006,   // ... of a day-to-day knock
    pitIL: 0.0004,     // a pitcher's chance of an injured-list injury a pitch
    pitKnock: 0.00011, // ... of a day-to-day knock
    age: 0.05, ageFrom: { hit: 30, pit: 29 }, young: 0.02, youngTo: 26,
    catcher: 1.25,
    over: 3, backToBack: 1.3, shortRest: 1.6,
    proneSd: 0.55,
    // The lengths' calibration (Session 39: the tables' medians from general knowledge, then x these and a wider spread so a
    // team's in-season days lost come near the target above).
    days: { hit: 1.3, pit: 1.5 }, spread: 0.1,
    seasonPast: 30     // days past the regular season's end that make an injury "out for the season"
  };
  // The injured lists: the least days on each, and where the 60-day list starts.
  const LIST = { hit: 10, pit: 15, long: 60, knockMax: 5 };

  // [name, body part, side ('arm': his throwing arm, 'any': left or right, '': none), weight, median days, spread (log sd),
  //  season-ending (true: out a year or more, the days fixed near the median)]
  const HIT = [
    ['hamstring strain', 'hamstring', 'any', 14, 24, 0.45],
    ['oblique strain', 'oblique', 'any', 9, 30, 0.35],
    ['lower back strain', 'back', '', 6, 18, 0.45],
    ['ankle sprain', 'ankle', 'any', 6, 18, 0.5],
    ['calf strain', 'calf', 'any', 5, 22, 0.45],
    ['shoulder strain', 'shoulder', 'any', 5, 28, 0.55],
    ['groin strain', 'groin', 'any', 4, 20, 0.45],
    ['wrist sprain', 'wrist', 'any', 4, 24, 0.5],
    ['hand fracture', 'hand', 'any', 4, 45, 0.3],
    ['knee sprain', 'knee', 'any', 4, 25, 0.55],
    ['concussion', 'head', '', 3, 12, 0.4],
    ['quadriceps strain', 'quadriceps', 'any', 3, 20, 0.4],
    ['thumb sprain', 'thumb', 'any', 3, 20, 0.45],
    ['finger fracture', 'finger', 'any', 3, 32, 0.35],
    ['foot fracture', 'foot', 'any', 2, 40, 0.35],
    ['hip flexor strain', 'hip', 'any', 2, 20, 0.45],
    ['elbow inflammation', 'elbow', 'arm', 2, 20, 0.5],
    ['torn labrum', 'shoulder', 'any', 0.5, 300, 0.1, true],
    ['torn ACL', 'knee', 'any', 0.6, 300, 0.1, true],
    ['torn Achilles tendon', 'Achilles', 'any', 0.3, 320, 0.1, true]
  ];
  const PIT = [
    ['elbow inflammation', 'elbow', 'arm', 12, 25, 0.5],
    ['shoulder inflammation', 'shoulder', 'arm', 12, 30, 0.55],
    ['forearm strain', 'forearm', 'arm', 8, 40, 0.5],
    ['UCL sprain', 'elbow', 'arm', 6, 60, 0.45],
    ['rotator cuff strain', 'shoulder', 'arm', 5, 55, 0.45],
    ['oblique strain', 'oblique', 'any', 5, 30, 0.35],
    ['lower back strain', 'back', '', 5, 20, 0.4],
    ['lat strain', 'lat', 'arm', 4, 50, 0.4],
    ['blister', 'finger', 'arm', 4, 16, 0.3],
    ['UCL tear (Tommy John surgery)', 'elbow', 'arm', 5, 420, 0.1, true],
    ['hamstring strain', 'hamstring', 'any', 3, 24, 0.45],
    ['biceps tendinitis', 'biceps', 'arm', 2, 30, 0.45],
    ['groin strain', 'groin', 'any', 2, 22, 0.4],
    ['neck strain', 'neck', '', 2, 18, 0.4],
    ['knee inflammation', 'knee', 'any', 1.5, 30, 0.5],
    ['ankle sprain', 'ankle', 'any', 1.5, 18, 0.45],
    ['torn labrum', 'shoulder', 'arm', 1, 320, 0.1, true]
  ];
  // Day-to-day knocks: [name, part, side, weight, the least and most days out, who ('hit', 'pit' or '' for both)]
  const KNOCK = [
    ['hand contusion', 'hand', 'any', 4, 1, 3, 'hit'],
    ['knee contusion', 'knee', 'any', 3, 1, 3, 'hit'],
    ['hamstring tightness', 'hamstring', 'any', 3, 2, 5, ''],
    ['back tightness', 'back', '', 3, 1, 4, ''],
    ['ankle soreness', 'ankle', 'any', 2, 1, 3, 'hit'],
    ['wrist soreness', 'wrist', 'any', 2, 1, 4, 'hit'],
    ['neck stiffness', 'neck', '', 1.5, 1, 3, ''],
    ['illness', '', '', 2, 1, 3, ''],
    ['blister', 'finger', 'arm', 2, 2, 5, 'pit'],
    ['forearm tightness', 'forearm', 'arm', 2, 2, 5, 'pit'],
    ['shoulder soreness', 'shoulder', 'arm', 2, 2, 5, 'pit']
  ];

  function fail(msg) { throw new Error('B3.injury: ' + msg); }

  function prone(seed, id) {
    const r = B3.rng.create('prone:' + seed + ':' + id);
    const sd = RATE.proneSd;
    return Math.exp(sd * r.normal(0, 1) - sd * sd / 2);
  }

  function ageFactor(p, kind) {
    const a = p.age || 28, from = RATE.ageFrom[kind];
    return 1 + RATE.age * Math.max(0, a - from) - RATE.young * Math.max(0, RATE.youngTo - a);
  }

  function sideOf(rng, p, side) {
    if (side === 'arm') return p.throws === 'L' ? 'left' : 'right';
    if (side === 'any') return rng.chance(0.5) ? 'left' : 'right';
    return '';
  }

  // One injury: an injured-list one ('il') from the hitters' or pitchers' table, or a day-to-day knock ('dtd').
  function make(rng, p, day, kind) {
    const pit = !!p.pitches, who = pit ? 'pit' : 'hit';
    if (kind === 'dtd') {
      const rows = KNOCK.filter((k) => !k[6] || k[6] === who);
      const k = rows[rng.weighted(rows.map((x) => x[3]))];
      const days = k[4] + Math.floor(rng.next() * (k[5] - k[4] + 1));
      return { name: k[0], part: k[1], side: sideOf(rng, p, k[2]), list: 'DTD', days: days, day: day, back: day + 1 + days, season: false };
    }
    const T = pit ? PIT : HIT;
    const k = T[rng.weighted(T.map((x) => x[3]))];
    const least = pit ? LIST.pit : LIST.hit;
    let days = k[6] ? Math.round(k[4] * Math.exp(k[5] * rng.normal(0, 1)))
      : Math.round(k[4] * RATE.days[who] * Math.exp((k[5] + RATE.spread) * rng.normal(0, 1)));
    days = Math.max(least, days);
    const list = days >= LIST.long ? 'IL60' : pit ? 'IL15' : 'IL10';
    return { name: k[0], part: k[1], side: sideOf(rng, p, k[2]), list: list, days: days, day: day, back: day + 1 + days, season: !!k[6] };
  }

  function text(x) {
    const nm = (x.side ? x.side + ' ' : '') + x.name;
    const lists = { DTD: 'day-to-day', IL10: '10-day IL', IL15: '15-day IL', IL60: '60-day IL' };
    return nm.charAt(0).toUpperCase() + nm.slice(1) + ' (' + lists[x.list] + (x.season ? ', out for the season' : ', out ' + x.days + ' day' + (x.days === 1 ? '' : 's')) + ')';
  }

  // After a played game: each player who played may get hurt. The draws come from their own generator (the season's seed and
  // the game's id), so the games themselves don't change.
  function roll(L, S, g, gm) {
    const rng = B3.rng.create('injury:' + S.seed + ':' + gm.id), out = [];
    const day = gm.day;
    for (const side of g.teams) {
      const hurt = (id, p, chanceIL, chanceKnock) => {
        if (S.inj[id]) return; // already hurt (a day-to-day knock he played through doesn't happen: he sat)
        const u = rng.next();
        let kind = null;
        if (u < chanceIL) kind = 'il';
        else if (u < chanceIL + chanceKnock) kind = 'dtd';
        if (!kind) return;
        const x = make(rng, p, day, kind);
        x.team = side.id;
        // Out for the season: a season-ending kind, or one that runs RATE.seasonPast days or more past the regular season's end.
        if (x.list !== 'DTD' && x.back - S.days >= RATE.seasonPast) x.season = true;
        S.inj[id] = x;
        S.injLog.push(Object.assign({ id: id }, x));
        out.push(Object.assign({ id: id }, x));
      };
      for (const id of side.lineup) {
        const p = B3.staff.player(L, id);
        const f = ageFactor(p, 'hit') * (side.pos[id] === 'C' ? RATE.catcher : 1) * proneOf(L, p);
        hurt(id, p, RATE.hitIL * f, RATE.hitKnock * f);
      }
      for (const id of side.used) {
        const p = B3.staff.player(L, id), live = side.live[id];
        const x = live.pitches / Math.max(1, side.inp[id].pit.stamina);
        let w = 1 + RATE.over * Math.max(0, x - 1);
        const u = S.use[id] || [];
        if (u.some((o) => o[0] === day - 1)) w *= RATE.backToBack;
        if (side.used[0] !== id && !B3.staff.ready(S, id, day)) w *= RATE.shortRest; // a reliever on short rest (S.use is still yesterday's)
        const f = ageFactor(p, 'pit') * proneOf(L, p) * w * live.pitches;
        hurt(id, p, RATE.pitIL * f, RATE.pitKnock * f);
      }
    }
    return out;
  }

  // The hidden proneness, read once a league (it is fixed by the league's seed and the player's id).
  const memo = new WeakMap();
  function proneOf(L, p) {
    let m = memo.get(L);
    if (!m) { m = {}; memo.set(L, m); }
    if (m[p.id] === undefined) m[p.id] = p.prone !== undefined ? p.prone : prone(L.seed, p.id);
    return m[p.id];
  }

  // The injuries over by day (the player can play again): removed from S.inj; returns their ids.
  function heal(S, day) {
    const back = [];
    for (const id in S.inj) if (S.inj[id].back <= day) back.push(id);
    back.sort();
    for (const id of back) delete S.inj[id];
    return back;
  }

  B3.injury = { prone: prone, proneOf: proneOf, roll: roll, make: make, heal: heal, text: text,
    RATE: RATE, LIST: LIST, HIT: HIT, PIT: PIT, KNOCK: KNOCK, fail: fail };
})(typeof globalThis !== 'undefined' ? globalThis : this);
