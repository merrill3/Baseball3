// The pitch ladders (ratings overhaul R2.1a; docs/overhaul/phase2-r21.md section 2): the measuring tool every later R2.1 packet
// fits against. Plays N seeded regular-season games and records every pitch's physics (type, release speed, perceived speed,
// flight time, rpm, spin efficiency, induced vertical and arm-side break, release height, side and extension, VAA and HAA) with
// its outcome (swing, whiff, contact, exit speed, launch angle); then prints each Layer 1 ladder beside its MLB target from
// tools/lib/audit/ledger.json (a few from tools/lib/audit/out/P6.json and docs/overhaul/briefs/P3.md, marked), each with its n
// and a pass or miss. Columns the engine doesn't have yet print "not built". Reads only: no core file changes (B3.game.sim
// and B3.pitch.throw are wrapped inside loadCore()'s sandbox, as tools/lib/audit/engine.js does).
// Usage: node tools/pitchladder.js [--games=2430] [--seed=1] [--json[=FILE]]
//   --games  regular-season games to play (default one season, 2,430); more than a season plays the next seeds' leagues
//            (seed S, S+1, ...: tools/lib/audit/engine.js seedOf), each a pitcher-season of its own, as MLB's rows are
//   --json   writes the table as JSON (to FILE, or to stdout in place of the text table), for the briefs
// Pass rules (Claude's defaults, R2.1a):
//   percentile ladders (5/25/50/75/95 across pitchers): the engine's median inside MLB's 25-75 and its 5-95 width 0.5-1.5x MLB's
//   a target with an interval: the engine's estimate inside it
//   a single number with no interval: within 25% of it
//   Coors' break ratio: the engine's break loss at its thinnest-air park, scaled by that park's air-density loss (MLB's is
//   Coors' 0.82), inside MLB's scaled interval
// Per-pitcher type means need 100+ pitches of the type (the ledger's rule); the velocity slopes use P6's own season rows
// (250+ PA, 100+ primary fastballs) and P6's code (tools/lib/audit/P6.js aggregate / views), so they match G-VELO-engine.
'use strict';
const fs = require('fs');
const path = require('path');
const { loadCore } = require('./lib/load');
const S = require('./lib/stats');
const P6 = require('./lib/audit/P6');
const { seedOf } = require('./lib/audit/engine');
const GSOFT = require('./lib/audit/gsoft');

const AUDIT = path.join(__dirname, 'lib', 'audit');
const LEDGER = JSON.parse(fs.readFileSync(path.join(AUDIT, 'ledger.json'), 'utf8'));
const TYPES = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'];
const FBT = ['FF', 'SI', 'FC'];
const SEC = ['SL', 'ST', 'CU', 'CH', 'FS'];
const MIN_TYPE = 100, REPS = 500;
const NB = 'not built';
// The per-pitch columns: what each is today. Engine-built columns are measured; the rest wait for R2.1b-d.
const COLUMNS = {
  type: 'built', release_speed: 'built', perceived_speed: 'built (per pitcher: extension, R2.1b)', flight_ms: 'built',
  rpm: 'built (R2.1c: Spin, the type, speed, slot, extension)', spin_efficiency: 'built (R2.1c: one per type, P2\'s active-spin medians)',
  ivb: 'built (R2.1c: P2\'s models, Spin, Mastery, their own draws, the park\'s air)', hb: 'built (R2.1c, as ivb)',
  release_height: 'built (R2.1b)', release_side: 'built (R2.1b)', extension: 'built (R2.1b)', arm_angle: 'built (R2.1b)', vaa: 'built (R2.1d: release, spot, gravity, break)', haa: 'built (R2.1d)',
  swing: 'built', whiff: 'built', contact: 'built', exit_speed: 'built', launch_angle: 'built'
};

function args() {
  const a = process.argv.slice(2);
  const opt = (k, d) => { const x = a.find((s) => s === '--' + k || s.startsWith('--' + k + '=')); return x === undefined ? d : x.includes('=') ? x.slice(k.length + 3) : true; };
  return { games: parseInt(opt('games', '2430'), 10), seed: opt('seed', '1'), json: opt('json', null) };
}

const fin = Number.isFinite;
const r2 = (x) => (fin(x) ? Math.round(x * 100) / 100 : null), r3 = (x) => (fin(x) ? Math.round(x * 1000) / 1000 : null);

// ---- playing and recording ----
function play(o) {
  const rows = [], bad = { align: 0 };
  let count = 0, k = 0, B3 = null;
  while (count < o.games) {
    B3 = loadCore();
    const L = B3.league.create(seedOf(o.seed, k)), Sn = B3.season.create(L, { user: null }), year = 2027 + k;
    let thrown = [];
    const thr = B3.pitch.throw;
    B3.pitch.throw = function () { const p = thr.apply(this, arguments); thrown.push(p); return p; };
    const sim = B3.game.sim;
    B3.game.sim = function (opts) {
      thrown = [];
      const g = sim.apply(this, arguments);
      if (opts.type === 'regular' && count < o.games) { record(B3, g, thrown, opts, year, rows, bad, count); count++; }
      return g;
    };
    B3.season.sim(L, Sn, { to: Sn.days, stop: () => count >= o.games });
    B3.pitch.throw = thr; B3.game.sim = sim;
    k++;
  }
  return { rows, bad, B3, seasons: k };
}

