'use strict';
// R2.3b2 (phase2-r23.md 6.3 item 1s; state.md 349, 353; report 350): the bullpen's roles, one set of measures for MLB and the engine.
// Tools only: reads appearance lists (mlb.js from cache v2, engine.js from seeded seasons) and returns tables.
//
// METHOD (written before any number was read; Claude's defaults unless marked):
// - Appearances and ranks are r23b1's (tools/lib/audit/r23b1/measures.js: a reliever appearance = any pitcher but the team's first
//   that game; ranks 1-8 by relief outs within a team-season; 9+). Position players pitching (mlb.js's `pos`) are out of every b2
//   measure: not counted, not ranked (fix (b)).
// - ENTRY: the state at the reliever's first batter: inning, half, outs, bases, the home team's lead, and the leverage index there
//   (we.js; MLB's table for both sides). `lead` below is the reliever's own team's lead in runs when he came in (negative: behind).
//   A "high-leverage" entry is LI >= 1.5, a "low" one LI < 0.7, "mid" between (the average plate appearance is 1.0; Claude's cut-offs,
//   fixed before the numbers; the shares are reported, never tuned).
// - ROLES BY USE (fix (b); b1's definitions, the same on both sides): a team-season's CLOSER is the reliever with the most entries in
//   the 9th or later with a lead of 1-3 (MLB's save spot); its SETUP man the other reliever with the most 8th-inning entries with a
//   lead of 1-3; of the rest, LONG = a mean of 4.5 or more outs an appearance over 8+ appearances, MIDDLE = every other. The engine's own
//   day labels (CL / SU / MR / LR) are shown apart, never mixed in. The engine's tie-game 9th-or-later entries (its closer's spot is a
//   lead of 0-3, MLB's save rule 1-3) are reported apart as their own row (`tie9`).
// - Per group (rank, role by use, engine label, pickReliever's branch): entries a team-game, share of all relief outs, mean entry LI
//   (the outs-weighted mean beside it), shares of entries high / mid / low, share entering with a lead of 1-3 in the 7th or later,
//   share trailing / tied, outs an appearance, share of 4+-out outings (multi-inning). Entries with no leverage (the engine's
//   forced substitutions, counted) are left out of the leverage columns only.
// - WORKLOAD (fix (e); DESIGN.md section 8's flagged line): per league-season the busiest reliever's innings and relief games
//   (r23b1's busiest), the top three's mean innings and games, against 84-96 innings and 75 games (the section's target, owner's
//   choice, state.md 342, 349).
// - FIRST RELIEVER AFTER THE STARTER: the team-game's second pitcher: his LI, his lead, the share that is the engine's first MR / LR.
const path = require('path');
const b1 = require(path.join(__dirname, '..', 'r23b1', 'measures'));
const M = { b1 };
const mean = b1.mean;
const MARGINS = b1.MARGINS, INNS = b1.INNS;
const innBin = (i) => (i <= 5 ? 0 : i >= 10 ? 5 : i - 5);
const HI = 1.5, LO = 0.7;

function classify(T) {
  for (const k in T) {
    const t = T[k], n9 = {}, n8 = {}, outsBy = {}, appsBy = {};
    for (const a of t.apps) {
      if (a.start) continue;
      if (a.entryInn >= 9 && a.margin >= 1 && a.margin <= 3) n9[a.id] = (n9[a.id] || 0) + 1;
      if (a.entryInn === 8 && a.margin >= 1 && a.margin <= 3) n8[a.id] = (n8[a.id] || 0) + 1;
      outsBy[a.id] = (outsBy[a.id] || 0) + a.outs; appsBy[a.id] = (appsBy[a.id] || 0) + 1;
    }
    const top = (n, skip) => Object.keys(n).filter((id) => id !== skip).sort((x, y) => n[y] - n[x] || (x < y ? -1 : 1))[0];
    const c = top(n9), s = top(n8, c);
    t.use = {};
    for (const id in appsBy) t.use[id] = id === c ? 'closer' : id === s ? 'setup' : appsBy[id] >= 8 && outsBy[id] / appsBy[id] >= 4.5 ? 'long' : 'middle';
  }
}

