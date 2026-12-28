// Each team's staff, day by day (M2 step 2.3, Session 39; DESIGN.md sections 5 and 8, docs/plan.md "Step 2.3"): the roster
// as plain data in the season, each game's team (the lineup with planned days off and substitutes, the starter in turn by his
// rest, the rested relievers with the day's roles) and the workloads that rest follows. Logic file: no DOM.
//
//   B3.staff.init(L, S)                   S.org (each team's roster and depth chart, from the league's organizations), S.use
//                                         (pitchers' recent outings), S.start (each starter's last start), S.debt (regulars'
//                                         rest owed)
//   B3.staff.gameTeam(L, S, teamId, day)  the team as B3.game.create takes it for that day's game (B3.game's input plus roles:
//                                         the day's bullpen roles, resting: the tired arms for an empty
//                                         bullpen, and info: { sat, subs, spot, shortRest, outOfPos, sore } for the checks)
//   B3.staff.startDay(L, S, day)          the morning's roster moves (step 2.3 task 4): the injured to the injured list and a
//                                         reserve up for each, the healed back and their fill-ins down, the weekly check for
//                                         clearly better reserves, the depth chart re-set by ability; logged in S.moves
//   B3.staff.afterGame(L, S, g, day)      records a played game: each pitcher's pitches that day, the starter's day and the
//                                         rotation's turn, the regulars' rest owed
//   B3.staff.ready(S, id, day)            a reliever's rest (DESIGN.md section 8): true if he may pitch that day
//   B3.staff.out(S, id, day)              true if he can't play that day (injured; B3.injury from task 3)
//   B3.staff.player(L, id)                a player of the league by id
//   B3.staff.moveCost(p, pos)             the fielding points a hitter gives up at pos (null if he can't play it)
//   B3.staff.REST, B3.staff.MOVE          the numbers below (and MOVES)
//   Your hand on the team (step 3.3, Session 58): mine, setMine, setCard, setBench, setRotation, setPen, swapJobs, callUp, sendDown,
//   swap, canMove, staffCard, starterHand (see "Your hand on the team" below; ARCHITECTURE.md lists them). gameTeam's opts:
//   { vs, hand, preview }. S.org[team] may also hold mine ({ lineup, pitching, roster }), cards ({ R, L }) and plan
//   ({ bench, rot, pen }); missing means the staff's.
//
// S.org[team] = { active: [26 ids], reserves: [ids], il: [ids on an injured list], fill: { call-up id: the injured player he
// came up for }, reg: { C: id, ..., DH: id } (the regulars), bench: [ids], rot: [5 ids,
// the rotation in order], pen: [ids, the bullpen in order: closer, setup men, middle relief, the long man last], next: the
// rotation's next turn }. Plain data, so step 2.4 saves it; the players themselves stay in the league (B3.league).
//
// The owner's choices (DESIGN.md sections 5 and 8): no reliever pitches 3 days in a row, and a long outing needs rest (over 20
// pitches 1 day off, over 35 2, over 50 3); roles each day from the rested arms (the closer in the 9th or later with a lead of
// 0-3, two setup men for the 7th and 8th of a close game, middle relief); a 5-man rotation; regulars rest on planned days off
// by position, catchers most, and the bench plays (Session 39). Everything else here is Claude's default:
// - Rest counts calendar days (an off day rests everyone). A starter starts again at least REST.starter days after his last
//   start (4 days' rest) and his relief rest since any outing; the rotation goes strictly in turn (MLB's usual way now), skipping a starter who can't go (the next
//   one in turn who can); with none, the long man (else the most rested reliever) starts a bullpen game.
// - The day's roles: the rested relievers in the bullpen's order, the first the closer, the next two the setup men, the rest
//   middle relief, the most rested of them first (the fewest pitches in the last REST.fresh days); the long man keeps his
//   role (a starter outside the rotation is ranked as a reliever, so some games have no long man: Session 41's review,
//   reported for a later look). With fewer than REST.minPen rested, the soonest-ready join (the pitch-count
//   rest gives way in such an emergency, never the 3-days-in-a-row rule) and the game notes it.
// - Planned days off: each regular owes rest at (1 - his share of starts) a team game and sits when he owes a full game,
//   catchers at REST.share.C (about 126 of 162), the rest at REST.share.any (about 155), REST.old.less less from age
//   REST.old.age, each a little apart (REST.jitter, fixed by his id). At most one non-catcher sits a game; the catcher may sit
//   with him, but only with another healthy catcher on hand (Session 62's bug fix). Who owes most sits first.
// - The catcher out or resting with no free catcher on hand: a catcher starting elsewhere (a regular at first or DH) moves
//   behind the plate and his spot is filled as any other (Session 62's bug fix: a non-catcher had caught instead).
// - Substitutes: the best bench player at the open position by his overall there, after the position-move cost below; the
//   designated hitter's spot to the best bat left. With nobody able, anyone left (a resting regular too) at his usual cost
//   where he can play the position, else at MOVE.emergency (MOVE.catcher behind the plate). A regular moved off his own
//   position by the depth chart pays the same cost (Session 41's review fix: before it, only substitutes paid).
// - Position moves (DESIGN.md section 5, owner's choice, Session 6: down the infield ladder SS -> 2B or 3B -> 1B, 2B <-> 3B
//   sideways, outfielders swap, infield <-> outfield only for the 1 in 20 with a cross position, only catchers catch, a
//   catcher can play first, anyone can DH; "the exact costs are Claude's default"): MOVE.step points of Range, Hands and Arm a
//   step down the ladder or sideways, MOVE.outfield between outfield spots, MOVE.cross at his cross position.
// - A hitter's emergency (R2.4s, Claude's default): with no healthy hitter on hand left for a position (enough day-to-day
//   knocks at once; the morning's rules count those as healthy, so nobody was called up), the best healthy reserve hitter
//   is recalled, past the option clock, those who can play the position first, else anyone at MOVE.emergency (MOVE.catcher
//   behind the plate). With no healthy reserve hitter, the best day-to-day hitter on hand plays, chosen the same way (never
//   one on an injured list; counted in info.sore). Only then does the season stop.
// - The batting order: the nine by hitting value, best first (as B3.league.gameTeam).
// - Roster moves (the owner's choice, Session 39: injured spots filled from the reserves and the fill-in back down when the
//   player returns; now and then a clearly better reserve up, and the rotation, closer and setup roles by ability; CPU teams
//   see true ratings): each morning a player hurt badly enough for an injured list leaves the 26 and the best reserve who can
//   take his place comes up (a catcher for a catcher while the team has fewer than two, a starter for a starter, a reliever
//   for a reliever, else the best of his kind; a hitter who can play the injured man's position first). Day-to-day knocks stay
//   on the roster, and nobody hurt is sent down or called up (Session 41's review fix). When the injured player is healthy he comes back and his fill-in goes down (else the weakest active player
//   of his kind he can replace). Every MOVES.every days (from Opening Day) a reserve at least MOVES.margin overall points
//   better than an active player he can replace (a hitter who can play that man's position; a starter for the fifth starter;
//   a reliever for a reliever) comes up and that one goes down. After any move the depth chart is re-set: hitters keep their
//   spots (Session 39) and an open spot goes to the best man there; on the weekly check a bench player MOVES.job points
//   better at a regular's position takes the job (step 3.3), a bat MOVES.dh runs a season better the DH's (R2.4 step 4e); the open spots: the regular at each position by his overall there (the hardest spots first, the position-move costs counted), the best bat
//   left the designated hitter, the bench the rest; the rotation the five best starters by their overall as starters (ace
//   first; the next turn stays with the same man if he is still in it), the bullpen by its overall as relievers (the long
//   man last), so the closer and setup men are the best relievers.
// - The bullpen shuttle (the owner's choice, Session 39, after the first measurements: MLB teams spread relief innings over
//   20+ relievers by sending tired arms down for fresh ones): each morning a worn-down middle reliever or long man (he can't
//   pitch today by section 8's rest) goes down for the best rested reserve reliever (a reserve starter as a long man when no
//   reserve reliever is rested), at most MOVES.shuttles a team a day; from R2.4 step 4e only with fewer than
//   MOVES.short.enough relievers ready, and up to MOVES.short.shuttles with fewer than MOVES.short.ready; the closer and the setup men stay. The rotation keeps
//   its healthy starters (an open spot to the best other starter on hand), so a starter up as a long man stays in the
//   bullpen. MLB's option clock for every optioned player: he stays down 15 days (a
//   pitcher) or 10 (a hitter) unless he comes up to replace an injured player.
// - Emergency signings (Session 44, Claude's default; the fix for seed 4's season stopping on day 169 when one team had 20 of
//   its 21 pitchers hurt): MLB's 40-man roster leaves out players on the 60-day list, and a team short of healthy players
//   signs a replacement. Each morning, when a team's healthy pitchers (on hand and in the reserves; day-to-day knocks count
//   as healthy) are fewer than MOVES.sign.min, or its healthy hitters are, or its healthy catchers fewer than MOVES.catchers,
//   it signs a reserve-level player (B3.players' reserve tier, age MOVES.sign.age; a starter while it has fewer than five
//   healthy starters, else a middle reliever; a hitter at the position fewest of its healthy hitters can play) into the
//   reserves, while the 40-man roster has room; with no room, the weakest healthy reserve of the other kind is released
//   (designated for assignment) when that kind has more than MOVES.sign.spare healthy. An injured player still without a
//   fill-in then gets one when his kind is short on hand. When a player back from the 60-day list puts the 40-man roster over
//   40, the weakest signed player is released (healthy ones first; R2.3g: one on a short injured list when no signed player
//   is healthy). A signed player joins the league (his team's org.reserves, with signed: day); a released one keeps his
//   season's line and is marked released: day (B3.staff.init leaves him out of a new season).
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  const REST = {
    pen: [[50, 3], [35, 2], [20, 1]], // over this many pitches, this many days off (DESIGN.md section 8)
    inRow: 2,                         // days in a row a reliever may pitch (never a third)
    keep: 4,                          // days of outings kept (enough for the longest rest)
    starter: 5,                       // days from one start to the next at least (4 days' rest)
    minPen: 3,                        // rested relievers a game at least, else the soonest-ready join
    called: 1,                        // days off more for a tired arm called in once the bullpen was empty (R2.4 step 4e)
    fresh: 3,                         // days of pitches that rank the middle relievers (the most rested first)
    share: { C: 0.78, any: 0.955 },   // a regular's share of his team's games started, by position
    old: { age: 34, less: 0.03 },     // older regulars rest more
    jitter: 0.012,                    // each regular's share apart from the next (fixed by his id)
    maxSit: 1                         // non-catchers resting a game, at most
  };
  const MOVE = { step: 3, outfield: 1, cross: 6, emergency: 10, catcher: 15 };
  // Roster moves: the weekly check, its margin, catchers kept; the shuttle (a worn-down reliever down, a rested one up: worn
  // when he can't pitch for `worn` days from today), at most `shuttles` a team a day; MLB's option clock (an optioned
  // player stays down 15 days if a pitcher, 10 a hitter, unless he comes up for an injured player).
  const MOVES = { every: 7, margin: 4, catchers: 2, worn: 1, shuttles: 1, clock: { pit: 15, hit: 10 }, keepTop: 3, job: 8, dh: 4, short: { ready: 5, shuttles: 3, enough: 6 },
    sign: { min: 13, age: [27, 33], spare: 15 } }; // emergency signings (Session 44; see the header)
  const INF = ['SS', '2B', '3B', '1B'];
  const OF = ['LF', 'CF', 'RF'];
  const HIT = B3.ratings.HIT; // R2.2s (plan check item 3): the one hitting list
  // Fill the open spots hardest to fill first.
  const FILL = ['C', 'SS', 'CF', '2B', '3B', 'RF', 'LF', '1B', 'DH'];

  function fail(msg) { throw new Error('B3.staff: ' + msg); }
  function hash(s) { let h = 0x811c9dc5; for (let i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 0x01000193) >>> 0; return h; }

  // ---- Players and values (cached per league; ratings don't change inside a season) ----
  const cache = new WeakMap();
  function memo(L) {
    let m = cache.get(L);
    if (!m) {
      const by = {};
      for (const t of L.teams) for (const k of ['regulars', 'bench', 'starters', 'relievers', 'reserves']) for (const p of t.org[k]) by[p.id] = p;
      m = { by: by, ov: {}, bat: {} };
      cache.set(L, m);
    }
    return m;
  }
  function player(L, id) { return memo(L).by[id] || null; }

  // The fielding points he gives up at pos (null: he can't play it; DH is free).
  function moveCost(p, pos) {
    const from = p.pos;
    if (pos === from || pos === 'DH') return 0;
    if (pos === 'C') return null;
    if (from === 'C') return pos === '1B' ? MOVE.step : null;
    if (from === 'DH') return null;
    const i = INF.indexOf(from), j = INF.indexOf(pos);
    if (i >= 0 && j >= 0) {
      if ((from === '2B' && pos === '3B') || (from === '3B' && pos === '2B')) return MOVE.step;
      if (j < i) return null; // never up the ladder
      return MOVE.step * (from === 'SS' ? (pos === '1B' ? 2 : 1) : 1);
    }
    if (OF.indexOf(from) >= 0 && OF.indexOf(pos) >= 0) return MOVE.outfield;
    if (p.cross) {
      if (pos === p.cross) return MOVE.cross;
      if (OF.indexOf(p.cross) >= 0 && OF.indexOf(pos) >= 0) return MOVE.cross + MOVE.outfield;
    }
    return null;
  }

  // The player as he plays at pos: his Range, Hands and Arm lowered by the cost (a copy; the league's player is untouched).
  function at(p, pos, cost) {
    if (!cost) return p;
    const r = Object.assign({}, p.ratings);
    for (const k of ['range', 'hands', 'arm']) if (r[k] !== undefined) r[k] = Math.max(B3.ratings.MIN, r[k] - cost);
    return Object.assign({}, p, { ratings: r });
  }
  function overallAt(L, p, pos, cost) {
    const m = memo(L), key = p.id + '|' + pos + '|' + cost;
    if (m.ov[key] === undefined) m.ov[key] = B3.overall.of(at(p, pos, cost), { pos: pos });
    return m.ov[key];
  }
  function hitValue(L, p) {
    const m = memo(L);
    if (m.bat[p.id] === undefined) {
      const d = B3.overall.detail(p);
      let s = 0;
      for (const k of HIT) s += d.parts[k] || 0;
      m.bat[p.id] = s;
    }
    return m.bat[p.id];
  }

  // ---- The season's staff data ----
  function init(L, S) {
    S.org = {}; S.use = {}; S.start = {}; S.debt = {};
    S.moves = [];  // the transactions: { day, team, kind: 'IL' | 'activate' | 'recall' | 'option' | 'sign' | 'release', id, list?, for? }
    S.inj = S.inj || {}; S.injLog = S.injLog || []; // the injuries now (by player) and every injury this season (B3.injury)
    for (const t of L.teams) {
      const o = t.org, reg = {};
      for (const p of o.regulars) reg[p.pos] = p.id;
      const ids = (a) => a.filter((p) => !p.released).map((p) => p.id);
      S.org[t.id] = {
        active: ids(o.regulars).concat(ids(o.bench), ids(o.starters), ids(o.relievers)),
        reserves: ids(o.reserves),
        il: [], fill: {}, home: {}, down: {},
        reg: reg, bench: ids(o.bench), rot: ids(o.starters), pen: ids(o.relievers), next: 0
      };
      for (const p of o.regulars) S.debt[p.id] = 0;
    }
  }

  function out(S, id, day) {
    const x = S.inj && S.inj[id];
    return !!x && day < x.back;
  }

  // A reliever's rest on day d: never a third day in a row, and each recent outing's days off by its pitches.
  function ready(S, id, day) { return readyDay(S, id, day) <= day && !third(S, id, day); }
  function third(S, id, day) {
    const u = S.use[id];
    if (!u) return false;
    let n = 0;
    for (let k = 1; k <= REST.inRow; k++) if (u.some((o) => o[0] === day - k)) n++;
    return n >= REST.inRow;
  }
  function readyDay(S, id) {
    const u = S.use[id];
    let d = -Infinity;
    if (!u) return d;
    for (const o of u) {
      let need = 0;
      for (const r of REST.pen) if (o[1] > r[0]) { need = r[1]; break; }
      d = Math.max(d, o[0] + need + (o[2] || 0) + 1);
    }
    return d;
  }

  // May he start today? 4 days' rest since his last start (REST.starter) and his relief rest (section 8) since any outing.
  function startRest(S, id, day) {
    return day - (S.start[id] === undefined ? -Infinity : S.start[id]) >= REST.starter && ready(S, id, day);
  }

  function share(L, p) {
    const base = p.pos === 'C' ? REST.share.C : REST.share.any;
    const old = p.age >= REST.old.age ? REST.old.less : 0;
    const j = ((hash(B3.ratings.drawId(p)) % 1000) / 999 - 0.5) * 2 * REST.jitter;
    return Math.min(1, base - old + j);
  }

  // ---- A game's team ----
  // The day's starter (no changes to the season): the next in turn who can go (rested and healthy), else a bullpen game: the
  // long man, then the most rested reliever, a starter on short rest, a sore pitcher, then a reserve (recall: true, an
  // emergency recall past the option clock that gameTeam makes).
  function pickStarter(L, S, o, day) {
    const P = (id) => player(L, id), healthy = (id) => !out(S, id, day);
    for (let i = 0; i < o.rot.length; i++) {
      const k = (o.next + i) % o.rot.length, id = o.rot[k];
      if (healthy(id) && startRest(S, id, day)) return { sp: id, spot: false };
    }
    const penAll = o.pen.filter(healthy);
    const most = (ids) => ids.slice().sort((a, b) => readyDay(S, a) - readyDay(S, b) || (a < b ? -1 : 1))[0];
    let sp = penAll.find((id) => P(id).role === 'LR' && startRest(S, id, day)) || penAll.find((id) => startRest(S, id, day)) ||
      penAll.slice().sort((a, b) => readyDay(S, a) - readyDay(S, b))[0];
    if (!sp) sp = most(o.active.filter((id) => P(id).pitches && o.il.indexOf(id) < 0 && healthy(id)));
    if (!sp) sp = most(o.active.filter((id) => P(id).pitches && o.il.indexOf(id) < 0));
    if (!sp) { sp = most(o.reserves.filter((id) => P(id).pitches && !S.inj[id])); if (sp) return { sp: sp, spot: true, recall: true }; }
    return { sp: sp || null, spot: true };
  }
  // The hand of a team's starter that day ('L' or 'R'), for the other team's lineup card.
  function starterHand(L, S, tid, day) {
    const pk = pickStarter(L, S, S.org[tid], day);
    return pk.sp && player(L, pk.sp).throws === 'L' ? 'L' : 'R';
  }

  // The best of ids at pos: those who can play it first, else anyone at the emergency cost (a catcher's more). null: no ids.
  function bestAt(L, ids, pos) {
    let best = null;
    for (const id of ids) {
      const p = player(L, id), c = moveCost(p, pos), cost = c !== null ? c : pos === 'C' ? MOVE.catcher : MOVE.emergency;
      const v = pos === 'DH' ? hitValue(L, p) : overallAt(L, p, pos, cost), odd = c === null;
      if (!best || (best.odd && !odd) || (best.odd === odd && v > best.v)) best = { id: id, cost: cost, v: v, odd: odd };
    }
    return best;
  }

  // opts: { vs: the other team's id (its starter's hand picks your lineup card), hand: 'L' | 'R' (instead of vs), preview:
  // true (change nothing: no emergency recall; B3.manage's preview of today) }.
  function gameTeam(L, S, tid, day, opts) {
    opts = opts || {};
    const o = S.org[tid];
    if (!o) fail('unknown team ' + tid);
    const t = L.byId(tid), P = (id) => player(L, id);
    const info = { sat: [], subs: [], spot: null, shortRest: 0, outOfPos: 0, shortStart: 0, sore: 0 };
    const hitters = o.active.filter((id) => !P(id).pitches && o.il.indexOf(id) < 0);
    const healthy = (id) => !out(S, id, day);
    const mine = o.mine || {};
    // Your lineup card against the starter's hand (Auto-manage's Lineup part is yours: step 3.3, owner's choice, Session 50).
    let card = null;
    if (mine.lineup && o.cards) {
      const hand = opts.hand || (opts.vs && S.org[opts.vs] ? starterHand(L, S, opts.vs, day) : 'R');
      card = o.cards[hand] || o.cards.R;
      info.hand = hand;
    }
    // Planned days off: who owes a full game sits (at most one non-catcher; the catcher may sit too). With your card, its
    // nine owe the rest (the staff's planned days off still happen: owner's choice, Session 50).
    const owe = [];
    const starters = card ? card.map((x) => ({ id: x.id, pos: x.pos })) : Object.keys(o.reg).map((pos) => ({ id: o.reg[pos], pos: pos }));
    for (const x of starters) {
      if (hitters.indexOf(x.id) >= 0 && healthy(x.id) && (S.debt[x.id] || 0) >= 1) owe.push({ id: x.id, pos: x.pos, d: S.debt[x.id] });
    }
    owe.sort((a, b) => b.d - a.d || (a.id < b.id ? -1 : 1));
    let others = 0;
    for (const x of owe) {
      if (x.pos !== 'C') { if (others >= REST.maxSit) continue; others++; }
      // The catcher rests only with another healthy catcher on hand (else a non-catcher would catch).
      else if (!hitters.some((id) => id !== x.id && P(id).pos === 'C' && healthy(id))) continue;
      info.sat.push(x.id);
    }
    // The lineup: each position's starter unless he is out, resting or gone, else the best substitute there (with your card,
    // the first on your bench who can play it).
    const used = {}, slot = {};
    for (const x of starters) {
      const id = x.id, cost = hitters.indexOf(id) >= 0 ? moveCost(P(id), x.pos) : null; // a regular off his position pays its cost (Session 41)
      if (cost !== null && healthy(id) && info.sat.indexOf(id) < 0 && !used[id]) { slot[x.pos] = { id: id, cost: cost }; used[id] = true; }
    }
    // The catcher out or resting and no free catcher on hand, but a catcher starting elsewhere (a regular at first or DH):
    // he moves behind the plate and his spot is filled below, so nobody catches out of position while a catcher plays.
    const freeC = (id) => !used[id] && hitters.indexOf(id) >= 0 && P(id).pos === 'C' && healthy(id) && info.sat.indexOf(id) < 0;
    if (!slot.C && !hitters.some(freeC)) {
      const pos = Object.keys(slot).find((k) => P(slot[k].id).pos === 'C');
      if (pos) { slot.C = { id: slot[pos].id, cost: 0 }; delete slot[pos]; }
    }
    const order = card ? (o.bench || []).concat(hitters.filter((id) => (o.bench || []).indexOf(id) < 0)) : null;
    for (const pos of FILL) {
      if (slot[pos]) continue;
      let best = null;
      if (order) {
        for (const id of order) {
          if (used[id] || hitters.indexOf(id) < 0 || !healthy(id) || info.sat.indexOf(id) >= 0) continue;
          const cost = moveCost(P(id), pos);
          if (cost !== null) { best = { id: id, cost: cost }; break; }
        }
      }
      if (!best) {
        for (const id of hitters) {
          if (used[id] || !healthy(id) || info.sat.indexOf(id) >= 0) continue;
          const p = P(id), cost = moveCost(p, pos);
          if (cost === null) continue;
          const v = pos === 'DH' ? hitValue(L, p) : overallAt(L, p, pos, cost);
          if (!best || v > best.v) best = { id: id, cost: cost, v: v };
        }
      }
      if (!best) {
        // An emergency: anyone left (a resting regular too), at his usual cost where he can play the position, else the
        // emergency cost (a catcher's more).
        for (const id of hitters) {
          if (used[id] || !healthy(id)) continue;
          const p = P(id), c = moveCost(p, pos), cost = c !== null ? c : pos === 'C' ? MOVE.catcher : MOVE.emergency;
          const v = pos === 'DH' ? hitValue(L, p) : overallAt(L, p, pos, cost);
          if (!best || v > best.v) best = { id: id, cost: cost, v: v, odd: c === null };
        }
        if (best && best.odd) info.outOfPos++;
        if (best && info.sat.indexOf(best.id) >= 0) info.sat.splice(info.sat.indexOf(best.id), 1); // he plays after all
      }
      if (!best) {
        // No healthy hitter on hand is left (see the header): an emergency recall, else a day-to-day hitter plays.
        best = bestAt(L, o.reserves.filter((id) => !P(id).pitches && !used[id] && healthy(id)), pos);
        if (best) {
          if (!opts.preview) { o.reserves.splice(o.reserves.indexOf(best.id), 1); o.active.push(best.id); log(S, day, tid, 'recall', best.id, { emergency: true }); }
        } else {
          best = bestAt(L, hitters.filter((id) => !used[id] && !healthy(id) && S.inj[id].list === 'DTD'), pos);
          if (best) info.sore++;
        }
        if (best && best.odd) info.outOfPos++;
      }
      if (!best) fail(tid + ' has nobody to play ' + pos + ' on day ' + day);
      slot[pos] = { id: best.id, cost: best.cost }; used[best.id] = true;
      const was = starters.find((x) => x.pos === pos);
      info.subs.push({ id: best.id, pos: pos, cost: best.cost, for: was ? was.id : null });
    }
    const players = {}, lineup = [];
    let nine = Object.keys(slot).map((pos) => ({ pos: pos, id: slot[pos].id, cost: slot[pos].cost }));
    if (card) nine.sort((a, b) => card.findIndex((x) => x.pos === a.pos) - card.findIndex((x) => x.pos === b.pos)); // your batting order
    else nine.sort((a, b) => hitValue(L, P(b.id)) - hitValue(L, P(a.id)) || (a.id < b.id ? -1 : 1));
    for (const x of nine) { players[x.id] = at(P(x.id), x.pos, x.cost); lineup.push({ id: x.id, pos: x.pos }); }
    // The starter: the next in turn who can go, else a bullpen game (pickStarter).
    const pk = pickStarter(L, S, o, day);
    let sp = pk.sp;
    if (!sp) fail(tid + ' has no pitcher on day ' + day);
    if (pk.recall && !opts.preview) { o.reserves.splice(o.reserves.indexOf(sp), 1); o.active.push(sp); log(S, day, tid, 'recall', sp, { emergency: true }); }
    if (pk.spot) {
      info.spot = sp;
      if (!startRest(S, sp, day)) info.shortStart = 1; // a start on short rest (an emergency), for the checks
    }
    // The bullpen: the rested relievers in order (with fewer than REST.minPen, the soonest-ready join).
    const penAll = o.pen.filter((id) => healthy(id) && id !== sp);
    let pen = penAll.filter((id) => ready(S, id, day));
    if (pen.length < REST.minPen) {
      const more = penAll.filter((id) => pen.indexOf(id) < 0 && !third(S, id, day))
        .sort((a, b) => readyDay(S, a) - readyDay(S, b));
      while (pen.length < REST.minPen && more.length) { pen.push(more.shift()); info.shortRest++; }
      pen = o.pen.filter((id) => pen.indexOf(id) >= 0); // back in the bullpen's order
    }
    // The day's roles from the rested arms.
    const roles = {};
    let k = 0;
    for (const id of pen) {
      if (P(id).role === 'LR') { roles[id] = 'LR'; continue; }
      roles[id] = k === 0 ? 'CL' : k <= 2 ? 'SU' : 'MR';
      k++;
    }
    players[sp] = P(sp);
    roles[sp] = info.spot ? 'SP' : (P(sp).role || 'SP');
    // Setup and middle relief go to the most rested of their role first (the fewest pitches in the last REST.fresh days, then
    // the bullpen's order): B3.manager takes the first of a role in the bullpen's list.
    const recent = (id) => (S.use[id] || []).reduce((a, x) => a + (x[0] >= day - REST.fresh ? x[1] : 0), 0);
    for (const R of ['SU', 'MR']) {
      const list = pen.filter((id) => roles[id] === R).map((id, i) => ({ id: id, r: recent(id), i: i }))
        .sort((a, b) => a.r - b.r || a.i - b.i).map((x) => x.id);
      let m = 0;
      pen = pen.map((id) => (roles[id] === R ? list[m++] : id));
    }
    for (const id of pen) players[id] = P(id);
    // The resting arms, the least tired first (R2.4 step 4e): they come in only once the bullpen is empty, never for a third day in a row.
    const resting = penAll.filter((id) => pen.indexOf(id) < 0 && !third(S, id, day))
      .sort((a, b) => readyDay(S, a) - readyDay(S, b) || recent(a) - recent(b) || (a < b ? -1 : 1));
    for (const id of resting) { players[id] = P(id); roles[id] = 'MR'; }
    return { id: t.id, code: t.id, name: t.full, players: players, lineup: lineup, pitcher: sp, bullpen: pen, resting: resting, roles: roles, info: info };
  }

  // ---- Roster moves (each morning) ----
  function isP(L, id) { return !!player(L, id).pitches; }
  function isSP(L, id) { return player(L, id).role === 'SP'; }
  function value(L, id, as) {
    const m = memo(L), p = player(L, id), key = id + '|v|' + (as || '');
    if (m.ov[key] === undefined) m.ov[key] = p.pitches ? B3.overall.of(p, { role: as || (p.role === 'SP' ? 'SP' : 'RP') }) : B3.overall.of(p);
    return m.ov[key];
  }
  // Can reserve r take active player a's place? A hitter who can play a's position; a starter for a starter, a reliever for a
  // reliever (any pitcher when his kind has nobody left).
  function canFill(L, r, a) {
    if (isP(L, r) !== isP(L, a)) return false;
    if (isP(L, a)) return isSP(L, r) === isSP(L, a);
    return moveCost(player(L, r), player(L, a).pos) !== null;
  }
  function catchers(L, ids) { return ids.filter((id) => player(L, id).pos === 'C').length; }
  function log(S, day, tid, kind, id, more) { S.moves.push(Object.assign({ day: day, team: tid, kind: kind, id: id }, more || {})); }
  // MLB's option clock: may he come up today (not for an injured player)?
  function clockOk(L, o, id, day) {
    const d = o.down[id];
    return d === undefined || day - d >= (isP(L, id) ? MOVES.clock.pit : MOVES.clock.hit);
  }

  // The best reserve to come up for player a (hurt or sent down): first those who can take his place, then any of his kind.
  function bestFor(L, S, o, a) {
    const need = player(L, a).pos === 'C' && catchers(L, o.active.filter((id) => o.il.indexOf(id) < 0 && id !== a)) < MOVES.catchers;
    const pool = o.reserves.filter((id) => isP(L, id) === isP(L, a) && !S.inj[id]);
    const by = (list) => list.slice().sort((x, y) => value(L, y) - value(L, x) || (x < y ? -1 : 1))[0];
    if (need) { const c = by(pool.filter((id) => player(L, id).pos === 'C')); if (c) return c; }
    return by(pool.filter((id) => canFill(L, id, a))) || by(pool) || null;
  }

  // ---- Emergency signings (Session 44; see the header) ----
  function hurt(S, id) { return !!S.inj[id] && S.inj[id].list !== 'DTD'; }
  // The 40-man roster: the organization less those on the 60-day list (MLB's rule).
  function forty(S, o) { return o.active.length + o.reserves.length - o.il.filter((id) => S.inj[id] && S.inj[id].list === 'IL60').length; }
  function healthyOf(L, S, o, pit) { return o.active.concat(o.reserves).filter((id) => o.il.indexOf(id) < 0 && !hurt(S, id) && isP(L, id) === pit); }
  function drop(L, S, tid, o, id, day, why) {
    for (const k of ['active', 'reserves', 'bench', 'rot', 'pen', 'il']) { const i = o[k].indexOf(id); if (i >= 0) o[k].splice(i, 1); }
    for (const pos in o.reg) if (o.reg[pos] === id) delete o.reg[pos];
    for (const f in o.fill) if (o.fill[f] === id) delete o.fill[f]; // his fill-in stays up, a fill-in no more (R2.3g)
    delete o.fill[id]; delete o.down[id]; delete o.home[id];
    if (o.next >= o.rot.length) o.next = 0;
    player(L, id).released = day;
    log(S, day, tid, 'release', id, why);
  }
  function release(L, S, tid, o, day) {
    let n = 0;
    while (forty(S, o) > 40) {
      const cand = o.reserves.concat(o.active).filter((id) => player(L, id).signed !== undefined && o.il.indexOf(id) < 0 && !o.fill[id]);
      const pool = cand.length ? cand : o.reserves.concat(o.active).filter((id) => player(L, id).signed !== undefined && o.il.indexOf(id) < 0);
      // R2.3g (Claude's default): with no healthy signed player, a signed one on a short injured list goes (one on the
      // 60-day list is off the 40 already). Before, the loop stopped there and the roster stayed over 40 until he healed.
      if (!pool.length) for (const id of o.il) if (player(L, id).signed !== undefined && !(S.inj[id] && S.inj[id].list === 'IL60')) pool.push(id);
      const x = pool.sort((a, b) => (o.reserves.indexOf(b) >= 0) - (o.reserves.indexOf(a) >= 0) || value(L, a) - value(L, b) || (a < b ? -1 : 1))[0];
      if (!x) break;
      drop(L, S, tid, o, x, day, { roster: true });
      n++;
    }
    return n;
  }
  function signOne(L, S, t, day, pit, what) {
    const m = memo(L);
    if (m.seq === undefined) {
      m.seq = 0; m.used = {};
      for (const id in m.by) {
        m.seq = Math.max(m.seq, +id.slice(1) || 0);
        m.used[B3.names.key(m.by[id].first, m.by[id].last)] = 1;
        if (m.by[id].deal !== undefined) m.deal = m.by[id].deal; // the league's tag, as its players carry it (B3.players.dealOf)
      }
    }
    const rng = B3.rng.create('sign:' + S.seed + ':' + t.id + ':' + day + ':' + m.seq), ctx = { seq: m.seq, used: m.used };
    if (m.deal !== undefined) ctx.deal = m.deal;
    const age = MOVES.sign.age[0] + rng.int(MOVES.sign.age[1] - MOVES.sign.age[0] + 1);
    const p = pit ? B3.players.pitcher(rng, ctx, { role: what, tier: 'reserve', age: age })
      : B3.players.hitter(rng, ctx, { pos: what, tier: 'reserve', age: age });
    m.seq = ctx.seq;
    p.signed = day;
    t.org.reserves.push(p);
    m.by[p.id] = p;
    if (L._index) L._index[p.id] = p; // B3.stats' index of the league's players
    return p;
  }
  function signings(L, S, t, o, day) {
    let n = 0;
    for (const pit of [true, false]) {
      for (;;) {
        const have = healthyOf(L, S, o, pit);
        let what = null;
        if (pit) { if (have.length < MOVES.sign.min) what = have.filter((id) => isSP(L, id)).length < 5 ? 'SP' : 'MR'; }
        else if (catchers(L, have) < MOVES.catchers) what = 'C';
        else if (have.length < MOVES.sign.min) {
          const can = (pos) => have.filter((id) => moveCost(player(L, id), pos) !== null).length;
          what = FILL.slice(0, -1).reduce((a, pos) => (can(pos) < can(a) ? pos : a), FILL[0]);
        }
        if (!what) break;
        if (forty(S, o) >= 40) {
          // No room: the weakest healthy reserve of the other kind goes (designated for assignment) if that kind can spare him.
          const other = healthyOf(L, S, o, !pit);
          const cut = other.length > MOVES.sign.spare && o.reserves.filter((id) => other.indexOf(id) >= 0 && !(player(L, id).pos === 'C' && catchers(L, other) <= MOVES.catchers + 1))
            .sort((a, b) => value(L, a) - value(L, b) || (a < b ? -1 : 1))[0];
          if (!cut) break;
          drop(L, S, t.id, o, cut, day, { room: true });
        }
        const p = signOne(L, S, t, day, pit, what);
        o.reserves.push(p.id);
        log(S, day, t.id, 'sign', p.id);
        n++;
      }
    }
    return n;
  }
  // An injured player without a fill-in gets one when his kind has fewer than 13 on hand (after signings, or a reserve back).
  // With Roster moves yours it also stops at 26 on hand (your 14th hitter keeps his place; the M3 review, Session 60).
  function topUp(L, S, tid, o, day) {
    let n = 0;
    const yours = !!(o.mine && o.mine.roster);
    for (const id of o.il) {
      const pit = isP(L, id);
      if (Object.keys(o.fill).some((f) => o.fill[f] === id)) continue;
      if (o.active.filter((x) => o.il.indexOf(x) < 0 && isP(L, x) === pit).length >= 13) continue;
      if (yours && onHand(o).length >= 26) continue;
      const up = bestFor(L, S, o, id);
      if (!up) continue;
      o.reserves.splice(o.reserves.indexOf(up), 1); o.active.push(up);
      o.fill[up] = id;
      log(S, day, tid, 'recall', up, { for: id });
      n++;
    }
    return n;
  }

  function startDay(L, S, day) {
    for (const t of L.teams) {
      const o = S.org[t.id], mine = o.mine || {};
      let changed = false;
      // The healed come back; their fill-ins (else the weakest of their kind they can replace) go down.
      for (const id of o.il.slice()) {
        if (S.inj[id]) continue;
        o.il.splice(o.il.indexOf(id), 1);
        let down = Object.keys(o.fill).find((f) => o.fill[f] === id && o.active.indexOf(f) >= 0 && o.il.indexOf(f) < 0 && !S.inj[f]) || null;
        if (!down) {
          const mine = o.active.filter((x) => o.il.indexOf(x) < 0 && !S.inj[x] && x !== id && canFill(L, id, x) && !(player(L, x).pos === 'C' && catchers(L, o.active.filter((y) => o.il.indexOf(y) < 0)) <= MOVES.catchers && player(L, id).pos !== 'C'));
          down = mine.sort((x, y) => value(L, x) - value(L, y) || (x < y ? -1 : 1))[0] || null;
        }
        for (const f in o.fill) if (o.fill[f] === id) delete o.fill[f];
        log(S, day, t.id, 'activate', id);
        if (down && o.active.filter((x) => o.il.indexOf(x) < 0).length > 26) {
          o.active.splice(o.active.indexOf(down), 1); o.reserves.push(down);
          delete o.fill[down]; o.down[down] = day;
          log(S, day, t.id, 'option', down);
        } // else the roster was short (or nobody fits): he simply rejoins
        changed = true;
      }
      // Back from the 60-day list past the 40-man roster's 40: the weakest signed players are released.
      if (release(L, S, t.id, o, day)) changed = true;
      // The newly hurt go on the injured list and a reserve comes up for each.
      for (const id of o.active.slice()) {
        const x = S.inj[id];
        if (!x || x.list === 'DTD' || o.il.indexOf(id) >= 0) continue;
        o.il.push(id);
        for (const pos in o.reg) if (o.reg[pos] === id) o.home[id] = pos; // he gets his spot back when healthy
        log(S, day, t.id, 'IL', id, { list: x.list });
        const up = bestFor(L, S, o, id);
        if (up) {
          o.reserves.splice(o.reserves.indexOf(up), 1); o.active.push(up);
          o.fill[up] = id;
          log(S, day, t.id, 'recall', up, { for: id });
        }
        changed = true;
      }
      // Emergency signings, then a fill-in for each injured player still without one while his kind is short on hand.
      if (signings(L, S, t, o, day)) changed = true;
      if (topUp(L, S, t.id, o, day)) changed = true;
      // The bullpen shuttle (the owner's choice, Session 39): a worn-down middle reliever or long man (he can't pitch for the
      // next MOVES.worn days) goes down and the best rested reserve reliever off the option clock comes up; the closer and the
      // setup men (the bullpen's best MOVES.keepTop) stay.
      // With fewer than MOVES.short.ready arms ready (R2.4 step 4e), up to MOVES.short.shuttles go that day, until there are enough, and an
      // arm who has pitched two days in a row counts as worn too. The option clock and the top three hold as ever.
      let shuttles = mine.roster ? Infinity : 0; // your roster moves: no optional moves (owner's choice, Session 50)
      const pens = o.active.filter((id) => isP(L, id) && o.rot.indexOf(id) < 0 && o.il.indexOf(id) < 0 && !S.inj[id]);
      let rested = pens.filter((id) => ready(S, id, day)).length;
      const thin = rested < MOVES.short.ready;
      if (rested >= MOVES.short.enough) shuttles = Infinity; // enough arms today: the reserves' trips are saved for a day that needs them
      const top = o.pen.filter((id) => o.il.indexOf(id) < 0).slice(0, MOVES.keepTop);
      const worn = o.active.filter((id) => isP(L, id) && o.rot.indexOf(id) < 0 && o.il.indexOf(id) < 0 && top.indexOf(id) < 0 && !S.inj[id] &&
        (readyDay(S, id) > day + MOVES.worn - 1 || (thin && third(S, id, day)))).sort((a, b) => readyDay(S, b) - readyDay(S, a) || (a < b ? -1 : 1));
      for (const w of worn) {
        if (shuttles >= (rested < MOVES.short.ready ? MOVES.short.shuttles : MOVES.shuttles)) break;
        const fresh = (sp) => o.reserves.filter((id) => isP(L, id) && isSP(L, id) === sp && !S.inj[id] && clockOk(L, o, id, day) && ready(S, id, day))
          .sort((a, b) => value(L, b, 'RP') - value(L, a, 'RP') || (a < b ? -1 : 1))[0];
        const up = fresh(false) || fresh(true); // a reserve starter as a long man when no reserve reliever is rested
        if (!up) break;
        o.active.splice(o.active.indexOf(w), 1); o.reserves.push(w); o.down[w] = day;
        o.reserves.splice(o.reserves.indexOf(up), 1); o.active.push(up);
        if (o.fill[w]) { o.fill[up] = o.fill[w]; delete o.fill[w]; }
        log(S, day, t.id, 'option', w, { shuttle: true });
        log(S, day, t.id, 'recall', up, { shuttle: true });
        shuttles++; rested++; changed = true;
      }
      // Every MOVES.every days: a clearly better reserve comes up for an active player he can replace.
      if (day % MOVES.every === 0 && !mine.roster) {
        for (const r of o.reserves.slice().sort((x, y) => value(L, y) - value(L, x) || (x < y ? -1 : 1))) {
          if (!clockOk(L, o, r, day) || S.inj[r]) continue;
          const cand = o.active.filter((a) => o.il.indexOf(a) < 0 && !S.inj[a] && !o.fill[a] && canFill(L, r, a) && value(L, r) >= value(L, a) + MOVES.margin)
            .sort((x, y) => value(L, x) - value(L, y) || (x < y ? -1 : 1));
          const a = cand[0];
          if (!a) continue;
          if (player(L, a).pos === 'C' && player(L, r).pos !== 'C' && catchers(L, o.active) <= MOVES.catchers) continue;
          o.active.splice(o.active.indexOf(a), 1); o.reserves.push(a); o.down[a] = day;
          o.reserves.splice(o.reserves.indexOf(r), 1); o.active.push(r);
          for (const pos in o.reg) if (o.reg[pos] === a) o.reg[pos] = r; // he takes the spot of the man he replaces
          if (o.rot.indexOf(a) >= 0) o.rot[o.rot.indexOf(a)] = r;
          log(S, day, t.id, 'option', a);
          log(S, day, t.id, 'recall', r, { better: a });
          changed = true;
        }
      }
      // No more than 13 of a kind on hand (an emergency recall can leave one over): the weakest extra goes down (a pitcher
      // outside the rotation; a hitter, keeping two catchers). With Roster moves yours, more than 13 hitters stay while the
      // roster is at most 26 (the M3 review, Session 60: before, an injured man's fill-in could make it 27).
      for (const pit of [true, false]) {
        for (;;) {
          const here = o.active.filter((id) => o.il.indexOf(id) < 0 && isP(L, id) === pit);
          if (here.length <= 13 || (!pit && mine.roster && onHand(o).length <= 26)) break; // MLB's rule is 13 pitchers; 14 hitters only by your hand
          const cand = here.filter((id) => (pit ? o.rot.indexOf(id) < 0 : !(player(L, id).pos === 'C' && catchers(L, here) <= MOVES.catchers)))
            .sort((a, b) => value(L, a) - value(L, b) || (a < b ? -1 : 1));
          const x = cand[0];
          if (!x) break;
          o.active.splice(o.active.indexOf(x), 1); o.reserves.push(x); o.down[x] = day; delete o.fill[x];
          for (const pos in o.reg) if (o.reg[pos] === x) delete o.reg[pos];
          log(S, day, t.id, 'option', x);
          changed = true;
        }
      }
      // The staff's weekly job check (step 3.3, Claude's default): a bench player MOVES.job overall points better at a
      // regular's position takes the job.
      if (day % MOVES.every === 0 && !mine.lineup && jobCheck(L, S, t.id, o, day)) changed = true;
      if (changed || day === 0) depth(L, S, t.id);
    }
  }

  // The weekly job check (see startDay): each position, the hardest first; the regular goes to the bench. The designated hitter's job
  // (R2.4 step 4e; before it was skipped, so the first to get it kept it) goes by hitting value, to a bat MOVES.dh runs a season better
  // whose leaving keeps the bench's backup shortstop and center fielder (a catcher at DH can still go behind the plate: gameTeam). Up to three
  // passes, since a regular who loses his job may be the better man at another position.
  function jobCheck(L, S, tid, o, day) {
    let n = 0;
    for (let pass = 0; pass < 3; pass++) { const n0 = n; // a regular who loses his job may be the better man elsewhere
    for (const pos of FILL) {
      const r = o.reg[pos], dh = pos === 'DH', margin = dh ? MOVES.dh : MOVES.job;
      if (!r || o.il.indexOf(r) >= 0) continue;
      const cr = moveCost(player(L, r), pos), vr = cr === null ? -Infinity : dh ? hitValue(L, player(L, r)) : overallAt(L, player(L, r), pos, cr);
      let best = null;
      const regs = Object.keys(o.reg).map((k) => o.reg[k]);
      const spare = dh ? onHand(o).filter((b) => !isP(L, b) && regs.indexOf(b) < 0 && !S.inj[b]) : null;
      for (const b of onHand(o)) { // the bench as it stands this morning (a call-up joins it before depth runs)
        if (isP(L, b) || regs.indexOf(b) >= 0 || S.inj[b]) continue;
        const pb = player(L, b), cb = moveCost(pb, pos);
        if (cb === null) continue;
        if (dh && player(L, b).pos !== 'C' && covers(L, spare.filter((x) => x !== b).concat(r)) < covers(L, spare)) continue;
        const vb = dh ? hitValue(L, pb) : overallAt(L, pb, pos, cb);
        if (vb >= vr + margin && (!best || vb > best.v || (vb === best.v && b < best.id))) best = { id: b, v: vb };
      }
      if (!best) continue;
      o.reg[pos] = best.id;
      const bi = o.bench.indexOf(best.id);
      if (bi >= 0) o.bench[bi] = r; else o.bench.push(r);
      S.debt[best.id] = S.debt[best.id] || 0;
      log(S, day, tid, 'job', best.id, { pos: pos, over: r });
      n++;
    }
    if (n === n0) break; }
    return n;
  }

  // The depth chart from the active players not on an injured list (see the header).
  const COVER = ['C', 'SS', 'CF']; // the bench keeps a backup catcher, shortstop and center fielder when it can
  function covers(L, bench) {
    let n = 0;
    for (const pos of COVER) if (bench.some((id) => moveCost(player(L, id), pos) !== null)) n++;
    return n;
  }
  function depth(L, S, tid) {
    const o = S.org[tid], here = o.active.filter((id) => o.il.indexOf(id) < 0), mine = o.mine || {};
    const hit = here.filter((id) => !isP(L, id)), pit = here.filter((id) => isP(L, id));
    if (mine.lineup && o.cards) myLineup(L, S, o, hit);
    else staffLineup(L, S, o, hit);
    if (mine.pitching && o.plan && o.plan.rot) myPitching(L, S, o, pit);
    else staffPitching(L, S, o, pit);
  }
  // Your lineup: the regulars are your card against right-handers (those on hand); the bench in your order, newcomers last
  // by ability. Missing men are the game's to fill (gameTeam).
  function myLineup(L, S, o, hit) {
    const reg = {}, taken = {};
    for (const x of o.cards.R) if (hit.indexOf(x.id) >= 0 && !taken[x.id]) { reg[x.pos] = x.id; taken[x.id] = true; }
    for (const id in o.home) delete o.home[id];
    o.reg = reg;
    for (const pos in reg) if (S.debt[reg[pos]] === undefined) S.debt[reg[pos]] = 0;
    for (const c of ['R', 'L']) for (const x of o.cards[c]) if (S.debt[x.id] === undefined) S.debt[x.id] = 0;
    const plan = (o.plan && o.plan.bench) || o.bench || [];
    const rest = hit.filter((id) => !taken[id]);
    o.bench = plan.filter((id) => rest.indexOf(id) >= 0).concat(rest.filter((id) => plan.indexOf(id) < 0)
      .sort((a, b) => value(L, b) - value(L, a) || (a < b ? -1 : 1)));
  }
  // Your pitching: your rotation (an open spot to the best other starter on hand, the staff's cover) and your bullpen order
  // (newcomers last by ability, the long man with them).
  function myPitching(L, S, o, pit) {
    const next = o.rot[o.next];
    const rot = o.plan.rot.filter((id) => pit.indexOf(id) >= 0);
    const sps = pit.filter((id) => isSP(L, id) && rot.indexOf(id) < 0).sort((a, b) => value(L, b, 'SP') - value(L, a, 'SP') || (a < b ? -1 : 1));
    while (rot.length < 5 && sps.length) rot.push(sps.shift());
    o.rot = rot;
    const k = o.rot.indexOf(next);
    o.next = k >= 0 ? k : Math.min(o.next, Math.max(0, o.rot.length - 1));
    const rest = pit.filter((id) => o.rot.indexOf(id) < 0), plan = o.plan.pen || [];
    o.pen = plan.filter((id, i) => rest.indexOf(id) >= 0 && plan.indexOf(id) === i).concat(rest.filter((id) => plan.indexOf(id) < 0)
      .sort((a, b) => value(L, b, 'RP') - value(L, a, 'RP') || (a < b ? -1 : 1)));
  }
  function staffLineup(L, S, o, hit) {
    // Hitters keep their spots; a healed regular takes his back; an open spot goes to the best player there who leaves the
    // bench covered (else the best).
    const reg = {}, taken = {};
    for (const id in o.home) {
      if (hit.indexOf(id) >= 0) { reg[o.home[id]] = id; taken[id] = true; delete o.home[id]; }
    }
    for (const pos in o.reg) {
      const id = o.reg[pos];
      if (!reg[pos] && hit.indexOf(id) >= 0 && !taken[id] && moveCost(player(L, id), pos) !== null) { reg[pos] = id; taken[id] = true; }
    }
    for (const pos of FILL) {
      if (reg[pos]) continue;
      const bench0 = hit.filter((id) => !taken[id]);
      const need = covers(L, bench0);
      let best = null;
      for (const id of bench0) {
        const p = player(L, id), cost = moveCost(p, pos);
        if (cost === null) continue;
        const v = pos === 'DH' ? hitValue(L, p) : overallAt(L, p, pos, cost);
        const keep = covers(L, bench0.filter((x) => x !== id)) >= need ? 1 : 0;
        if (!best || keep > best.keep || (keep === best.keep && (v > best.v || (v === best.v && id < best.id)))) best = { id: id, v: v, keep: keep };
      }
      if (best) { reg[pos] = best.id; taken[best.id] = true; }
    }
    o.reg = reg;
    for (const pos in reg) if (S.debt[reg[pos]] === undefined) S.debt[reg[pos]] = 0;
    o.bench = hit.filter((id) => !taken[id]);
  }
  function staffPitching(L, S, o, pit) {
    // Pitchers by ability: the rotation keeps its healthy starters, an open spot goes to the best other starter on hand, and
    // it goes ace first; the bullpen by its overall as relievers.
    const next = o.rot[o.next];
    const sps = pit.filter((id) => isSP(L, id)).sort((a, b) => value(L, b, 'SP') - value(L, a, 'SP') || (a < b ? -1 : 1));
    const rot = o.rot.filter((id) => pit.indexOf(id) >= 0);
    for (const id of sps) if (rot.length < 5 && rot.indexOf(id) < 0) rot.push(id);
    o.rot = rot.sort((a, b) => value(L, b, 'SP') - value(L, a, 'SP') || (a < b ? -1 : 1));
    const k = o.rot.indexOf(next);
    o.next = k >= 0 ? k : Math.min(o.next, Math.max(0, o.rot.length - 1));
    const rest = pit.filter((id) => o.rot.indexOf(id) < 0);
    const lr = rest.filter((id) => player(L, id).role === 'LR');
    o.pen = rest.filter((id) => player(L, id).role !== 'LR').sort((a, b) => value(L, b, 'RP') - value(L, a, 'RP') || (a < b ? -1 : 1)).concat(lr);
  }

  // ---- Your hand on the team (step 3.3; owner's choices, Session 50: Auto-manage's three parts, each the staff's or yours;
  // a hand change makes that part yours; the staff always covers injuries) ----
  // Each call returns { ok: true } or { ok: false, why: a plain reason }. Every rule here is Claude's default unless marked.
  const PARTS = ['lineup', 'pitching', 'roster'];
  const no = (why) => ({ ok: false, why: why });
  const nm = (L, id) => { const p = player(L, id); return p ? p.name : id; };
  function onHand(o) { return o.active.filter((id) => o.il.indexOf(id) < 0); }
  function mineOf(S, tid) { const o = S.org[tid]; return { lineup: !!(o.mine && o.mine.lineup), pitching: !!(o.mine && o.mine.pitching), roster: !!(o.mine && o.mine.roster) }; }
  // The staff's lineup as a card (the nine by hitting value, best first), from the depth chart.
  function staffCard(L, o) {
    return Object.keys(o.reg).map((pos) => ({ id: o.reg[pos], pos: pos }))
      .sort((a, b) => hitValue(L, player(L, b.id)) - hitValue(L, player(L, a.id)) || (a.id < b.id ? -1 : 1));
  }
  // Make a part yours (taking over the staff's plan as it stands) or hand it back to the staff (on: false).
  function setMine(L, S, tid, part, on) {
    const o = S.org[tid];
    if (!o) fail('unknown team ' + tid);
    if (PARTS.indexOf(part) < 0) fail('unknown part ' + part);
    o.mine = o.mine || {};
    o.plan = o.plan || {};
    if (on) {
      if (o.mine[part]) return { ok: true };
      o.mine[part] = true;
      if (part === 'lineup') { const c = staffCard(L, o); o.cards = { R: c, L: c.map((x) => Object.assign({}, x)) }; o.plan.bench = o.bench.slice(); }
      if (part === 'pitching') { o.plan.rot = o.rot.slice(); o.plan.pen = o.pen.slice(); }
    } else {
      delete o.mine[part];
      if (part === 'lineup') { delete o.cards; delete o.plan.bench; }
      if (part === 'pitching') { delete o.plan.rot; delete o.plan.pen; }
    }
    if (!Object.keys(o.mine).length) delete o.mine;
    if (!Object.keys(o.plan).length) delete o.plan;
    depth(L, S, tid);
    return { ok: true };
  }
  // A lineup card against right- ('R') or left-handed ('L') starters: nine { id, pos }, in batting order. A man already on
  // that card who is hurt or sent down keeps his place (the game fills it while he's away), so the card can still be
  // changed around him (the M3 review, Session 60: before, one man away blocked every change to his card).
  const NINE = ['C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF', 'DH'];
  function checkCard(L, o, card, hand) {
    if (!Array.isArray(card) || card.length !== 9) return 'A lineup has nine players.';
    const ids = {}, pos = {}, was = {};
    const hit = onHand(o).filter((id) => !isP(L, id));
    if (o.cards && o.cards[hand]) for (const x of o.cards[hand]) was[x.id] = true;
    for (const x of card) {
      if (!x || (hit.indexOf(x.id) < 0 && !was[x.id])) return nm(L, x && x.id) + ' is not on the active roster.';
      if (ids[x.id]) return nm(L, x.id) + ' is in the lineup twice.';
      if (NINE.indexOf(x.pos) < 0 || pos[x.pos]) return 'Each position once: ' + x.pos + ' twice.';
      if (moveCost(player(L, x.id), x.pos) === null) return nm(L, x.id) + ' can\'t play ' + x.pos + '.';
      ids[x.id] = pos[x.pos] = true;
    }
    return null;
  }
  function setCard(L, S, tid, hand, card) {
    const o = S.org[tid];
    if (hand !== 'R' && hand !== 'L') fail('hand ' + hand);
    const why = checkCard(L, o, card, hand);
    if (why) return no(why);
    setMine(L, S, tid, 'lineup', true);
    o.cards[hand] = card.map((x) => ({ id: x.id, pos: x.pos }));
    depth(L, S, tid);
    return { ok: true };
  }
  // The bench's order (who subs first): every bench player once.
  function setBench(L, S, tid, ids) {
    const o = S.org[tid];
    if (!Array.isArray(ids) || ids.length !== o.bench.length || o.bench.some((id) => ids.indexOf(id) < 0)) return no('The bench order lists each bench player once.');
    setMine(L, S, tid, 'lineup', true);
    o.plan.bench = ids.slice();
    depth(L, S, tid);
    return { ok: true };
  }
  // The rotation in order: five different pitchers on hand (a reliever may start: your call); a rotation the staff could
  // fill only short (fewer than five starters on hand) may be reordered at its length.
  function checkRotation(L, o, ids) {
    const pit = onHand(o).filter((id) => isP(L, id));
    if (!Array.isArray(ids) || !(ids.length === 5 || (ids.length && ids.length === o.rot.length))) return 'A rotation has five starters.';
    for (const id of ids) if (pit.indexOf(id) < 0) return nm(L, id) + ' is not a pitcher on the active roster.';
    if (new Set(ids).size !== ids.length) return 'Each starter once.';
    return null;
  }
  const once = (ids) => ids.filter((id, i) => ids.indexOf(id) === i);
  function setRotation(L, S, tid, ids) {
    const o = S.org[tid], why = checkRotation(L, o, ids);
    if (why) return no(why);
    setMine(L, S, tid, 'pitching', true);
    const next = o.rot[o.next];
    o.plan.rot = ids.slice();
    o.plan.pen = once((o.plan.pen || o.pen).concat(o.rot)).filter((id) => ids.indexOf(id) < 0);
    depth(L, S, tid);
    if (o.rot.indexOf(next) < 0) o.next = 0; // the next start goes to the top of your rotation
    return { ok: true };
  }
  // A starter and a reliever trade jobs in one step (the M3 review, Session 60: before, the page made two calls and the
  // first could stand when the second was refused): the reliever takes the starter's place and turn in the rotation, the
  // starter the reliever's place in the bullpen.
  function swapJobs(L, S, tid, sp, rp) {
    const o = S.org[tid], ri = o.rot.indexOf(sp), pi = o.pen.indexOf(rp);
    if (ri < 0) return no(nm(L, sp) + ' is not in the rotation.');
    if (pi < 0) return no(nm(L, rp) + ' is not in the bullpen.');
    const rot = o.rot.slice(), pen = o.pen.slice();
    rot[ri] = rp; pen[pi] = sp;
    const why = checkRotation(L, o, rot);
    if (why) return no(why);
    setMine(L, S, tid, 'pitching', true);
    o.plan.rot = rot;
    o.plan.pen = pen;
    depth(L, S, tid); // myPitching keeps the turn's index, so the reliever takes the starter's turn
    return { ok: true };
  }
  // The bullpen's order: the closer first, two setup men, middle relief (the long man keeps his role wherever he is).
  function setPen(L, S, tid, ids) {
    const o = S.org[tid];
    if (!Array.isArray(ids) || ids.length !== o.pen.length || o.pen.some((id) => ids.indexOf(id) < 0)) return no('The bullpen order lists each reliever once.');
    setMine(L, S, tid, 'pitching', true);
    o.plan.rot = o.rot.slice();
    o.plan.pen = ids.slice();
    depth(L, S, tid);
    return { ok: true };
  }
  // Moves by hand (Roster moves becomes yours): the rules are MLB's 26 on hand, at most 13 pitchers, its option clock (a
  // player sent down stays down 15 days if a pitcher, 10 a hitter, unless he comes up for an injured player), and two
  // catchers kept (the staff's rule).
  function clockText(L, o, id) {
    const back = o.down[id] + (isP(L, id) ? MOVES.clock.pit : MOVES.clock.hit);
    return nm(L, id) + ' was sent down on ' + B3.calendar.label(o.down[id], 'md') + ' and can come back on ' + B3.calendar.label(back, 'md') +
      ' (MLB\'s option clock: ' + (isP(L, id) ? MOVES.clock.pit : MOVES.clock.hit) + ' days), unless replacing an injured player.';
  }
  function openInjured(L, o, pit) { // an injured player of that kind without a fill-in
    const filled = {};
    for (const f in o.fill) filled[o.fill[f]] = true;
    return o.il.find((x) => isP(L, x) === pit && !filled[x]) || null;
  }
  function checkUp(L, S, o, id, day, room, fillFor) {
    if (o.reserves.indexOf(id) < 0) return nm(L, id) + ' is not in the reserves.';
    if (S.inj[id]) return nm(L, id) + ' is hurt.';
    const here = onHand(o).filter((x) => x !== room.down);
    if (here.length >= 26) return 'The roster has 26: send someone down to make room (Swap).';
    if (isP(L, id) && here.filter((x) => isP(L, x)).length >= 13) return 'At most 13 pitchers on the active roster.';
    if (!fillFor && !clockOk(L, o, id, day)) return clockText(L, o, id);
    return null;
  }
  function checkDown(L, S, o, id, upId) {
    if (o.active.indexOf(id) < 0 || o.il.indexOf(id) >= 0) return nm(L, id) + ' is not on the active roster.';
    const here = onHand(o);
    if (player(L, id).pos === 'C' && !(upId && player(L, upId).pos === 'C') && catchers(L, here) <= MOVES.catchers) return 'Keep two catchers on the active roster.';
    return null;
  }
  function moved(L, S, tid, o) { o.mine = o.mine || {}; o.mine.roster = true; depth(L, S, tid); }
  function callUp(L, S, tid, id, day) {
    const o = S.org[tid], fillFor = openInjured(L, o, isP(L, id));
    const why = checkUp(L, S, o, id, day, {}, fillFor);
    if (why) return no(why);
    o.reserves.splice(o.reserves.indexOf(id), 1); o.active.push(id);
    if (fillFor) o.fill[id] = fillFor;
    log(S, day, tid, 'recall', id, fillFor ? { for: fillFor, hand: true } : { hand: true });
    moved(L, S, tid, o);
    return { ok: true };
  }
  function sendDown(L, S, tid, id, day) {
    const o = S.org[tid];
    const why = checkDown(L, S, o, id, null) || (onHand(o).length <= 26 ? 'That leaves fewer than 26: call someone up to fill the spot (Swap).' : null);
    if (why) return no(why);
    o.active.splice(o.active.indexOf(id), 1); o.reserves.push(id); o.down[id] = day; delete o.fill[id];
    log(S, day, tid, 'option', id, { hand: true });
    moved(L, S, tid, o);
    return { ok: true };
  }
  // One up, one down: up comes from the reserves for down (a fill-in's place stays a fill-in's, so the clock gives way).
  function swap(L, S, tid, upId, downId, day) {
    const o = S.org[tid];
    const fillFor = o.fill[downId] || openInjured(L, o, isP(L, upId));
    const why = checkDown(L, S, o, downId, upId) || checkUp(L, S, o, upId, day, { down: downId }, fillFor);
    if (why) return no(why);
    o.active.splice(o.active.indexOf(downId), 1); o.reserves.push(downId); o.down[downId] = day; delete o.fill[downId];
    o.reserves.splice(o.reserves.indexOf(upId), 1); o.active.push(upId);
    if (fillFor) o.fill[upId] = fillFor;
    for (const pos in o.reg) if (o.reg[pos] === downId) o.reg[pos] = upId; // he takes the spot when he can play it (depth checks)
    log(S, day, tid, 'option', downId, { hand: true });
    log(S, day, tid, 'recall', upId, { hand: true, better: downId });
    moved(L, S, tid, o);
    return { ok: true };
  }
  // What a move would say (the Roster page's buttons): null if allowed, else the reason.
  function canMove(L, S, tid, kind, a, b, day) {
    const o = S.org[tid];
    if (kind === 'up') return checkUp(L, S, o, a, day, {}, openInjured(L, o, isP(L, a)));
    if (kind === 'down') return checkDown(L, S, o, a, null) || (onHand(o).length <= 26 ? 'That leaves fewer than 26: call someone up to fill the spot (Swap).' : null);
    if (kind === 'swap') return checkDown(L, S, o, b, a) || checkUp(L, S, o, a, day, { down: b }, o.fill[b] || openInjured(L, o, isP(L, a)));
    fail('kind ' + kind);
  }

  // ---- After a game ----
  function afterGame(L, S, g, day) {
    for (const side of g.teams) {
      const o = S.org[side.id];
      for (const id of side.used) {
        const u = S.use[id] = (S.use[id] || []).filter((x) => x[0] > day - REST.keep);
        u.push(side.called.indexOf(id) >= 0 ? [day, side.live[id].pitches, REST.called] : [day, side.live[id].pitches]);
      }
      const sp = side.used[0], k = o.rot.indexOf(sp);
      S.start[sp] = day;
      if (k >= 0) o.next = (k + 1) % o.rot.length;
      const played = {};
      for (const id of side.lineup) played[id] = true;
      const regs = {};
      for (const pos in o.reg) regs[o.reg[pos]] = true;
      if (o.mine && o.mine.lineup && o.cards) for (const c of ['R', 'L']) for (const x of o.cards[c]) regs[x.id] = true;
      for (const id in regs) {
        if (out(S, id, day) || o.active.indexOf(id) < 0) continue;
        const p = player(L, id);
        if (played[id]) S.debt[id] = (S.debt[id] || 0) + (1 - share(L, p));
        else S.debt[id] = Math.max(0, (S.debt[id] || 0) - 1);
      }
    }
  }

  B3.staff = { init: init, startDay: startDay, depth: depth, gameTeam: gameTeam, afterGame: afterGame, ready: ready, out: out, player: player,
    moveCost: moveCost, share: share, value: value, overallAt: overallAt, hitValue: hitValue, readyDay: readyDay, starterHand: starterHand,
    mine: mineOf, setMine: setMine, setCard: setCard, setBench: setBench, setRotation: setRotation, setPen: setPen, swapJobs: swapJobs,
    callUp: callUp, sendDown: sendDown, swap: swap, canMove: canMove, staffCard: staffCard,
    REST: REST, MOVE: MOVE, MOVES: MOVES, PARTS: PARTS };
})(typeof globalThis !== 'undefined' ? globalThis : this);