// One game's pitches, the log's pitch events matched in order to the pitches as thrown (checked by type and speed).
function record(B3, g, thrown, opts, year, rows, bad, gi) {
  const log = g.log, elev = opts.park && fin(opts.park.elevation) ? opts.park.elevation : B3.tune.BALL.air.ref, first = {};
  let j = 0;
  for (let i = 0; i < log.length; i++) {
    const e = log[i];
    if (e.e !== 'pitch') continue;
    const p = thrown[j++];
    if (!p || p.type !== e.t || p.speed !== e.v) { bad.align++; continue; }
    const pa = log[i + 1] && log[i + 1].e === 'pa' ? log[i + 1] : null;
    const mirror = p.throws === 'L' ? -1 : 1;
    const pit = (g.teams[0].inp[e.p] || g.teams[1].inp[e.p]).pit; // their release (R2.1b): extension, arm angle, perceived share
    const start = first[e.p] === undefined ? (first[e.p] = e.i === 1) : false; // a pitcher whose first pitch is in the 1st: a starter (P6: pc 0, inning 1)
    rows.push({
      y: year, g: year * 10000 + gi, pid: e.p, start, throws: p.throws, type: p.type, v: p.speed, ms: p.ms,
      ivb: p.vz, hb: -p.hx * mirror, rpm: fin(p.rpm) ? p.rpm : NaN, eff: fin(p.eff) ? p.eff : NaN, ext: p.ext, rz: p.rz, rx: -p.rx * mirror, ang: pit.armAngle, pshare: pit.perc, elev, zone: p.zone ? 1 : 2,
      vaa: fin(p.vaa) ? p.vaa : NaN, haa: fin(p.haa) ? p.haa : NaN, z: p.z, bid: e.b,
      swing: e.r === 'S' || e.r === 'F' || e.r === 'X' ? 1 : 0, whiff: e.r === 'S' ? 1 : 0, contact: e.r === 'F' || e.r === 'X' ? 1 : 0,
      inplay: e.r === 'X' ? 1 : 0, ev: e.r === 'X' && fin(e.ev) ? e.ev : NaN, la: e.r === 'X' && fin(e.la) ? e.la : NaN,
      pa: pa ? 1 : 0, k: pa && pa.res === 'K' ? 1 : 0, bb: pa && pa.res === 'BB' ? 1 : 0,
      c: e.c, res: resultOf(e.r, pa), // R2.1f: the count and the result, for the count-and-result run value (tools/breakscatter.js)
      ...GSOFT.extra(g, e, pa, p) // R2.3b: the batter's side, plate x, inning, event and batted-ball type (the G-SOFT row)
    });
  }
  if (j !== thrown.length) bad.align += Math.abs(thrown.length - j);
}

// A pitch's result as tools/breakscatter.js classes MLB's: B, C, S, F, H, or in play O (an out), 1B, 2B, 3B, HR, E.
function resultOf(r, pa) {
  if (r !== 'X') return r;
  const x = pa ? pa.res : null;
  return x === '1B' || x === '2B' || x === '3B' || x === 'HR' || x === 'E' ? x : 'O';
}

// Perceived speed (Claude's default; R2.1b: the engine's own, B3.tune.releaseOf's perc): release speed x (60.5 - MLB's median
// fastball extension) / the release distance, so a pitcher at MLB's median extension is perceived at release speed; a foot more
// adds about speed / 54 mph (P6's 1.68 / ft).
function perceive(rows) {
  for (const r of rows) r.perc = r.v * r.pshare;
}

// ---- targets ----
const target = (id) => {
  const t = LEDGER.targets.find((x) => x.id === id);
  if (!t) throw new Error('pitchladder: no ledger target ' + id);
  return t;
};
function parse(t) {
  if (typeof t.value === 'number') return { kind: 'one', v: t.value };
  if (typeof t.value === 'string' && t.value[0] === '{') return { kind: 'pct', p: JSON.parse(t.value) }; // only percentile targets are read this way
  const m = /^(-?[\d.]+) \[(-?[\d.]+), (-?[\d.]+)\]/.exec(String(t.value));
  if (m) return { kind: 'ci', v: +m[1], ci: [+m[2], +m[3]] };
  return { kind: 'one', v: parseFloat(t.value) };
}

const fmtP = (p) => [5, 25, 50, 75, 95].map((k) => r2(p[k])).join(' / ');
function pctRow(id, stat, xs, t) {
  const T = parse(t), row = { id, stat, mlb: fmtP(T.p), mlb_n: t.n, n: xs.length };
  if (xs.length < 5) return Object.assign(row, { engine: 'too few', verdict: 'miss' });
  const E = S.quantiles(xs), wE = E[95] - E[5], wM = T.p[95] - T.p[5], w = wM ? wE / wM : NaN;
  const ok = E[50] >= T.p[25] && E[50] <= T.p[75] && w >= 0.5 && w <= 1.5;
  return Object.assign(row, { engine: fmtP(E) + '  (width ' + r2(w) + 'x)', verdict: ok ? 'pass' : 'miss', e: E });
}
const nbRow = (id, stat, t, mlb) => ({ id, stat, mlb: mlb || (t ? (parse(t).kind === 'pct' ? fmtP(parse(t).p) : String(t.value)) : ''), mlb_n: t ? t.n : null, n: 0, engine: NB, verdict: NB });
function ciRow(id, stat, est, n, v, ci) {
  if (!fin(est.b)) return { id, stat, mlb: r3(v) + ' [' + r3(ci[0]) + ', ' + r3(ci[1]) + ']', engine: 'too few', n: n || 0, verdict: 'miss' };
  return { id, stat, mlb: r3(v) + ' [' + r3(ci[0]) + ', ' + r3(ci[1]) + ']', engine: est.ci ? r3(est.b) + ' [' + r3(est.ci[0]) + ', ' + r3(est.ci[1]) + ']' : String(r3(est.b)), n, verdict: fin(est.b) && est.b >= ci[0] && est.b <= ci[1] ? 'pass' : 'miss' };
}
function oneRow(id, stat, est, n, v, mlbN) {
  if (!(n >= 5)) return { id, stat, mlb: String(r3(v)), mlb_n: mlbN, engine: 'too few', n: n || 0, verdict: 'miss' };
  return { id, stat, mlb: String(r3(v)), mlb_n: mlbN, engine: String(r3(est)), n, verdict: fin(est) && Math.abs(est - v) <= 0.25 * Math.abs(v) ? 'pass' : 'miss' };
}

