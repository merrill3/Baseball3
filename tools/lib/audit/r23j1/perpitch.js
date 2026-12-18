// R2.3j1 (docs/overhaul/phase2-r23.md 6.2, Gate 1 and Lift measured): the per-pitch read, on cache v2 or an engine cache.
//   node perpitch.js CACHE [--years=2024,2025,2026] [--json=FILE]
// (a) the misread proxy: how far this pitch's break (ivb, hb) strays from the pitcher-season's usual for the type (219b's idea 2);
// (b) the tunnel proxy (MLB only: the engine cache has no release point or path): the distance (inches) at 20 ft past the 50 ft mark
//     between this pitch's path and the previous pitch's in the same PA (H3's pairs), for pitches of a different type than the one
//     before (H3's matched = its lowest tercile);
// each against exit speed, launch angle, spray (pulled / center / opposite, 15 deg), the opposite share of fly balls (25-50 deg),
// whiff per swing and chase (a swing at a pitch out of the zone: Savant's shadow-out, chase or waste), every outcome residualized
// by its stratum: type (8, folded) x location (5 x 5 cells, mirrored for the batter's side) x count (12).
// (c) fly balls (25-50 deg) going the opposite way, by exit speed and by the timing columns: contact depth
//     (intercept_ball_minus_batter_pos_y_inches), attack direction, bat speed.
// Measuring only (Claude's defaults: the strata, the 15 deg spray classes as r23d4/flydir.js, the deciles, n >= 100 for a
// pitcher-season-type's usual break, the chase definition).
'use strict';
const fs = require('fs');
const cache = require('../cache');

const dir = process.argv[2];
const arg = (k, d) => { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; };
const years = arg('years', null) ? arg('years').split(',').map(Number) : null;
const man = cache.manifest(dir), has = (c) => man.columns.some((x) => x.name === c);
const TY = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'], FOLD = { KC: 'CU', SV: 'CU', CS: 'CU', FO: 'FS', SC: 'FS' };
const TI = (t) => { const i = TY.indexOf(t); return i >= 0 ? i : TY.indexOf(FOLD[t]); };
const OUTZ = { shadowOut: 1, chase: 1, waste: 1 };
const COLS = ['game_pk', 'game_date', 'at_bat_number', 'pitch_number', 'pitcher', 'batter', 'stand', 'balls', 'strikes', 'pitch_type', 'plate_x', 'plate_z',
  'sz_top', 'sz_bot', 'ivb', 'hb', 'zone', 'swing', 'whiff', 'inplay', 'bunt', 'launch_speed', 'launch_angle', 'hc_x', 'hc_y', 'events', 'bb_type',
  'intercept_ball_minus_batter_pos_y_inches', 'attack_direction', 'bat_speed', 'release_pos_x', 'release_pos_z', 'vx0', 'vy0', 'vz0', 'ax', 'ay', 'az', 'spray'].filter(has);
const fin = Number.isFinite;

function path20(r) { // H3's: position (ft) at 20 ft after the 50 ft mark
  if (![r.vy0, r.ay, r.vx0, r.vz0, r.ax, r.az, r.release_pos_x, r.release_pos_z].every(fin)) return null;
  const disc = r.vy0 * r.vy0 - 40 * r.ay; if (disc < 0 || r.ay === 0) return null; const t = (-r.vy0 - Math.sqrt(disc)) / r.ay;
  return [r.release_pos_x + r.vx0 * t + 0.5 * r.ax * t * t, r.release_pos_z + r.vz0 * t + 0.5 * r.az * t * t];
}
function cell(x, z, top, bot, stand) { // 5 x 5: off-inside, inside, middle, away, off-away (mirrored) x off-high .. off-low
  if (![x, z, top, bot].every(fin) || top <= bot) return -1;
  const xs = stand === 'L' ? -x : x, zn = (z - bot) / (top - bot), hw = 0.83;
  const cx = xs < -hw ? 0 : xs > hw ? 4 : 1 + Math.min(2, Math.floor((xs + hw) / (2 * hw / 3)));
  const cz = zn > 1 ? 0 : zn < 0 ? 4 : 1 + Math.min(2, Math.floor((1 - zn) * 3));
  return cx * 5 + cz;
}