function groupStats(list, teamGames) {
  const o = { n: list.length, per_team_game: list.length / teamGames };
  const withLi = list.filter((a) => typeof a.li === 'number');
  const outs = list.reduce((s, a) => s + a.outs, 0);
  o.outs = outs;
  o.mean_li = mean(withLi.map((a) => a.li));
  const w = withLi.reduce((s, a) => s + a.outs, 0);
  o.mean_li_outs_weighted = w ? withLi.reduce((s, a) => s + a.li * a.outs, 0) / w : NaN;
  const sh = (f, l) => (l.length ? +(100 * l.filter(f).length / l.length).toFixed(1) : NaN);
  o.high_pct = sh((a) => a.li >= HI, withLi); o.mid_pct = sh((a) => a.li >= LO && a.li < HI, withLi); o.low_pct = sh((a) => a.li < LO, withLi);
  o.lead13_7p_pct = sh((a) => a.entryInn >= 7 && a.margin >= 1 && a.margin <= 3, list);
  o.trailing_pct = sh((a) => a.margin < 0, list); o.tied_pct = sh((a) => a.margin === 0, list);
  o.outs_per_app = list.length ? outs / list.length : NaN;
  o.four_outs_pct = sh((a) => a.outs >= 4, list);
  return o;
}

M.all = function (apps0) {
  const apps = apps0.filter((a) => !a.pos);
  const T = b1.teams(apps);
  classify(T);
  const nT = Object.keys(T).length;
  const teamGames = Object.values(T).reduce((s, t) => s + t.apps.filter((a) => a.start).length, 0);
  const relief = [];
  const sum = (arr) => arr.reduce((s, x) => s + x, 0);
  for (const k in T) for (const a of T[k].apps) if (!a.start) { a.rankN = T[k].rank[a.id]; a.useRole = T[k].use[a.id]; relief.push(a); }
  const totalOuts = sum(relief.map((a) => a.outs));
  const grp = (f) => { const m = {}; for (const a of relief) { const k = f(a); if (k === null) continue; (m[k] = m[k] || []).push(a); } return m; };
  const fmt = (m, order) => (order || Object.keys(m).sort()).filter((k) => m[k]).map((k) => Object.assign({ group: k, outs_share_pct: +(100 * sum(m[k].map((a) => a.outs)) / totalOuts).toFixed(1) }, groupStats(m[k], teamGames)));
  const out = {};
  out.teamSeasons = nT; out.teamGames = teamGames; out.relief_entries = relief.length;
  out.all = groupStats(relief, teamGames);
  out.byRank = fmt(grp((a) => (a.rankN < 8 ? String(a.rankN + 1) : '9+')), ['1', '2', '3', '4', '5', '6', '7', '8', '9+']);
  out.byUse = fmt(grp((a) => a.useRole), ['closer', 'setup', 'long', 'middle']);
  out.byEntryInning = fmt(grp((a) => INNS[innBin(a.entryInn)]), INNS);
  out.tie9 = groupStats(relief.filter((a) => a.entryInn >= 9 && a.margin === 0), teamGames);
  out.save9 = groupStats(relief.filter((a) => a.entryInn >= 9 && a.margin >= 1 && a.margin <= 3), teamGames);
  out.firstReliever = groupStats(relief.filter((a) => a.ord === 1), teamGames);
  // the engine only: the day's labels, pickReliever's branches, the arms left idle
  if (relief.some((a) => a.role)) {
    out.byLabel = fmt(grp((a) => a.role || 'none'), ['CL', 'SU', 'MR', 'LR']);
    const withBranch = relief.filter((a) => a.branch);
    out.branches = ['CL', 'SU', 'else'].map((b) => { const l = withBranch.filter((a) => a.branch === b); return Object.assign({ branch: b, share_pct: +(100 * l.length / withBranch.length).toFixed(1) }, groupStats(l, teamGames)); });
    const els = withBranch.filter((a) => a.branch === 'else'), fr = withBranch.filter((a) => a.ord === 1), frElse = fr.filter((a) => a.branch === 'else');
    const pc = (n, d) => (d ? +(100 * n / d).toFixed(1) : NaN);
    out.cause = {
      else_entries: els.length, else_to_first_MR_pct: pc(els.filter((a) => a.firstMR).length, els.length),
      else_by_label_pct: Object.fromEntries(['MR', 'LR', 'SU', 'CL'].map((r) => [r, pc(els.filter((a) => a.role === r).length, els.length)])),
      first_reliever_entries: fr.length, first_reliever_else_pct: pc(frElse.length, fr.length), first_reliever_else_to_MR_LR_pct: pc(frElse.filter((a) => a.role === 'MR' || a.role === 'LR').length, frElse.length),
      high_li_entries_pct: pc(withBranch.filter((a) => a.li >= HI).length, withBranch.length),
      high_li_to_MR_LR_pct: pc(withBranch.filter((a) => a.li >= HI && (a.role === 'MR' || a.role === 'LR')).length, withBranch.filter((a) => a.li >= HI).length),
      high_li_to_MR_LR_with_CL_or_SU_idle_pct: pc(withBranch.filter((a) => a.li >= HI && (a.role === 'MR' || a.role === 'LR') && (a.idleCL || a.idleSU)).length, withBranch.filter((a) => a.li >= HI).length),
      low_li_to_CL_SU_pct: pc(withBranch.filter((a) => a.li < LO && (a.role === 'CL' || a.role === 'SU')).length, withBranch.filter((a) => a.li < LO).length)
    };
  }
  // workload
  const r = b1.ranks(T);
  out.workload = { busiest: r.busiest, busiest_ip_mean: r.busiest_mean, most_games_mean: r.most_g_mean, rank_ip: r.rows.map((x) => +x.ip.toFixed(1)), rank_g: r.rows.map((x) => +x.g.toFixed(1)),
    top3_ip: mean(r.rows.slice(0, 3).map((x) => x.ip)), top3_g: mean(r.rows.slice(0, 3).map((x) => x.g)), relievers_used: r.relievers_used };
  const rs = b1.rest(T).rows.slice(0, 3); // the top three's rest (fix (e): the workload beside innings and games)
  out.workload.b2b_top3_pct = mean(rs.map((x) => x.b2b_pct)); out.workload.three_in_four_top3_pct = mean(rs.map((x) => x.three_in_four_pct));
  return out;
};