// ---- the ladders ----
function perPitcher(rows) { // season:pitcher -> { type -> { n, v, ivb, hb, ext } }, plus pooled fastballs
  const M = new Map();
  for (const r of rows) {
    const key = r.y + ':' + r.pid; let m = M.get(key); if (!m) { m = {}; M.set(key, m); }
    for (const t of [r.type].concat(FBT.includes(r.type) ? ['FB'] : [])) {
      const c = m[t] || (m[t] = { n: 0, v: 0, ivb: 0, hb: 0, rpm: 0, ext: 0, rz: 0, rx: 0, perc: 0, vaa: 0, haa: 0, ang: r.ang });
      c.n++; c.v += r.v; c.ivb += r.ivb; c.hb += r.hb; c.rpm += r.rpm; c.ext += r.ext; c.rz += r.rz; c.rx += r.rx; c.perc += r.perc; c.vaa += r.vaa; c.haa += r.haa;
    }
  }
  return M;
}
function resid(M, t, k, B3) { // per pitcher-season: mean break (k 0 ivb, 1 hb) less the engine's model at their means
  const o = [];
  for (const m of M.values()) { const c = m[t]; if (c && c.n >= MIN_TYPE) o.push((k ? c.hb : c.ivb) / c.n - B3.tune.moveModel(t, c.v / c.n, c.ang, c.ext / c.n)[k]); }
  return o;
}
const means = (M, t, f) => { const o = []; for (const m of M.values()) { const c = m[t]; if (c && c.n >= MIN_TYPE) o.push(c[f] / c.n); } return o; };

