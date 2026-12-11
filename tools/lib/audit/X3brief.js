// X3's gates (fixed before the run; the thresholds are X3.js's PRE), the JSON and the brief.
// build(o, data, report) writes both; node tools/lib/audit/X3brief.js CACHE rebuilds them from CACHE/X3-raw.json without rerunning.
'use strict';
const fs = require('fs');
const path = require('path');

const fin = Number.isFinite;
const f2 = (x) => (fin(x) ? x.toFixed(2) : 'n/a'), f1 = (x) => (fin(x) ? x.toFixed(1) : 'n/a'), f3 = (x) => (fin(x) ? x.toFixed(3) : 'n/a'), r0 = (x) => Math.round(x).toLocaleString('en-US');
const sig = (x) => (fin(x) ? Number(x.toPrecision(5)) : null);
const ci2 = (c, f) => '[' + f(c[0]) + ', ' + f(c[1]) + ']';

function gates(data) {
  const { PRE, R } = data, G = [];
  const meets = (e) => e.ci[0] > 1 || e.ci[1] < 1 ? Math.abs(e.est - 1) >= 0.05 : false;
  // G-VAA
  { const rows = [];
    for (const g of ['FF_up', 'SI_down']) {
      const c25 = R[2025].vaa[g].cells[R[2025].vaa[g].hyp], c26 = R[2026].vaa[g].cells[R[2026].vaa[g].hyp];
      const m25 = meets(c25.lift_whiff), same = Math.sign(c25.lift_whiff.est - 1) === Math.sign(c26.lift_whiff.est - 1);
      rows.push({ g, c25, c26, meets25: m25, same, floor: c25.swings >= PRE.lift_floor_swings && c26.swings >= PRE.lift_floor_swings, pass: m25 && same });
    }
    const pass = rows.some((r) => r.pass);
    const lead = rows.find((r) => r.pass) || rows[0];
    G.push({ id: 'G-VAA', question: 'Does the pitch approach angle x the batter attack angle make a real interaction on four-seamers up and sinkers down?', rule: PRE.vaa.pass + ' (' + PRE.lift_rule + '; primary ' + PRE.vaa.primary + '; each cell 300+ swings)',
      value: sig(lead.c25.lift_whiff.est), ci: [sig(lead.c25.lift_whiff.ci[0]), sig(lead.c25.lift_whiff.ci[1])], n: lead.c25.swings, season: 2025, verdict: pass ? 'pass' : rows.every((r) => r.floor) ? 'fail' : 'inconclusive',
      replicated: pass ? true : null, consequence: 'pass: Gate 3 reads the approach angle against the swing path (a lift on whiffs of that size) and the pitch-type guardrail uses the table; fail: no swing-plane term in Phase 2', detail: rows.map((r) => ({ cell: r.g, lift_2025: sig(r.c25.lift_whiff.est), ci_2025: r.c25.lift_whiff.ci.map(sig), n_swings_2025: r.c25.swings, lift_2026: sig(r.c26.lift_whiff.est), ci_2026: r.c26.lift_whiff.ci.map(sig), n_swings_2026: r.c26.swings, meets_rule_2025: r.meets25, same_sign_2026: r.same, floor_ok: r.floor })) });
  }
  // G-PLAT
  { const rows = R[2025].plat.types.map((t, i) => { const u = R[2026].plat.types[i]; const m25 = meets(t.lift_opp), same = Math.sign(t.lift_opp.est - 1) === Math.sign(u.lift_opp.est - 1);
      return { type: t.type, t, u, meets25: m25, same, floor: Math.min(t.swings_same, t.swings_opp, u.swings_same, u.swings_opp) >= PRE.lift_floor_swings, pass: m25 && same }; });
    const passing = rows.filter((r) => r.pass), lead = passing.sort((a, b) => Math.abs(b.t.lift_opp.est - 1) - Math.abs(a.t.lift_opp.est - 1))[0] || rows.filter((r) => r.floor).sort((a, b) => Math.abs(b.t.lift_opp.est - 1) - Math.abs(a.t.lift_opp.est - 1))[0] || rows[0];
    G.push({ id: 'G-PLAT', question: 'Does the platoon split differ by pitch type beyond one constant (a real interaction)?', rule: PRE.plat.pass + ' (' + PRE.lift_rule + '; ' + PRE.plat.primary + '; each cell 300+ swings)',
      value: sig(lead.t.lift_opp.est), ci: [sig(lead.t.lift_opp.ci[0]), sig(lead.t.lift_opp.ci[1])], n: lead.t.swings_opp, season: 2025, verdict: passing.length ? 'pass' : rows.every((r) => r.floor || !r.meets25) ? 'fail' : 'inconclusive',
      replicated: passing.length ? true : null, consequence: 'pass: the platoon split is built from break plane and arm slot by pitch type; fail: a constant platoon term stays', n_types_pass: passing.length,
      detail: rows.map((r) => ({ type: r.type, lift_2025: sig(r.t.lift_opp.est), ci_2025: r.t.lift_opp.ci.map(sig), n_swings_2025: r.t.swings_opp, lift_2026: sig(r.u.lift_opp.est), n_swings_2026: r.u.swings_opp, meets_rule_2025: r.meets25, same_sign_2026: r.same, floor_ok: r.floor })) });
  }
  // G-AIR
  { const [lo, hi] = PRE.air.interval, ok = (y) => { const m = R[y].air.coors.m; return m.est >= lo && m.est <= hi && m.ci[1] < 1; }, floor = (y) => R[y].air.coors.n_pairs >= PRE.air.floor_pairs;
    const pass = ok(2025) && ok(2026), m = R[2025].air.coors.m;
    G.push({ id: 'G-AIR', question: 'Does Coors Field dampen pitch movement by the air-density ratio (Magnus proportional to density)?', rule: PRE.air.pass + '; the physics interval is ' + lo + '-' + hi + ' around the density ratio ' + PRE.air.ratio + '; each season 30+ pitcher-type pairs',
      value: sig(m.est), ci: m.ci.map(sig), n: R[2025].air.coors.n_pitches, season: 2025, verdict: !floor(2025) || !floor(2026) ? 'inconclusive' : pass ? 'pass' : 'fail', replicated: pass ? true : floor(2026) ? false : null,
      consequence: 'pass: use air density on pitch movement (Magnus scaled by BALL.air); fail: batted balls only', detail: [2025, 2026].map((y) => ({ season: y, ratio: sig(R[y].air.coors.m.est), ci: R[y].air.coors.m.ci.map(sig), n_pairs: R[y].air.coors.n_pairs, n_pitches: R[y].air.coors.n_pitches, inside_interval: R[y].air.coors.m.est >= lo && R[y].air.coors.m.est <= hi, ci_excludes_1: R[y].air.coors.m.ci[1] < 1 })) });
  }
  // G-STRETCH
  { const S = PRE.stretch, ms = [
      { id: 'FF speed, runners on minus bases empty, mph (pitch-count adjusted)', thr: S.speed_mph, get: (y) => R[y].stretch.velo.all.speed_adj, n: (y) => R[y].stretch.velo.all.n_pitchers },
      { id: 'FF extension, runners on minus bases empty, ft (pitch-count adjusted)', thr: S.ext_ft, get: (y) => R[y].stretch.velo.all.ext_adj, n: (y) => R[y].stretch.velo.all.n_pitchers },
      { id: 'fastball share by count, runners on minus bases empty, points', thr: S.share_pts, get: (y) => R[y].stretch.share.all.any_on, n: (y) => R[y].stretch.share.all.n_pitchers },
      { id: 'fastball share by count, fast runner alone on first minus bases empty, points', thr: S.share_pts, get: (y) => R[y].stretch.share.all.fast_first, n: (y) => R[y].stretch.share.all.n_pitchers, nP: (y) => R[y].stretch.share.all.pitches_fast_first }].map((m) => {
      const a = m.get(2025), b = m.get(2026), floor = m.n(2025) >= S.floor_pitchers && m.n(2026) >= S.floor_pitchers && (!m.nP || (m.nP(2025) >= S.floor_fast_pitches && m.nP(2026) >= S.floor_fast_pitches));
      return Object.assign(m, { a, b, floor, pass: Math.abs(a.est) >= m.thr && (a.ci[0] > 0 || a.ci[1] < 0) && Math.abs(b.est) >= m.thr && Math.sign(a.est) === Math.sign(b.est) }); });
    const passing = ms.filter((m) => m.pass), lead = passing[0] || ms[0];
    G.push({ id: 'G-STRETCH', question: 'Does pitching from the stretch (or with a fast runner on first) change velocity, extension or the fastball share enough for a hook?', rule: S.pass + '; thresholds ' + S.speed_mph + ' mph, ' + S.ext_ft + ' ft, ' + S.share_pts + ' points; 100+ pitchers a season, 3,000+ pitches with a fast runner on first',
      value: sig(lead.a.est), ci: lead.a.ci.map(sig), n: lead.n(2025), season: 2025, verdict: passing.length ? 'pass' : ms.every((m) => m.floor) ? 'fail' : 'inconclusive', replicated: passing.length ? true : null,
      consequence: 'pass: a light hook on the changed measure at its measured size (here the fastball share, which post hoc sits in scoring position, not in the stretch; velocity and extension below their thresholds; the fast-runner share does not replicate); fail: skip', detail: ms.map((m) => ({ measure: m.id, threshold: m.thr, change_2025: sig(m.a.est), ci_2025: m.a.ci.map(sig), change_2026: sig(m.b.est), ci_2026: m.b.ci.map(sig), n_pitchers_2025: m.n(2025), floor_ok: m.floor, meets: m.pass })) });
  }
  return G;
}

function build(o, data, report) {
  const { PRE, R } = data, G = gates(data);
  const T = require('./X3brief2');
  return T.write(o, data, G, report, { f1, f2, f3, r0, sig, ci2 });
}

if (require.main === module) {
  const dir = process.argv[2], raw = JSON.parse(fs.readFileSync(path.join(dir, 'X3-raw.json'), 'utf8'));
  build({ cache: dir, commit: process.argv[3] || 'unknown', argv: [], t0: Date.now() }, Object.assign(raw, { seed: raw.PRE ? require('./X3').SEED : 0, reps: 1000, runtime: raw.runtime || 0 }), require('./report'));
}
module.exports = { build, gates };
