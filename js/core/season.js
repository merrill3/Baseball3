// The season (M2 step 2.2, Session 38; DESIGN.md section 5, docs/plan.md "Step 2.2"): a league's schedule played day by
// day, with each team's record, the standings, every player's season lines, the counts the Archive's diagnostics need,
// recent box scores and the tiebreaker games. Logic file: no DOM. The season is plain data (JSON), so step 2.4 can save it;
// the league (B3.league.create) is passed in beside it.
//
//   B3.season.create(L, opts)       a new season for league L: { v, seed, day, days, phase, user, results, extra, teams,
//                                   bat, pit, fld, diag, boxes, userBoxes, post }. opts.user: your team's id (its box
//                                   scores are all kept); opts.keepDays: days of full box scores kept (7).
//   B3.season.gamesOn(L, S, day)    the games of a day: [{ id, day, away, home, kind? }] (regular or tiebreaker)
//   B3.season.playDay(L, S)         plays the next day's games (or moves past an off day); returns the day's results
//   B3.season.sim(L, S, opts)       plays days: opts.days (a number), opts.to (play every day before this one) or nothing
//                                   (to the end, tiebreakers included); opts.stop(games, day) true stops before that day
//   B3.season.standings(L, S)       { leagues: [{ id, name, divisions: [{ id, name, teams: [row] }], wild: [row] }] }: each
//                                   row { id, W, L, pct, GB, RS, RA, diff, home, away, last10, streak, div }; a division
//                                   in order (ties by B3.season.rank), wild: the league's other teams, GB from the third
//                                   wild card (WCGB)
//   B3.season.rank(L, S, ids)       the tiebreak order of tied teams (below)
//   B3.season.RV                    the count run values the swing-decision diagnostic uses
//   B3.season.zoneCell(x, z)        a pitch's cell in a pitcher's 5 x 5 location grid (S.loc, from Session 57)
//
// Every rule here is Claude's default unless marked (the owner's choices are in DESIGN.md section 5):
// - A game's random numbers come from the season's seed and the game's id; the home team's park. From step 2.3 (Session 39)
//   each team's game comes from B3.staff (the day's lineup with days off and substitutes, the starter in turn by rest, the
//   rested bullpen with the day's roles), which also keeps the rosters (S.org) and workloads.
// - Season lines (S.bat, S.pit by player id; S.fld by player id and position) add up the box scores (B3.box.build), with
//   G (and GS for pitchers) and the team he played for. Team lines are the sums of their players' (B3.stats).
// - Box scores: every game's for the last opts.keepDays days, and all of your team's (DESIGN.md section 5: full box
//   scores for your games and recent days only).
// - Tiebreaker games (the owner's choice: a tie for a division title or the last wild-card spot is played off, and the
//   game counts in the regular-season stats): after the last day, each league's division ties first, then its
//   wild-card tie, using the records before any tiebreaker game; a tie for spots every tied team gets is not played (MLB's
//   seeding by head-to-head waits for M5). One spot among tied teams is a ladder (A hosts B, the winner hosts C, ...);
//   more spots: A hosts B and the winner is in, then the rest play for the spots left (MLB's old A / B / C formats).
//   A, B, C are B3.season.rank's order. One round of tiebreaker games a day.
// - rank: head-to-head winning % among the tied teams, then the winning % inside the division (teams of one division),
//   then inside the league, then a coin flip from the season's seed.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  const KEEP_DAYS = 7;
  const BAT = ['G', 'PA', 'AB', 'R', 'H', '2B', '3B', 'HR', 'RBI', 'BB', 'HBP', 'K', 'SB', 'CS', 'SF', 'GIDP', 'FC', 'ROE'];
  const PIT = ['G', 'GS', 'W', 'L', 'SV', 'HLD', 'BS', 'GF', 'CG', 'SHO', 'QS', 'outs', 'BF', 'P', 'S', 'H', 'R', 'ER', 'BB', 'HBP', 'K', 'HR'];
  const FLD = ['G', 'outs', 'PO', 'A', 'E'];
  // The diagnostics' counts (DESIGN.md section 10: squared-up %, chase on strike-looking pitches, launch-angle spread,
  // swing-decision run value), for hitters and, against, for pitchers:
  //   n pitches, sw swings, wh whiffs, z in the zone, zsw zone swings, o outside it, osw chases; sl strike-looking
  //   (outside the zone but in Savant's shadow band, within a third of the zone's size of its edge), slsw their swings;
  //   c contact with a measured exit speed (fouls too), sq squared up (80% of the most that swing could give, Savant's);
  //   bip balls in play with ev, ev, la, la2 sums, hard (95+ mph), brl barrels; rvs / rvt the run value of his swings and
  //   takes, and by attack zone (rv + zone + s or t: rvhs, rvht, rvss, rvst, rvcs, rvct, rvws, rvwt) with counts (ns +
  //   zone: nhs, nht, ...).
  const DIAG = ['n', 'sw', 'wh', 'z', 'zsw', 'o', 'osw', 'sl', 'slsw', 'c', 'sq', 'bip', 'ev', 'la', 'la2', 'hard', 'brl', 'rvs', 'rvt', 'gb', 'ld', 'fb', 'pu'];
  const ZK = ['h', 's', 'c', 'w'];

  // Run values of the counts against 0-0 for the batting side (Claude's default: MLB-like values from published count
  // run expectancy, about 2010s-2020s), and of a plate appearance's end against 0-0's average (linear weights).
  const RV = {
    count: { '0-0': 0, '1-0': 0.038, '2-0': 0.104, '3-0': 0.2, '0-1': -0.043, '1-1': -0.015, '2-1': 0.039, '3-1': 0.147,
      '0-2': -0.103, '1-2': -0.081, '2-2': -0.044, '3-2': 0.06 },
    end: { BB: 0.31, HBP: 0.33, K: -0.27, '1B': 0.47, '2B': 0.77, '3B': 1.05, HR: 1.4, out: -0.26, ROE: 0.47 }
  };

  function fail(msg) { throw new Error('B3.season: ' + msg); }
  function zero(keys) { const o = {}; for (const k of keys) o[k] = 0; return o; }
  function add(to, from, keys) { for (const k of keys) to[k] += from[k] || 0; }

  function create(L, opts) {
    opts = opts || {};
    if (!L || !L.schedule) fail('create needs a league with its schedule (B3.league.create)');
    if (opts.user && !L.byId(opts.user)) fail('unknown team ' + opts.user);
    const teams = {};
    for (const t of L.teams) {
      teams[t.id] = { W: 0, L: 0, RS: 0, RA: 0, home: [0, 0], away: [0, 0], last: '', streak: 0, games: 0, vs: {} };
    }
    const S = {
      v: 1, seed: String(L.seed), day: 0, days: L.schedule.days, phase: 'regular', user: opts.user || null,
      keepDays: opts.keepDays === undefined ? KEEP_DAYS : opts.keepDays,
      results: {},   // game id: [away runs, home runs, innings]
      extra: [],     // tiebreaker games: { id, day, away, home, kind: 'tiebreak', league, for: 'division' | 'wild' }
      tb: null,      // the tiebreak state (below) once the regular season is over
      teams: teams, bat: {}, pit: {}, fld: {}, diag: { bat: {}, pit: {} },
      loc: {},       // where each pitcher's pitches went (step 3.2, Session 57): { id: { pitch type: 25 counts } } (zoneCell)
      boxes: [],     // [{ day, games: [{ id, box }] }], the last keepDays days
      userBoxes: [], // your team's games: [{ id, day, box }]
      post: null,    // after the tiebreakers: { leagues: { id: { division: [ids by division], wild: [ids] } } }
      notes: { spot: 0, shortRest: 0, outOfPos: 0, shortStart: 0, subs: 0, sat: 0 } // the staff's counts (step 2.3): bullpen games, relievers on
      // short rest (an emergency), hitters out of position in an emergency, substitutes, regulars' days off
    };
    B3.staff.init(L, S); // the rosters and workloads (step 2.3: S.org, S.use, S.start, S.debt, S.inj)
    return S;
  }

  function gamesOn(L, S, day) {
    if (day < S.days) {
      const out = [];
      for (const gm of L.schedule.games) if (gm.day === day) out.push(gm);
      return out;
    }
    return S.extra.filter((x) => x.day === day);
  }

  // ---- Playing a day ----

  function playDay(L, S) {
    if (S.phase === 'done') return [];
    if (S.phase === 'regular' && S.day >= S.days) startTiebreaks(L, S);
    if (S.phase === 'tiebreak') nextTiebreaks(L, S);
    if (S.phase === 'done') return [];
    const day = S.day, games = gamesOn(L, S, day), out = [];
    B3.injury.heal(S, day);       // the injuries over by today (step 2.3)
    B3.staff.startDay(L, S, day); // the morning's roster moves
    const boxes = { day: day, games: [] };
    for (const gm of games) {
      if (S.results[gm.id]) continue;
      out.push(playGame(L, S, gm, boxes));
    }
    if (S.keepDays > 0 && boxes.games.length) {
      S.boxes.push(boxes);
      while (S.boxes.length && S.boxes[0].day <= day - S.keepDays) S.boxes.shift();
    }
    S.day++;
    if (S.phase === 'tiebreak') resolveTiebreaks(L, S);
    return out;
  }

  function playGame(L, S, gm, boxes) {
    const a = L.byId(gm.away), h = L.byId(gm.home);
    const ta = S.teams[a.id], th = S.teams[h.id];
    const day = gm.day, A = B3.staff.gameTeam(L, S, a.id, day, { vs: h.id }), H = B3.staff.gameTeam(L, S, h.id, day, { vs: a.id });
    for (const x of [A.info, H.info]) {
      S.notes.spot += x.spot ? 1 : 0; S.notes.shortRest += x.shortRest; S.notes.outOfPos += x.outOfPos;
      S.notes.shortStart += x.shortStart;
      S.notes.subs += x.subs.length; S.notes.sat += x.sat.length;
    }
    const g = B3.game.sim({ away: A, home: H, type: 'regular', park: h.park, rng: B3.rng.create('season:' + S.seed + ':' + gm.id) });
    for (const t of g.teams) S.notes.shortRest += t.called.length; // tired arms called in once the bullpen was empty (step 4e)
    B3.war.addGame(S, g);        // WAR's fielding and framing counts (step 2.3)
    B3.injury.roll(L, S, g, gm); // who got hurt (step 2.3; its own random numbers, so the game is unchanged)
    B3.staff.afterGame(L, S, g, day);
    ta.games++; th.games++;
    const box = B3.box.build(g);
    const s = g.score;
    S.results[gm.id] = [s[0], s[1], g.inning];
    record(S, a.id, h.id, s[0], s[1], 'away', !gm.kind);
    record(S, h.id, a.id, s[1], s[0], 'home', !gm.kind);
    addLines(S, g, box, [a.id, h.id]);
    addDiag(S, g);
    if (S.keepDays > 0) boxes.games.push({ id: gm.id, box: box });
    if (S.user && (S.user === a.id || S.user === h.id)) S.userBoxes.push({ id: gm.id, day: gm.day, box: box });
    return { id: gm.id, away: a.id, home: h.id, score: s.slice() };
  }

  // A team's record after a game. vs (head to head, for the tiebreaks) counts only scheduled games.
  function record(S, id, opp, rs, ra, where, scheduled) {
    const t = S.teams[id], won = rs > ra;
    if (won) t.W++; else t.L++;
    t.RS += rs; t.RA += ra;
    t[where][won ? 0 : 1]++;
    t.last = (t.last + (won ? 'W' : 'L')).slice(-10);
    t.streak = won ? (t.streak > 0 ? t.streak + 1 : 1) : (t.streak < 0 ? t.streak - 1 : -1);
    if (scheduled) {
      const v = t.vs[opp] = t.vs[opp] || [0, 0];
      v[won ? 0 : 1]++;
    }
  }

  function addLines(S, g, box, ids) {
    box.teams.forEach((bt, side) => {
      const team = ids[side];
      for (const b of bt.batting) {
        const l = S.bat[b.id] = S.bat[b.id] || Object.assign({ team: team }, zero(BAT));
        l.team = team;
        l.G++;
        add(l, b, BAT.slice(1));
      }
      bt.pitching.forEach((p) => {
        const l = S.pit[p.id] = S.pit[p.id] || Object.assign({ team: team }, zero(PIT));
        l.team = team;
        l.G++;
        add(l, p, PIT.slice(1));
      });
      for (const f of bt.fielding) {
        const byPos = S.fld[f.id] = S.fld[f.id] || {};
        const l = byPos[f.pos] = byPos[f.pos] || zero(FLD);
        l.G++;
        add(l, f, FLD.slice(1));
      }
    });
  }

  // ---- The diagnostics' counts ----

  function attack(x, z) {
    const Z = B3.data.ZONE, mid = (Z.top + Z.bottom) / 2, hh = (Z.top - Z.bottom) / 2;
    const u = Math.max(Math.abs(x) / Z.halfWidth, Math.abs(z - mid) / hh);
    return u <= 0.67 ? 'h' : u <= 1.33 ? 's' : u <= 2 ? 'c' : 'w';
  }
  function barrel(ev, la) {
    if (ev < 98) return false;
    if (ev >= 116) return la >= 8 && la <= 50;
    const lo = ev < 100 ? 26 - (ev - 98) : 24 - (ev - 100);
    const hi = ev < 100 ? 30 + 1.5 * (ev - 98) : 33 + (ev - 100) * 17 / 16;
    return la >= lo && la <= hi;
  }
  function diagLine(map, id) {
    let d = map[id];
    if (!d) {
      d = map[id] = zero(DIAG);
      for (const k of ZK) { d['rv' + k + 's'] = 0; d['rv' + k + 't'] = 0; d['n' + k + 's'] = 0; d['n' + k + 't'] = 0; }
    }
    return d;
  }
  // The run value of a pitch for the batting side: the count after it against the count before, or the plate
  // appearance's end (a ball in play by its result) against the count before.
  function pitchValue(e, next) {
    const c = e.c, before = RV.count[c];
    const b = +c[0], s = +c[2];
    switch (e.r) {
      case 'B': return b === 3 ? RV.end.BB - before : RV.count[(b + 1) + '-' + s] - before;
      case 'C': case 'S': return s === 2 ? RV.end.K - before : RV.count[b + '-' + (s + 1)] - before;
      case 'F': return s === 2 ? 0 : RV.count[b + '-' + (s + 1)] - before;
      case 'H': return RV.end.HBP - before;
      case 'X': {
        const res = next ? next.res : 'GO';
        const v = RV.end[res] !== undefined ? RV.end[res] : res === 'E' ? RV.end.ROE : RV.end.out;
        return v - before;
      }
      default: return 0;
    }
  }
  // A pitch's cell in the 5 x 5 location grid (the owner's choice, Session 57: a pitcher's pitches on a strike zone): the zone's
  // 3 x 3 in the middle and a ring of misses around it, seen from the catcher (column 0 the third-base side, row 0 the lowest);
  // index row x 5 + column.
  function zoneCell(x, z) {
    const Z = B3.data.ZONE, mid = (Z.top + Z.bottom) / 2, hh = (Z.top - Z.bottom) / 2;
    const c = Math.max(0, Math.min(4, Math.floor((x / Z.halfWidth + 1) * 1.5) + 1));
    const r = Math.max(0, Math.min(4, Math.floor(((z - mid) / hh + 1) * 1.5) + 1));
    return r * 5 + c;
  }
  function addDiag(S, g) {
    const SW = B3.tune.SWING, log = g.log;
    const loc = S.loc = S.loc || {}; // a save from before Session 57 starts its grids now
    for (let i = 0; i < log.length; i++) {
      const e = log[i];
      if (e.e !== 'pitch') continue;
      const hb = diagLine(S.diag.bat, e.b), hp = diagLine(S.diag.pit, e.p);
      const pl = loc[e.p] = loc[e.p] || {};
      (pl[e.t] = pl[e.t] || [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0])[zoneCell(e.x, e.z)]++;
      const inZ = B3.data.inZone(e.x, e.z), az = attack(e.x, e.z);
      const swung = e.r === 'S' || e.r === 'F' || e.r === 'X';
      let next = null;
      if (e.r === 'X') for (let j = i + 1; j < log.length; j++) if (log[j].e === 'pa') { next = log[j]; break; }
      const rv = pitchValue(e, next);
      for (const d of [hb, hp]) {
        d.n++;
        if (inZ) d.z++; else { d.o++; if (az === 's') d.sl++; }
        d['rv' + az + (swung ? 's' : 't')] += rv;
        d['n' + az + (swung ? 's' : 't')]++;
        if (swung) d.rvs += rv; else d.rvt += rv;
        if (!swung) continue;
        d.sw++;
        if (inZ) d.zsw++; else { d.osw++; if (az === 's') d.slsw++; }
        if (e.r === 'S') { d.wh++; continue; }
        if (e.ev === undefined) continue;
        d.c++;
        const bat = e.bat !== undefined ? e.bat : 0;
        if (bat > 0 && e.ev / (SW.collision * e.v * SW.plateShare + (1 + SW.collision) * bat) >= 0.8) d.sq++;
        if (e.r === 'X' && e.la !== undefined) {
          d.bip++; d.ev += e.ev; d.la += e.la; d.la2 += e.la * e.la;
          // Batted-ball types by launch angle, Statcast's bands, for SIERA (Session 61): a save from before starts them now.
          const bt = e.la < 10 ? 'gb' : e.la < 25 ? 'ld' : e.la <= 50 ? 'fb' : 'pu';
          d[bt] = (d[bt] || 0) + 1;
          if (e.ev >= 95) d.hard++;
          if (barrel(e.ev, e.la)) d.brl++;
        }
      }
    }
    // Round the run-value sums now and then would cost time; they stay floats (a season's sums are about +-30).
  }

  // ---- Days ----

  function sim(L, S, opts) {
    opts = opts || {};
    let n = 0;
    const until = opts.to !== undefined ? opts.to : Infinity;
    while (S.phase !== 'done' && S.day < until && (opts.days === undefined || n < opts.days)) {
      if (opts.stop && S.phase === 'regular' && S.day < S.days && opts.stop(gamesOn(L, S, S.day), S.day)) break;
      playDay(L, S);
      n++;
    }
    return S;
  }

  // ---- Standings ----

  function pct(w, l) { return w + l ? w / (w + l) : 0; }
  // Records that count for the tiebreaks: the regular season's alone (vs never holds tiebreaker games).
  function regRecord(S, id) {
    const t = S.teams[id];
    let w = 0, l = 0;
    for (const o in t.vs) { w += t.vs[o][0]; l += t.vs[o][1]; }
    return [w, l];
  }
  function recIn(S, id, others) {
    const t = S.teams[id];
    let w = 0, l = 0;
    for (const o of others) if (o !== id && t.vs[o]) { w += t.vs[o][0]; l += t.vs[o][1]; }
    return [w, l];
  }
  function hash(s) { let h = 0x811c9dc5; for (let i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 0x01000193) >>> 0; return h; }

  function rank(L, S, ids) {
    const T = (id) => L.byId(id);
    const sameDiv = ids.every((id) => T(id).division === T(ids[0]).division);
    const divOf = (id) => L.teams.filter((t) => t.league === T(id).league && t.division === T(id).division).map((t) => t.id);
    const lgOf = (id) => L.teams.filter((t) => t.league === T(id).league).map((t) => t.id);
    const key = (id) => {
      const h2h = recIn(S, id, ids), dv = recIn(S, id, divOf(id)), lg = recIn(S, id, lgOf(id));
      return [pct(h2h[0], h2h[1]), sameDiv ? pct(dv[0], dv[1]) : 0, pct(lg[0], lg[1]), hash(S.seed + ':' + id) / 4294967296];
    };
    const keys = {};
    for (const id of ids) keys[id] = key(id);
    return ids.slice().sort((a, b) => {
      for (let i = 0; i < 4; i++) if (keys[a][i] !== keys[b][i]) return keys[b][i] - keys[a][i];
      return 0;
    });
  }

  // Teams in order: by winning % (all games), ties by rank. In the tiebreak phase and after, the division winners first.
  function order(L, S, ids) {
    const p = (id) => pct(S.teams[id].W, S.teams[id].L);
    const byPct = ids.slice().sort((a, b) => p(b) - p(a));
    const out = [];
    for (let i = 0; i < byPct.length;) {
      let j = i;
      while (j < byPct.length && p(byPct[j]) === p(byPct[i])) j++;
      const grp = byPct.slice(i, j);
      out.push.apply(out, grp.length > 1 ? rank(L, S, grp) : grp);
      i = j;
    }
    return out;
  }

  function row(S, id, lead) {
    const t = S.teams[id];
    return { id: id, W: t.W, L: t.L, pct: Math.round(pct(t.W, t.L) * 1000) / 1000,
      GB: lead ? ((lead.W - t.W) + (t.L - lead.L)) / 2 : 0, RS: t.RS, RA: t.RA, diff: t.RS - t.RA,
      home: t.home.slice(), away: t.away.slice(), last10: t.last, streak: t.streak };
  }

  // The leagues and divisions of the league's own (saved) teams, so an old save keeps its groups whatever B3.teams says later
  // (review fix, Session 41); the names come from B3.teams where the ids match.
  const groupsMemo = new WeakMap();
  function leaguesOf(L) {
    if (groupsMemo.has(L)) return groupsMemo.get(L);
    const out = [];
    for (const t of L.teams) {
      let lg = out.find((x) => x.id === t.league);
      if (!lg) {
        const known = B3.teams.LEAGUES.find((x) => x.id === t.league);
        lg = { id: t.league, name: known ? known.name : t.league, divisions: [], known: known };
        out.push(lg);
      }
      let d = lg.divisions.find((x) => x.id === t.division);
      if (!d) {
        const kd = lg.known && lg.known.divisions.find((x) => x.id === t.division);
        d = { id: t.division, name: kd ? kd.name : t.division, teams: [] };
        lg.divisions.push(d);
      }
      d.teams.push(t.id);
    }
    for (const lg of out) delete lg.known;
    groupsMemo.set(L, out);
    return out;
  }

  function standings(L, S) {
    const leagues = leaguesOf(L).map((lg) => {
      const divs = lg.divisions.map((d) => {
        let ids = order(L, S, d.teams);
        const won = S.post && S.post.leagues[lg.id] ? S.post.leagues[lg.id].division : null;
        if (won) { const w = ids.find((id) => won.indexOf(id) >= 0); if (w) ids = [w].concat(ids.filter((x) => x !== w)); }
        const lead = S.teams[ids[0]];
        return { id: d.id, name: d.name, teams: ids.map((id) => Object.assign(row(S, id, lead), { div: d.id })) };
      });
      // The wild card: every team but the division leaders, GB from the third.
      const leaders = divs.map((d) => d.teams[0].id);
      let rest = order(L, S, lg.divisions.reduce((a, d) => a.concat(d.teams), []).filter((id) => leaders.indexOf(id) < 0));
      const wc = S.post && S.post.leagues[lg.id] ? S.post.leagues[lg.id].wild : null;
      if (wc) rest = wc.concat(rest.filter((id) => wc.indexOf(id) < 0));
      const third = S.teams[rest[Math.min(2, rest.length - 1)]];
      const wild = rest.map((id, i) => {
        const r = row(S, id, third);
        r.div = L.byId(id).division;
        // Ahead of the line: GB is already negative (shown as +, MLB's WCGB). Session 57: it was flipped here, so the teams
        // above the line read as behind it.
        if (i < 3 && !r.GB) r.GB = 0;
        return r;
      });
      return { id: lg.id, name: lg.name, divisions: divs, wild: wild };
    });
    return { leagues: leagues };
  }

  // ---- Tiebreakers ----
  // S.tb = { stage: 'division' | 'wild', groups: [group] }; a group is { league, for, pool: [ids in rank order], spots,
  // in: [], champ, idx, game } (game: the id of its game being played, if any).

  function startTiebreaks(L, S) {
    S.phase = 'tiebreak';
    S.tb = { stage: 'division', groups: [], won: {} };
    for (const lg of leaguesOf(L)) {
      for (const d of lg.divisions) {
        const rp = (id) => { const r = regRecord(S, id); return pct(r[0], r[1]); };
        const best = Math.max.apply(null, d.teams.map(rp));
        const tied = d.teams.filter((id) => rp(id) === best);
        S.tb.groups.push(group(L, S, lg.id, 'division', tied, 1, d.id));
      }
    }
  }

  function group(L, S, league, kind, ids, spots, div) {
    return { league: league, for: kind, div: div || null, pool: rank(L, S, ids), spots: spots, in: [], champ: null, idx: 0, game: null };
  }

  // Schedules the next round of games (one a group at most) on today; finishes a stage when its groups are resolved.
  function nextTiebreaks(L, S) {
    for (;;) {
      const open = S.tb.groups.filter((gp) => !gp.done);
      for (const gp of open) step(gp);
      const wanting = S.tb.groups.filter((gp) => !gp.done);
      if (wanting.length) {
        for (const gp of wanting) {
          if (gp.game) continue;
          const pair = nextPair(gp);
          const id = 'tb' + (S.extra.length + 1);
          S.extra.push({ id: id, day: S.day, away: pair[1], home: pair[0], kind: 'tiebreak', league: gp.league, for: gp.for });
          gp.game = id;
        }
        return;
      }
      if (S.tb.stage === 'division') {
        S.tb.stage = 'wild';
        const won = {};
        for (const gp of S.tb.groups) won[gp.league] = (won[gp.league] || []).concat(gp.in);
        S.tb.division = won;
        S.tb.groups = [];
        for (const lg of leaguesOf(L)) {
          const all = lg.divisions.reduce((a, d) => a.concat(d.teams), []).filter((id) => won[lg.id].indexOf(id) < 0);
          const rp = (id) => { const r = regRecord(S, id); return pct(r[0], r[1]); };
          const sorted = all.slice().sort((a, b) => rp(b) - rp(a));
          const cut = rp(sorted[2]);
          const above = sorted.filter((id) => rp(id) > cut), tied = sorted.filter((id) => rp(id) === cut);
          const gp = group(L, S, lg.id, 'wild', tied, 3 - above.length);
          gp.above = above;
          S.tb.groups.push(gp);
        }
        continue;
      }
      // Done: the qualified teams.
      const leagues = {};
      for (const lg of leaguesOf(L)) {
        const division = lg.divisions.map((d) => S.tb.division[lg.id].find((id) => d.teams.indexOf(id) >= 0));
        const gp = S.tb.groups.find((x) => x.league === lg.id);
        const wild = order(L, S, gp.above.concat(gp.in));
        leagues[lg.id] = { division: division, wild: wild };
      }
      S.post = { leagues: leagues };
      S.phase = 'done';
      S.tb.groups = [];
      return;
    }
  }

  // A group's state after its games: resolved when it has no spots left or no more teams than spots.
  function step(gp) {
    if (gp.game) return;
    if (gp.spots <= 0) { gp.done = true; return; }
    if (gp.pool.length <= gp.spots && gp.champ === null) { gp.in = gp.in.concat(gp.pool); gp.pool = []; gp.done = true; return; }
    if (gp.spots === 1 && gp.champ !== null && gp.idx >= gp.pool.length) { gp.in.push(gp.champ); gp.spots = 0; gp.done = true; }
  }
  // [home, away] of the group's next game.
  function nextPair(gp) {
    if (gp.spots === 1) {
      if (gp.champ === null) { gp.idx = 2; return [gp.pool[0], gp.pool[1]]; }
      return [gp.champ, gp.pool[gp.idx]];
    }
    return [gp.pool[0], gp.pool[1]];
  }
  // After a day of tiebreaker games: each group's result.
  function resolveTiebreaks(L, S) {
    if (!S.tb) return;
    for (const gp of S.tb.groups) {
      if (!gp.game) continue;
      const x = S.extra.find((e) => e.id === gp.game), r = S.results[gp.game];
      if (!r) continue;
      const winner = r[0] > r[1] ? x.away : x.home, loser = winner === x.away ? x.home : x.away;
      gp.game = null;
      if (gp.spots === 1) {
        if (gp.champ === null) gp.champ = winner;
        else { gp.champ = winner; gp.idx++; }
        if (gp.idx >= gp.pool.length) { gp.in.push(gp.champ); gp.spots = 0; gp.done = true; }
      } else {
        gp.in.push(winner);
        gp.spots--;
        // The loser goes behind the rest (MLB's old format: three teams for two spots, A hosts B and the loser plays at C).
        gp.pool = gp.pool.filter((id) => id !== winner && id !== loser).concat([loser]);
      }
    }
  }

  B3.season = { zoneCell: zoneCell, create: create, gamesOn: gamesOn, playDay: playDay, sim: sim, standings: standings, rank: rank, RV: RV,
    KEYS: { bat: BAT, pit: PIT, fld: FLD, diag: DIAG } };
})(typeof globalThis !== 'undefined' ? globalThis : this);