function ladders(run) {
  const rows = run.rows, M = perPitcher(rows), out = [], has = (t) => !!run.B3.data.PITCH[t];
  const noType = (id, stat, T, t) => Object.assign(nbRow(id, stat, T), { engine: NB + ' (the engine has no ' + t + ')' });
  const sec = (title) => out.push({ section: title });
  // Release and velocity
  sec('Release and velocity (R2.1b)');
  out.push(pctRow('L1.velocity.fb_velo', 'fastball (FF SI FC) speed, per pitcher, mph', means(M, 'FB', 'v'), target('L1.velocity.fb_velo')));
  out.push(pctRow('L1.velocity.ff_velo', 'four-seam speed, per pitcher, mph', means(M, 'FF', 'v'), target('L1.velocity.ff_velo')));
  out.push(pctRow('L1.extension.extension', 'fastball extension, per pitcher, ft', means(M, 'FB', 'ext'), target('L1.extension.extension')));
  // Arm angle a pitcher (every pitch: one per pitcher-season with 100+ pitches); release height and side of their fastballs.
  const angles = []; { const seen = new Map(); for (const r of rows) { const k = r.y + ':' + r.pid; seen.set(k, (seen.get(k) || { n: 0, a: r.ang })); seen.get(k).n++; } for (const x of seen.values()) if (x.n >= MIN_TYPE) angles.push(x.a); }
  out.push(pctRow('L1.arm_slot.arm_angle', 'arm angle, per pitcher, deg', angles, target('L1.arm_slot.arm_angle')));
  out.push(pctRow('L1.arm_slot.release_z', 'fastball release height, per pitcher, ft', means(M, 'FB', 'rz'), target('L1.arm_slot.release_z')));
  out.push(pctRow('L1.arm_slot.release_x', 'fastball release side (arm side +), per pitcher, ft', means(M, 'FB', 'rx'), target('L1.arm_slot.release_x')));
  const vel = velocity(rows, run.B3);
  for (const y of vel.years) {
    const V = vel.v.across[y] || {}, tag = vel.years.length > 1 ? ' (' + y + ')' : '';
    const w = parse(target('P6.across.whiff.2025')), k = parse(target('P6.across.k.2025'));
    out.push(ciRow('P6.across.whiff.2025' + tag, 'whiff per swing (pts) per mph of primary fastball, across pitchers (G-VELO-engine)', V.whiff || { b: NaN }, V.whiff ? V.whiff.n : 0, w.v, w.ci));
    out.push(ciRow('P6.across.k.2025' + tag, 'K % (pts) per mph of primary fastball, across pitchers', V.k || { b: NaN }, V.k ? V.k.n : 0, k.v, k.ci));
    const sd = vel.v.sd[y] || {};
    out.push(oneRow('P6.json velocity.2025.sd' + tag, 'SD of primary-fastball speed across pitchers, mph (out/P6.json)', sd.sd, sd.n, vel.p6.sd, null));
    out.push(oneRow('P6.json velocity.2025.game_sd' + tag, 'game-to-game SD of a pitcher\'s fastball speed, mph (out/P6.json)', sd.game_sd, sd.game_n, vel.p6.game_sd, null));
  }
  const pf = vel.p6.per_ft;
  { // perceived minus release speed of a pitcher's fastballs on their extension, across pitcher-seasons (OLS)
    const xs = means(M, 'FB', 'ext'), ys = []; for (const m of M.values()) { const c = m.FB; if (c && c.n >= MIN_TYPE) ys.push((c.perc - c.v) / c.n); }
    const mx = xs.reduce((a, b) => a + b, 0) / xs.length, my = ys.reduce((a, b) => a + b, 0) / ys.length;
    let sxy = 0, sxx = 0; xs.forEach((x, i) => { sxy += (x - mx) * (ys[i] - my); sxx += (x - mx) * (x - mx); });
    out.push(pf ? ciRow('P6.json perceived_speed.2025.per_ft', 'perceived mph per foot of extension, fastballs, across pitchers (out/P6.json)', { b: sxx ? sxy / sxx : NaN }, xs.length, pf.b, pf.ci)
      : nbRow('P6.json perceived_speed.2025.per_ft', 'perceived mph per foot of extension (out/P6.json)', null, ''));
  }
  const sp = sep(rows, vel.A, run.B3), st = parse(target('P6.sep.fe.whiff.2025'));
  out.push(ciRow('P6.sep.fe.whiff.2025', 'G-SEP: secondaries\' whiff per swing per mph of the day\'s fastball, own speed held, within pitcher and type', sp, sp.n, st.v, st.ci));
  // Movement by type
  sec('Movement by type (R2.1c, R2.1d)');
  for (const t of TYPES) {
    for (const f of ['spd', 'spin', 'ivb', 'hb', 'vaa', 'haa']) {
      const id = 'L1.movement.' + f + '_' + t, T = LEDGER.targets.find((x) => x.id === id);
      if (!T) continue;
      if (!has(t)) out.push(noType(id, T.stat.replace(/ \(100\+ pitches of the type\)/, ''), T, t));
      else out.push(pctRow(id, T.stat.replace(/ \(100\+ pitches of the type\)/, ''), means(M, t, f === 'spd' ? 'v' : f === 'spin' ? 'rpm' : f), T));
    }
  }
  sec('Mastery: the per-pitcher spread of a type\'s break (R2.1c)');
  for (const t of TYPES) for (const [f, ax] of [['v', 'ivb'], ['h', 'hb']]) {
    const id = 'L1.mastery.' + t + '_' + f + '_sd', T = LEDGER.targets.find((x) => x.id === id);
    if (!T) continue;
    if (!has(t)) { out.push(noType(id, t + ' break SD across pitchers (MLB: residual SD)', T, t)); continue; }
    // R2.1c: MLB's figure is P2's residual SD (after speed, arm angle and extension), so the engine's side is the same residual:
    // each pitcher-season's mean break less the engine's own model (B3.tune.moveModel) at their mean speed, arm angle and extension.
    const xs = resid(M, t, f === 'v' ? 0 : 1, run.B3);
    out.push(oneRow(id, t + ' ' + (f === 'v' ? 'induced vertical' : 'arm-side') + ' break residual SD across pitchers (after speed, arm angle, extension), in (MLB: residual SD)', xs.length > 2 ? S.sd(xs) : NaN, xs.length, parse(T).v, T.n));
  }
  sec('Slot and air (R2.1c)');
  { // R2.1c: a pitcher's four-seam ride against their arm angle, per pitcher-season (100+ four-seamers)
    const xs = [], ys = []; for (const m of M.values()) { const c = m.FF; if (c && c.n >= MIN_TYPE) { xs.push(c.ang); ys.push(c.ivb / c.n); } }
    out.push(ciRow('P3 ff_ride', 'four-seam induced vertical break against arm angle, r, per pitcher (docs/overhaul/briefs/P3.md; not in the ledger)', { b: xs.length > 2 ? S.corr(xs, ys) : NaN }, xs.length, 0.72, [0.62, 0.80]));
  }
  out.push(coors(rows, run.B3));
  sec('Approach angle and ride (R2.1d)');
  for (const r of approachRows(rows, run.B3)) out.push(r);
  { // ground balls per batted ball against, per pitcher-season (100+ balls in play), and pop-ups per batter-season (100+)
    const gb = new Map(), pu = new Map();
    for (const r of rows) {
      if (!r.inplay || !fin(r.la)) continue;
      const a = gb.get(r.y + ':' + r.pid) || [0, 0]; a[0]++; if (r.la < 10) a[1]++; gb.set(r.y + ':' + r.pid, a);
      const b = pu.get(r.y + ':' + r.bid) || [0, 0]; b[0]++; if (r.la > 50) b[1]++; pu.set(r.y + ':' + r.bid, b);
    }
    const sh = (M2) => [...M2.values()].filter((a) => a[0] >= MIN_TYPE).map((a) => 100 * a[1] / a[0]);
    out.push(pctRow('L1.shape.gb', 'ground balls per batted ball against (GB %, under 10 deg), per pitcher-season with 100+ balls in play, %', sh(gb), target('L1.shape.gb')));
    out.push(pctRow('L1.launch.popup', 'pop-ups (over 50 deg) per ball in play, per batter-season with 100+, %', sh(pu), target('L1.launch.popup')));
  }
  sec('Pitch-to-pitch scatter and each pitcher\'s spin efficiency (R2.1f; MLB 2025 from tools/lib/audit/r21f-targets.json)');
  for (const r of scatterRows(rows, run.B3)) out.push(r);
  sec('G-SOFT: each pitcher\'s exit-speed residual (R2.3b; P5\'s definition on the engine\'s own pitch log, tools/lib/audit/gsoft.js; MLB 2025 re-read from out/P5.json)');
  for (const r of gsoftRows(run.gsoft)) out.push(r);
  return out;
}

