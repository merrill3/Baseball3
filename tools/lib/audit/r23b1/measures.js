'use strict';
// R2.3b1 (phase2-r23.md 6.3 item 1o; state.md 328; report 327): the bullpen's workload, one set of measures for MLB and the engine.
// Tools only: reads appearance lists (mlb.js from cache v2, engine.js from seeded seasons) and returns tables. Nothing in js/ moves.
//
// METHOD (written before any number was read; Claude's defaults unless marked):
// - The unit is an APPEARANCE: one pitcher in one game, { lg, team, id, day, start, outs, entryInn, entryOuts, margin, pitches,
//   role? }. lg is the league-season (MLB: '2024-AL' ...; engine: 's1-UL' ...), team the team-season inside it, day a calendar day
//   number (rest counts calendar days on both sides, as the engine's rest rules do), start true for the team's first pitcher,
//   margin the pitcher's team's lead (runs) when the pitcher came in (0 for a starter), entryInn / entryOuts the inning and outs
//   then. A RELIEVER APPEARANCE is any appearance with start false (an opener's bulk man counts as relief on both sides).
// - (a) RANKS: each team-season's pitchers ranked by relief outs (relief appearances only; a starter's starts don't count), 1st to
//   8th, ties by id. At each rank: mean relief innings, relief appearances and innings per appearance over the team-seasons; plus
//   ranks 9+ (the depth: every reliever past the 8th) as a share of the team's relief innings, relievers used a team-season, and
//   the relief share of all innings. The BUSIEST RELIEVER of a league-season is the max relief innings over its 15 teams (MLB's
//   leagues by the real AL / NL split; the engine's UL / DL), so 6 league-seasons a side (3 seasons x 2 leagues, 3 seeds x 2).
//   Most relief appearances by one pitcher the same way.
// - (b) REST, by rank (1-8, 9+): for each relief appearance, the days since the pitcher's previous appearance of any kind in the
//   season (same team-season list only, so a traded pitcher's first game with a new team is left out), minus 1: rest 0 (pitched
//   the day before; a doubleheader's second game also counts as 0), 1, 2, 3+. The season's first appearance is left out.
//   Back-to-back share = rest 0. Three-in-four = the pitcher also appeared on at least 2 of the 3 calendar days before.
// - (c) ROLE: relief innings by entry inning (1-5, 6, 7, 8, 9, 10+) x margin (trail 4+, trail 1-3, tied, lead 1-3, lead 4+), as
//   shares of all relief innings. The closer and setup man are defined by USE, the same on both sides (the engine's day roles are
//   reported apart in (d)): a team-season's closer is the reliever with the most entries in the 9th or later with a lead of 1-3
//   (MLB's save spot; the engine's closer spot is a lead of 0-3, owner's choice, so tied 9ths are shown apart), its setup man the
//   other reliever with the most 8th-inning entries with a lead of 1-3. Shares: of the team's 9th+ lead-1-3 entries, the closer's;
//   of its 8th lead-1-3 entries, the setup man's. Multi-inning outings: relief appearances with 4+ outs (more than one inning's
//   outs), and those that span 2+ innings (entry inning < exit inning, exit read as the inning of the last out), by rank too.
// - (d) PROFILE of each team's 1st-ranked reliever against MLB's: entry inning, margin, rest 0 share, innings per appearance,
//   appearances; the engine adds the day roles (CL / SU / MR / LR from B3.staff's roles that game). The reserve shuttle's share:
//   the engine's relief innings by pitchers not on the team's opening-day active roster; MLB's nearest like is ranks 9+ (no
//   opening-day rosters in the cache), and both sides give relievers used a team-season.
// - Margins on the MLB side are rebuilt from the base-out states (mlb.js says how); a run scored on a half's last play is lost
//   there, so its margins are a touch low in the late innings. Reported, not corrected.
const M = {};

const MARGINS = ['trail4+', 'trail1-3', 'tied', 'lead1-3', 'lead4+'];
const INNS = ['1-5', '6', '7', '8', '9', '10+'];
const RANKS = 8;
function marginBin(m) { return m <= -4 ? 0 : m < 0 ? 1 : m === 0 ? 2 : m <= 3 ? 3 : 4; }
function innBin(i) { return i <= 5 ? 0 : i >= 10 ? 5 : i - 5; }
function rankBin(r) { return r < RANKS ? r : RANKS; } // 0..7 ranks 1-8, 8 = 9+
const mean = (a) => (a.length ? a.reduce((s, x) => s + x, 0) / a.length : NaN);
const sd = (a) => { const m = mean(a); return a.length > 1 ? Math.sqrt(a.reduce((s, x) => s + (x - m) * (x - m), 0) / (a.length - 1)) : NaN; };
M.mean = mean; M.sd = sd; M.MARGINS = MARGINS; M.INNS = INNS;

