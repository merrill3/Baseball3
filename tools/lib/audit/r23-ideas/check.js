// Ideas 2-4 against cache v2 (read-only). node check.js CACHE
'use strict';
const cache = require('../cache');
const dir = process.argv[2];
const COLS = ['game_pk','game_date','pitcher','batter','pitch_type','release_speed','ivb','hb','plate_x','plate_z','sz_top','sz_bot',
 'description','bb_type','events','launch_speed','launch_angle','hc_x','hc_y','hit_distance_sc','inplay','bunt','swing','whiff','stand',
 'estimated_woba_using_speedangle','home_team','bat_speed','intercept_ball_minus_batter_pos_y_inches'];
const rows = [];
(async () => {
  await cache.each(dir, (r) => {
    if (!r.pitch_type || r.plate_x === null) return;
    rows.push({ g: r.game_pk, y: +String(r.game_date).slice(0, 4), d: r.game_date, p: r.pitcher, b: r.batter, t: r.pitch_type, v: r.release_speed,
      ivb: r.ivb, hb: r.hb, x: r.plate_x, z: r.plate_z, top: r.sz_top, bot: r.sz_bot, sw: r.swing, ip: r.inplay && !r.bunt ? 1 : 0,
      bb: r.bb_type, ev: r.events, es: r.launch_speed, la: r.launch_angle, hx: r.hc_x, hy: r.hc_y, dist: r.hit_distance_sc,
      xw: r.estimated_woba_using_speedangle, home: r.home_team, cy: r.intercept_ball_minus_batter_pos_y_inches });
  }, { cols: COLS });
  console.error('rows', rows.length);
  const mean = (a) => a.reduce((s, x) => s + x, 0) / a.length;
  const corr = (a, b) => { const ma = mean(a), mb = mean(b); let sab = 0, saa = 0, sbb = 0; for (let i = 0; i < a.length; i++) { sab += (a[i]-ma)*(b[i]-mb); saa += (a[i]-ma)**2; sbb += (b[i]-mb)**2; } return sab / Math.sqrt(saa * sbb); };
  // grid cell 3x3 in zone (normalized), plus outside ring -> 9 inside cells + 'o'
  const cell = (r) => { const zn = (r.z - r.bot) / (r.top - r.bot); if (Math.abs(r.x) > 0.83 || zn < 0 || zn > 1) return 9;
    const cx = Math.min(2, Math.floor((r.x + 0.83) / (1.66 / 3))), cz = Math.min(2, Math.floor(zn * 3)); return cz * 3 + cx; };
  for (const r of rows) { r.c = cell(r); r.xs = r.x * (r.stand === 'L' ? -1 : 1); }
  // ---------- Idea 2: unexpected movement -> weaker contact ----------
  const key = (r) => r.p + '|' + r.y + '|' + r.t;
  const M = new Map();
  for (const r of rows) { if (r.ivb === null || r.hb === null || r.v === null) continue; let m = M.get(key(r)); if (!m) M.set(key(r), m = { n: 0, i: 0, h: 0, v: 0 }); m.n++; m.i += r.ivb; m.h += r.hb; m.v += r.v; }
  // league EV mean on contact by (type x cell) for residuals
  const L = new Map();
  const bip = rows.filter((r) => r.ip && r.es !== null);
  for (const r of bip) { const k = r.t + '|' + r.c; let m = L.get(k); if (!m) L.set(k, m = { n: 0, s: 0, x: 0, xn: 0 }); m.n++; m.s += r.es; if (r.xw !== null) { m.x += r.xw; m.xn++; } }
  const res = [];
  for (const r of bip) { const m = M.get(key(r)); if (!m || m.n < 100 || r.ivb === null) continue; const l = L.get(r.t + '|' + r.c);
    const dv = Math.hypot(r.ivb - m.i / m.n, r.hb - m.h / m.n); res.push({ dv, e: r.es - l.s / l.n, xw: r.xw === null ? null : r.xw - l.x / l.xn, r }); }
  res.sort((a, b) => a.dv - b.dv);
  console.log('IDEA 2: balls in play by the pitch\'s break away from its pitcher-season-type mean (in), EV and xwOBAcon residual vs type x location');
  for (let q = 0; q < 10; q++) { const s = res.slice(Math.floor(q * res.length / 10), Math.floor((q + 1) * res.length / 10));
    const xs = s.filter((o) => o.xw !== null); console.log('  decile', q + 1, 'dev', s[0].dv.toFixed(2) + '-' + s[s.length - 1].dv.toFixed(2), 'n', s.length, 'EV resid', mean(s.map((o) => o.e)).toFixed(2), 'xwOBAcon resid', mean(xs.map((o) => o.xw)).toFixed(4)); }
  // pitcher-season: SD of dev vs stable EV residual (split-half by game parity)
  const P = new Map();
  for (const o of res) { const k = o.r.p + '|' + o.r.y; let m = P.get(k); if (!m) P.set(k, m = { e: [0, 0], n: [0, 0], d: [] }); const h = o.r.g % 2; m.e[h] += o.e; m.n[h]++; m.d.push(o.dv); }
  const ps = [...P.values()].filter((m) => m.n[0] >= 120 && m.n[1] >= 120);
  const a = ps.map((m) => m.e[0] / m.n[0]), b = ps.map((m) => m.e[1] / m.n[1]), sd = ps.map((m) => mean(m.d)), tot = ps.map((m) => (m.e[0] + m.e[1]) / (m.n[0] + m.n[1]));
  const r0 = corr(a, b); console.log('  pitcher-seasons (240+ BIP)', ps.length, 'split-half r of EV residual', r0.toFixed(3), 'SB', (2 * r0 / (1 + r0)).toFixed(3),
    '| r(mean break deviation, EV residual)', corr(sd, tot).toFixed(3));
  // contact depth: does deviation move the contact point (intercept y) ?
  const cy = res.filter((o) => o.r.cy !== null); if (cy.length) { const lo = cy.filter((o) => o.dv < 1), hi = cy.filter((o) => o.dv > 3);
    console.log('  contact point depth (in, intercept y): dev<1 in', mean(lo.map((o) => o.r.cy)).toFixed(2), 'sd', Math.sqrt(mean(lo.map((o) => o.r.cy ** 2)) - mean(lo.map((o) => o.r.cy)) ** 2).toFixed(2), '| dev>3 in', mean(hi.map((o) => o.r.cy)).toFixed(2), 'sd', Math.sqrt(mean(hi.map((o) => o.r.cy ** 2)) - mean(hi.map((o) => o.r.cy)) ** 2).toFixed(2), 'n', lo.length, hi.length); }
  // ---------- Idea 3: hitter hot zones ----------
  console.log('IDEA 3: hitter hot zones (xwOBAcon residual vs league type x cell, by 9 in-zone cells mirrored for side)');
  const cellM = (r) => r.c === 9 ? 9 : (r.stand === 'L' ? Math.floor(r.c / 3) * 3 + (2 - r.c % 3) : r.c);
  const H = new Map();
  for (const o of res) { if (o.xw === null) continue; const r = o.r, c = cellM(r); if (c === 9) continue; const k = r.b + '|' + r.y; let m = H.get(k);
    if (!m) H.set(k, m = { s: [[], []], all: [0, 0] }); const h = r.g % 2; (m.s[h][c] = m.s[h][c] || []).push(o.xw); }
  const shape = (arr) => { const v = arr.map((x) => (x && x.length >= 8 ? mean(x) : null)); const ok = v.filter((x) => x !== null); if (ok.length < 9) return null; const mu = mean(ok); return v.map((x) => x - mu); };
  const rs = [], rsShuf = []; const hs = [];
  for (const m of H.values()) { const A = shape(m.s[0]), B = shape(m.s[1]); if (!A || !B) continue; hs.push([A, B]); rs.push(corr(A, B)); }
  for (let i = 0; i < hs.length; i++) rsShuf.push(corr(hs[i][0], hs[(i + 7) % hs.length][1]));
  console.log('  hitter-seasons with 8+ BIP in every cell in both halves', hs.length, 'mean split-half r of the zone shape', mean(rs).toFixed(3), '(other hitters, placebo', mean(rsShuf).toFixed(3) + ')');
  // year to year on the same hitter
  const byB = new Map(); for (const [k, m] of H) { const [b, y] = k.split('|'); const all = []; for (let c = 0; c < 9; c++) all[c] = [].concat(m.s[0][c] || [], m.s[1][c] || []); const s = shape(all); if (s) (byB.get(b) || byB.set(b, {}).get(b))[y] = s; }
  const yy = []; for (const v of byB.values()) { if (v[2024] && v[2025]) yy.push(corr(v[2024], v[2025])); if (v[2025] && v[2026]) yy.push(corr(v[2025], v[2026])); }
  console.log('  year-to-year r of the zone shape, same hitter', mean(yy).toFixed(3), 'n', yy.length);
  // do hitters already swing more at their own hot cells? (2nd half swing rate in 1st-half hot vs cold cells, relative to league cell swing rates)
  const LS = new Array(9).fill(0).map(() => [0, 0]); for (const r of rows) { const c = cellM(r); if (c < 9) { LS[c][0] += r.sw; LS[c][1]++; } }
  const SW = new Map(); for (const r of rows) { const c = cellM(r); if (c === 9) continue; const k = r.b + '|' + r.y; let m = SW.get(k); if (!m) SW.set(k, m = Array.from({ length: 9 }, () => [0, 0])); if (r.g % 2 === 1) { m[c][0] += r.sw; m[c][1]++; } }
  const sel = []; const xwT = [];
  for (const [k, m] of H) { const A = shape(m.s[0]); const s = SW.get(k); if (!A || !s) continue; const ord = A.map((v, i) => [v, i]).sort((p, q) => q[0] - p[0]); const hot = ord.slice(0, 3).map((p) => p[1]), cold = ord.slice(6).map((p) => p[1]);
    const rel = (cs) => mean(cs.map((c) => s[c][1] ? s[c][0] / s[c][1] - LS[c][0] / LS[c][1] : 0)); sel.push(rel(hot) - rel(cold));
    const B = m.s[1]; const all = [].concat(...B.filter(Boolean)); xwT.push(mean(all)); }
  console.log('  2nd-half swing rate, own 1st-half hot cells minus cold, beyond league: mean', (100 * mean(sel)).toFixed(2), 'pts; r(selectivity, 2nd-half xwOBAcon resid)', corr(sel, xwT).toFixed(3), 'n', sel.length);
  // ---------- Idea 4: liners, roll before pickup ----------
  console.log('IDEA 4: line drives landing in the outfield: where fielded (hc, ~2.5 ft a unit) against where they landed (hit_distance_sc)');
  const LD = bip.filter((r) => r.bb === 'line_drive' && r.dist !== null && r.hx !== null && r.home !== 'COL' && /single|double/.test(r.ev || ''));
  for (const [lo, hi] of [[180, 230], [230, 280], [280, 330]]) { for (const e of ['single', 'double']) { const s = LD.filter((r) => r.dist >= lo && r.dist < hi && r.ev === e);
      const roll = s.map((r) => 2.5 * Math.hypot(r.hx - 125.42, 198.27 - r.hy) - r.dist); console.log('  land', lo + '-' + hi, e.padEnd(6), 'n', s.length, 'fielded minus landed (ft) mean', mean(roll).toFixed(1), 'median', roll.sort((p, q) => p - q)[roll.length >> 1].toFixed(1)); }
    const all = LD.filter((r) => r.dist >= lo && r.dist < hi); console.log('    doubles share', (100 * all.filter((r) => r.ev === 'double').length / all.length).toFixed(1) + '%'); }
})();
