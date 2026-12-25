// The batter ladders (ratings overhaul R2.2a; docs/overhaul/phase2-r22.md section 2): the measuring tool every later R2.2 packet
// fits against, the batter side of tools/pitchladder.js. Plays seeded regular seasons through A5's engine cache
// (tools/lib/audit/engine.js exportSeasons, into a scratch folder) with a hook that fills the MLB-named columns the engine can
// supply, then reads them with the briefs' own code (B1's values, B2's squared-up, B3's effort / across / two-strike, B4's
// tendencies), so every number here is what B1-B4 would print for the engine today. Each row stands beside its MLB target from
// tools/lib/audit/ledger.json (a few from out/B1.json, B2.json, B4.json, marked) with its n and a pass or miss. Columns the
// engine doesn't have print "not built". Reads only: no core file changes (B3.pitch.resolve is wrapped in loadCore()'s sandbox).
// Usage: node tools/batladder.js [--games=4860] [--seed=1] [--links=on|off|both] [--json[=FILE]] [--keep=DIR] [--cache=DIR]
//        node tools/batladder.js --mlb=CACHE   (R2.3b) writes MLB's side of the Vision and Discipline rows, tools/lib/audit/r23b-targets.json,
//            from an MLB audit cache with its tables built (node tools/audit.js run tables --cache=CACHE); plays nothing
//   --games  regular-season games (default two seasons, as B3 pooled two); whole seasons are played (rounded up), each a new
//            league from seed S, S+1, ... (engine.js seedOf), each batter-season a row of its own
//   --links  off: GEN.hitLinks zeroed inside the sandbox only (E2's "links off"); both: plays the links-off league too and adds
//            its rows (zone contact x bat speed, the across-hitter slopes) beside the main ones
//   --keep   keeps the scratch cache in DIR (default: a temporary folder, removed after); --cache=DIR reads a kept one, no play
//   --json   writes the table as JSON (to FILE, or to stdout in place of the text table)
// The engine's MLB-named columns (Claude's defaults, R2.2a; each row that uses one says so):
//   attack_angle  the engine's swing plane, SWING.hit.at + pathLA x the hitter's Swing Path ("engine plane": one per hitter)
//   intercept_ball_minus_batter_pos_y_inches  contact depth: MLB's median depth (29.2 in, L1.timing.depth_mean) less the swing's
//                 timing (ms, early below 0) x the pitch's plate speed (release x SWING.plateShare, in a ms); so the league's
//                 level is MLB's by construction and the rows measure the spread across and within hitters
//   delta_run_exp each pitch scored with MLB 2025's mean delta_run_exp by count and result (tools/lib/audit/r21f-targets.json
//                 rv, R2.1f's table), so the swing/take value and the runs per 600 PA read on MLB's scale
//   woba_value    balls in play: FanGraphs' weights (E2's), 0 for outs and errors
//   miss distance, attack-angle spread, tilt, attack direction and the lateral contact point stay blank (not built)
// Rows marked info (R2.2c's hidden timing draw) report a size and aren't counted.
// Pass rules (Claude's defaults, pitchladder.js's): percentile ladders, the engine's median inside MLB's 25-75 and its 5-95 width
// 0.5-1.5x MLB's; tier ladders (10/30/70/90), the engine's 30-70 middle inside MLB's 10-90 and its 10-90 width 0.5-1.5x; a target
// with an interval, the engine's estimate inside it; a single number, within 25%.
'use strict';
const fs = require('fs');
const os = require('os');
const path = require('path');
const S = require('./lib/stats');
const engine = require('./lib/audit/engine');
const T = require('./lib/audit/tables');
const cache = require('./lib/audit/cache');
const B1 = require('./lib/audit/B1');
const B2 = require('./lib/audit/B2');
const B3a = require('./lib/audit/B3');
const B4 = require('./lib/audit/B4');
const FAM = require('./lib/audit/families');
const { loadCore } = require('./lib/load');

const AUDIT = path.join(__dirname, 'lib', 'audit');
const LEDGER = JSON.parse(fs.readFileSync(path.join(AUDIT, 'ledger.json'), 'utf8'));
const OUT = (k) => JSON.parse(fs.readFileSync(path.join(AUDIT, 'out', k + '.json'), 'utf8'));
const RV = JSON.parse(fs.readFileSync(path.join(AUDIT, 'r21f-targets.json'), 'utf8')).rv['2025'];
const SEASON = 2430, DEPTH0 = 29.2, MPH_IN_MS = 17.6 / 1000, SEED = 20261212;
const WOBA = { '1B': 0.884, '2B': 1.261, '3B': 1.601, HR: 2.072 };
const NB = 'not built';
// R2.2d2 (the architect's review of R2.2d, state.md 176): MLB's mean exit speed by Statcast type and by launch-angle band, every ball
// in play, Statcast 2024-2026 (the architect's cache), the over-50 share and the 90th-percentile launch angle (MLB 2024).
const LA_BANDS = [[-Infinity, 10], [10, 25], [25, 50], [50, Infinity]];
const EV_TYPE = [['ground_ball', 'ground balls', 84.9], ['line_drive', 'line drives', 93.8], ['fly_ball', 'fly balls', 92.1], ['popup', 'pop-ups', 76.9]];
const EV_LA = [['under 10', 86.5], ['10-25', 93.4], ['25-50', 90.0], ['over 50', 82.0]];
const SHARE_TYPE = [43.8, 22.0, 23.8, 10.4], OVER50 = 10.4, LA_P90 = 51;
const fin = Number.isFinite;
const r2 = (x) => (fin(x) ? Math.round(x * 100) / 100 : null), r3 = (x) => (fin(x) ? Math.round(x * 1000) / 1000 : null);

function args() {
  const a = process.argv.slice(2);
  const opt = (k, d) => { const x = a.find((s) => s === '--' + k || s.startsWith('--' + k + '=')); return x === undefined ? d : x.includes('=') ? x.slice(k.length + 3) : true; };
  const links = opt('links', 'on');
  if (!['on', 'off', 'both'].includes(links)) throw new Error('batladder: --links is on, off or both');
  return { games: parseInt(opt('games', '4860'), 10), seed: opt('seed', '1'), links, json: opt('json', null), keep: opt('keep', null), cache: opt('cache', null), mlb: opt('mlb', null) };
}