// Group the appearances by team-season, with each team-season's relievers ranked.
function teams(apps) {
  const T = {};
  for (const a of apps) {
    const k = a.lg + '|' + a.team;
    const t = T[k] = T[k] || { lg: a.lg, team: a.team, apps: [], outs: 0, rOuts: 0, by: {} };
    t.apps.push(a); t.outs += a.outs;
    if (!a.start) { t.rOuts += a.outs; const p = t.by[a.id] = t.by[a.id] || { id: a.id, outs: 0, g: 0 }; p.outs += a.outs; p.g++; }
  }
  for (const k in T) {
    const t = T[k];
    t.ranked = Object.values(t.by).sort((x, y) => y.outs - x.outs || (x.id < y.id ? -1 : 1));
    t.rank = {}; t.ranked.forEach((p, i) => { t.rank[p.id] = i; });
    t.apps.sort((x, y) => x.day - y.day || (x.gi || 0) - (y.gi || 0));
  }
  return T;
}
M.teams = teams;

// (a) the rank curve.
M.ranks = function (T) {
  const rows = [];
  for (let r = 0; r < RANKS; r++) {
    const ip = [], g = [];
    for (const k in T) { const p = T[k].ranked[r]; ip.push(p ? p.outs / 3 : 0); g.push(p ? p.g : 0); }
    rows.push({ rank: r + 1, ip: mean(ip), ip_sd: sd(ip), g: mean(g), ip_per_g: mean(ip) / mean(g) });
  }
  const depth = [], used = [], relief = [];
  for (const k in T) {
    const t = T[k], top = t.ranked.slice(0, RANKS).reduce((s, p) => s + p.outs, 0);
    depth.push(100 * (t.rOuts - top) / t.rOuts); used.push(t.ranked.length); relief.push(100 * t.rOuts / t.outs);
  }
  const lgs = {};
  for (const k in T) { const t = T[k], L = lgs[t.lg] = lgs[t.lg] || { ip: 0, g: 0 }; const p = t.ranked[0]; if (p && p.outs / 3 > L.ip) L.ip = p.outs / 3; for (const q of t.ranked) if (q.g > L.g) L.g = q.g; }
  return {
    teamSeasons: Object.keys(T).length, rows,
    depth_share_pct: mean(depth), relievers_used: mean(used), relief_share_pct: mean(relief),
    busiest: Object.keys(lgs).sort().map((lg) => ({ lg, ip: +lgs[lg].ip.toFixed(1), g: lgs[lg].g })),
    busiest_mean: mean(Object.values(lgs).map((x) => x.ip)), most_g_mean: mean(Object.values(lgs).map((x) => x.g))
  };
};

// Each relief appearance's rest (days off before it) and three-in-four flag, within its team-season.
function restOf(T) {
  for (const k in T) {
    const last = {};
    for (const a of T[k].apps) {
      const h = last[a.id] = last[a.id] || [];
      a.rest = h.length ? Math.max(0, a.day - h[h.length - 1] - 1) : null;
      a.three = h.filter((d) => d < a.day && d >= a.day - 3).map((d) => d).filter((d, i, s) => s.indexOf(d) === i).length >= 2;
      a.rank = a.start ? null : T[k].rank[a.id];
      h.push(a.day);
    }
  }
}

// (b) rest by rank.
M.rest = function (T) {
  restOf(T);
  const rows = [];
  for (let r = 0; r <= RANKS; r++) rows.push({ rank: r < RANKS ? String(r + 1) : '9+', n: 0, rest: [0, 0, 0, 0], three: 0 });
  const all = { rank: 'all', n: 0, rest: [0, 0, 0, 0], three: 0 };
  for (const k in T) for (const a of T[k].apps) {
    if (a.start || a.rest === null) continue;
    for (const o of [rows[rankBin(a.rank)], all]) { o.n++; o.rest[Math.min(3, a.rest)]++; if (a.three) o.three++; }
  }
  const fmt = (o) => ({ rank: o.rank, n: o.n, rest0_pct: 100 * o.rest[0] / o.n, rest1_pct: 100 * o.rest[1] / o.n, rest2_pct: 100 * o.rest[2] / o.n,
    rest3p_pct: 100 * o.rest[3] / o.n, b2b_pct: 100 * o.rest[0] / o.n, three_in_four_pct: 100 * o.three / o.n });
  return { rows: rows.map(fmt), all: fmt(all) };
};

