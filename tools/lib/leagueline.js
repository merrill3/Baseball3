// The league line for the drift guard (R2.3x; docs/overhaul/phase2-r23.md section 2, "The drift guard"): one season's whole
// league in numbers, for tools/seasontest.js --json and tools/driftcheck.js. Reads the season; changes nothing in play.
//   watch(B3) -> w     wraps B3.box.build to split pitching into starts and relief (as tools/eraspread.js does); call before
//                      B3.season.sim, then w.stop() after it
//   line(B3, L, S, w, ms, bytes) -> { id: number }   the league line (ids below), every seasonreal row as 'real.<league> <measure>'
// Ids (Claude's defaults, R2.3x): per team-game where marked "a game"; percents 0-100; ERA spread over qualified starters
// (10+ starts and at least half their games starts, tools/eraspread.js's definition).
'use strict';

function watch(B3) {
  const w = { sOuts: 0, rOuts: 0, starts: 0, sP: 0 };
  const build = B3.box.build;
  B3.box.build = function (g) {
    const b = build(g);
    for (const t of b.teams) for (const p of t.pitching) {
      if (p.GS) { w.sOuts += p.outs; w.starts++; w.sP += p.P; } else w.rOuts += p.outs;
    }
    return b;
  };
  w.stop = () => { B3.box.build = build; };
  return w;
}

const mean = (xs) => xs.reduce((a, b) => a + b, 0) / xs.length;
const sd = (xs) => { const m = mean(xs); return Math.sqrt(xs.reduce((a, b) => a + (b - m) * (b - m), 0) / (xs.length - 1)); };

function line(B3, L, S, w, ms, bytes) {
  const C = B3.stats.constants(L, S), b = C.bat, p = C.pit;
  const g = Object.keys(S.results).length * 2; // team-games
  let E = 0;
  for (const id in S.fld) for (const pos in S.fld[id]) E += S.fld[id][pos].E || 0;
  const hit = B3.stats.players(L, S, 'bat', C), pit = B3.stats.players(L, S, 'pit', C);
  const qs = pit.filter((r) => r.qualified && r.line.GS >= 10 && 2 * r.line.GS >= r.line.G);
  const qp = pit.filter((r) => r.qualified);
  const hr = hit.map((r) => r.line.HR).sort((x, y) => y - x);
  const out = {
    'league.runs': b.R / g, 'league.avg': b.H / b.AB, 'league.obp': C.OBP, 'league.slg': C.SLG,
    'league.k_pct': 100 * b.K / b.PA, 'league.bb_pct': 100 * b.BB / b.PA, 'league.hbp_pct': 100 * b.HBP / b.PA,
    'league.hr': b.HR / g, 'league.doubles': b['2B'] / g, 'league.triples': b['3B'] / g,
    'league.sb': b.SB / g, 'league.cs': b.CS / g, 'league.errors': E / g,
    'league.era': C.ERA, 'league.era_sd_starters': qs.length > 1 ? sd(qs.map((r) => r.rate.ERA)) : NaN,
    'league.era_sd_qualified': qp.length > 1 ? sd(qp.map((r) => r.rate.ERA)) : NaN,
    'league.pitches': p.P / g, 'league.pitches_per_pa': p.P / p.BF
  };
  if (w && w.starts) {
    out['league.starter_ip_per_start'] = w.sOuts / 3 / w.starts;
    out['league.starter_ip_share'] = 100 * w.sOuts / (w.sOuts + w.rOuts);
    out['league.starter_pitches_per_start'] = w.sP / w.starts;
  }
  for (let i = 0; i < 5; i++) out['league.hr_leader_' + (i + 1)] = hr[i];
  out['league.slg600'] = hit.filter((r) => r.qualified && r.rate.SLG >= 0.5995).length;
  out['league.seconds'] = ms / 1000;
  out['league.save_mb'] = bytes / 1e6;
  for (const r of require('./seasonreal').rows(B3, L, S)) out['real.' + r.league + ' ' + r.measure] = r.value;
  for (const k in out) if (!Number.isFinite(out[k])) out[k] = null;
  return out;
}

module.exports = { watch, line };
