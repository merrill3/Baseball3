// The Library's data (M3 step 3.2 task 1, Session 57; docs/plan.md "Step 3.2", the page map in docs/look/library/notes.md):
// everything the Library's pages show, computed from the league and the season, cached for the day so the pages sort at
// once. Logic file: no DOM.
//
//   B3.library.day(L, S)                 the day's shared numbers, cached until a game is played or a move is made:
//                                        { C (B3.stats.constants), bat, pit (B3.stats.players rows by id), war (B3.war.season),
//                                        teams (B3.stats.teams rows by id), standings (B3.season.standings) }
//   B3.library.who(L, S, id)             a player and where he is now: { p, team (id), status ('active' | 'il' | 'reserves'),
//                                        kind ('bat' | 'pit') } or null
//   B3.library.all(L, S)                 every player as who() gives him, in id order
//   B3.library.standings(L, S, view)     'divisions' | 'wildcard' | 'league': { view, leagues: [{ id, name, groups: [{ name,
//                                        rows, cut (rows above the line: the wild card's 3) }] }], tiebreaks: [games] }; each
//                                        row { id, city, name, W, L, pct, GB, gb (text), home, away, last10, streak, RS, RA,
//                                        diff, mine, tb (played a tiebreaker game) }
//   B3.library.scoreDays(L, S)           the days with finals, in order
//   B3.library.scores(L, S, day)         { day, label, games: [game line], prev, next (days with finals or null) }; your game
//                                        first. A game line is { id, day, kind, away, home, runs: [a, h], inn, mine, kept, W, L,
//                                        SV (pitchers' { id, name } from a kept box score) }
//   B3.library.game(L, S, id)            one game: { id, day, kind, away, home, played, runs, inn, box (B3.box.build's, or
//                                        null when it isn't kept), kept, decisions: { W, L, SV, HLD, BS }, others (the day's
//                                        other game lines) } or null for an unknown id
//   B3.library.leaders(L, S, scope, n)   { cats: [{ kind, k, name, low, dec, rows: [{ id, name, team, value }] }] } for
//                                        'UL' | 'DL' | 'all': B3.stats' categories plus WAR (batting and pitching); n (5);
//                                        each cat's parts: its full table's address parts (tableParts), sorted by it
//   B3.library.COLS                      the column sets: COLS[kind][set] = [col]; kind 'batting' | 'pitching' | 'fielding' |
//                                        'ratings'; a col is { k, label, dec, low (smaller is better), ref ('stats/<slug>' or
//                                        'ratings/<slug>': its Reference entry), name (true for the pinned name column) }
//   B3.library.SETS                      the sets of each kind, in order: { batting: ['standard', ...], ... }
//   B3.library.table(L, S, opts)         { cols, rows: [{ id, name, team, pos, mine, v: { k: value } }] } sorted by opts.sort
//                                        (a col k; default the set's own) in its better-first order (opts.asc flips it). opts:
//                                        kind, set, league, team, pos, qualified, reserves (see "Filters" below)
//   B3.library.tableParts(opts) / parseTable(parts)  a table's address parts after #/library/players (or /teams) and back
//                                        (batting and pitching show the qualified unless the parts say 'all')
//   B3.library.teamTable(L, S, opts)     one row a team: opts.kind 'batting' | 'pitching', set as above
//   B3.library.scale(L, S, kind, set)   the league's scale for shading a table's columns (advanced and diagnostics; null
//                                        for the rest), as a table's own: for the player page's lines (Session 61)
//   B3.library.shade(col, scale, v)      a cell's shade against the league: 5 to -5 (better is positive), null unshaded; a table's
//                                        scale (advanced and diagnostics only) holds each column's quartiles and tenths
//   B3.library.fmt(col, v)               a cell as text ('.312', '3.45', '12.5', '–' for a missing value)
//   B3.library.player(L, S, id)          a player's page: { id, name, pos, team, status, age, bats, throws, country, overall,
//                                        potential, groups (ratings), arsenal, batting, pitching, fielding, war, diag, injury,
//                                        injuries, moves, zone (a pitcher's 5 x 5 location grid by pitch type, or null), card (a
//                                        pitcher's pitch card, B3.pitchCard.of; null for a hitter) }
//   B3.library.team(L, S, id)            a team's page: { id, city, name, full, colors, league, mine, record, place, ranks,
//                                        leaders, park, roster, games (B3.home.content's 162, each with its game id), extra }
//   B3.library.moves(L, S, opts)         the moves, newest first: [{ day, team, kind, id, name, text, shuttle }]; opts: team,
//                                        kind ('all' | 'injuries' | 'roster' | 'signings'), shuttle (true keeps the bullpen
//                                        shuttle's routine trips: left out by default)
//   B3.library.injured(L, S, team)       everyone on an injured list or day-to-day now: [{ id, name, team, pos, list, text,
//                                        since, back, backLabel }], soonest back first
//   B3.library.moveText(L, m)            a move in words (moved here from B3.home, which uses it)
//   B3.library.search(L, S, q, n)        players and teams by name: [{ kind: 'team' | 'player', id, name, team, pos, overall }]
//   B3.library.posOf(p)                  a player's position for the tables ('SP', 'RP' for pitchers)
//   B3.library.REFS()                    every Reference address the columns use (the Reference must have an entry for each)
//
// Every rule here is Claude's default (Session 57) unless marked:
// - Filters: league ('UL' | 'DL'), team (an id: the team his line is for, his organization's in the ratings view), pos (a
//   lineup position, 'P', 'SP' or 'RP'), qualified (MLB's qualifiers, B3.stats), reserves (the ratings view lists the 26 and
//   the injured; with reserves, the organization's reserves too; the stats tables list everyone who played, reserves who
//   played included, since their numbers count, unless reserves is false).
// - Fielding is one row a player: his games, innings, putouts, assists and errors at every position he played, his positions
//   most-innings first, and his fielding and framing runs from WAR.
// - The diagnostics (DESIGN.md section 10): squared-up % per contact, chase % on strike-looking pitches (Savant's shadow
//   band), launch-angle spread (the standard deviation of his batted balls' launch angles), swing-decision run value (the
//   run value of his swings and takes from the counts, B3.season.RV), with chase %, whiff %, exit speed, hard-hit % and
//   barrel % beside them; for pitchers the same, against.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  const cache = new WeakMap();
  const div = (a, b) => (b ? a / b : null);
  const pct = (a, b) => (b ? 100 * a / b : null);

  // ---- The day's numbers ----
  function stamp(S) {
    let n = 0;
    for (const k in S.results) n++; // eslint-disable-line no-unused-vars
    return S.day + '|' + S.phase + '|' + n + '|' + (S.moves ? S.moves.length : 0) + '|' + (S.injLog ? S.injLog.length : 0);
  }
  function memo(L, S) {
    let m = cache.get(S);
    const st = stamp(S);
    if (!m || m.stamp !== st || m.L !== L) { m = { stamp: st, L: L }; cache.set(S, m); }
    return m;
  }
  function once(L, S, key, fn) {
    const m = memo(L, S);
    if (!(key in m)) m[key] = fn();
    return m[key];
  }

  function day(L, S) {
    return once(L, S, 'day', () => {
      const C = B3.stats.constants(L, S);
      const byId = (rows) => { const o = {}; for (const r of rows) o[r.id] = r; return o; };
      const teams = byId(B3.stats.teams(L, S, C));
      return { C: C, bat: byId(B3.stats.players(L, S, 'bat', C)), pit: byId(B3.stats.players(L, S, 'pit', C)),
        war: B3.war.season(L, S), teams: teams, standings: B3.season.standings(L, S) };
    });
  }

  // Every player and where he is now (S.org's lists), plus his original organization.
  function people(L, S) {
    return once(L, S, 'people', () => {
      const by = {};
      for (const t of L.teams) for (const g in t.org) for (const p of t.org[g]) by[p.id] = { p: p, team: t.id, status: 'reserves', kind: p.pos === 'P' ? 'pit' : 'bat' };
      if (S.org) {
        for (const tid in S.org) {
          const o = S.org[tid];
          for (const [list, st] of [[o.reserves, 'reserves'], [o.active, 'active'], [o.il, 'il']]) { // the injured stay in active
            for (const id of list || []) if (by[id]) { by[id].team = tid; by[id].status = st; }
          }
        }
      }
      return by;
    });
  }
  function who(L, S, id) { return people(L, S)[id] || null; }
  function all(L, S) {
    const by = people(L, S);
    return Object.keys(by).sort((a, b) => +a.slice(1) - +b.slice(1)).map((k) => by[k]);
  }
  function posOf(p) { return p.pos === 'P' ? (p.role === 'SP' ? 'SP' : 'RP') : p.pos; }
  function overall(L, S, id) {
    const m = once(L, S, 'ovr', () => ({}));
    if (!(id in m)) {
      const x = who(L, S, id);
      // One rule for potential everywhere in the Library (Session 57, after the owner's Baseball1 note: its pages disagreed): the
      // shown potential on the overall's scale when it is above his overall, else none (he is at or past his best).
      if (!x) m[id] = null;
      else { const ovr = B3.overall.of(x.p), pot = B3.overall.potential(x.p); m[id] = { ovr: ovr, pot: pot > ovr ? pot : null }; }
    }
    return m[id];
  }
  function tname(L, id) { const t = L.byId(id); return t ? t.full : id; }
  function pname(L, S, id) { const x = who(L, S, id); return x ? x.p.name : id; }

  // ---- Standings ----
  function gbText(x) {
    if (!x) return '–';
    const a = Math.abs(x);
    return (x < 0 ? '+' : '') + ((a >= 1 ? String(Math.floor(a)) : '') + (a % 1 ? '½' : '') || '0');
  }
  function standings(L, S, view) {
    view = view || 'divisions';
    const st = day(L, S).standings;
    const tbTeams = {};
    const tiebreaks = (S.extra || []).map((x) => {
      tbTeams[x.away] = tbTeams[x.home] = true;
      const r = S.results[x.id];
      return { id: x.id, day: x.day, away: x.away, home: x.home, league: x.league, for: x.for, runs: r ? [r[0], r[1]] : null };
    });
    const row = (r) => {
      const t = L.byId(r.id);
      return { id: r.id, city: t.city, name: t.name, full: t.full, colors: t.colors, W: r.W, L: r.L, pct: r.pct, GB: r.GB,
        gb: gbText(r.GB), home: r.home, away: r.away, last10: r.last10, streak: r.streak, RS: r.RS, RA: r.RA, diff: r.diff,
        mine: r.id === S.user, tb: !!tbTeams[r.id], div: r.div };
    };
    const leagues = st.leagues.map((lg) => {
      let groups;
      if (view === 'wildcard') {
        groups = [{ name: lg.name + ' division leaders', rows: lg.divisions.map((d) => row(d.teams[0])), cut: 0 },
          { name: lg.name + ' wild card', rows: lg.wild.map(row), cut: Math.min(3, lg.wild.length) }];
        groups[0].rows.forEach((r) => { r.gb = '–'; r.GB = 0; });
      } else if (view === 'league') {
        const rows = [];
        for (const d of lg.divisions) for (const r of d.teams) rows.push(row(r));
        rows.sort((a, b) => b.pct - a.pct || b.W - a.W || (a.id < b.id ? -1 : 1));
        const top = rows[0];
        for (const r of rows) { r.GB = ((top.W - r.W) + (r.L - top.L)) / 2; r.gb = gbText(r.GB); }
        groups = [{ name: lg.name, rows: rows, cut: 0 }];
      } else {
        groups = lg.divisions.map((d) => ({ name: lg.name + ' ' + d.name, rows: d.teams.map(row), cut: 0 }));
      }
      return { id: lg.id, name: lg.name, groups: groups };
    });
    return { view: view, leagues: leagues, tiebreaks: tiebreaks };
  }

  // ---- Scores and box scores ----
  function gameIndex(L, S) {
    return once(L, S, 'games', () => {
      const by = {};
      for (const g of L.schedule.games) by[g.id] = g;
      for (const g of S.extra || []) by[g.id] = g;
      const boxes = {};
      for (const d of S.boxes || []) for (const x of d.games) boxes[x.id] = x.box;
      for (const x of S.userBoxes || []) boxes[x.id] = x.box;
      const days = {};
      for (const id in S.results) { const g = by[id]; if (g) (days[g.day] = days[g.day] || []).push(g); }
      return { by: by, boxes: boxes, days: days, list: Object.keys(days).map(Number).sort((a, b) => a - b) };
    });
  }
  function scoreDays(L, S) { return gameIndex(L, S).list.slice(); }
  function decisionOf(box) {
    const d = { W: null, L: null, SV: null, HLD: [], BS: [] };
    if (!box) return d;
    for (const t of box.teams) for (const p of t.pitching) {
      const x = { id: p.id, name: p.name, team: t.id };
      if (p.W) d.W = x;
      if (p.L) d.L = x;
      if (p.SV) d.SV = x;
      if (p.HLD) d.HLD.push(x);
      if (p.BS) d.BS.push(x);
    }
    return d;
  }
  function line(L, S, g) {
    const ix = gameIndex(L, S), r = S.results[g.id], box = ix.boxes[g.id] || null, dec = decisionOf(box);
    return { id: g.id, day: g.day, kind: g.kind || 'regular', away: g.away, home: g.home, runs: r ? [r[0], r[1]] : null,
      inn: r ? r[2] : null, mine: !!S.user && (g.away === S.user || g.home === S.user), kept: !!box, W: dec.W, L: dec.L, SV: dec.SV };
  }
  function scores(L, S, d) {
    const ix = gameIndex(L, S);
    if (d === undefined || d === null) d = ix.list.length ? ix.list[ix.list.length - 1] : 0;
    const games = (ix.days[d] || []).map((g) => line(L, S, g));
    games.sort((a, b) => (b.mine - a.mine) || (a.id < b.id ? -1 : 1));
    const i = ix.list.indexOf(d);
    let prev = null, next = null;
    if (i >= 0) { prev = i > 0 ? ix.list[i - 1] : null; next = i < ix.list.length - 1 ? ix.list[i + 1] : null; } else {
      for (const x of ix.list) { if (x < d) prev = x; if (x > d && next === null) next = x; }
    }
    return { day: d, label: B3.calendar.label(d, 'long'), iso: B3.calendar.iso(d), games: games, prev: prev, next: next };
  }
  function game(L, S, id) {
    const ix = gameIndex(L, S), g = ix.by[id];
    if (!g) return null;
    const ln = line(L, S, g), box = ix.boxes[id] || null;
    return Object.assign(ln, { played: !!S.results[id], box: box, decisions: decisionOf(box),
      others: (ix.days[g.day] || []).filter((x) => String(x.id) !== String(id)).map((x) => line(L, S, x)) });
  }

  // ---- The tables ----
  const C3 = { dec: 3 }, C2 = { dec: 2 }, C1 = { dec: 1 }, C0 = { dec: 0 }, SG = { dec: 1, signed: true }; // SG: runs, with a + sign
  const col = (k, label, ref, o) => Object.assign({ k: k, label: label, ref: ref ? 'stats/' + ref : null, dec: null, low: false }, o || {});
  const rcol = (k, label) => ({ k: k, label: label, ref: 'ratings/' + k.toLowerCase(), dec: null, low: false });
  const NAME = { k: 'name', label: 'Player', name: true, ref: null };
  const TEAM = { k: 'team', label: 'Team', ref: null, text: true };
  const POS = { k: 'pos', label: 'Pos', ref: null, text: true };
  const DIAG_COLS = [col('pitches', 'Pitches', 'pitches'), col('sqp', 'Sq-up%', 'squared-up', C1), col('slch', 'SL chase%', 'strike-looking-chase', C1),
    col('chase', 'Chase%', 'chase', C1), col('whiff', 'Whiff%', 'whiff', C1), col('ev', 'EV', 'exit-velocity', C1),
    col('hard', 'Hard%', 'hard-hit', C1), col('brl', 'Barrel%', 'barrel', C1), col('lasd', 'LA SD', 'launch-angle-spread', C1),
    col('sdrv', 'Decision RV', 'swing-decision-run-value', SG)];
  const COLS = {
    batting: {
      standard: [NAME, TEAM, POS, col('G', 'G', 'g'), col('PA', 'PA', 'pa'), col('AB', 'AB', 'ab'), col('R', 'R', 'r'), col('H', 'H', 'h'),
        col('2B', '2B', '2b'), col('3B', '3B', '3b'), col('HR', 'HR', 'hr'), col('RBI', 'RBI', 'rbi'), col('BB', 'BB', 'bb'),
        col('K', 'K', 'k', { low: true }), col('SB', 'SB', 'sb'), col('CS', 'CS', 'cs', { low: true }), col('AVG', 'AVG', 'avg', C3),
        col('OBP', 'OBP', 'obp', C3), col('SLG', 'SLG', 'slg', C3), col('OPS', 'OPS', 'ops', C3)],
      advanced: [NAME, TEAM, POS, col('PA', 'PA', 'pa'), col('OPSplus', 'OPS+', 'ops-plus', C0), col('wOBA', 'wOBA', 'woba', C3),
        col('wRCplus', 'wRC+', 'wrc-plus', C0), col('ISO', 'ISO', 'iso', C3), col('BABIP', 'BABIP', 'babip', C3),
        col('Kp', 'K%', 'k-pct', Object.assign({ low: true }, C1)), col('BBp', 'BB%', 'bb-pct', C1), col('bsr', 'BsR', 'baserunning-runs', SG),
        col('WAR', 'WAR', 'war', C1)],
      // Lower is better for a hitter: fewer chases and whiffs, a tighter launch-angle band (the Reference's entries; the flags were
      // missing, so a low whiff % was shaded red: a bug the owner found, Session 63).
      diagnostics: [NAME, TEAM, POS].concat(DIAG_COLS.map((c) => Object.assign({}, c, { low: ['slch', 'chase', 'whiff', 'lasd'].indexOf(c.k) >= 0 })))
    },
    pitching: {
      standard: [NAME, TEAM, POS, col('G', 'G', 'g'), col('GS', 'GS', 'gs'), col('W', 'W', 'w'), col('L', 'L', 'l', { low: true }),
        col('SV', 'SV', 'sv'), col('HLD', 'HLD', 'hld'), col('QS', 'QS', 'qs'), col('ip', 'IP', 'ip', C1), col('H', 'H', 'h-allowed', { low: true }),
        col('R', 'R', 'r-allowed', { low: true }), col('ER', 'ER', 'er', { low: true }), col('HR', 'HR', 'hr-allowed', { low: true }),
        col('BB', 'BB', 'bb-allowed', { low: true }), col('K', 'K', 'k-pitching'), col('ERA', 'ERA', 'era', Object.assign({ low: true }, C2)),
        col('WHIP', 'WHIP', 'whip', Object.assign({ low: true }, C2))],
      advanced: [NAME, TEAM, POS, col('ip', 'IP', 'ip', C1), col('ERAplus', 'ERA+', 'era-plus', C0), col('FIP', 'FIP', 'fip', Object.assign({ low: true }, C2)),
        col('Kp', 'K%', 'k-pct-pitching', C1), col('BBp', 'BB%', 'bb-pct-pitching', Object.assign({ low: true }, C1)), col('KBBp', 'K-BB%', 'k-bb-pct', C1),
        col('WHIP', 'WHIP', 'whip', Object.assign({ low: true }, C2)), col('K9', 'K/9', 'k-9', C1), col('BB9', 'BB/9', 'bb-9', Object.assign({ low: true }, C1)),
        col('HR9', 'HR/9', 'hr-9', Object.assign({ low: true }, C1)), col('BABIP', 'BABIP', 'babip-pitching', Object.assign({ low: true }, C3)),
        col('WAR', 'WAR', 'war', C1)],
      // Against: fewer squared up, softer and fewer barrels, more chases and whiffs, a lower decision value for the batters.
      diagnostics: [NAME, TEAM, POS].concat(DIAG_COLS.map((c) => Object.assign({}, c, { low: ['sqp', 'ev', 'hard', 'brl', 'sdrv'].indexOf(c.k) >= 0 })),
        [col('siera', 'SIERA', 'siera', Object.assign({ low: true }, C2))])
    },
    fielding: {
      standard: [NAME, TEAM, col('positions', 'Pos', null, { text: true }), col('G', 'G', 'g-fielding'), col('inn', 'Inn', 'innings-fielded', C1),
        col('PO', 'PO', 'po'), col('A', 'A', 'a'), col('E', 'E', 'e', { low: true }), col('FPCT', 'FPCT', 'fpct', C3),
        col('fld', 'Fld runs', 'fielding-runs', SG), col('frame', 'Framing', 'framing-runs', SG)]
    },
    ratings: {
      hitters: [NAME, TEAM, POS, col('ovr', 'Ovr', 'overall'), col('pot', 'Pot', 'potential'), col('age', 'Age', 'age', { low: true }),
        col('bt', 'B/T', null, { text: true }), rcol('contact', 'Con'), rcol('barrel', 'Bar'), rcol('launch', 'Lau'), rcol('rawPower', 'Pow'),
        rcol('vision', 'Vis'), rcol('discipline', 'Dis'), rcol('speed', 'Spd'), rcol('baserunning', 'BsR'), rcol('range', 'Rng'),
        rcol('hands', 'Hnd'), rcol('arm', 'Arm'), rcol('framing', 'Frm'), rcol('gameCalling', 'Call')],
      pitchers: [NAME, TEAM, POS, col('ovr', 'Ovr', 'overall'), col('pot', 'Pot', 'potential'), col('age', 'Age', 'age', { low: true }),
        col('bt', 'B/T', null, { text: true }), rcol('velocity', 'Vel'), rcol('command', 'Cmd'), rcol('stamina', 'Sta'), rcol('spin', 'Spn'), rcol('extension', 'Ext'), rcol('craftiness', 'Crf'),
        Object.assign(rcol('arsenal', 'Ars'), {}), Object.assign(rcol('fastball', 'FB'), { ref: 'ratings/arsenal' }),
        Object.assign(rcol('breaking', 'Brk'), { ref: 'ratings/arsenal' }), Object.assign(rcol('offspeed', 'Off'), { ref: 'ratings/arsenal' }),
        col('pitchCount', 'Pitches', 'pitch-types')]
    }
  };
  // The rating columns' ids follow the ratings' keys (lowercased): rawPower is ratings/rawpower.
  const SETS = { batting: ['standard', 'advanced', 'diagnostics'], pitching: ['standard', 'advanced', 'diagnostics'], fielding: ['standard'], ratings: ['hitters', 'pitchers'] };
  const DEFAULT_SORT = { batting: { standard: 'OPS', advanced: 'WAR', diagnostics: 'sqp' }, pitching: { standard: 'ERA', advanced: 'WAR', diagnostics: 'whiff' },
    fielding: { standard: 'fld' }, ratings: { hitters: 'ovr', pitchers: 'ovr' } };

  function diagCells(d, line) {
    if (!d) return {};
    const lasd = d.bip > 1 ? Math.sqrt(Math.max(0, d.la2 / d.bip - Math.pow(d.la / d.bip, 2))) : null;
    const out = { pitches: d.n, sqp: pct(d.sq, d.c), slch: pct(d.slsw, d.sl), chase: pct(d.osw, d.o), whiff: pct(d.wh, d.sw),
      ev: div(d.ev, d.bip), hard: pct(d.hard, d.bip), brl: pct(d.brl, d.bip), lasd: lasd, sdrv: d.rvs + d.rvt };
    if (line) out.siera = siera(line, d, sieraShift);
    return out;
  }
  // SIERA (owner's request, Session 61): FanGraphs' published formula, from strikeouts, walks and the batted-ball mix per batter
  // faced. GB, FB and PU are the diagnostics' launch-angle bands (Statcast's: under 10°, 25–50°, over 50°); their shares of the
  // typed balls are put on the season's balls in play, so a save whose typing started late still reads right (Claude's default).
  // Plus a constant that makes the league's SIERA (by batters faced) its ERA, as FIP's does (Claude's default: the published
  // constant reads about a quarter-run low in this league). sieraShift is set by sieraOn before a table is built.
  let sieraShift = 0;
  function sieraOn(L, S) {
    sieraShift = once(L, S, 'sieraShift', () => {
      let w = 0, sum = 0;
      for (const id in S.pit) {
        const v = siera(S.pit[id], S.diag.pit[id] || {}, 0);
        if (v !== null) { w += S.pit[id].BF; sum += v * S.pit[id].BF; }
      }
      const C = day(L, S).C;
      return w ? C.ERA - sum / w : 0;
    });
  }
  function siera(l, d, shift) {
    const typed = (d.gb || 0) + (d.ld || 0) + (d.fb || 0) + (d.pu || 0);
    const pa = l.BF, bip = l.BF - l.K - l.BB - (l.HBP || 0);
    if (!pa || typed < 10 || bip <= 0) return null;
    const k = l.K / pa, bb = l.BB / pa, net = ((d.gb || 0) - (d.fb || 0) - (d.pu || 0)) / typed * bip / pa;
    return shift + 6.145 - 16.986 * k + 11.434 * bb - 1.858 * net + 7.653 * k * k - 6.664 * net * Math.abs(net) + 10.130 * k * net - 5.195 * bb * net;
  }
  function fieldingOf(S, id) {
    const f = S.fld[id];
    if (!f) return null;
    const out = { G: 0, outs: 0, PO: 0, A: 0, E: 0, positions: [] };
    const ps = Object.keys(f).sort((a, b) => f[b].outs - f[a].outs || f[b].G - f[a].G);
    for (const pos of ps) { const l = f[pos]; out.G += l.G; out.outs += l.outs; out.PO += l.PO; out.A += l.A; out.E += l.E; out.positions.push(pos); }
    out.inn = out.outs / 3;
    out.FPCT = div(out.PO + out.A, out.PO + out.A + out.E);
    out.byPos = ps.map((pos) => Object.assign({ pos: pos, inn: f[pos].outs / 3, FPCT: div(f[pos].PO + f[pos].A, f[pos].PO + f[pos].A + f[pos].E) }, f[pos]));
    return out;
  }

  function filterOk(L, S, opts, x, lineTeam, qualified) {
    const team = lineTeam || x.team;
    if (opts.team && team !== opts.team) return false;
    if (opts.league) { const t = L.byId(team); if (!t || t.league !== opts.league) return false; }
    if (opts.qualified && qualified === false) return false;
    if (opts.pos) {
      const p = x.p, pos = posOf(p);
      if (opts.pos === 'P') { if (p.pos !== 'P') return false; } else if (opts.pos === 'SP' || opts.pos === 'RP') { if (pos !== opts.pos) return false; }
      else if (opts.kind === 'fielding') { const f = S.fld[p.id]; if (!f || !f[opts.pos]) return false; }
      else if (p.pos !== opts.pos) return false;
    }
    return true;
  }

  function table(L, S, opts) {
    opts = Object.assign({ kind: 'batting' }, opts || {});
    const kind = COLS[opts.kind] ? opts.kind : 'batting';
    const set = COLS[kind][opts.set] ? opts.set : SETS[kind][0];
    const cols = COLS[kind][set];
    const D = day(L, S), rows = [];
    if (kind === 'pitching' && set === 'diagnostics') sieraOn(L, S);
    const base = (x, team) => ({ id: x.p.id, name: x.p.name, team: team, pos: posOf(x.p), mine: team === S.user, status: x.status, v: {} });
    if (kind === 'batting' || kind === 'pitching') {
      const map = kind === 'batting' ? D.bat : D.pit, dg = kind === 'batting' ? S.diag.bat : S.diag.pit;
      for (const id in map) {
        const r = map[id], x = who(L, S, id);
        if (!x) continue;
        if (opts.reserves === false && x.status === 'reserves') continue;
        if (!filterOk(L, S, Object.assign({}, opts, { kind: kind }), x, r.team, r.qualified)) continue;
        const row = base(x, r.team);
        row.qualified = r.qualified;
        if (set === 'diagnostics') Object.assign(row.v, diagCells(dg[id], kind === 'pitching' ? r.line : null));
        else {
          Object.assign(row.v, r.line, r.rate);
          if (kind === 'pitching') row.v.ip = r.rate.ip;
          const w = (kind === 'batting' ? D.war.bat : D.war.pit)[id];
          row.v.WAR = w ? w.war : null;
          if (kind === 'batting') row.v.bsr = w ? w.bsr : null;
        }
        if (kind === 'pitching' && set === 'diagnostics' && !dg[id]) continue;
        rows.push(row);
      }
    } else if (kind === 'fielding') {
      for (const id in S.fld) {
        const x = who(L, S, id), f = fieldingOf(S, id);
        if (!x || !f) continue;
        const lineTeam = (S.bat[id] || S.pit[id] || {}).team || x.team;
        if (opts.reserves === false && x.status === 'reserves') continue;
        if (!filterOk(L, S, Object.assign({}, opts, { kind: kind }), x, lineTeam, null)) continue;
        const row = base(x, lineTeam);
        const w = D.war.bat[id];
        Object.assign(row.v, f, { positions: f.positions.join(', '), fld: w ? w.fld : null, frame: w && f.positions.indexOf('C') >= 0 ? w.frame : null });
        delete row.v.byPos;
        rows.push(row);
      }
    } else {
      const pit = set === 'pitchers';
      for (const x of all(L, S)) {
        if ((x.p.pos === 'P') !== pit) continue;
        if (!opts.reserves && x.status === 'reserves') continue;
        if (!filterOk(L, S, Object.assign({}, opts, { kind: kind }), x, x.team, null)) continue;
        const row = base(x, x.team), p = x.p, o = overall(L, S, p.id);
        Object.assign(row.v, p.ratings, { ovr: o.ovr, pot: o.pot, age: p.age, bt: p.bats + '/' + p.throws });
        if (pit) {
          const a = B3.overall.arsenal(p);
          Object.assign(row.v, { arsenal: a.arsenal, fastball: a.fastball, breaking: a.breaking, offspeed: a.offspeed, pitchCount: (p.pitches || []).length });
        }
        rows.push(row);
      }
    }
    for (const r of rows) r.v.name = r.name, r.v.team = r.team, r.v.pos = r.pos;
    sortRows(rows, cols, opts.sort || DEFAULT_SORT[kind][set], opts.asc);
    return { kind: kind, set: set, cols: cols, rows: rows, scale: scaleOf(L, S, kind, set, cols), sort: cols.some((c) => c.k === opts.sort) ? opts.sort : DEFAULT_SORT[kind][set], asc: !!opts.asc };
  }
  // The league's middle for shading (the owner OK'd Claude's default, Session 57): on the advanced and diagnostics tables, each
  // rate column's quartiles among the qualified players of the whole league (whatever the filters), so a cell can say "well
  // above" or "well below" the league. Counts (PA, IP, pitches) aren't shaded.
  const NO_SHADE = { PA: 1, ip: 1, pitches: 1 }; // WAR and BsR shaded too (owner's request, Session 61)
  function scaleOf(L, S, kind, set, cols) {
    if ((kind !== 'batting' && kind !== 'pitching') || (set !== 'advanced' && set !== 'diagnostics')) return null;
    return once(L, S, 'scale:' + kind + ':' + set, () => {
      const D = day(L, S), map = kind === 'batting' ? D.bat : D.pit, dg = kind === 'batting' ? S.diag.bat : S.diag.pit;
      if (kind === 'pitching' && set === 'diagnostics') sieraOn(L, S);
      const vals = {};
      for (const id in map) {
        const r = map[id];
        if (!r.qualified) continue;
        const v = set === 'diagnostics' ? diagCells(dg[id], kind === 'pitching' ? r.line : null) : Object.assign({}, r.line, r.rate);
        if (set !== 'diagnostics') {
          const w = (kind === 'batting' ? D.war.bat : D.war.pit)[id];
          if (w) v.WAR = w.war, v.bsr = w.bsr;
        }
        for (const c of cols) if (!c.name && !c.text && !NO_SHADE[c.k] && typeof v[c.k] === 'number' && isFinite(v[c.k])) (vals[c.k] = vals[c.k] || []).push(v[c.k]);
      }
      const out = {};
      for (const k in vals) {
        const a = vals[k].sort((x, y) => x - y);
        if (a.length < 8) continue;
        const q = (p) => a[Math.min(a.length - 1, Math.floor(p * (a.length - 1)))];
        out[k] = { cut: CUTS.map(q), lo: q(0.1), q1: q(0.25), mid: q(0.5), q3: q(0.75), hi: q(0.9) };
      }
      return out;
    });
  }
  // A cell's shade (owner's requests, Session 61: more colors; the steps Claude's default): 5 to 1 better than
  // the league (the top 4%, 10%, 20%, 30%, 40%), -1 to -5 worse (the bottom 40%, 30%, 20%, 10%, 4%), 0 the middle 20% (yellow);
  // null when the cell isn't shaded.
  const CUTS = [0.04, 0.1, 0.2, 0.3, 0.4, 0.6, 0.7, 0.8, 0.9, 0.96];
  function shade(c, s, v) {
    if (!s || !s.cut || typeof v !== 'number' || !isFinite(v)) return null;
    const t = s.cut;
    let up = 0;
    for (let i = 5; i < 10; i++) if (v >= t[i]) up = i - 4;
    for (let i = 4; i >= 0; i--) if (v <= t[i]) up = i - 5;
    return c.low ? -up || 0 : up;
  }

  function sortRows(rows, cols, k, asc) {
    const c = cols.find((x) => x.k === k) || cols[0];
    const text = c.name || c.text;
    const dir = (text ? 1 : c.low ? 1 : -1) * (asc ? -1 : 1);
    rows.sort((a, b) => {
      const x = a.v[c.k], y = b.v[c.k];
      const nx = x === null || x === undefined, ny = y === null || y === undefined;
      if (nx || ny) return nx === ny ? (a.id < b.id ? -1 : 1) : nx ? 1 : -1; // missing values always last
      if (text) return dir * String(x).localeCompare(String(y)) || (a.id < b.id ? -1 : 1);
      return dir * (x - y) || (a.id < b.id ? -1 : 1); // ties as B3.stats.leaders breaks them, so a leader's table agrees
    });
    return rows;
  }

  function teamTable(L, S, opts) {
    opts = opts || {};
    const kind = opts.kind === 'pitching' ? 'pitching' : 'batting';
    const set = kind === 'pitching' ? (opts.set === 'advanced' ? 'advanced' : 'standard') : (opts.set === 'advanced' ? 'advanced' : 'standard');
    const D = day(L, S);
    const cols = [{ k: 'name', label: 'Team', name: true, ref: null }].concat(COLS[kind][set].filter((c) => !c.name && c.k !== 'team' && c.k !== 'pos' && c.k !== 'WAR' && c.k !== 'bsr' && c.k !== 'GS' && c.k !== 'SV' && c.k !== 'HLD'));
    if (kind === 'batting' && set === 'standard') cols.splice(1, 1); // G is the team's games: shown as W-L elsewhere
    const rows = [];
    for (const t of L.teams) {
      const r = D.teams[t.id];
      if (opts.league && t.league !== opts.league) continue;
      const v = Object.assign({}, kind === 'batting' ? r.bat : r.pit, kind === 'batting' ? r.batRate : r.pitRate, { name: t.full });
      if (kind === 'pitching') v.ip = r.pitRate.ip;
      let war = 0;
      for (const id in (kind === 'batting' ? D.war.bat : D.war.pit)) { const w = (kind === 'batting' ? D.war.bat : D.war.pit)[id]; if (w.team === t.id) war += w.war; }
      v.WAR = war;
      rows.push({ id: t.id, name: t.full, team: t.id, mine: t.id === S.user, v: v });
    }
    cols.push(COLS[kind].advanced.find((c) => c.k === 'WAR'));
    const sort = opts.sort && cols.some((c) => c.k === opts.sort) ? opts.sort : kind === 'batting' ? (set === 'standard' ? 'R' : 'wRCplus') : (set === 'standard' ? 'ERA' : 'FIP');
    sortRows(rows, cols, sort, opts.asc);
    return { kind: kind, set: set, cols: cols, rows: rows, sort: sort, asc: !!opts.asc };
  }

  // The batting and pitching tables list the qualified players unless asked for all (Claude's default: a rate stat's leaders
  // are then real ones); fielding and ratings list everyone.
  function qualDefault(kind) { return kind === 'batting' || kind === 'pitching'; }

  // A table's address: the parts after #/library/players (kind, set, then options): by-<col>, asc, qualified, reserves,
  // UL / DL, team-<id>, pos-<pos>, all (every player, not only the qualified: batting and pitching list the qualified unless
  // it is there). parseTable takes them back (unknown parts are ignored).
  function tableParts(o) {
    const parts = [o.kind || 'batting', o.set || SETS[o.kind || 'batting'][0]];
    if (o.sort) parts.push('by-' + o.sort);
    if (o.asc) parts.push('asc');
    if (o.league) parts.push(o.league);
    if (o.team) parts.push('team-' + o.team);
    if (o.pos) parts.push('pos-' + o.pos);
    if (qualDefault(o.kind || 'batting')) { if (o.qualified === false) parts.push('all'); } else if (o.qualified) parts.push('qualified');
    if (o.reserves) parts.push('reserves');
    return parts;
  }
  function parseTable(parts) {
    const o = { kind: 'batting', set: null };
    const ps = (parts || []).slice();
    if (ps[0] && COLS[ps[0]]) o.kind = ps.shift();
    if (ps[0] && COLS[o.kind][ps[0]]) o.set = ps.shift();
    o.set = o.set || SETS[o.kind][0];
    if (qualDefault(o.kind)) o.qualified = true;
    for (const x of ps) {
      if (x.slice(0, 3) === 'by-') o.sort = x.slice(3);
      else if (x === 'asc') o.asc = true;
      else if (x === 'UL' || x === 'DL') o.league = x;
      else if (x.slice(0, 5) === 'team-') o.team = x.slice(5);
      else if (x.slice(0, 4) === 'pos-') o.pos = x.slice(4);
      else if (x === 'qualified') o.qualified = true;
      else if (x === 'all') o.qualified = false;
      else if (x === 'reserves') o.reserves = true;
    }
    return o;
  }

  function fmt(c, v) {
    if (v === null || v === undefined || (typeof v === 'number' && !isFinite(v))) return '–';
    if (typeof v !== 'number') return String(v);
    if (c.k === 'ip') return B3.box.ip(Math.round(v * 3));
    if (c.dec === 3) { const s = v.toFixed(3); return Math.abs(v) < 1 ? s.replace(/^(-?)0\./, '$1.') : s; }
    if (c.dec !== null && c.dec !== undefined) {
      const s = v.toFixed(c.dec).replace(/^-(0\.?0*)$/, '$1'); // never "-0.0"
      return c.signed && Number(s) > 0 ? '+' + s : s; // runs above average read with their sign
    }
    return String(Math.round(v));
  }

  // ---- Leaders ----
  function leaders(L, S, scope, n) {
    scope = scope || 'all'; n = n || 5;
    const D = day(L, S);
    const ld = B3.stats.leaders(L, S, { n: n })[scope] || {};
    const cats = [];
    for (const kind of ['bat', 'pit']) {
      for (const c of B3.stats.CATS[kind]) cats.push({ kind: kind === 'bat' ? 'batting' : 'pitching', k: c.k, name: c.name || c.k, low: !!c.low, dec: c.dec === undefined ? null : c.dec, rate: !!c.rate, rows: ld[c.k] || [] });
      const w = kind === 'bat' ? D.war.bat : D.war.pit;
      const rows = Object.keys(w).map((id) => w[id]).filter((r) => scope === 'all' || r.league === scope)
        .sort((a, b) => b.war - a.war || (a.id < b.id ? -1 : 1)).slice(0, n)
        .map((r) => ({ id: r.id, name: pname(L, S, r.id), team: r.team, value: r.war }));
      cats.push({ kind: kind === 'bat' ? 'batting' : 'pitching', k: 'WAR', name: 'WAR', low: false, dec: 1, rate: false, rows: rows });
    }
    // Where each category's full table is: its set and its column in Players.
    for (const c of cats) {
      const sets = COLS[c.kind];
      c.set = sets.standard.some((x) => x.k === c.k) ? 'standard' : 'advanced';
      if (!sets[c.set].some((x) => x.k === c.k)) c.set = 'standard';
      c.parts = tableParts({ kind: c.kind, set: c.set, sort: c.k, league: scope === 'all' ? null : scope, qualified: c.rate });
    }
    return { scope: scope, cats: cats, games: D.C.games };
  }

  // ---- Moves and injuries ----
  const LISTS = { DTD: 'day-to-day', IL10: 'the 10-day IL', IL15: 'the 15-day IL', IL60: 'the 60-day IL' };
  function moveText(L, m) {
    const nm = (id) => { const p = B3.staff.player(L, id); return p ? p.name : id; };
    const who = nm(m.id), other = m.for || m.better;
    switch (m.kind) {
      case 'IL': return who + ' to ' + (LISTS[m.list] || 'the injured list');
      case 'activate': return who + ' back from the injured list';
      case 'recall': return who + ' called up' + (m.for ? ' in place of ' + nm(m.for) : m.better ? ' to replace ' + nm(m.better) : m.emergency ? ' (an emergency)' : '');
      case 'option': return who + ' sent down';
      case 'sign': return who + ' signed (an emergency signing)';
      case 'release': return who + ' released';
      case 'job': return who + ' takes over at ' + m.pos + ' from ' + nm(m.over);
      default: return who + ': ' + m.kind + (other ? ' (' + nm(other) + ')' : '');
    }
  }
  const KINDS = { injuries: ['IL', 'activate'], roster: ['recall', 'option', 'job'], signings: ['sign', 'release'] };
  function moves(L, S, opts) {
    opts = opts || {};
    const out = [];
    const list = S.moves || [];
    for (let i = list.length - 1; i >= 0; i--) {
      const m = list[i];
      if (m.shuttle && !opts.shuttle) continue;
      if (m.kind === 'IL' && m.list === 'DTD') continue;
      if (opts.team && m.team !== opts.team) continue;
      if (opts.id && m.id !== opts.id && m.for !== opts.id && m.better !== opts.id) continue;
      if (opts.kind && opts.kind !== 'all' && KINDS[opts.kind] && KINDS[opts.kind].indexOf(m.kind) < 0) continue;
      out.push({ day: m.day, team: m.team, kind: m.kind, id: m.id, name: pname(L, S, m.id), text: moveText(L, m), shuttle: !!m.shuttle, list: m.list || null });
    }
    return out;
  }
  function injured(L, S, team) {
    const out = [];
    for (const id in S.inj || {}) {
      const x = S.inj[id];
      if (x.back <= S.day) continue;
      const w = who(L, S, id), tid = w ? w.team : x.team;
      if (team && tid !== team) continue;
      const last = x.back - 1;
      out.push({ id: id, name: pname(L, S, id), team: tid, pos: w ? posOf(w.p) : '', list: x.list, text: B3.injury.text(x), since: x.day,
        back: x.back, season: !!x.season,
        backLabel: x.season ? 'out for the season' : last < S.days ? 'back ' + B3.calendar.label(x.back, 'md') : 'out past the season' });
    }
    out.sort((a, b) => a.back - b.back || (a.id < b.id ? -1 : 1));
    return out;
  }

  // ---- A player's page ----
  const RATING_GROUPS = {
    hitting: B3.ratings.HIT, // R2.2s: the one hitting list
    running: ['speed', 'baserunning'],
    defense: ['range', 'hands', 'arm', 'framing', 'gameCalling'],
    pitching: ['velocity', 'command', 'stamina', 'spin', 'extension', 'craftiness']
  };
  // His tendencies as shown: Zone Intent is hidden (R2.0b, the ratings overhaul's spec section 3).
  const HIDDEN_TEND = { zoneIntent: true };
  function shownTendencies(p) {
    const out = {};
    for (const k in p.tendencies || {}) if (!HIDDEN_TEND[k]) out[k] = p.tendencies[k];
    return out;
  }
  function player(L, S, id) {
    const x = who(L, S, id);
    if (!x) return null;
    const p = x.p, D = day(L, S), t = L.byId(x.team), o = overall(L, S, id);
    const pitcher = p.pos === 'P';
    const groups = (pitcher ? ['pitching'] : ['hitting', 'running', 'defense']).map((g) => ({ name: g,
      ratings: RATING_GROUPS[g].filter((k) => p.ratings[k] !== undefined).map((k) => ({ k: k, value: p.ratings[k], ref: 'ratings/' + k.toLowerCase() })) }));
    // Bat Control (R2.2f; Claude's default placement, as Movement sits beside Spin and Mastery): the display rollup of Contact, Barrel
    // and Launch, shown right after Launch and marked as a rollup (not stored, not in the overall).
    const hit = groups.find((g) => g.name === 'hitting');
    if (hit) {
      const at = hit.ratings.findIndex((r) => r.k === 'launch');
      hit.ratings.splice(at < 0 ? hit.ratings.length : at + 1, 0, { k: 'batControl', value: B3.ratings.batControl(p), ref: 'ratings/batcontrol', rollup: true });
    }
    let arsenal = null;
    if (pitcher) {
      const a = B3.overall.arsenal(p);
      arsenal = Object.assign({}, a, { pitches: (p.pitches || []).map((code) => {
        const d = B3.data.PITCHES.find((q) => q.code === code);
        return { code: code, name: d ? d.name : code, mastery: p.arsenal[code] ? p.arsenal[code].mastery : null };
      }) });
    }
    const bat = D.bat[id] || null, pit = D.pit[id] || null;
    const wb = D.war.bat[id] || null, wp = D.war.pit[id] || null;
    const injuries = (S.injLog || []).filter((i) => i.id === id).map((i) => ({ day: i.day, text: B3.injury.text(i), list: i.list, back: i.back }));
    const now = S.inj && S.inj[id] && S.inj[id].back > S.day ? S.inj[id] : null;
    return {
      id: id, p: p, name: p.name, first: p.first, last: p.last, pos: posOf(p), posName: B3.data.POS_NAME[p.pos] || (pitcher ? 'Pitcher' : p.pos),
      cross: p.cross || null, role: p.role || null, team: x.team, teamName: t ? t.full : x.team, colors: t ? t.colors : null, status: x.status,
      age: p.age, bats: p.bats, throws: p.throws, country: p.country, mine: x.team === S.user,
      overall: o.ovr, potential: o.pot, groups: groups, arsenal: arsenal, tendencies: shownTendencies(p),
      card: pitcher && B3.pitchCard ? B3.pitchCard.of(p) : null, // the pitch card (R2.1e, B3.pitchCard): speed, spin, break, the chart
      batting: bat ? { line: bat.line, rate: bat.rate, qualified: bat.qualified } : null,
      pitching: pit ? { line: pit.line, rate: pit.rate, qualified: pit.qualified } : null,
      fielding: fieldingOf(S, id),
      war: { bat: wb, pit: wp, total: (wb ? wb.war : 0) + (wp ? wp.war : 0) },
      diag: { bat: S.diag.bat[id] ? diagCells(S.diag.bat[id]) : null, pit: S.diag.pit[id] ? (sieraOn(L, S), diagCells(S.diag.pit[id], S.pit[id] || null)) : null },
      zone: zoneOf(S, id, p),
      injury: now ? { text: B3.injury.text(now), back: now.back, season: !!now.season } : null,
      injuries: injuries,
      moves: moves(L, S, { id: id, shuttle: true })
    };
  }

  // A pitcher's locations (S.loc): every pitch type he threw this season with its 25 counts and its share of his pitches, the
  // most used first, plus all of them together. Null for a hitter or a pitcher with no grid (none thrown, or an older save's
  // games before the grids).
  function zoneOf(S, id, p) {
    const m = S.loc && S.loc[id];
    if (!m) return null;
    const all = new Array(25).fill(0);
    let n = 0;
    const types = Object.keys(m).map((code) => {
      const cells = m[code], k = cells.reduce((a, b) => a + b, 0);
      cells.forEach((v, i) => { all[i] += v; });
      n += k;
      const d = B3.data.PITCHES.find((q) => q.code === code);
      return { code: code, name: d ? d.name : code, n: k, cells: cells.slice() };
    }).filter((t) => t.n > 0).sort((a, b) => b.n - a.n);
    if (!n) return null;
    for (const t of types) t.share = t.n / n;
    const inZone = [6, 7, 8, 11, 12, 13, 16, 17, 18].reduce((a, i) => a + all[i], 0);
    return { n: n, cells: all, types: types, zonePct: 100 * inZone / n, hand: p.throws };
  }

  // ---- A team's page ----
  function team(L, S, id) {
    const t = L.byId(id);
    if (!t) return null;
    const D = day(L, S), r = S.teams[id], park = t.park || {};
    let place = null;
    for (const lg of D.standings.leagues) for (const d of lg.divisions) {
      const i = d.teams.findIndex((x) => x.id === id);
      if (i >= 0) {
        const w = B3.home.placeWords(d.teams, i + 1, lg.name + ' ' + d.name);
        place = { rank: i + 1, ord: B3.home.ord(i + 1), division: lg.name + ' ' + d.name, GB: d.teams[i].GB, gb: gbText(d.teams[i].GB), text: w.text, short: w.short };
      }
    }
    // The team's ranks among the 30 (1 the best): runs scored, wRC+, runs allowed, FIP, fielding runs.
    const all30 = L.teams.map((x) => x.id);
    const fldRuns = {};
    for (const tid of all30) fldRuns[tid] = 0;
    for (const pid in D.war.bat) { const w = D.war.bat[pid]; if (fldRuns[w.team] !== undefined) fldRuns[w.team] += w.fld + w.frame; }
    const rankBy = (val, low) => {
      const v = (x) => val(x);
      const sorted = all30.slice().sort((a, b) => (low ? v(a) - v(b) : v(b) - v(a)));
      return sorted.indexOf(id) + 1;
    };
    const ranks = {
      hitting: { rank: rankBy((x) => D.teams[x].batRate.wRCplus), value: D.teams[id].batRate.wRCplus, label: 'wRC+' },
      runs: { rank: rankBy((x) => S.teams[x].RS), value: r.RS, label: 'runs scored' },
      pitching: { rank: rankBy((x) => D.teams[x].pitRate.FIP || 99, true), value: D.teams[id].pitRate.FIP, label: 'FIP' },
      prevent: { rank: rankBy((x) => S.teams[x].RA, true), value: r.RA, label: 'runs allowed' },
      defense: { rank: rankBy((x) => fldRuns[x]), value: fldRuns[id], label: 'fielding runs' }
    };
    // The team's own leaders.
    const mineBat = Object.keys(D.bat).map((k) => D.bat[k]).filter((x) => x.team === id);
    const minePit = Object.keys(D.pit).map((k) => D.pit[k]).filter((x) => x.team === id);
    const top = (rows, val, low) => { const s = rows.filter((x) => val(x) !== null && val(x) !== undefined).sort((a, b) => (low ? val(a) - val(b) : val(b) - val(a)))[0]; return s ? { id: s.id, name: s.name, value: val(s) } : null; };
    const qb = mineBat.filter((x) => x.qualified), qp = minePit.filter((x) => x.qualified);
    const warOf = (x, k) => { const w = D.war[k][x.id]; return w ? w.war : null; };
    const leadersT = [
      { k: 'AVG', label: 'AVG', dec: 3, who: top(qb.length ? qb : mineBat.filter((x) => x.line.PA >= 50), (x) => x.rate.AVG) },
      { k: 'HR', label: 'HR', dec: null, who: top(mineBat, (x) => x.line.HR) },
      { k: 'RBI', label: 'RBI', dec: null, who: top(mineBat, (x) => x.line.RBI) },
      { k: 'WAR', label: 'WAR (hitters)', dec: 1, who: top(mineBat, (x) => warOf(x, 'bat')) },
      { k: 'ERA', label: 'ERA', dec: 2, who: top(qp.length ? qp : minePit.filter((x) => x.line.outs >= 60), (x) => x.rate.ERA, true) },
      { k: 'K', label: 'K', dec: null, who: top(minePit, (x) => x.line.K) },
      { k: 'SV', label: 'SV', dec: null, who: top(minePit, (x) => x.line.SV) },
      { k: 'WARp', label: 'WAR (pitchers)', dec: 1, who: top(minePit, (x) => warOf(x, 'pit')) }
    ];
    // The roster: S.org's lists, the 26 by role.
    const o = S.org ? S.org[id] : null;
    const card = (pid) => {
      const w = who(L, S, pid), ov = overall(L, S, pid);
      return { id: pid, name: w ? w.p.name : pid, pos: w ? posOf(w.p) : '', age: w ? w.p.age : null, bats: w ? w.p.bats : null,
        throws: w ? w.p.throws : null, overall: ov ? ov.ovr : null, potential: ov ? ov.pot : null,
        injury: S.inj && S.inj[pid] && S.inj[pid].back > S.day ? B3.injury.text(S.inj[pid]) : null };
    };
    let roster = null;
    if (o) {
      const regs = B3.data.LINEUP_POS.filter((pos) => o.reg[pos]).map((pos) => Object.assign(card(o.reg[pos]), { slot: pos }));
      roster = {
        lineup: regs, bench: (o.bench || []).map(card), rotation: (o.rot || []).map(card),
        bullpen: (o.pen || []).map((pid, i) => Object.assign(card(pid), { slot: i === 0 ? 'CL' : i < 3 ? 'SU' : i === o.pen.length - 1 ? 'LR' : 'MR' })),
        il: (o.il || []).map(card), reserves: (o.reserves || []).map(card), active: o.active.filter((x) => (o.il || []).indexOf(x) < 0).length
      };
    }
    const home = B3.home.content(L, S, id);
    const pf = B3.stats.PARK_RUNS[id] || 0;
    const fence = (sp) => (park.fence ? Math.round(B3.data.fenceAt(sp, park)) : null);
    return {
      id: id, city: t.city, name: t.name, full: t.full, colors: t.colors, league: t.league, mine: id === S.user,
      record: { W: r.W, L: r.L, pct: r.W + r.L ? r.W / (r.W + r.L) : 0, RS: r.RS, RA: r.RA, diff: r.RS - r.RA, streak: home.record.streak, last10: home.record.last10 },
      place: place, ranks: ranks, leaders: leadersT,
      park: { name: park.name || t.city + ' park', elevation: park.elevation || 0, odd: park.odd || null,
        fences: { LF: fence(-45), LC: fence(-22.5), CF: fence(0), RC: fence(22.5), RF: fence(45) }, runs: pf },
      roster: roster, extra: home.extra,
      // Each game with its id (for its box score's address).
      games: home.games.map((g) => { const gm = (L.schedule.games.find((x) => x.day === g.day && (g.home ? x.home === id : x.away === id))); return Object.assign({ id: gm ? gm.id : null }, g); })
    };
  }

  // ---- Search ----
  function search(L, S, q, n) {
    q = String(q || '').trim().toLowerCase();
    n = n || 8;
    if (!q) return [];
    const out = [];
    for (const t of L.teams) {
      if (out.length >= 3) break;
      if (t.full.toLowerCase().indexOf(q) >= 0 || t.id.toLowerCase() === q) out.push({ kind: 'team', id: t.id, name: t.full, team: t.id });
    }
    const at = (x) => ((' ' + x.p.name.toLowerCase()).indexOf(' ' + q) >= 0 ? 0 : 1);
    const ps = all(L, S).filter((x) => x.p.name.toLowerCase().indexOf(q) >= 0)
      .map((x) => ({ x: x, at: at(x), ov: overall(L, S, x.p.id).ovr }))
      .sort((a, b) => a.at - b.at || b.ov - a.ov || (a.x.p.id < b.x.p.id ? -1 : 1)).slice(0, n - out.length);
    for (const r of ps) out.push({ kind: 'player', id: r.x.p.id, name: r.x.p.name, team: r.x.team, pos: posOf(r.x.p), overall: r.ov, status: r.x.status });
    return out;
  }

  function REFS() {
    const out = {};
    for (const k in COLS) for (const s in COLS[k]) for (const c of COLS[k][s]) if (c.ref) out[c.ref] = true;
    for (const g in RATING_GROUPS) for (const k of RATING_GROUPS[g]) out['ratings/' + k.toLowerCase()] = true;
    out['ratings/batcontrol'] = true; // R2.2f: the rollup on the player page
    return Object.keys(out).sort();
  }

  B3.library = { day: day, who: who, all: all, posOf: posOf, standings: standings, scoreDays: scoreDays, scores: scores, game: game,
    leaders: leaders, COLS: COLS, SETS: SETS, DEFAULT_SORT: DEFAULT_SORT, table: table, teamTable: teamTable, tableParts: tableParts,
    parseTable: parseTable, fmt: fmt, shade: shade, scale: (L, S, kind, set) => scaleOf(L, S, kind, set, COLS[kind][set]), player: player, team: team, moves: moves, injured: injured, moveText: moveText, search: search,
    gbText: gbText, REFS: REFS, RATING_GROUPS: RATING_GROUPS, tname: tname };
})(typeof globalThis !== 'undefined' ? globalThis : this);