// (c) role.
M.role = function (T) {
  const grid = INNS.map(() => MARGINS.map(() => 0));
  let tot = 0;
  const cl = [], su = [], clTie = [];
  const multi = []; for (let r = 0; r <= RANKS; r++) multi.push({ rank: r < RANKS ? String(r + 1) : '9+', n: 0, four: 0, span: 0 });
  const mAll = { rank: 'all', n: 0, four: 0, span: 0 };
  for (const k in T) {
    const t = T[k], n9 = {}, n8 = {}, n9t = {};
    let e9 = 0, e8 = 0, e9t = 0;
    for (const a of t.apps) {
      if (a.start) continue;
      grid[innBin(a.entryInn)][marginBin(a.margin)] += a.outs; tot += a.outs;
      if (a.entryInn >= 9 && a.margin >= 1 && a.margin <= 3) { e9++; n9[a.id] = (n9[a.id] || 0) + 1; }
      if (a.entryInn >= 9 && a.margin === 0) { e9t++; n9t[a.id] = (n9t[a.id] || 0) + 1; }
      if (a.entryInn === 8 && a.margin >= 1 && a.margin <= 3) { e8++; n8[a.id] = (n8[a.id] || 0) + 1; }
      for (const o of [multi[rankBin(t.rank[a.id])], mAll]) { o.n++; if (a.outs >= 4) o.four++; if (a.exitInn > a.entryInn) o.span++; }
    }
    const top = (n, skip) => Object.keys(n).filter((id) => id !== skip).sort((x, y) => n[y] - n[x] || (x < y ? -1 : 1))[0];
    const c = top(n9), s = top(n8, c);
    t.closer = c; t.setup = s;
    if (e9) cl.push(n9[c] / e9);
    if (e8 && s) su.push(n8[s] / e8);
    if (e9t) clTie.push((n9t[c] || 0) / e9t);
  }
  const shares = INNS.map((inn, i) => Object.assign({ inn }, Object.fromEntries(MARGINS.map((m, j) => [m, +(100 * grid[i][j] / tot).toFixed(2)]))));
  const fm = (o) => ({ rank: o.rank, n: o.n, four_outs_pct: 100 * o.four / o.n, two_innings_pct: 100 * o.span / o.n });
  const rankOf = (id, t) => (id ? t.rank[id] + 1 : null);
  const clRank = [], suRank = [];
  for (const k in T) { if (T[k].closer) clRank.push(rankOf(T[k].closer, T[k])); if (T[k].setup) suRank.push(rankOf(T[k].setup, T[k])); }
  const hist = (a) => { const h = {}; for (const x of a) { const b = x > 8 ? '9+' : String(x); h[b] = (h[b] || 0) + 1; } for (const b in h) h[b] = +(100 * h[b] / a.length).toFixed(1); return h; };
  return {
    relief_ip_by_entry_pct: shares,
    closer_share_9th_lead1_3_pct: 100 * mean(cl), setup_share_8th_lead1_3_pct: 100 * mean(su), closer_share_9th_tied_pct: 100 * mean(clTie),
    closer_rank_pct: hist(clRank), setup_rank_pct: hist(suRank),
    multi: multi.map(fm), multi_all: fm(mAll)
  };
};

// (d) what each team's busiest (1st-ranked) reliever does, beside the 2nd and 3rd.
M.profile = function (T) {
  restOf(T);
  const out = [];
  for (let r = 0; r < 3; r++) {
    const inn = INNS.map(() => 0), mar = MARGINS.map(() => 0), role = {};
    let n = 0, outs = 0, r0 = 0, nr = 0, four = 0;
    for (const k in T) {
      const t = T[k], p = t.ranked[r];
      if (!p) continue;
      for (const a of t.apps) {
        if (a.start || a.id !== p.id) continue;
        n++; outs += a.outs; inn[innBin(a.entryInn)]++; mar[marginBin(a.margin)]++;
        if (a.rest !== null) { nr++; if (a.rest === 0) r0++; }
        if (a.outs >= 4) four++;
        if (a.role) role[a.role] = (role[a.role] || 0) + 1;
      }
    }
    for (const x in role) role[x] = +(100 * role[x] / n).toFixed(1);
    out.push({
      rank: r + 1, apps_per_team: n / Object.keys(T).length, ip_per_app: outs / 3 / n, rest0_pct: 100 * r0 / nr, four_outs_pct: 100 * four / n,
      entry_inn_pct: Object.fromEntries(INNS.map((x, i) => [x, +(100 * inn[i] / n).toFixed(1)])),
      margin_pct: Object.fromEntries(MARGINS.map((x, i) => [x, +(100 * mar[i] / n).toFixed(1)])),
      day_role_pct: Object.keys(role).length ? role : null
    });
  }
  return out;
};

// Every table at once.
M.all = function (apps) {
  const T = teams(apps);
  return { ranks: M.ranks(T), rest: M.rest(T), role: M.role(T), profile: M.profile(T) };
};

module.exports = M;