// ---- playing: A5's export with the hook ----
// The hook wraps B3.pitch.resolve (every pitch, in order, as game.js calls it once a pitch) to keep the batter, the swing's plane
// and its contact depth, and returns ctx.extra, which fills the cache row of the matching pitch event (checked by batter id).
function hook(linksOff, bad) {
  return (B3) => {
    if (linksOff) B3.players.GEN.hitLinks = {};
    let buf = [], at = 0;
    const res = B3.pitch.resolve;
    B3.pitch.resolve = function (g, pitch, swing) {
      const out = res.apply(this, arguments), Sw = B3.tune.SWING;
      const side = g.teams[g.half], id = side.lineup[side.spot], b = side.inp[id];
      const rec = { b: id, hx: pitch.hx, vz: pitch.vz };
      if (swing.swing) {
        rec.plane = Sw.hit.at + Sw.pathLA * (b.bat.swingPath || 0);
        rec.depth = DEPTH0 - swing.timing * pitch.speed * Sw.plateShare * MPH_IN_MS;
      }
      buf.push(rec);
      return out;
    };
    const sim = B3.game.sim;
    B3.game.sim = function () { buf = []; at = 0; return sim.apply(this, arguments); };
    return (e, r, pa) => {
      const rec = buf[at++], x = {};
      if (!rec || rec.b !== e.b) { bad.align++; return x; }
      const res = e.r !== 'X' ? e.r : pa && ['1B', '2B', '3B', 'HR', 'E'].includes(pa.res) ? pa.res : 'O';
      const v = RV[e.c] && RV[e.c][res];
      if (fin(v)) x.delta_run_exp = v; else bad.rv++;
      if (e.r === 'X') x.woba_value = WOBA[res] || 0;
      // R2.3b: the pitch's break as thrown, Savant's pfx (feet, the catcher's view), so the cache's ivb / hb follow (families.js)
      if (fin(rec.hx) && fin(rec.vz)) { x.pfx_x = rec.hx / 12; x.pfx_z = rec.vz / 12; }
      if (rec.plane !== undefined) { x.attack_angle = Math.round(rec.plane * 100) / 100; x.intercept_ball_minus_batter_pos_y_inches = Math.round(rec.depth * 100) / 100; }
      return x;
    };
  };
}

async function play(o, dir, linksOff) {
  const bad = { align: 0, rv: 0 }, seasons = Math.max(1, Math.ceil(o.games / SEASON));
  const say = (s) => process.stderr.write(s + '\n');
  engine.exportSeasons({ seasons, seed: o.seed, out: dir, say, hook: hook(linksOff, bad) });
  await T.build(dir, { say });
  if (bad.align || bad.rv) say('batladder: ' + bad.align + ' pitches unmatched, ' + bad.rv + ' without a run value');
  return bad;
}

// ---- reading: the briefs' code on the engine's cache ----
async function measure(dir) {
  const tab = T.load(dir), ys = Object.keys(tab.seasons).sort(), rng = loadCore().rng.create(SEED);
  const V1 = B1.values(tab), b1 = ys.flatMap((y) => Object.values(V1[y]).map((e) => e.all));
  // B2: squared-up as Savant counts it, and the G-SQ residual on the engine's columns
  const St = {}; for (const y of ys) St[y] = await B2.season(dir, +y, null, loadCore().tune.SWING.plateShare);
  const V2 = B2.rows(tab, St);
  // B3: effort and two strikes on the pooled swings (batter ids re-keyed per season, as B3's run does), across on the tables
  const D = { y: ys.join('+'), sw: [], pas: [], bat: {} };
  for (const y of ys) {
    const d = await B3a.season(dir, y), off = (+y - 2000) * 1e6;
    for (const s of d.sw) { s.b += off; D.sw.push(s); } for (const p of d.pas) { p.b += off; D.pas.push(p); } for (const b in d.bat) D.bat[+b + off] = d.bat[b];
  }
  D.q = (b) => D.bat[b] && D.bat[b].n >= 300;
  const E3 = { eff: B3a.effort(D, rng), ts: B3a.twoStrike(D, rng), acr: B3a.across(tab, ys, rng) };
  // B4: tendencies
  const X4 = await B4.collect(dir), V4 = B4.values(tab, X4, dir);
  const bctl = {}, BC = require('./lib/load').loadCore(); // R2.2f: each hitter's Bat Control (the display rollup, B3.ratings.batControl)
  const speed = {}; // the engine's sprint stand-in: each hitter's Speed rating (players-YYYY.json)
  for (const y of ys) { const f = path.join(dir, 'players-' + y + '.json'); if (!fs.existsSync(f)) continue; const P = JSON.parse(fs.readFileSync(f, 'utf8')).players; speed[y] = {}; bctl[y] = {}; for (const id in P) { speed[y][id.replace(/^p/, '')] = P[id].ratings ? P[id].ratings.speed : NaN; bctl[y][id.replace(/^p/, '')] = P[id].ratings ? BC.ratings.batControl({ ratings: P[id].ratings }) : NaN; } }
  // R2.2d2: the league's balls in play, exit speed by batted-ball type and by launch-angle band, and the launch angle's top
  const lg = { bands: LA_BANDS.map(() => ({ n: 0, ev: 0 })), types: {}, la: [] };
  await cache.each(dir, (r) => {
    if (r.inplay !== 1 || !fin(r.launch_speed) || !fin(r.launch_angle)) return;
    const b = lg.bands[LA_BANDS.findIndex((x) => r.launch_angle >= x[0] && r.launch_angle < x[1])]; b.n++; b.ev += r.launch_speed;
    const t = lg.types[r.bb_type] = lg.types[r.bb_type] || { n: 0, ev: 0 }; t.n++; t.ev += r.launch_speed;
    lg.la.push(r.launch_angle);
  }, { cols: ['inplay', 'launch_speed', 'launch_angle', 'bb_type'] });
  // R2.2e (the architect's R2.2s tails, state.md 182): squared-up inside fair balls alone, and fouls' squared-up share (Savant's rule's
  // exit-speed test applied to fouls), per batter-season on B2's competitive swings (bat speed at or above the batter's season 10th
  // percentile, or exit speed 90+ with bat speed 60+); plate speed = release x SWING.plateShare.
  const share = loadCore().tune.SWING.plateShare, cs = [], bsH = {};
  const pa = {}; // R2.2e: walks and strikeouts per batter-season (G-AGG's guard: Session 33 stopped aggLean when the walks spread past MLB's)
  await cache.each(dir, (r) => {
    if (r.events) { const e = (pa[r.game_date.slice(0, 4) + ':' + r.batter] = pa[r.game_date.slice(0, 4) + ':' + r.batter] || { pa: 0, bb: 0, k: 0 }); e.pa++;
      if (r.events === 'walk') e.bb++; else if (r.events === 'strikeout') e.k++; }
    if (r.swing !== 1 || r.bunt || !fin(r.bat_speed)) return;
    const k = r.game_date.slice(0, 4) + ':' + r.batter; (bsH[k] = bsH[k] || []).push(r.bat_speed);
    if (r.contact === 1 && fin(r.launch_speed) && fin(r.release_speed)) cs.push([k, r.bat_speed, r.launch_speed, r.release_speed, r.inplay === 1 ? 1 : 0]);
  }, { cols: ['game_date', 'batter', 'swing', 'bunt', 'bat_speed', 'contact', 'inplay', 'launch_speed', 'release_speed', 'events'] });
  const p10 = {}; for (const k in bsH) p10[k] = S.quantiles(bsH[k], [10])[10];
  const fair = {}, lgF = { ip: 0, sqIp: 0, fo: 0, sqFo: 0 };
  for (const [k, bs, ev, rel, ip] of cs) {
    if (!(bs >= p10[k] || (ev >= 90 && bs >= 60))) continue;
    const sq = ev >= 0.8 * (1.23 * bs + 0.23 * rel * share) ? 1 : 0, e = (fair[k] = fair[k] || { ip: 0, sqIp: 0, fo: 0, sqFo: 0 });
    for (const a of [e, lgF]) { if (ip) { a.ip++; a.sqIp += sq; } else { a.fo++; a.sqFo += sq; } }
  }
  const fam = await FAM.values(dir, tab); // R2.3b: the Vision and Discipline families
  return { ys, tab, V1, b1, V2, St, E3, V4, speed, bctl, rng, lg, fair, lgF, pa, fam };
}