// G-SOFT (R2.3b): the engine's split-half SB (inside MLB 2025's interval) and true SD of the full model's exit-speed residual (within 25% of
// MLB's), per pitcher-season with 250+ batters faced and 30+ balls in play each half; every season played pooled. Claude's default pass rules.
function gsoftRows(G) {
  const P5 = JSON.parse(fs.readFileSync(path.join(__dirname, 'lib/audit/out/P5.json'), 'utf8')).metrics.ev_D, h = P5.rel.half[GSOFT.YEAR], sd = P5.value.sd_true;
  const tag = G ? ' (engine: ' + G.seasons + ' season' + (G.seasons > 1 ? 's' : '') + ' pooled)' : '';
  if (!G) return [nbRow('P5.ev_D.sb', 'G-SOFT split-half SB', null, h.r + ' [' + h.ci.join(', ') + ']'), nbRow('P5.ev_D.sd_true', 'G-SOFT true SD, mph', null, String(sd))];
  const e = G.half;
  return [
    Object.assign(ciRow('P5.ev_D.sb', 'G-SOFT: split-half SB of the exit-speed residual (full model D), pitcher-seasons with 250+ batters faced, 30+ balls in play each half' + tag, e ? { b: e.r, ci: e.ci } : { b: NaN }, G.n, h.r, h.ci), { mlb_n: h.n }),
    oneRow('P5.ev_D.sd_true', 'G-SOFT: true SD of that residual (halves\' covariance), mph' + tag, G.sdTrue, G.n, sd, P5.value.n)
  ];
}

// R2.1f (tools/breakscatter.js measures MLB's side the same way; its JSON holds MLB 2025's numbers, so no cache is needed here):
//   the within pitcher-season break SD by type (pitcher-seasons with 50+ of the type, pooled), each axis within 25% of MLB's;
//   spin efficiency by type, per pitcher-season, against Savant's active-spin leaderboard (percentiles);
//   efficiency's link to the break: each pitcher-season's mean break less the engine's model, on their efficiency and rpm
//   residual (OLS), inches a point, within 25% of MLB's (the engine's own draws cap it where Mastery holds the spread: say so);
//   do pitchers differ in scatter consistently (split halves of odd and even games, r of the logs) as MLB's;
//   the hanger: runs per 100 pitches (the count-and-result value) of a pitch's least-breaking tenth along its quality line less
//   its most-breaking tenth, within the pitcher, against MLB's held at location and count (the engine's scatter doesn't move the
//   location), with MLB's 95% interval.
function scatterRows(rows, B3) {
  const f = path.join(AUDIT, 'r21f-targets.json');
  if (!fs.existsSync(f)) return [nbRow('R21f', 'scatter and efficiency rows (run node tools/breakscatter.js --cache=DIR first)', null, '')];
  const J = JSON.parse(fs.readFileSync(f, 'utf8')), Y = '2025', SC = J.scatter[Y], EF = J.eff[Y], HA = J.hanger[Y], HV = J.halves[Y], RV = J.rv[Y], out = [];
  const G = new Map(); // year:pitcher:type -> pitches
  for (const r of rows) { if (!B3.tune.MOVE.model[r.type]) continue; const k = r.y + ':' + r.pid + ':' + r.type; let g = G.get(k); if (!g) G.set(k, (g = [])); g.push(r); }
  const mean = (a) => a.reduce((s, x) => s + x, 0) / a.length;
  for (const t of Object.keys(B3.tune.MOVE.model)) {
    const M = SC[t]; if (!M) continue;
    let vv = 0, hh = 0, vh = 0, df = 0, np = 0;
    for (const g of G.values()) {
      if (g[0].type !== t || g.length < J.minScatter) continue;
      np++; const mv = mean(g.map((r) => r.ivb)), mh = mean(g.map((r) => r.hb));
      for (const r of g) { vv += (r.ivb - mv) ** 2; hh += (r.hb - mh) ** 2; vh += (r.ivb - mv) * (r.hb - mh); }
      df += g.length - 1;
    }
    const tag = ' (corr: MLB ' + M.r + ', engine ' + (df ? r3(vh / Math.sqrt(vv * hh)) : '-') + ')';
    out.push(oneRow('R21f.scatter.' + t + '_v', t + ' induced vertical break SD within pitcher-season, in' + tag, df ? Math.sqrt(vv / df) : NaN, np, M.sdV, M.pitchers));
    out.push(oneRow('R21f.scatter.' + t + '_h', t + ' arm-side break SD within pitcher-season, in', df ? Math.sqrt(hh / df) : NaN, np, M.sdH, M.pitchers));
  }
  // Efficiency by type, and its link to the break.
  for (const t of Object.keys(B3.tune.MOVE.model)) {
    const E = EF && EF[t]; if (!E) continue;
    const xs = [], X = [], yv = [], yh = [];
    for (const g of G.values()) {
      if (g[0].type !== t || g.length < MIN_TYPE) continue;
      const e = 100 * mean(g.map((r) => r.eff)), spd = mean(g.map((r) => r.v)), ext = mean(g.map((r) => r.ext)), rpm = mean(g.map((r) => r.rpm));
      if (!fin(e)) continue;
      xs.push(e);
      const b = B3.tune.moveModel(t, spd, g[0].ang, ext);
      X.push([e - E.p[50], rpm - b[2]]); yv.push(mean(g.map((r) => r.ivb)) - b[0]); yh.push(mean(g.map((r) => r.hb)) - b[1]);
    }
    const T = { n: E.n, value: JSON.stringify(E.p) };
    out.push(pctRow('R21f.eff.' + t, t + ' spin efficiency (active spin), per pitcher-season, % (Savant\'s leaderboard)', xs, T));
    const L = E.link; if (!L) continue;
    const ok = X.length >= 30 && S.sd(xs) > 0.1, cv = ok ? S.ols(yv, X) : [NaN, NaN], ch = ok ? S.ols(yh, X) : [NaN, NaN];
    out.push(oneRow('R21f.eff_link.' + t + '_v', t + ' induced vertical break per point of efficiency (rpm held), in, across pitcher-seasons', cv[1], X.length, L.vPerPoint, L.n));
    out.push(oneRow('R21f.eff_link.' + t + '_h', t + ' arm-side break per point of efficiency (rpm held), in, across pitcher-seasons', ch[1], X.length, L.hPerPoint, L.n));
  }
  // Split halves: r of the log scatter in odd and even games, per type (pitcher-seasons with 200+ of the type).
  for (const t of Object.keys(B3.tune.MOVE.model)) {
    const H = HV && HV[t]; if (!H) continue;
    const a = [], b = [];
    for (const g of G.values()) {
      if (g[0].type !== t || g.length < J.minHanger) continue;
      const games = [...new Set(g.map((r) => r.g))].sort((x, y) => x - y), half = new Map(games.map((x, i) => [x, i % 2]));
      const sc = [0, 1].map((h) => { const p = g.filter((r) => half.get(r.g) === h); if (p.length < J.minHanger / 4) return NaN; return Math.log(Math.hypot(S.sd(p.map((r) => r.ivb)), S.sd(p.map((r) => r.hb)))); });
      if (sc.every(fin)) { a.push(sc[0]); b.push(sc[1]); }
    }
    out.push(oneRow('R21f.halves.' + t, t + ' scatter\'s split-half r across pitchers (odd and even games, log 2-D SD; MLB raw r, partial ' + H.rPartial + ')', a.length >= 10 ? S.corr(a, b) : NaN, a.length, H.r, H.n));
  }
  // The hanger.
  const units = [];
  for (const g of G.values()) {
    if (g.length < J.minHanger) continue;
    const K = J.line[g[0].type]; if (!K) continue;
    const mv = mean(g.map((r) => r.ivb)), mh = mean(g.map((r) => r.hb)), d = g.map((r) => (r.ivb - mv) * K.dv + (r.hb - mh) * K.dh);
    const ix = d.map((x, i) => i).sort((i, j) => d[i] - d[j]), u = { t: g[0].type, lo: [], hi: [] };
    ix.forEach((i, rk) => { const dec = Math.min(9, Math.floor(10 * rk / d.length)); if (dec !== 0 && dec !== 9) return; const r = g[i]; const v = RV[r.c] && RV[r.c][r.res]; if (fin(v)) (dec === 0 ? u.lo : u.hi).push(v); });
    units.push(u);
  }
  const gap = (us) => { let lo = 0, nl = 0, hi = 0, nh = 0; for (const u of us) { for (const v of u.lo) { lo += v; nl++; } for (const v of u.hi) { hi += v; nh++; } } return 100 * (lo / nl - hi / nh); };
  const rng = B3.rng.create(20261212);
  for (const t of ['all'].concat(Object.keys(B3.tune.MOVE.model))) {
    const H = HA[t]; if (!H) continue;
    const us = t === 'all' ? units : units.filter((u) => u.t === t);
    let est = { b: NaN };
    if (us.length >= 10) { const bt = S.bootstrap(us.length, (ix) => gap(ix.map((i) => us[i])), rng, { reps: 200 }); est = { b: gap(us), ci: bt.ci }; }
    out.push(ciRow('R21f.hanger.' + t, (t === 'all' ? 'every type' : t) + ': runs per 100 pitches, least-breaking tenth less most-breaking tenth within the pitcher (MLB held at location and count; raw ' + H.rv + ')', est, us.length, H.rvHeld, H.rvHeldCi));
  }
  return out;
}