(async () => {
  const P = []; // compact pitch records
  let prev = null;
  await cache.each(dir, (r) => {
    const t = TI(r.pitch_type), y = +String(r.game_date).slice(0, 4);
    const pth = path20(r);
    const same = prev && prev.g === r.game_pk && prev.ab === r.at_bat_number && prev.pn + 1 === r.pitch_number;
    let tun = null, sameT = null;
    if (same && pth && prev.pth && t >= 0 && prev.t >= 0) { tun = 12 * Math.hypot(pth[0] - prev.pth[0], pth[1] - prev.pth[1]); sameT = t === prev.t ? 1 : 0; }
    prev = { g: r.game_pk, ab: r.at_bat_number, pn: r.pitch_number, pth, t };
    if (t < 0 || !fin(r.balls) || !fin(r.strikes)) return;
    const c = cell(r.plate_x, r.plate_z, r.sz_top, r.sz_bot, r.stand); if (c < 0) return;
    const o = { p: r.pitcher, y, t, k: (t * 25 + c) * 12 + Math.min(3, r.balls) * 3 + Math.min(2, r.strikes), ivb: r.ivb, hb: r.hb, tun, sameT,
      sw: r.swing ? 1 : 0, wh: r.whiff ? 1 : 0, out: OUTZ[r.zone] ? 1 : 0, ip: r.inplay && !r.bunt ? 1 : 0, g: r.game_pk };
    if (o.ip && fin(r.launch_speed) && fin(r.launch_angle)) {
      o.ev = r.launch_speed; o.la = r.launch_angle;
      const sp = fin(r.hc_x) && fin(r.hc_y) ? Math.atan2(r.hc_x - 125.42, 198.27 - r.hc_y) * 180 / Math.PI : fin(r.spray) ? r.spray : null;
      if (sp !== null) { const pl = r.stand === 'L' ? sp : -sp; o.dir = pl > 15 ? 0 : pl < -15 ? 2 : 1; }
      o.hr = r.events === 'home_run' ? 1 : 0;
      o.depth = fin(r.intercept_ball_minus_batter_pos_y_inches) ? r.intercept_ball_minus_batter_pos_y_inches : null;
      o.adir = fin(r.attack_direction) ? (r.stand === 'L' ? -r.attack_direction : r.attack_direction) : null;
      o.bs = fin(r.bat_speed) ? r.bat_speed : null;
    }
    P.push(o);
  }, { cols: COLS, years: years || undefined });
  console.log('pitches ' + P.length + (years ? ' (' + years.join(', ') + ')' : ''));
  const OUT = {};

  // the outcomes and their strata means
  const Y = {
    ev: (o) => o.ev, la: (o) => o.la, pull: (o) => (o.dir === undefined ? undefined : o.dir === 0 ? 1 : 0), oppo: (o) => (o.dir === undefined ? undefined : o.dir === 2 ? 1 : 0),
    flyOppo: (o) => (o.dir === undefined || o.la < 25 || o.la > 50 ? undefined : o.dir === 2 ? 1 : 0),
    whiff: (o) => (o.sw ? o.wh : undefined), chase: (o) => (o.out ? o.sw : undefined), swing: (o) => o.sw,
  };
  const S = {};
  for (const k in Y) { const m = new Map(); for (const o of P) { const v = Y[k](o); if (v === undefined || !fin(v)) continue; const a = m.get(o.k) || [0, 0]; a[0] += v; a[1]++; m.set(o.k, a); } S[k] = m; }
  const resid = (k, o) => { const v = Y[k](o); if (v === undefined || !fin(v)) return null; const a = S[k].get(o.k); return a[1] < 5 ? null : v - a[0] / a[1]; };

  const table = (name, recs, xOf, unit) => {
    const R = recs.map((o) => [xOf(o), o]).filter((p) => fin(p[0])).sort((a, b) => a[0] - b[0]);
    const rows = [];
    console.log('\n' + name + ' (' + R.length + ' pitches; residuals against type x location x count; whiff, chase, pull and oppo in points)');
    console.log('  tenth  ' + unit.padEnd(11) + '    EV      LA    pull   oppo  flyOppo  whiff  chase   n(BIP)');
    for (let q = 0; q < 10; q++) {
      const s = R.slice(Math.floor(q * R.length / 10), Math.floor((q + 1) * R.length / 10)), row = { q: q + 1, lo: s[0][0], hi: s[s.length - 1][0] };
      for (const k of ['ev', 'la', 'pull', 'oppo', 'flyOppo', 'whiff', 'chase']) { let a = 0, n = 0; for (const [, o] of s) { const v = resid(k, o); if (v !== null) { a += v; n++; } } row[k] = n ? a / n : null; row['n_' + k] = n; }
      rows.push(row);
      const f = (k, m, d) => (row[k] === null ? '   -  ' : (row[k] * m >= 0 ? '+' : '') + (row[k] * m).toFixed(d)).padStart(7);
      console.log('  ' + String(q + 1).padStart(4) + '  ' + (row.lo.toFixed(2) + '-' + row.hi.toFixed(2)).padEnd(13) + f('ev', 1, 2) + f('la', 1, 2) + f('pull', 100, 2) + f('oppo', 100, 2) + f('flyOppo', 100, 2) + f('whiff', 100, 2) + f('chase', 100, 2) + String(row.n_ev).padStart(9));
    }
    // the slope per unit of x (least squares on the residuals)
    const slope = {};
    for (const k of ['ev', 'la', 'pull', 'oppo', 'flyOppo', 'whiff', 'chase']) {
      let n = 0, sx = 0, sy = 0, sxx = 0, sxy = 0;
      for (const [x, o] of R) { const v = resid(k, o); if (v === null) continue; n++; sx += x; sy += v; sxx += x * x; sxy += x * v; }
      const b = (n * sxy - sx * sy) / (n * sxx - sx * sx), a = (sy - b * sx) / n;
      let ss = 0; for (const [x, o] of R) { const v = resid(k, o); if (v === null) continue; ss += (v - a - b * x) ** 2; }
      const se = Math.sqrt(ss / (n - 2) / (sxx - sx * sx / n));
      slope[k] = { b, se, n };
    }
    console.log('  slope a ' + unit + ': ' + Object.entries(slope).map(([k, s]) => k + ' ' + (s.b * (['ev', 'la'].includes(k) ? 1 : 100)).toFixed(3) + ' +- ' + (s.se * (['ev', 'la'].includes(k) ? 1 : 100)).toFixed(3)).join(', '));
    return { rows, slope };
  };

  // (a) the misread proxy
  const M = new Map();
  for (const o of P) { if (!fin(o.ivb) || !fin(o.hb)) continue; const key = o.p + '|' + o.y + '|' + o.t; const m = M.get(key) || { n: 0, i: 0, h: 0 }; m.n++; m.i += o.ivb; m.h += o.hb; M.set(key, m); }
  for (const o of P) { if (!fin(o.ivb) || !fin(o.hb)) continue; const m = M.get(o.p + '|' + o.y + '|' + o.t); if (m.n >= 100) o.dev = Math.hypot(o.ivb - m.i / m.n, o.hb - m.h / m.n); }
  OUT.misread = table('(a) THE MISREAD PROXY: the break away from the pitcher-season-type usual', P, (o) => o.dev, 'inches');
  OUT.misreadByType = {};
  for (let t = 0; t < TY.length; t++) {
    const sub = P.filter((o) => o.t === t && fin(o.dev)); if (sub.length < 20000) continue;
    let n = 0, sx = 0, sy = 0, sxx = 0, sxy = 0; for (const o of sub) { const v = resid('ev', o); if (v === null) continue; n++; sx += o.dev; sy += v; sxx += o.dev * o.dev; sxy += o.dev * v; }
    OUT.misreadByType[TY[t]] = { evSlope: (n * sxy - sx * sy) / (n * sxx - sx * sx), nBip: n };
  }
  console.log('  EV slope a inch by type: ' + Object.entries(OUT.misreadByType).map(([t, s]) => t + ' ' + s.evSlope.toFixed(3) + ' (' + s.nBip + ')').join(', '));

  // (b) the tunnel proxy
  if (P.some((o) => o.tun !== null)) {
    OUT.tunnel = table('(b) THE TUNNEL PROXY: the early-path distance from the previous pitch, different type only', P.filter((o) => o.sameT === 0), (o) => o.tun, 'inches');
    const st = P.filter((o) => o.sameT === 1);
    const mr = (k, arr) => { let a = 0, n = 0; for (const o of arr) { const v = resid(k, o); if (v !== null) { a += v; n++; } } return n ? a / n : null; };
    OUT.tunnelSameType = Object.fromEntries(['ev', 'la', 'oppo', 'whiff', 'chase'].map((k) => [k, mr(k, st)]));
    console.log('  after a same-type pitch (reference): ' + Object.entries(OUT.tunnelSameType).map(([k, v]) => k + ' ' + (v * (['ev', 'la'].includes(k) ? 1 : 100)).toFixed(2)).join(', '));
  } else console.log('\n(b) the tunnel proxy: no release point or path in this cache');

  // (c) fly balls going the opposite way, by exit speed and by timing
  const fly = P.filter((o) => o.ev !== undefined && o.dir !== undefined && o.la >= 25 && o.la <= 50);
  const C = { n: fly.length, byEv: [], byDepth: [], byAdir: [], dirDepth: {} };
  console.log('\n(c) FLY BALLS (25-50 deg) ' + fly.length + '; opposite ' + (100 * fly.filter((o) => o.dir === 2).length / fly.length).toFixed(1) + ' %');
  const oppo = fly.filter((o) => o.dir === 2);
  for (const [lo, hi] of [[0, 85], [85, 90], [90, 95], [95, 100], [100, 105], [105, 130]]) {
    const s = oppo.filter((o) => o.ev >= lo && o.ev < hi), a = fly.filter((o) => o.ev >= lo && o.ev < hi);
    C.byEv.push({ lo, hi, shareOfOppo: s.length / oppo.length, oppoShareOfBin: s.length / a.length, hr: s.filter((o) => o.hr).length / Math.max(1, s.length) });
  }
  console.log('  opposite fly balls by exit speed: ' + C.byEv.map((b) => b.lo + '-' + b.hi + ' ' + (100 * b.shareOfOppo).toFixed(1) + ' % (oppo share of the bin ' + (100 * b.oppoShareOfBin).toFixed(1) + ', HR ' + (100 * b.hr).toFixed(1) + ')').join('; '));
  C.oppo100 = oppo.filter((o) => o.ev >= 100).length / oppo.length;
  console.log('  opposite fly balls at 100+ mph: ' + (100 * C.oppo100).toFixed(1) + ' %; mean EV oppo / center / pulled ' + [2, 1, 0].map((d) => { const s = fly.filter((o) => o.dir === d); return (s.reduce((a, o) => a + o.ev, 0) / s.length).toFixed(1); }).join(' / '));
  const fd = fly.filter((o) => fin(o.depth));
  if (fd.length > 1000) {
    fd.sort((a, b) => a.depth - b.depth);
    for (const d of [0, 1, 2]) { const s = fd.filter((o) => o.dir === d); C.dirDepth[['pulled', 'center', 'oppo'][d]] = s.reduce((a, o) => a + o.depth, 0) / s.length; }
    console.log('  contact depth (in, intercept y; ' + fd.length + ' fly balls with it): mean pulled / center / oppo ' + ['pulled', 'center', 'oppo'].map((k) => C.dirDepth[k].toFixed(2)).join(' / '));
    for (let q = 0; q < 5; q++) {
      const s = fd.slice(Math.floor(q * fd.length / 5), Math.floor((q + 1) * fd.length / 5)), so = s.filter((o) => o.dir === 2);
      C.byDepth.push({ lo: s[0].depth, hi: s[s.length - 1].depth, oppo: so.length / s.length, pulled: s.filter((o) => o.dir === 0).length / s.length, ev: s.reduce((a, o) => a + o.ev, 0) / s.length, oppoEv: so.reduce((a, o) => a + o.ev, 0) / Math.max(1, so.length), oppo100: so.filter((o) => o.ev >= 100).length / Math.max(1, so.length) });
    }
    console.log('  by contact depth fifth (deep -> out front): ' + C.byDepth.map((b) => b.lo.toFixed(1) + '..' + b.hi.toFixed(1) + ' oppo ' + (100 * b.oppo).toFixed(1) + ' %, pulled ' + (100 * b.pulled).toFixed(1) + ' %, EV ' + b.ev.toFixed(1) + ', oppo EV ' + b.oppoEv.toFixed(1) + ' (100+ ' + (100 * b.oppo100).toFixed(1) + ' %)').join('\n    '));
  } else console.log('  no contact depth in this cache');
  const fa = fly.filter((o) => fin(o.adir));
  if (fa.length > 1000) {
    fa.sort((a, b) => a.adir - b.adir);
    for (let q = 0; q < 5; q++) { const s = fa.slice(Math.floor(q * fa.length / 5), Math.floor((q + 1) * fa.length / 5)), so = s.filter((o) => o.dir === 2); C.byAdir.push({ lo: s[0].adir, hi: s[s.length - 1].adir, oppo: so.length / s.length, oppoEv: so.reduce((a, o) => a + o.ev, 0) / Math.max(1, so.length) }); }
    console.log('  by attack direction fifth (mirrored for side): ' + C.byAdir.map((b) => b.lo.toFixed(1) + '..' + b.hi.toFixed(1) + ' oppo ' + (100 * b.oppo).toFixed(1) + ' %, oppo EV ' + b.oppoEv.toFixed(1)).join('; '));
  }
  const fb = oppo.filter((o) => fin(o.bs)), fbp = fly.filter((o) => o.dir === 0 && fin(o.bs));
  if (fb.length > 1000) console.log('  bat speed: oppo fly balls ' + (fb.reduce((a, o) => a + o.bs, 0) / fb.length).toFixed(2) + ', pulled ' + (fbp.reduce((a, o) => a + o.bs, 0) / fbp.length).toFixed(2) + ' mph');
  OUT.fly = C;
  const j = arg('json', null); if (j) fs.writeFileSync(j, JSON.stringify(OUT, null, 1) + '\n');
})();