// ---- targets and rows ----
const target = (id) => { const t = LEDGER.targets.find((x) => x.id === id); if (!t) throw new Error('batladder: no ledger target ' + id); return t; };
const pctOf = (t) => (typeof t.value === 'string' ? JSON.parse(t.value) : t.value);
const fmtP = (p, ks) => (ks || [5, 25, 50, 75, 95]).map((k) => r2(p[k])).join(' / ');
function pctRow(id, stat, xs, P, n) {
  const row = { id, stat, mlb: fmtP(P), mlb_n: n, n: xs.length };
  if (xs.length < 5) return Object.assign(row, { engine: 'too few', verdict: 'miss' });
  const E = S.quantiles(xs), w = (E[95] - E[5]) / (P[95] - P[5]);
  return Object.assign(row, { engine: fmtP(E) + '  (width ' + r2(w) + 'x)', verdict: E[50] >= P[25] && E[50] <= P[75] && w >= 0.5 && w <= 1.5 ? 'pass' : 'miss' });
}
const ladder = (id, stat, xs, note) => { const t = target(id); return Object.assign(pctRow(id, stat + (note ? ' [' + note + ']' : ''), xs, pctOf(t), t.n)); };
function tierRow(id, stat, xs, note) {
  const t = target(id), P = pctOf(t), K = [10, 30, 70, 90], row = { id, stat: stat + (note ? ' [' + note + ']' : ''), mlb: fmtP(P, K), mlb_n: t.n, n: xs.length };
  if (xs.length < 5) return Object.assign(row, { engine: 'too few', verdict: 'miss' });
  const E = S.quantiles(xs, K), w = (E[90] - E[10]) / (P[90] - P[10]);
  return Object.assign(row, { engine: fmtP(E, K) + '  (width ' + r2(w) + 'x)', verdict: E[30] >= P[10] && E[70] <= P[90] && w >= 0.5 && w <= 1.5 ? 'pass' : 'miss' });
}
function ciRow(id, stat, est, v, ci, mlbN) {
  const mlb = r3(v) + ' [' + r3(ci[0]) + ', ' + r3(ci[1]) + ']';
  if (!est || !fin(est.b)) return { id, stat, mlb, mlb_n: mlbN, engine: 'too few', n: est ? est.n || 0 : 0, verdict: 'miss' };
  return { id, stat, mlb, mlb_n: mlbN, engine: est.ci ? r3(est.b) + ' [' + r3(est.ci[0]) + ', ' + r3(est.ci[1]) + ']' : String(r3(est.b)), n: est.n, verdict: est.b >= ci[0] && est.b <= ci[1] ? 'pass' : 'miss' };
}
// A knob target: {"per", "value", "ci", "n"} as JSON, though a few ledger strings are cut short with an ellipsis, so read by pattern.
function knobOf(id) {
  const t = target(id), s = String(t.value), g = (re) => { const m = re.exec(s); return m ? m[1] : null; };
  const ci = /"ci":\[(-?[\d.]+),(-?[\d.]+)/.exec(s);
  return { per: g(/"per":"([^"]*)"/), value: +g(/"value":(-?[\d.]+)/), ci: ci ? [+ci[1], +ci[2]] : null, n: +g(/"n":(\d+)[,}]/) || t.n || null };
}
const knob = (id, stat, est) => { const t = knobOf(id); if (!t.ci) throw new Error('batladder: no interval in ' + id); return ciRow(id, stat + ' (per ' + t.per + ')', est, t.value, t.ci, t.n); };
const nbRow = (id, stat, mlb, why) => ({ id, stat, mlb: mlb || '', n: 0, engine: NB + (why ? ' (' + why + ')' : ''), verdict: NB });
const col = (rows, k) => rows.map((e) => e[k]).filter(fin);
function bootR(a, b, rng, sb) {
  const f = (ix) => { const r = S.corr(ix.map((i) => a[i]), ix.map((i) => b[i])); return sb ? S.spearmanBrown(r) : r; };
  const bt = S.bootstrap(a.length, f, rng, { reps: 1000 }); return { b: bt.est, ci: bt.ci, n: a.length };
}
const pairs = (rows, x, y) => { const R = rows.filter((e) => fin(e[x]) && fin(e[y])); return [R.map((e) => e[x]), R.map((e) => e[y])]; };

// G-SQ's residual on the engine's columns: B2's model less what the engine has no column for (miss distance, the attack angle's
// spread and ideal share: the engine's plane is one number per hitter). Split-half SB per season (B2's reliability), and the
// worth of +-1 SD of the residual in the same season's run value (the engine's seasons are new leagues: no next season).
const SQ_XS = ['bat_speed', 'zone_contact', 'vwe_sd', 'timing_sd', 'depth_mean'];
function gsq(V2, ys, rng) {
  const halves = ys.map((y) => { const sel = (f) => Object.fromEntries(Object.entries(V2[y]).map(([id, e]) => [id, f(e)]));
    return B2.pairR(B2.resid(sel((e) => e.h[0]), SQ_XS), B2.resid(sel((e) => e.h[1]), SQ_XS), rng, true); }).filter(Boolean);
  const sb = halves.length ? { b: S.mean(halves.map((h) => h.r)), ci: [Math.min(...halves.map((h) => h.ci[0])), Math.max(...halves.map((h) => h.ci[1]))], n: halves.reduce((t, h) => t + h.n, 0) } : null;
  const W = [];
  for (const y of ys) {
    const R = V2[y], res = B2.resid(Object.fromEntries(Object.entries(R).map(([id, e]) => [id, e.all])), SQ_XS), ids = [...res.keys()].filter((id) => fin(R[id].all.rv));
    if (ids.length < 30) continue;
    const z = (a) => { const m = S.mean(a), s = S.sd(a); return a.map((x) => (x - m) / s); };
    const rz = z(ids.map((id) => res.get(id))), C = SQ_XS.map((k) => z(ids.map((id) => R[id].all[k]))), rv = ids.map((id) => R[id].all.rv);
    W.push({ b: S.olsFit(rv, ids.map((_, i) => [...C.map((c) => c[i]), rz[i]])).b[SQ_XS.length + 1] * 600, n: ids.length });
  }
  const worth = W.length ? { b: W.reduce((t, w) => t + w.b * w.n, 0) / W.reduce((t, w) => t + w.n, 0), n: W.reduce((t, w) => t + w.n, 0) } : null;
  return { sb, worth, halves };
}

// Swing Path's worth (B4-SWPATH's C1): runs per 600 PA per SD of mean launch angle within the middle bat-speed tercile and the middle
// sprint tercile (the engine's Speed rating), B4's slope (OLS of runs per 600 PA on the season's own z of mean LA), pooled seasons.
function swpath(V4, speed, rng) {
  const rows = [];
  for (const y of Object.keys(V4).sort()) {
    const R = Object.values(V4[y]).filter((e) => fin(e.la) && fin(e.bat_speed) && fin(e.runs600) && fin(e.woba_con)), lm = S.mean(R.map((e) => e.la)), ls = S.sd(R.map((e) => e.la));
    const sp = (e) => (speed[y] ? speed[y][e.id] : NaN), q = (xs) => S.quantiles(xs, [100 / 3, 200 / 3]), mid = (x, c) => x > c[100 / 3] && x <= c[200 / 3];
    const bq = q(R.map((e) => e.bat_speed)), sr = R.filter((e) => fin(sp(e))), sq = sr.length ? q(sr.map(sp)) : null;
    for (const e of R) rows.push({ id: y + ':' + e.id, z: (e.la - lm) / ls, r: e.runs600, bm: mid(e.bat_speed, bq), sm: sq && fin(sp(e)) ? mid(sp(e), sq) : false });
  }
  const slope = (R) => { if (R.length < 30) return null; const f = (ix) => S.olsFit(ix.map((i) => R[i].r), ix.map((i) => [R[i].z])).b[1], bt = S.bootstrap(R.length, f, rng, { reps: 1000 }); return { b: bt.est, ci: bt.ci, n: R.length }; };
  return { bat: slope(rows.filter((r) => r.bm)), sprint: slope(rows.filter((r) => r.sm)), n: rows.length };
}

function ladders(M, MO) {
  const out = [], sec = (t) => out.push({ section: t }), rng = M.rng, b1 = M.b1, B1J = OUT('B1').metrics, B2J = OUT('B2'), B4J = OUT('B4');
  const plane = 'engine plane: SWING.hit.at + pathLA x Swing Path, one per hitter', depth = 'engine depth: 29.2 in less timing ms x plate speed';
  sec('B1: the batter ladders (batter-seasons, B1\'s filter: 250+ PA or 300+ competitive swings)');
  out.push(ladder('L1.contact.zone_contact', 'zone contact, %', col(b1, 'zone_contact')));
  out.push(ladder('L1.contact.whiff', 'whiffs per swing, %', col(b1, 'whiff')));
  out.push(ladder('L1.contact.fb_whiff', 'whiffs per swing at fastballs and the rest (not off-speed), %', col(b1, 'fb_whiff')));
  out.push(ladder('L1.vision.off_whiff', 'whiffs per swing at off-speed, %', col(b1, 'off_whiff')));
  out.push(ladder('L1.vision.brk_whiff', 'whiffs per swing at breaking balls, %', col(b1, 'brk_whiff')));
  out.push(ladder('L1.raw_power.bat_speed', 'mean bat speed, competitive swings, mph', col(b1, 'bat_speed')));
  out.push(ladder('L1.raw_power.bat_speed_p90', '90th-percentile bat speed, mph', col(b1, 'bat_speed_p90')));
  out.push(ladder('L1.raw_power.ev', 'mean exit speed, balls in play, mph', col(b1, 'ev')));
  out.push(ladder('L1.raw_power.ev_p90', '90th-percentile exit speed, mph', col(b1, 'ev_p90')));
  out.push(ladder('L1.raw_power.maxev', 'mean of max(EV, 88), mph', col(b1, 'maxev')));
  out.push(ladder('L1.raw_power.blast', 'blasts per contact, %', col(b1, 'blast')));
  out.push(ladder('L1.swing_path.la', 'mean launch angle, deg', col(b1, 'la')));
  out.push(ladder('L1.launch.la_sd', 'launch-angle spread (SD), deg', col(b1, 'la_sd')));
  out.push(ladder('L1.launch.vwe_sd', 'vertical where-error: SD of LA less attack angle, deg', col(b1, 'vwe_sd'), plane + '; so it equals the LA spread'));
  // R2.2s (the architect, Dec 13): Statcast's bb_type pop-up (6.9 %) and the engine's over-50 deg count differ by definition, so this row is
  // info only; the counted pop-up row is R2.2d2 la.over50 (10.4 %).
  out.push(Object.assign(ladder('L1.launch.popup', 'pop-ups per ball in play, % (info: Statcast\'s bb_type; counted as R2.2d2 la.over50)', col(b1, 'popup')), { verdict: 'info' }));
  out.push(pctRow('B1.json gb', 'ground balls per ball in play, % (out/B1.json\'s pooled ladder)', col(b1, 'gb'), B1J.gb.dist.p, B1J.gb.dist.n));
  out.push(pctRow('B1.json sweet', 'sweet spot (LA 8-32) per ball in play, % (out/B1.json\'s pooled ladder)', col(b1, 'sweet'), B1J.sweet.dist.p, B1J.sweet.dist.n));
  out.push(ladder('L1.swing_path.pull', 'pull per ball in play, %', col(b1, 'pull')));
  out.push(ladder('L1.discipline.chase', 'chase (swings out of the zone), %', col(b1, 'chase')));
  out.push(ladder('L1.aggressiveness.zone_swing', 'zone swing, %', col(b1, 'zone_swing')));
  out.push(ladder('L1.vision.gap', 'off-speed chase less fastball chase, pts', col(b1, 'gap')));
  out.push(ladder('L1.discipline.swing_take', 'swing/take value, runs per 100 pitches', col(b1, 'swing_take'), 'scored with MLB 2025\'s run value by count and result'));
  out.push(ladder('L1.swing_path.attack_angle', 'mean attack angle, deg', col(b1, 'attack_angle'), plane));
  out.push(nbRow('L1.launch.aa_sd', 'attack-angle spread within a hitter, deg', fmtP(pctOf(target('L1.launch.aa_sd'))), 'one plane per hitter'));
  out.push(nbRow('L1.launch.ideal_aa', 'share of swings with attack angle 5-20, %', fmtP(pctOf(target('L1.launch.ideal_aa'))), 'one plane per hitter'));
  out.push(nbRow('L1.contact.miss_dist', 'miss distance on whiffs, in', fmtP(pctOf(target('L1.contact.miss_dist'))), 'no bat-to-ball distance'));
  out.push(nbRow('L1.contact.lateral_sd', 'lateral contact point SD, in', fmtP(pctOf(target('L1.contact.lateral_sd'))), 'no lateral contact point'));

  sec('Exit speed by batted-ball type (R2.2d2; MLB: Statcast 2024-2026, every ball in play, the architect\'s cache, state.md 176)');
  // Claude's defaults (R2.2d2): pass within 1 mph (the plan's "each within about 1 mph"), the over-50 share within 1.5 points, the
  // 90th-percentile launch angle within 2 degrees. The engine's types are its launch-angle bands (B3.ball: under 10, 10-25, 25-50,
  // over 50), while Statcast's bb_type is a trajectory call that doesn't follow those bands exactly, so the by-type rows can't be met
  // like for like and are reported (info); the by-band rows are the fitted ones.
  { const L = M.lg, nAll = L.bands.reduce((t, b) => t + b.n, 0), evOf = (x) => (x && x.n ? x.ev / x.n : NaN);
    EV_LA.forEach(([lbl, v], i) => { const e = evOf(L.bands[i]);
      out.push({ id: 'R2.2d2 ev.la ' + lbl, stat: 'mean exit speed, launch angle ' + lbl + ' deg, mph (pass within 1)', mlb: String(v), n: L.bands[i].n, engine: String(r2(e)), verdict: Math.abs(e - v) <= 1 ? 'pass' : 'miss' }); });
    EV_TYPE.forEach(([k, lbl, v]) => { const e = evOf(L.types[k]);
      out.push({ id: 'R2.2d2 ev.type ' + k, stat: 'mean exit speed, ' + lbl + ' (Statcast\'s bb_type; engine: its launch-angle band), mph', mlb: String(v), n: L.types[k] ? L.types[k].n : 0, engine: String(r2(e)) + ' (' + r2(e - v) + ')', verdict: 'info' }); });
    out.push({ id: 'R2.2d2 ev.fb_minus_gb', stat: 'fly balls\' edge over ground balls, mph (by type; by band MLB 3.5)', mlb: '7.2', n: nAll, engine: String(r2(evOf(L.types.fly_ball) - evOf(L.types.ground_ball))), verdict: 'info' });
    out.push({ id: 'R2.2d2 la.shares', stat: 'shares of balls in play by band, under 10 / 10-25 / 25-50 / over 50, % (MLB: by type, as the architect listed them)', mlb: SHARE_TYPE.join(' / '), n: nAll,
      engine: L.bands.map((b) => r2(100 * b.n / nAll)).join(' / '), verdict: 'info' });
    const o50 = 100 * L.bands[3].n / nAll, p90 = S.quantiles(L.la, [90])[90];
    out.push({ id: 'R2.2d2 la.over50', stat: 'balls in play over 50 deg, % (pass within 1.5 points; beside L1.launch.popup, Statcast\'s bb_type pop-up)', mlb: String(OVER50), n: nAll, engine: String(r2(o50)), verdict: Math.abs(o50 - OVER50) <= 1.5 ? 'pass' : 'miss' });
    out.push({ id: 'R2.2d2 la.p90', stat: 'the league\'s 90th-percentile launch angle, deg (pass within 2)', mlb: String(LA_P90), n: nAll, engine: String(r2(p90)), verdict: Math.abs(p90 - LA_P90) <= 2 ? 'pass' : 'miss' }); }

  sec('Squared-up');
  out.push(ladder('L1.contact.sq_contact', 'squared-up per contact, Savant\'s way (plate speed, fouls counted), %', Object.values(M.V2).flatMap((R) => Object.values(R).map((e) => e.all.sq)).filter(fin)));
  out.push(ladder('L1.timing.sq_contact', 'squared-up per tracked contact, B1\'s way (release speed), %', col(b1, 'sq_contact')));
  out.push(ladder('L1.timing.sq_swing', 'squared-up contacts per competitive swing, %', col(b1, 'sq_swing')));
  const G = gsq(M.V2, M.ys, rng), gq = B2J.gates.find((g) => g.id === 'G-SQ');
  out.push(ciRow('G-SQ residual', 'squared-up\'s residual after bat speed, zone contact, vwe_sd, timing_sd and depth (B2\'s model on the engine\'s columns), split-half SB, mean of seasons', G.sb, gq.value, gq.ci, gq.n));
  out.push(ciRow('G-SQ worth', '+-1 SD of that residual in runs per 600 PA (engine: the same season; MLB: the next)', G.worth, gq.worth.est, gq.worth.ci, gq.worth.n));

  sec('R2.2s: Contact and Barrel apart (batter-seasons, B2\'s columns, seasons pooled; MLB: the architect\'s reading of the cache, 772 hitter-seasons 2024-2026)');
  { const R = Object.values(M.V2).flatMap((Y) => Object.values(Y).map((e) => e.all)).filter((e) => fin(e.sq) && fin(e.zone_contact) && fin(e.bat_speed) && fin(e.vwe_sd));
    const c = (a, b) => S.corr(R.map((e) => e[a]), R.map((e) => e[b])), held = (a, b, z) => { const ab = c(a, b), az = c(a, z), bz = c(b, z); return (ab - az * bz) / Math.sqrt((1 - az * az) * (1 - bz * bz)); };
    // Pass rules (Claude's default): within 0.10 of the architect's MLB reading; the squared-up x LA-spread row is info (R2.4 may need a Barrel-Launch link).
    const row = (id, stat, mlb, e, tol) => ({ id, stat, mlb: String(mlb), n: R.length, engine: String(r3(e)), verdict: tol ? (Math.abs(e - mlb) <= tol ? 'pass' : 'miss') : 'info' });
    out.push(row('R2.2s r.zc_sq', 'r of zone contact with squared-up (Savant\'s way), raw', 0.47, c('zone_contact', 'sq'), 0.1));
    out.push(row('R2.2s r.zc_sq.held', 'r of zone contact with squared-up, bat speed held (partial r)', 0.12, held('zone_contact', 'sq', 'bat_speed'), 0.1));
    out.push(row('R2.2s r.zc_lasd', 'r of zone contact with LA spread (vwe_sd), raw (bat speed held: MLB 0.04)', -0.01, c('zone_contact', 'vwe_sd'), 0.1));
    out.push(row('R2.2s r.zc_lasd.held', 'r of zone contact with LA spread, bat speed held (info)', 0.04, held('zone_contact', 'vwe_sd', 'bat_speed'), 0));
    out.push(row('R2.2s r.sq_lasd', 'r of squared-up with LA spread (info; R2.4 may need a Barrel-Launch link)', -0.21, c('sq', 'vwe_sd'), 0));
    // R2.2e (the architect's R2.2s tails): the held r inside fair balls (contact,barrel's fit; MLB -0.16, raw 0.20) and fouls' squared-up
    // share against fair balls' (MLB 24.4 % against 65.4 %, the architect's formula: the ratio 0.37 is the target, Claude's default pass
    // within 0.07).
    const F = []; for (const y of M.ys) for (const id in M.V2[y]) { const e = M.V2[y][id].all, f = M.fair[y + ':' + id];
      if (f && f.ip >= 30 && fin(e.zone_contact) && fin(e.bat_speed)) F.push({ fsq: 100 * f.sqIp / f.ip, zone_contact: e.zone_contact, bat_speed: e.bat_speed }); }
    const cf = (a, b) => S.corr(F.map((e) => e[a]), F.map((e) => e[b])), heldF = (a, b, z) => { const ab = cf(a, b), az = cf(a, z), bz = cf(b, z); return (ab - az * bz) / Math.sqrt((1 - az * az) * (1 - bz * bz)); };
    const rowF = (id, stat, mlb, e, tol) => ({ id, stat, mlb: String(mlb), n: F.length, engine: String(r3(e)), verdict: tol ? (Math.abs(e - mlb) <= tol ? 'pass' : 'miss') : 'info' });
    out.push(rowF('R2.2e r.zc_fsq', 'r of zone contact with squared-up per fair ball, raw (info)', 0.20, cf('zone_contact', 'fsq'), 0));
    out.push(rowF('R2.2e r.zc_fsq.held', 'r of zone contact with squared-up per fair ball, bat speed held (contact,barrel\'s fit)', -0.16, heldF('zone_contact', 'fsq', 'bat_speed'), 0.1));
    const L = M.lgF, pF = L.sqFo / L.fo, pI = L.sqIp / L.ip;
    out.push({ id: 'R2.2e foul.sq_ratio', stat: 'fouls squared up (the exit-speed rule) over fair balls squared up, league; engine ' + r2(100 * pF) + ' % of ' + L.fo + ' fouls against ' + r2(100 * pI) + ' % of fair balls', mlb: '0.37 (24.4 / 65.4)', n: L.fo + L.ip,
      engine: String(r3(pF / pI)), verdict: Math.abs(pF / pI - 0.373) <= 0.07 ? 'pass' : 'miss' }); }

  sec('Timing (' + depth + ')');
  out.push(ladder('L1.timing.depth_mean', 'mean contact depth, in', col(b1, 'depth_mean'), 'the league level is MLB\'s by construction; the spread is the engine\'s'));
  out.push(ladder('L1.timing.timing_sd', 'timing consistency: SD of depth after location, speed and type, in', col(b1, 'timing_sd')));
  // R2.2c (Claude's default): timing consistency read relative to the league's median, since the engine's timing ms scatter about
  // 3.9x Savant's depth (its level misses by construction of the units); the shape is what the hidden consistency draw is sized to.
  { const ts = col(b1, 'timing_sd'), med = S.quantiles(ts)[50], t = target('L1.timing.timing_sd'), P = pctOf(t), Pr = {};
    for (const k in P) Pr[k] = P[k] / P[50];
    out.push(pctRow('L1.timing.timing_sd relative', 'timing consistency relative to the median hitter\'s (each hitter\'s timing_sd / the median)', ts.map((x) => x / med), Pr, t.n)); }
  // R2.2c: built. Its worth (each draw +-1 SD for every hitter, paired replays) is tools/timingdraw.js's, too slow for this tool.
  { const TM = loadCore().tune.TIMING;
    out.push({ id: 'R2.2c hidden timing draw', stat: 'each hitter\'s hidden early / late lean and consistency (B3.tune.TIMING; worth: node tools/timingdraw.js, gate +-1 run per 600 PA)', mlb: 'spec 6.1', n: 0,
      engine: 'lean ' + TM.lean + ' ms SD, consistency ' + TM.cons + ' (SD of its log); depth and consistency rows above', verdict: 'info' }); }

  sec('B3: Raw Power\'s costs (engine seasons pooled, B3\'s code)');
  const E = M.E3;
  out.push(knob('L1.raw_power.effort.whiff', 'effort: within-batter whiff, adjusted', E.eff.out.whiff.adj));
  out.push(knob('L1.raw_power.effort.sq_timed', 'effort: within-batter squared-up, depth held', E.eff.out.sq.timed));
  out.push(knob('L1.raw_power.effort.ev', 'effort: within-batter exit speed, adjusted', E.eff.out.ev.mph));
  out.push(knob('L1.raw_power.speedCost.whiff', 'speedCost: across hitters, whiff %', E.acr.m.whiff));
  out.push(knob('L1.raw_power.speedCost.zone_contact', 'speedCost: across hitters, zone contact %', E.acr.m.zone_contact));
  out.push(knob('L1.raw_power.speedCost.sq_contact', 'speedCost: across hitters, squared-up % (B1\'s way)', E.acr.m.sq_contact));
  out.push(knob('L1.raw_power.speedCost.la_sd', 'speedCost: across hitters, LA spread, attack angle held [' + plane + ']', E.acr.m.la_sd ? E.acr.m.la_sd.aaFixed : null));
  out.push(nbRow('L1.raw_power.speedCost.miss_dist', 'speedCost: across hitters, miss distance', '0.072 [0.049, 0.096]', 'no bat-to-ball distance'));
  out.push(knob('L1.raw_power.barrelCost.ev', 'barrelCost: across hitters, mean exit speed', E.acr.m.ev));
  out.push(knob('L1.raw_power.barrelCost.ev_p90', 'barrelCost: across hitters, 90th-percentile exit speed', E.acr.m.ev_p90));
  out.push(knob('L1.raw_power.twoStrike.bat', 'twoStrike: bat speed, every swing, adjusted', E.ts.out.bs));
  out.push(knob('L1.raw_power.twoStrike.whiff', 'twoStrike: whiff points, adjusted', E.ts.out.whiff));
  out.push(knob('L1.raw_power.twoStrike.ev', 'twoStrike: exit speed in play, adjusted', E.ts.out.ev));
  { const t = target('L1.raw_power.batSd'); out.push(Object.assign({ id: t.id, stat: 'within-batter SD of competitive-swing bat speed, mph (300+ competitive swings)', mlb: fmtP(pctOf(t)), mlb_n: t.n },
    qRow(E.eff.sdq, E.eff.sdn, pctOf(t)))); }
  { const t = pctOf(target('L1.raw_power.batCap')), z = E.eff.zq, ok = fin(z[99]) && Math.abs(z[99] - t[99]) <= 0.1 * t[99] && Math.abs(z[95] - t[95]) <= 0.1 * t[95];
    out.push({ id: 'L1.raw_power.batCap', stat: 'a competitive swing\'s bat-speed z (own mean and SD): p1 / p5 / p50 / p95 / p99 (pass: p95 and p99 within 10%)', mlb: fmtP(t, [1, 5, 50, 95, 99]), mlb_n: target('L1.raw_power.batCap').n,
      n: E.eff.swings, engine: fmtP(z, [1, 5, 50, 95, 99]) + '  (max ' + r2(E.eff.zmax) + ')', verdict: ok ? 'pass' : 'miss' }); }

  sec('B4: tendencies (tiers 10 / 30 / 70 / 90)');
  const b4 = Object.values(M.V4).flatMap((R) => Object.values(R));
  out.push(tierRow('L1.aggressiveness.zone_swing.tiers', 'zone swing, %', col(b4, 'zone_swing')));
  out.push(tierRow('L1.aggressiveness.fp_swing.tiers', 'first-pitch swing, %', col(b4, 'fp_swing')));
  out.push(tierRow('L1.swing_path.la.tiers', 'mean launch angle, deg', col(b4, 'la')));
  out.push(tierRow('L1.swing_path.pull.tiers', 'pull, %', col(b4, 'pull')));
  out.push(tierRow('L1.swing_path.attack_angle.tiers', 'mean attack angle, deg', col(b4, 'attack_angle'), plane));
  // R2.2e: walks and strikeouts per PA, batter-seasons with 250+ PA, against MLB 2024-2026's hitters with 250+ PA (tools/lib/real.js,
  // Savant, 951 seasons): the guard on GEN.aggLean (Session 33: the walks spread past MLB's).
  { const RL = require('./lib/real'), q = Object.values(M.pa).filter((e) => e.pa >= 250), P = (k) => { const x = RL.pct['bat.' + k + '_percent']; return { 5: x.p5, 25: x.p25, 50: x.p50, 75: x.p75, 95: x.p95 }; };
    out.push(pctRow('R2.2e bb', 'walks per PA, %, batter-seasons with 250+ PA (MLB: tools/lib/real.js, Savant 2024-2026)', q.map((e) => 100 * e.bb / e.pa), P('bb'), RL.pct['bat.bb_percent'].n));
    out.push(pctRow('R2.2e k', 'strikeouts per PA, %, batter-seasons with 250+ PA (MLB: tools/lib/real.js)', q.map((e) => 100 * e.k / e.pa), P('k'), RL.pct['bat.k_percent'].n)); }
  { const t = target('L1.aggressiveness.zone_swing_chase_r'), m = /^(-?[\d.]+) \[(-?[\d.]+), (-?[\d.]+)\]/.exec(t.value), [a, b] = pairs(b4, 'zone_swing', 'chase');
    out.push(ciRow('G-AGG', 'r of zone swing with chase, batter-seasons (GEN.aggLean\'s target)', a.length >= 30 ? bootR(a, b, rng) : null, +m[1], [+m[2], +m[3]], t.n)); }
  { const W = swpath(M.V4, M.speed, rng), rel = B4J.relations[3].rows, mb = rel.find((x) => x.group === 'bat speed, middle tercile'), ms = rel.find((x) => x.group === 'sprint, middle tercile');
    out.push(ciRow('B4-SWPATH C1 bat', 'Swing Path\'s worth: runs per 600 PA per SD of mean LA, middle bat-speed tercile (out/B4.json; R2.2e sizes Lift to about +3.8)', W.bat, mb.b, mb.ci, mb.n));
    out.push(ciRow('B4-SWPATH C1 sprint', 'the same, middle sprint tercile [engine: the Speed rating\'s middle tercile]', W.sprint, ms.b, ms.ci, ms.n)); }

  sec('Generation links (E2)');
  const zcbs = (rows) => { const [a, b] = pairs(rows, 'zone_contact', 'bat_speed'); return { b: S.corr(a, b), n: a.length }; };
  const zt = target('L1.contact.zone_contact_x_bat_speed'), zv = JSON.parse(zt.value), zci = [Math.min(...zv), Math.max(...zv)];
  const one = (lbl, rows) => { const e = zcbs(rows); return { id: 'L1.contact.zone_contact_x_bat_speed' + lbl, stat: 'r of zone contact with bat speed, batter-seasons' + lbl, mlb: zv.map(r3).join(' / ') + ' (2024 / 25 / 26)', n: e.n, engine: String(r3(e.b)), verdict: e.b >= zci[0] && e.b <= zci[1] ? 'pass' : 'miss' }; };
  out.push(one(M.linksOff ? ' (links off)' : '', b1));
  if (MO) {
    const at = out.length;
    out.push(one(' (links off)', MO.b1));
    out.push(knob('L1.raw_power.speedCost.whiff', 'speedCost, links off: whiff %', MO.E3.acr.m.whiff));
    out.push(knob('L1.raw_power.speedCost.zone_contact', 'speedCost, links off: zone contact %', MO.E3.acr.m.zone_contact));
    out.push(knob('L1.raw_power.speedCost.sq_contact', 'speedCost, links off: squared-up %', MO.E3.acr.m.sq_contact));
    out.push(knob('L1.raw_power.speedCost.la_sd', 'speedCost, links off: LA spread, attack angle held', MO.E3.acr.m.la_sd ? MO.E3.acr.m.la_sd.aaFixed : null));
    out.push(knob('L1.raw_power.barrelCost.ev', 'barrelCost, links off: mean exit speed', MO.E3.acr.m.ev));
    out.push(knob('L1.raw_power.barrelCost.ev_p90', 'barrelCost, links off: 90th-percentile exit speed', MO.E3.acr.m.ev_p90));
    for (const r of out.slice(at + 1)) r.id += ' (links off)';
  } else if (!M.linksOff) out.push(nbRow('links off', 'the links-off rows', '', 'run with --links=both'));

  sec('Bat Control');
  // R2.2f (info, Claude's default): Bat Control is a display rollup with no hook, so the ladder only shows how it tracks the batter's
  // runs (B4's runs per 600 PA, batter-seasons pooled): its r and the runs per +10 points. R2.5's influence map measures the weights.
  { const R = []; for (const y of Object.keys(M.V4 || {})) for (const e of Object.values(M.V4[y])) { const b = M.bctl && M.bctl[y] ? M.bctl[y][e.id] : NaN; if (fin(b) && fin(e.runs600)) R.push([b, e.runs600]); }
    const xs = R.map((x) => x[0]), ys = R.map((x) => x[1]), r = R.length > 10 ? S.corr(xs, ys) : NaN, slope = fin(r) ? r * S.sd(ys) / S.sd(xs) * 10 : NaN;
    out.push({ id: 'R2.2f bat_control.r', stat: 'r of Bat Control (the rollup of Contact, Barrel and Launch) with runs per 600 PA (info)', mlb: '-', n: R.length, engine: String(r3(r)), verdict: 'info' });
    out.push({ id: 'R2.2f bat_control.runs10', stat: 'runs per 600 PA per +10 Bat Control (info; the spread of Bat Control is narrower than a rating\'s, as a weighted mean)', mlb: '-', n: R.length, engine: String(r3(slope)), verdict: 'info' }); }

  // R2.3b: the Vision and Discipline families (tools/lib/audit/families.js), batter-seasons on B1's filter, each a percentile ladder
  // against MLB's pooled 2024-2026 batter-seasons read off cache v1 (tools/lib/audit/r23b-targets.json; node tools/batladder.js --mlb=CACHE).
  { const TG = fs.existsSync(FAM.TARGETS) ? JSON.parse(fs.readFileSync(FAM.TARGETS, 'utf8')) : null, F = M.fam.rows;
    for (const fam of ['vision', 'discipline']) {
      sec(fam === 'vision' ? 'R2.3b: Vision (whiff and chase by pitch class; whiff by count, by platoon and against the pitch\'s break; batter-seasons, B1\'s filter)'
        : 'R2.3b: Discipline (zone swing and chase by count and by platoon; take value; batter-seasons, B1\'s filter)');
      for (const [f, k, stat] of FAM.ROWS) {
        if (f !== fam) continue;
        const id = FAM.idOf(f, k), t = TG && TG.rows[id];
        out.push(t ? pctRow(id, stat, F.map((e) => e[f][k]).filter(fin), t.p, t.n) : nbRow(id, stat, '', 'no MLB side: run node tools/batladder.js --mlb=CACHE'));
      }
    } }
  return out;
}
// A percentile row from quantiles already taken (B3's within-batter SDs).
function qRow(E, n, P) {
  if (!E || !fin(E[50])) return { engine: 'too few', n: n || 0, verdict: 'miss' };
  const w = (E[95] - E[5]) / (P[95] - P[5]);
  return { engine: fmtP(E) + '  (width ' + r2(w) + 'x)', n, verdict: E[50] >= P[25] && E[50] <= P[75] && w >= 0.5 && w <= 1.5 ? 'pass' : 'miss' };
}

function text(rows, meta) {
  const L = ['Batter ladders (R2.2a): ' + meta.seasons + ' season(s) from seed ' + meta.seed + ', ' + meta.games + ' games, ' + meta.batters + ' batter-seasons; links ' + meta.links + (meta.bad.align ? '; ' + meta.bad.align + ' pitches unmatched' : '')];
  for (const r of rows) {
    if (r.section) { L.push('', '== ' + r.section); continue; }
    L.push(`${r.verdict.padEnd(9)} ${r.id}: ${r.stat}`);
    L.push(`          engine ${r.engine}  (n ${r.n})`);
    L.push(`          MLB    ${r.mlb}${r.mlb_n ? '  (n ' + (Array.isArray(r.mlb_n) ? r.mlb_n.join(' / ') : r.mlb_n) + ')' : ''}`);
  }
  const c = count(rows);
  L.push('', `${c.pass} pass, ${c.miss} miss, ${c.nb} not built`);
  return L.join('\n');
}
const count = (rows) => { const v = rows.filter((r) => r.verdict); return { pass: v.filter((r) => r.verdict === 'pass').length, miss: v.filter((r) => r.verdict === 'miss').length, nb: v.filter((r) => r.verdict === NB).length }; };

async function side(o, linksOff, dirOpt) {
  let dir = dirOpt, tmp = false, bad = { align: 0, rv: 0 };
  if (!dir || !fs.existsSync(path.join(dir, 'manifest.json'))) {
    dir = dir || fs.mkdtempSync(path.join(os.tmpdir(), 'batladder-')); tmp = !dirOpt;
    bad = await play(o, dir, linksOff);
  }
  const M = await measure(dir);
  M.linksOff = linksOff; M.bad = bad;
  if (tmp) fs.rmSync(dir, { recursive: true, force: true });
  return M;
}

async function main() {
  const o = args(), t0 = Date.now();
  if (o.mlb) { await FAM.targets(o.mlb, (s) => process.stderr.write(s + '\n')); return; }
  const keep = o.keep === true ? null : o.keep, base = o.cache || keep;
  const M = await side(o, o.links === 'off', base);
  const MO = o.links === 'both' ? await side(o, true, base ? base + '-links-off' : null) : null;
  const rows = ladders(M, MO);
  const meta = { seed: o.seed, seasons: M.ys.length, games: M.ys.length * SEASON, batters: M.b1.length, links: o.links, bad: M.bad, seconds: Math.round((Date.now() - t0) / 1000) };
  const c = count(rows);
  if (o.json) {
    const j = JSON.stringify({ meta, counts: c, rows }, null, 1) + '\n';
    if (o.json === true) process.stdout.write(j); else { fs.writeFileSync(o.json, j); process.stdout.write(text(rows, meta) + '\n'); }
  } else process.stdout.write(text(rows, meta) + '\n');
  process.stderr.write('batladder: ' + meta.seconds + ' s\n');
}

if (require.main === module) main().catch((e) => { console.error(e); process.exit(1); });
module.exports = { hook, ladders, measure };