// X3's approach-angle table (docs/overhaul/briefs/X3.md; not in the ledger): four-seamers up (the upper third of the zone and above)
// and sinkers down (the lower third and below), VAA terciles within height bands of a tenth of the zone (height-controlled), whiff
// per swing and pop-ups (over 50 deg) per ball in play, MLB 2025. Each tercile within 25% of MLB's (oneRow), and the flat-minus-steep
// gap the same way.
function approachRows(rows, B3) {
  const Z = B3.data.ZONE, out = [];
  const X3 = { FF: { whiff: [23.1, 29.5, 32.8], popup: [10.8, 12.9, 14.5], up: true }, SI: { whiff: [18.7, 13.3, 13.8], popup: [1.3, 1.5, 2.6], up: false } };
  for (const t of ['FF', 'SI']) {
    const T = X3[t], band = new Map();
    for (const r of rows) {
      if (r.type !== t || !fin(r.vaa)) continue;
      const h = (r.z - Z.bottom) / (Z.top - Z.bottom);
      if (T.up ? h < 2 / 3 : h > 1 / 3) continue;
      const k = Math.floor(h * 10); let b = band.get(k); if (!b) { b = []; band.set(k, b); } b.push(r);
    }
    const c = [0, 1, 2].map(() => ({ sw: 0, wh: 0, bip: 0, pu: 0 }));
    for (const b of band.values()) {
      if (b.length < 30) continue;
      const q = S.quantiles(b.map((r) => r.vaa), [33.333, 66.667]);
      for (const r of b) {
        const i = r.vaa < q[33.333] ? 0 : r.vaa < q[66.667] ? 1 : 2, x = c[i];
        x.sw += r.swing; x.wh += r.whiff; if (r.inplay && fin(r.la)) { x.bip++; if (r.la > 50) x.pu++; }
      }
    }
    const nm = ['steep', 'middle', 'flat'], where = t === 'FF' ? 'four-seamers up' : 'sinkers down';
    for (const [f, a, b] of [['whiff', 'wh', 'sw'], ['popup', 'pu', 'bip']]) {
      const e = c.map((x) => 100 * x[a] / x[b]);
      for (let i = 0; i < 3; i++) out.push(oneRow('X3 ' + t + '_' + f + '_' + nm[i], where + ', ' + nm[i] + ' VAA (height-controlled): ' + (f === 'whiff' ? 'whiff per swing' : 'pop-ups per ball in play') + ', % (docs/overhaul/briefs/X3.md; not in the ledger)', e[i], c[i][b], T[f][i], null));
      out.push(oneRow('X3 ' + t + '_' + f + '_gap', where + ': flat minus steep, points', e[2] - e[0], c[0][b] + c[2][b], T[f][2] - T[f][0], null));
    }
  }
  return out;
}

