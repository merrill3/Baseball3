// Season stats (M2 step 2.2, Session 38; DESIGN.md section 5, docs/plan.md "Step 2.2"): the rate and modern stats from a
// season's lines (B3.season), the league's constants, park factors, team lines and the leaders. Logic file: no DOM.
//
//   B3.stats.constants(L, S)        the league's numbers for this season: { PA, OBP, SLG, wOBA, ERA, FIP: its constant,
//                                   RperPA, w: wOBA weights, scale, games: each team's games }
//   B3.stats.bat(line, C, pf)       a batting line's rates: AVG OBP SLG OPS ISO BABIP Kp BBp wOBA wRCplus OPSplus
//   B3.stats.pit(line, C, pf)       a pitching line's rates: IP (text) ip (innings) ERA WHIP Kp BBp KBBp FIP ERAplus K9 BB9
//                                   HR9 BABIP
//   B3.stats.fld(line)              FPCT
//   B3.stats.parkFactor(teamId)     the park's runs factor for a season's stats (half its effect: half the games at home)
//   B3.stats.players(L, S, kind)    one row a player with a season line ('bat' or 'pit'): { id, name, team, league, pos,
//                                   role, line, rate, qualified }
//   B3.stats.teams(L, S)            one row a team: { id, league, bat, pit, batRate, pitRate, fld }
//   B3.stats.leaders(L, S, opts)    { UL: { cat: [rows] }, DL: {...}, all: {...} } (the owner's choice: each league plus
//                                   all 30 teams); opts.n (10). CATS lists the categories.
//   B3.stats.CATS, B3.stats.PARK_RUNS, B3.stats.WOBA
//
// Claude's defaults (docs/plan.md "Step 2.2"):
// - wOBA: MLB 2024's weights (FanGraphs) scaled so the league's wOBA equals its OBP (FanGraphs' own rule), every walk
//   unintentional (the game has no intentional walks); its scale grows by the same factor.
// - FIP: (13 HR + 3 (BB + HBP) - 2 K) / IP plus the constant that makes the league's FIP its ERA.
// - OPS+ = 100 (OBP / lgOBP + SLG / lgSLG - 1) / PF; ERA+ = 100 lgERA x PF / ERA; wRC+ = 100 ((wRAA / PA + lgR/PA) +
//   (lgR/PA - PF x lgR/PA)) / lgR/PA (no pitcher bats, so the league's wRC/PA is its R/PA).
// - Park factors: each park's runs measured by tools/parks.js (Session 38, 1,500 games of replays, against the standard
//   park), half of it for a season line. Re-measure after a physics change.
// - Qualifying (the owner's choice, MLB's rules): 3.1 plate appearances or 1 inning a team game (his team's games).
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  const WOBA = { BB: 0.689, HBP: 0.720, '1B': 0.882, '2B': 1.254, '3B': 1.590, HR: 2.050, scale: 1.242 };
  // Runs % against the standard park, tools/parks.js, Session 40 on the 0.980 ball (seed 1, 1,500 games of plate appearances;
  // Session 38's on the 0.960 ball were within 0.7 points of these).
  const PARK_RUNS = {
    NM: 10.2, TOR: 7.4, SLC: 7.3, WI: 2.3, LV: 1.8, PHI: 1.1, NYC: 1, LAT: 0.8, OH: -0.1, PHX: -0.6, CHD: -0.7, ORL: -1,
    OKC: -1, NSH: -1.2, IND: -1.3, LA4: -1.5, MI: -1.6, DET: -1.7, VA: -1.7, MTL: -1.8, SD: -1.9, NYB: -2.1, ATL: -2.1,
    BOS: -2.1, SF: -2.2, AUS: -2.2, SEA: -2.5, PA: -4.1, DAK: -4.8, CHE: -5.1
  };

  const CATS = {
    bat: [
      { k: 'AVG', rate: true, dec: 3 }, { k: 'OBP', rate: true, dec: 3 }, { k: 'SLG', rate: true, dec: 3 },
      { k: 'OPS', rate: true, dec: 3 }, { k: 'OPSplus', name: 'OPS+', rate: true, dec: 0 },
      { k: 'wOBA', rate: true, dec: 3 }, { k: 'wRCplus', name: 'wRC+', rate: true, dec: 0 },
      { k: 'HR' }, { k: 'RBI' }, { k: 'R' }, { k: 'H' }, { k: '2B' }, { k: 'SB' }, { k: 'BB' }
    ],
    pit: [
      { k: 'ERA', rate: true, low: true, dec: 2 }, { k: 'ERAplus', name: 'ERA+', rate: true, dec: 0 },
      { k: 'FIP', rate: true, low: true, dec: 2 }, { k: 'WHIP', rate: true, low: true, dec: 2 },
      { k: 'Kp', name: 'K%', rate: true, dec: 1 }, { k: 'KBBp', name: 'K-BB%', rate: true, dec: 1 },
      { k: 'W' }, { k: 'K' }, { k: 'ip', name: 'IP', dec: 1 }, { k: 'QS' }, { k: 'SV' }, { k: 'HLD' }
    ]
  };

  function div(a, b) { return b ? a / b : 0; }
  function parkFactor(id) { return 1 + (PARK_RUNS[id] || 0) / 200; }

  function sumLines(map, keys) {
    const s = {};
    for (const k of keys) s[k] = 0;
    for (const id in map) for (const k of keys) s[k] += map[id][k] || 0;
    return s;
  }

  function rawWoba(l, w) {
    const singles = l.H - l['2B'] - l['3B'] - l.HR;
    return w.BB * l.BB + w.HBP * l.HBP + w['1B'] * singles + w['2B'] * l['2B'] + w['3B'] * l['3B'] + w.HR * l.HR;
  }

  function constants(L, S) {
    const K = B3.season.KEYS;
    const b = sumLines(S.bat, K.bat), p = sumLines(S.pit, K.pit);
    const den = b.AB + b.BB + b.SF + b.HBP;
    const OBP = div(b.H + b.BB + b.HBP, den), SLG = div(b.H + b['2B'] + 2 * b['3B'] + 3 * b.HR, b.AB);
    const k = div(OBP * den, rawWoba(b, WOBA)) || 1;
    const w = {};
    for (const x of ['BB', 'HBP', '1B', '2B', '3B', 'HR']) w[x] = WOBA[x] * k;
    const ip = p.outs / 3;
    const ERA = div(9 * p.ER, ip);
    const games = {};
    for (const id in S.teams) games[id] = S.teams[id].W + S.teams[id].L;
    return { PA: b.PA, OBP: OBP, SLG: SLG, wOBA: OBP, ERA: ERA, FIP: ERA - div(13 * p.HR + 3 * (p.BB + p.HBP) - 2 * p.K, ip),
      RperPA: div(b.R, b.PA), w: w, scale: WOBA.scale * k, games: games, bat: b, pit: p };
  }

  function bat(l, C, pf) {
    pf = pf || 1;
    const den = l.AB + l.BB + l.SF + l.HBP;
    const AVG = div(l.H, l.AB), OBP = div(l.H + l.BB + l.HBP, den);
    const TB = l.H + l['2B'] + 2 * l['3B'] + 3 * l.HR, SLG = div(TB, l.AB);
    const wOBA = div(rawWoba(l, C.w), den);
    const wRAA = (wOBA - C.wOBA) / C.scale * l.PA;
    const r = C.RperPA;
    return {
      AVG: AVG, OBP: OBP, SLG: SLG, OPS: OBP + SLG, ISO: SLG - AVG, TB: TB,
      BABIP: div(l.H - l.HR, l.AB - l.K - l.HR + l.SF),
      Kp: 100 * div(l.K, l.PA), BBp: 100 * div(l.BB, l.PA), wOBA: wOBA,
      wRCplus: l.PA && r ? 100 * ((wRAA / l.PA + r) + (r - pf * r)) / r : 0,
      OPSplus: l.PA ? 100 * (OBP / C.OBP + SLG / C.SLG - 1) / pf : 0
    };
  }

  function pit(l, C, pf) {
    pf = pf || 1;
    const ip = l.outs / 3;
    const ERA = div(9 * l.ER, ip);
    return {
      IP: B3.box.ip(l.outs), ip: ip, ERA: ERA, WHIP: div(l.BB + l.H, ip),
      Kp: 100 * div(l.K, l.BF), BBp: 100 * div(l.BB, l.BF), KBBp: 100 * div(l.K - l.BB, l.BF),
      FIP: ip ? (13 * l.HR + 3 * (l.BB + l.HBP) - 2 * l.K) / ip + C.FIP : 0,
      ERAplus: ERA ? 100 * C.ERA * pf / ERA : 0,
      K9: div(9 * l.K, ip), BB9: div(9 * l.BB, ip), HR9: div(9 * l.HR, ip),
      BABIP: div(l.H - l.HR, l.BF - l.BB - l.HBP - l.K - l.HR)
    };
  }

  function fld(l) { return { FPCT: div(l.PO + l.A, l.PO + l.A + l.E) }; }

  function index(L) {
    if (L._index) return L._index;
    const by = {};
    for (const t of L.teams) for (const k of ['regulars', 'bench', 'starters', 'relievers', 'reserves']) for (const p of t.org[k]) by[p.id] = p;
    Object.defineProperty(L, '_index', { value: by, enumerable: false });
    return by;
  }

  function players(L, S, kind, C) {
    C = C || constants(L, S);
    const by = index(L), map = kind === 'pit' ? S.pit : S.bat, out = [];
    for (const id in map) {
      const line = map[id], p = by[id], team = L.byId(line.team);
      const g = C.games[line.team] || 0;
      const pf = parkFactor(line.team);
      const rate = kind === 'pit' ? pit(line, C, pf) : bat(line, C, pf);
      out.push({ id: id, name: p ? p.name : id, team: line.team, league: team ? team.league : null,
        pos: p ? p.pos : null, role: p ? p.role || null : null, line: line, rate: rate,
        qualified: kind === 'pit' ? line.outs >= 3 * g : line.PA >= Math.round(3.1 * g) }); // 502 at 162 games, as MLB
    }
    return out;
  }

  function teams(L, S, C) {
    C = C || constants(L, S);
    const K = B3.season.KEYS, out = [];
    for (const t of L.teams) {
      const pick = (map) => { const m = {}; for (const id in map) if (map[id].team === t.id) m[id] = map[id]; return m; };
      const b = sumLines(pick(S.bat), K.bat), p = sumLines(pick(S.pit), K.pit);
      const f = { PO: 0, A: 0, E: 0 };
      for (const id in S.fld) if (S.bat[id] ? S.bat[id].team === t.id : S.pit[id] && S.pit[id].team === t.id) {
        for (const pos in S.fld[id]) { f.PO += S.fld[id][pos].PO; f.A += S.fld[id][pos].A; f.E += S.fld[id][pos].E; }
      }
      const pf = parkFactor(t.id);
      out.push({ id: t.id, league: t.league, bat: b, pit: p, batRate: bat(b, C, pf), pitRate: pit(p, C, pf), fld: Object.assign(f, fld(f)) });
    }
    return out;
  }

  function leaders(L, S, opts) {
    opts = opts || {};
    const n = opts.n || 10, C = constants(L, S);
    const rows = { bat: players(L, S, 'bat', C), pit: players(L, S, 'pit', C) };
    const out = {};
    for (const scope of ['UL', 'DL', 'all']) {
      out[scope] = {};
      for (const kind of ['bat', 'pit']) {
        for (const cat of CATS[kind]) {
          const val = (r) => (cat.rate || cat.k === 'ip' ? r.rate[cat.k] : r.line[cat.k]);
          const pool = rows[kind].filter((r) => (scope === 'all' || r.league === scope) && (!cat.rate || r.qualified));
          pool.sort((a, b) => (cat.low ? val(a) - val(b) : val(b) - val(a)) || (a.id < b.id ? -1 : 1));
          out[scope][cat.k] = pool.slice(0, n).map((r) => ({ id: r.id, name: r.name, team: r.team, value: val(r) }));
        }
      }
    }
    return out;
  }

  B3.stats = { constants: constants, bat: bat, pit: pit, fld: fld, parkFactor: parkFactor, players: players, teams: teams,
    leaders: leaders, CATS: CATS, PARK_RUNS: PARK_RUNS, WOBA: WOBA };
})(typeof globalThis !== 'undefined' ? globalThis : this);
