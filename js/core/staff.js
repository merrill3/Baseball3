// Each team's staff, day by day (M2 step 2.3, Session 39; DESIGN.md sections 5 and 8, docs/plan.md "Step 2.3"): the roster
// as plain data in the season, each game's team (the lineup with planned days off and substitutes, the starter in turn by his
// rest, the rested relievers with the day's roles) and the workloads that rest follows. Logic file: no DOM.
//
//   B3.staff.init(L, S)                   S.org (each team's roster and depth chart, from the league's organizations), S.use
//                                         (pitchers' recent outings), S.start (each starter's last start), S.debt (regulars'
//                                         rest owed)
//   B3.staff.gameTeam(L, S, teamId, day)  the team as B3.game.create takes it for that day's game (B3.game's input plus roles:
//                                         the day's bullpen roles, and info: { sat, subs, spot, emergency } for the checks)
//   B3.staff.afterGame(L, S, g, day)      records a played game: each pitcher's pitches that day, the starter's day and the
//                                         rotation's turn, the regulars' rest owed
//   B3.staff.ready(S, id, day)            a reliever's rest (DESIGN.md section 8): true if he may pitch that day
//   B3.staff.out(S, id, day)              true if he can't play that day (injured; B3.injury from task 3)
//   B3.staff.player(L, id)                a player of the league by id
//   B3.staff.moveCost(p, pos)             the fielding points a hitter gives up at pos (null if he can't play it)
//   B3.staff.REST, B3.staff.MOVE          the numbers below
//
// S.org[team] = { active: [26 ids], reserves: [ids], reg: { C: id, ..., DH: id } (the regulars), bench: [ids], rot: [5 ids,
// the rotation in order], pen: [ids, the bullpen in order: closer, setup men, middle relief, the long man last], next: the
// rotation's next turn }. Plain data, so step 2.4 saves it; the players themselves stay in the league (B3.league).
//
// The owner's choices (DESIGN.md sections 5 and 8): no reliever pitches 3 days in a row, and a long outing needs rest (over 20
// pitches 1 day off, over 35 2, over 50 3); roles each day from the rested arms (the closer in the 9th or later with a lead of
// 0-3, two setup men for the 7th and 8th of a close game, middle relief); a 5-man rotation; regulars rest on planned days off
// by position, catchers most, and the bench plays (Session 39). Everything else here is Claude's default:
// - Rest counts calendar days (an off day rests everyone). A starter starts again at least REST.starter days after his last
//   start (4 days' rest); the rotation goes strictly in turn (MLB's usual way now), skipping a starter who can't go (the next
//   one in turn who can); with none, the long man (else the most rested reliever) starts a bullpen game.
// - The day's roles: the rested relievers in the bullpen's order, the first the closer, the next two the setup men, the rest
//   middle relief, the most rested of them first (the fewest pitches in the last REST.fresh days); the long man keeps his
//   role. With fewer than REST.minPen rested, the soonest-ready join (the pitch-count
//   rest gives way in such an emergency, never the 3-days-in-a-row rule) and the game notes it.
// - Planned days off: each regular owes rest at (1 - his share of starts) a team game and sits when he owes a full game,
//   catchers at REST.share.C (about 126 of 162), the rest at REST.share.any (about 155), REST.old.less less from age
//   REST.old.age, each a little apart (REST.jitter, fixed by his id). At most one non-catcher sits a game; the catcher may sit
//   with him. Who owes most sits first.
// - Substitutes: the best bench player at the open position by his overall there, after the position-move cost below; the
//   designated hitter's spot to the best bat left. With nobody able, any bench player at MOVE.emergency.
// - Position moves (DESIGN.md section 5, owner's choice, Session 6: down the infield ladder SS -> 2B or 3B -> 1B, 2B <-> 3B
//   sideways, outfielders swap, infield <-> outfield only for the 1 in 20 with a cross position, only catchers catch, a
//   catcher can play first, anyone can DH; "the exact costs are Claude's default"): MOVE.step points of Range, Hands and Arm a
//   step down the ladder or sideways, MOVE.outfield between outfield spots, MOVE.cross at his cross position.
// - The batting order: the nine by hitting value, best first (as B3.league.gameTeam).
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  const REST = {
    pen: [[50, 3], [35, 2], [20, 1]], // over this many pitches, this many days off (DESIGN.md section 8)
    inRow: 2,                         // days in a row a reliever may pitch (never a third)
    keep: 4,                          // days of outings kept (enough for the longest rest)
    starter: 5,                       // days from one start to the next at least (4 days' rest)
    minPen: 3,                        // rested relievers a game at least, else the soonest-ready join
    fresh: 3,                         // days of pitches that rank the middle relievers (the most rested first)
    share: { C: 0.78, any: 0.955 },   // a regular's share of his team's games started, by position
    old: { age: 34, less: 0.03 },     // older regulars rest more
    jitter: 0.012,                    // each regular's share apart from the next (fixed by his id)
    maxSit: 1                         // non-catchers resting a game, at most
  };
  const MOVE = { step: 3, outfield: 1, cross: 6, emergency: 10, catcher: 15 };
  const INF = ['SS', '2B', '3B', '1B'];
  const OF = ['LF', 'CF', 'RF'];
  const HIT = ['contact', 'timing', 'launch', 'rawPower', 'recognition', 'discipline'];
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
    for (const k of ['range', 'hands', 'arm']) if (r[k] !== undefined) r[k] = Math.max(20, r[k] - cost);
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
    S.inj = S.inj || {};
    for (const t of L.teams) {
      const o = t.org, reg = {};
      for (const p of o.regulars) reg[p.pos] = p.id;
      const ids = (a) => a.map((p) => p.id);
      S.org[t.id] = {
        active: ids(o.regulars).concat(ids(o.bench), ids(o.starters), ids(o.relievers)),
        reserves: ids(o.reserves),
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
      d = Math.max(d, o[0] + need + 1);
    }
    return d;
  }

  function share(L, p) {
    const base = p.pos === 'C' ? REST.share.C : REST.share.any;
    const old = p.age >= REST.old.age ? REST.old.less : 0;
    const j = ((hash(p.id) % 1000) / 999 - 0.5) * 2 * REST.jitter;
    return Math.min(1, base - old + j);
  }

  // ---- A game's team ----
  function gameTeam(L, S, tid, day) {
    const o = S.org[tid];
    if (!o) fail('unknown team ' + tid);
    const t = L.byId(tid), P = (id) => player(L, id);
    const info = { sat: [], subs: [], spot: null, emergency: 0 };
    const hitters = o.active.filter((id) => !P(id).pitches);
    const healthy = (id) => !out(S, id, day);
    // Planned days off: who owes a full game sits (at most one non-catcher; the catcher may sit too).
    const owe = [];
    for (const pos in o.reg) {
      const id = o.reg[pos];
      if (healthy(id) && (S.debt[id] || 0) >= 1) owe.push({ id: id, pos: pos, d: S.debt[id] });
    }
    owe.sort((a, b) => b.d - a.d || (a.id < b.id ? -1 : 1));
    let others = 0;
    for (const x of owe) {
      if (x.pos !== 'C') { if (others >= REST.maxSit) continue; others++; }
      info.sat.push(x.id);
    }
    // The lineup: each position's regular unless he is out or resting, else the best substitute there.
    const used = {}, slot = {};
    for (const pos in o.reg) {
      const id = o.reg[pos];
      if (healthy(id) && info.sat.indexOf(id) < 0) { slot[pos] = { id: id, cost: 0 }; used[id] = true; }
    }
    for (const pos of FILL) {
      if (slot[pos]) continue;
      let best = null;
      for (const id of hitters) {
        if (used[id] || !healthy(id) || info.sat.indexOf(id) >= 0) continue;
        const p = P(id), cost = moveCost(p, pos);
        if (cost === null) continue;
        const v = pos === 'DH' ? hitValue(L, p) : overallAt(L, p, pos, cost);
        if (!best || v > best.v) best = { id: id, cost: cost, v: v };
      }
      if (!best) {
        // An emergency: anyone left, at the emergency cost (a catcher's more).
        for (const id of hitters) {
          if (used[id] || !healthy(id)) continue;
          const p = P(id), cost = pos === 'C' ? MOVE.catcher : MOVE.emergency;
          const v = overallAt(L, p, pos, cost);
          if (!best || v > best.v) best = { id: id, cost: cost, v: v };
        }
        if (best) info.emergency++;
      }
      if (!best) fail(tid + ' has nobody to play ' + pos + ' on day ' + day);
      slot[pos] = best; used[best.id] = true;
      info.subs.push({ id: best.id, pos: pos, cost: best.cost });
    }
    const players = {}, lineup = [];
    const nine = Object.keys(slot).map((pos) => ({ pos: pos, id: slot[pos].id, cost: slot[pos].cost }));
    nine.sort((a, b) => hitValue(L, P(b.id)) - hitValue(L, P(a.id)) || (a.id < b.id ? -1 : 1));
    for (const x of nine) { players[x.id] = at(P(x.id), x.pos, x.cost); lineup.push({ id: x.id, pos: x.pos }); }
    // The starter: the next in turn who can go (rested and healthy), else a bullpen game.
    let sp = null;
    for (let i = 0; i < o.rot.length && !sp; i++) {
      const k = (o.next + i) % o.rot.length, id = o.rot[k];
      if (healthy(id) && day - (S.start[id] === undefined ? -Infinity : S.start[id]) >= REST.starter) sp = id;
    }
    // The bullpen: the rested relievers in order (with fewer than REST.minPen, the soonest-ready join).
    const penAll = o.pen.filter((id) => healthy(id) && id !== sp);
    if (!sp) {
      const lr = penAll.find((id) => P(id).role === 'LR' && ready(S, id, day));
      sp = lr || penAll.slice().sort((a, b) => readyDay(S, a) - readyDay(S, b))[0];
      if (!sp) fail(tid + ' has no pitcher on day ' + day);
      info.spot = sp;
    }
    let pen = penAll.filter((id) => id !== sp && ready(S, id, day));
    if (pen.length < REST.minPen) {
      const more = penAll.filter((id) => id !== sp && pen.indexOf(id) < 0 && !third(S, id, day))
        .sort((a, b) => readyDay(S, a) - readyDay(S, b));
      while (pen.length < REST.minPen && more.length) { pen.push(more.shift()); info.emergency++; }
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
    // Middle relief goes to the most rested middle relievers first (the fewest pitches in the last REST.fresh days, then the
    // bullpen's order): B3.manager takes the first of a role in the bullpen's list.
    const recent = (id) => (S.use[id] || []).reduce((a, x) => a + (x[0] >= day - REST.fresh ? x[1] : 0), 0);
    const mr = pen.filter((id) => roles[id] === 'MR').map((id, i) => ({ id: id, r: recent(id), i: i }))
      .sort((a, b) => a.r - b.r || a.i - b.i).map((x) => x.id);
    let m = 0;
    pen = pen.map((id) => (roles[id] === 'MR' ? mr[m++] : id));
    for (const id of pen) players[id] = P(id);
    return { id: t.id, code: t.id, name: t.full, players: players, lineup: lineup, pitcher: sp, bullpen: pen, roles: roles, info: info };
  }

  // ---- After a game ----
  function afterGame(L, S, g, day) {
    for (const side of g.teams) {
      const o = S.org[side.id];
      for (const id of side.used) {
        const u = S.use[id] = (S.use[id] || []).filter((x) => x[0] > day - REST.keep);
        u.push([day, side.live[id].pitches]);
      }
      const sp = side.used[0], k = o.rot.indexOf(sp);
      if (k >= 0) { S.start[sp] = day; o.next = (k + 1) % o.rot.length; }
      const played = {};
      for (const id of side.lineup) played[id] = true;
      for (const pos in o.reg) {
        const id = o.reg[pos];
        if (out(S, id, day)) continue;
        const p = player(L, id);
        if (played[id]) S.debt[id] = (S.debt[id] || 0) + (1 - share(L, p));
        else S.debt[id] = Math.max(0, (S.debt[id] || 0) - 1);
      }
    }
  }

  B3.staff = { init: init, gameTeam: gameTeam, afterGame: afterGame, ready: ready, out: out, player: player,
    moveCost: moveCost, share: share, REST: REST, MOVE: MOVE };
})(typeof globalThis !== 'undefined' ? globalThis : this);