// The headline numbers one point is judged on.
M.headline = function (o) {
  const g = (arr, k) => (arr.find((x) => x.group === k) || {});
  const t = (x, d) => +x.toFixed(d === undefined ? 2 : d);
  return {
    li_rank1: t(g(o.byRank, '1').mean_li), li_rank2: t(g(o.byRank, '2').mean_li), li_rank3: t(g(o.byRank, '3').mean_li),
    lead13_7p_rank1: g(o.byRank, '1').lead13_7p_pct, four_outs_rank1: g(o.byRank, '1').four_outs_pct, high_pct_rank1: g(o.byRank, '1').high_pct,
    li_all: t(o.all.mean_li), four_outs_all: o.all.four_outs_pct, lead13_7p_all: o.all.lead13_7p_pct, outs_per_app: t(o.all.outs_per_app),
    closer_save9_share_pct: o.save9 ? t(o.save9.per_team_game, 3) : null,
    busiest_ip: t(o.workload.busiest_ip_mean, 1), busiest_range: o.workload.busiest.map((x) => x.ip).join('/'), most_games: t(o.workload.most_games_mean, 1),
    top3_ip: t(o.workload.top3_ip, 1), top3_g: t(o.workload.top3_g, 1), b2b_top3: t(o.workload.b2b_top3_pct, 1), three4_top3: t(o.workload.three_in_four_top3_pct, 1)
  };
};

module.exports = M;