// G-VELO's season rows through P6's own aggregate and views (one pseudo-year per season played).
function velocity(rows, B3) {
  const n = rows.length, ps = new Map(), P = [];
  const R = { PS: new Int32Array(n), GK: new Float64Array(n), T: new Int8Array(n), SPD: new Float32Array(n), EFF: new Float32Array(n).fill(NaN), EXT: new Float32Array(n).fill(NaN), n, P };
  const K = R.K = { sw: new Int8Array(n), wh: new Int8Array(n), zone: new Int8Array(n), pa: new Int8Array(n), k: new Int8Array(n), bb: new Int8Array(n), ev: new Float32Array(n).fill(NaN), rv: new Float32Array(n).fill(NaN) };
  rows.forEach((r, i) => {
    const key = r.y + ':' + r.pid; let k = ps.get(key);
    if (k === undefined) { k = P.length; ps.set(key, k); P.push({ y: r.y, pid: r.pid, g: new Set(), gs: new Set() }); }
    P[k].g.add(r.g); if (r.start) P[k].gs.add(r.g);
    R.PS[i] = k; R.GK[i] = r.g; R.T[i] = FBT.indexOf(r.type) + 1; R.SPD[i] = r.v;
    K.sw[i] = r.swing; K.wh[i] = r.whiff; K.zone[i] = r.zone; K.pa[i] = r.pa; K.k[i] = r.k; K.bb[i] = r.bb; if (r.inplay && fin(r.ev)) K.ev[i] = r.ev;
  });
  const A = P6.aggregate(R), years = [...new Set(rows.map((r) => r.y))].sort();
  A.ps = ps;
  const v = P6.views(A, years, B3.rng.create(P6.SEED), false);
  const j = JSON.parse(fs.readFileSync(path.join(AUDIT, 'out', 'P6.json'), 'utf8')).metrics;
  const p6 = { sd: j.velo_slopes.mlb.velocity['2025'].sd, game_sd: j.velo_slopes.mlb.velocity['2025'].game_sd, per_ft: j.perceived_speed.mlb['2025'].per_ft };
  return { A, years, v, p6 };
}

// G-SEP (the engine's version of P6's fe view, without the physics columns the engine lacks): secondary pitches swung at, whiff on
// the day's primary-fastball speed (10+ of them that game) and the pitch's own speed, demeaned within pitcher-season x type
// (fixed effects); cluster bootstrap over pitcher-seasons. Per mph, as a share (P6's units).
function sep(rows, A, B3) {
  const day = new Map();
  rows.forEach((r) => {
    const s = A.season[A.ps.get(r.y + ':' + r.pid)];
    if (!s || !s.ok || r.type !== FBT[s.prim - 1]) return;
    const k = r.y + ':' + r.pid + ':' + r.g, d = day.get(k) || { n: 0, v: 0 }; d.n++; d.v += r.v; day.set(k, d);
  });
  const cells = new Map();
  for (const r of rows) {
    if (!r.swing || !SEC.includes(r.type)) continue;
    const d = day.get(r.y + ':' + r.pid + ':' + r.g); if (!d || d.n < 10) continue;
    const ck = r.y + ':' + r.pid + ':' + r.type; let c = cells.get(ck); if (!c) { c = []; cells.set(ck, c); }
    c.push([d.v / d.n, r.v, r.whiff]);
  }
  const cl = new Map(); // pitcher-season -> summed demeaned cross-products [s11, s12, s22, s1y, s2y]
  for (const [ck, c] of cells) {
    if (c.length < 30) continue;
    const m = [0, 1, 2].map((q) => c.reduce((t, x) => t + x[q], 0) / c.length), a = [0, 0, 0, 0, 0];
    for (const x of c) { const d1 = x[0] - m[0], d2 = x[1] - m[1], dy = x[2] - m[2]; a[0] += d1 * d1; a[1] += d1 * d2; a[2] += d2 * d2; a[3] += d1 * dy; a[4] += d2 * dy; }
    const key = ck.slice(0, ck.lastIndexOf(':')), s = cl.get(key) || [0, 0, 0, 0, 0];
    for (let q = 0; q < 5; q++) s[q] += a[q];
    cl.set(key, s);
  }
  const C = [...cl.values()];
  const fit = (ix) => { const a = [0, 0, 0, 0, 0]; for (const i of ix) for (let q = 0; q < 5; q++) a[q] += C[i][q]; const det = a[0] * a[2] - a[1] * a[1]; return (a[3] * a[2] - a[4] * a[1]) / det; };
  if (C.length < 10) return { b: NaN, n: C.length };
  const bt = S.bootstrap(C.length, fit, B3.rng.create(P6.SEED + 1), { reps: REPS });
  return { b: bt.est, ci: bt.ci, n: C.length };
}

// Coors' break ratio (G-AIR): break magnitude at the engine's thinnest-air park over the same pitcher and type elsewhere, pooled
// (weighted by the thin park's pitches). Its target is MLB's ratio at Coors (density 0.82 of elsewhere), scaled to the engine
// park's own density loss (exp(-(elevation - elsewhere's mean elevation) / 27,500 ft), unscaled air: Claude's default).
function coors(rows, B3) {
  const t = target('L1.air.pitch_break_ratio'), T = parse(t), top = rows.reduce((m, r) => Math.max(m, r.elev), -Infinity);
  const cells = new Map();
  let eSum = 0, eN = 0;
  for (const r of rows) {
    const k = r.y + ':' + r.pid + ':' + r.type, c = cells.get(k) || { tn: 0, tb: 0, on: 0, ob: 0 }, b = Math.hypot(r.ivb, r.hb);
    if (r.elev === top) { c.tn++; c.tb += b; } else { c.on++; c.ob += b; eSum += r.elev; eN++; }
    cells.set(k, c);
  }
  let num = 0, den = 0, n = 0;
  for (const c of cells.values()) if (c.tn && c.on) { num += c.tb; den += c.tn * c.ob / c.on; n++; }
  const ratio = num / den, dens = Math.exp(-(top - eSum / eN) / B3.tune.BALL.air.height), mlbLoss = 1 - 0.82;
  const scale = (1 - dens) / mlbLoss, lo = 1 - (1 - T.ci[0]) * scale, hi = 1 - (1 - T.ci[1]) * scale;
  return {
    id: 'L1.air.pitch_break_ratio', stat: 'break magnitude at the thinnest-air park (' + top + ' ft, density ' + r3(dens) + ') over the same pitchers elsewhere',
    mlb: r3(T.v) + ' [' + r3(T.ci[0]) + ', ' + r3(T.ci[1]) + '] at Coors (0.82); scaled here ' + r3(1 - (1 - T.v) * scale) + ' [' + r3(lo) + ', ' + r3(hi) + ']',
    mlb_n: t.n, engine: String(r3(ratio)), n, verdict: ratio >= lo && ratio <= hi ? 'pass' : 'miss'
  };
}

// ---- printing ----
function text(o, tab) {
  const L = [];
  L.push(`pitch ladders: ${o.games} games (seed ${o.seed}, ${o.seasons} season${o.seasons > 1 ? 's' : ''}), ${o.pitches} pitches, ${o.pitchers} pitcher-seasons; ${o.align} log mismatches`);
  L.push('per-pitch columns: ' + Object.entries(COLUMNS).map(([k, v]) => k + (v === NB ? ' (' + NB + ')' : '')).join(', '));
  for (const r of tab) {
    if (r.section) { L.push('', '== ' + r.section + ' =='); continue; }
    L.push(`${r.verdict === 'pass' ? 'PASS' : r.verdict === 'miss' ? 'MISS' : '  --'}  ${r.id}: ${r.stat}`);
    L.push(`        MLB    ${r.mlb}${r.mlb_n ? '  (n ' + (Array.isArray(r.mlb_n) ? r.mlb_n.join('/') : r.mlb_n) + ')' : ''}`);
    L.push(`        engine ${r.engine}${r.n ? '  (n ' + r.n + ')' : ''}`);
  }
  const c = { pass: 0, miss: 0 }; c[NB] = 0;
  for (const r of tab) if (r.verdict) c[r.verdict]++;
  L.push('', `${c.pass} pass, ${c.miss} miss, ${c[NB]} not built`);
  return L.join('\n');
}

async function main() {
  const o = args(), t0 = Date.now();
  if (!(o.games > 0)) throw new Error('pitchladder: --games must be a positive number');
  const run = play(o);
  perceive(run.rows);
  run.gsoft = await GSOFT.measure(run.rows, run.B3, run.B3.rng.create('G-SOFT ' + o.seed), null);
  const tab = ladders(run);
  const info = { games: o.games, seed: String(o.seed), seasons: run.seasons, pitches: run.rows.length, pitchers: new Set(run.rows.map((r) => r.y + ':' + r.pid)).size, align: run.bad.align };
  const flight = S.quantiles(run.rows.filter((r) => r.type === 'FF').map((r) => r.ms)), perc = S.quantiles(run.rows.filter((r) => r.type === 'FF').map((r) => r.perc));
  info.ff_flight_ms = fmtP(flight); info.ff_perceived_mph = fmtP(perc);
  if (o.json) {
    const js = JSON.stringify(Object.assign({ tool: 'tools/pitchladder.js', columns: COLUMNS }, info, { rows: tab.filter((r) => !r.section).map((r) => { const x = Object.assign({}, r); delete x.e; return x; }) }), null, 1) + '\n';
    if (o.json === true) { process.stdout.write(js); return; }
    fs.writeFileSync(o.json, js);
  }
  console.log(text(Object.assign({}, info), tab));
  console.log(`four-seam flight time, ms (5/25/50/75/95): ${info.ff_flight_ms}; perceived speed, mph: ${info.ff_perceived_mph}`);
  console.log(`(${Math.round((Date.now() - t0) / 1000)} s)`);
  if (run.bad.align) process.exitCode = 1;
}

if (require.main === module) main().catch((e) => { console.error(e); process.exit(1); });
module.exports = { play, ladders, COLUMNS };
