// The architect's Mastery check (state.md 388): per pitcher-season-type (250+ pitches, 80+ swings) from cache v2: movement size, its
// consistency (SD of IVB and HB), release and location spread, whiff a swing, run value a 100. node mastery.js CACHE OUT.json, then
// node analyze.js OUT.json and node an2.js OUT.json.
// Per pitcher-season-type: movement size vs movement consistency vs value. Reads cache v2.
const cache = require('../cache');
const dir = process.argv[2];
const TYPES = { FF: 1, SI: 1, SL: 1, ST: 1, CU: 1, KC: 1, CH: 1, FS: 1, FC: 1 };
const G = new Map();
(async () => {
  await cache.each(dir, (r) => {
    if (!TYPES[r.pitch_type] || r.ivb === null || r.hb === null || r.release_speed === null) return;
    const y = r.game_date.slice(0, 4), k = r.pitcher + '|' + y + '|' + r.pitch_type;
    let g = G.get(k); if (!g) G.set(k, g = { p: r.pitcher, y, t: r.pitch_type, R: r.p_throws, n: 0, iv: 0, iv2: 0, hb: 0, hb2: 0, v: 0, rx: 0, rx2: 0, rz: 0, rz2: 0, px: 0, px2: 0, pz: 0, pz2: 0, sw: 0, wh: 0, re: 0, nre: 0, sp: 0, nsp: 0, pz12: 0, npz: 0, aa: 0, naa: 0, va: 0, nva: 0 });
    const hb = r.hb; // the cache's hb is already arm side + for both hands (state.md 410 fixed a second flip here)
    g.n++; g.iv += r.ivb; g.iv2 += r.ivb * r.ivb; g.hb += hb; g.hb2 += hb * hb; g.v += r.release_speed;
    if (r.release_pos_x !== null) { const x = r.p_throws === 'R' ? r.release_pos_x : -r.release_pos_x; g.rx += x; g.rx2 += x * x; g.rz += r.release_pos_z; g.rz2 += r.release_pos_z ** 2; }
    if (r.plate_x !== null) { g.px += r.plate_x; g.px2 += r.plate_x ** 2; g.pz += r.plate_z; g.pz2 += r.plate_z ** 2; }
    if (r.release_spin_rate !== null) { g.sp += r.release_spin_rate; g.nsp++; }
    if (r.pfx_z !== null) { g.pz12 += r.pfx_z * 12; g.npz++; } if (r.arm_angle !== null) { g.aa += r.arm_angle; g.naa++; } if (r.vaa !== null) { g.va += r.vaa; g.nva++; }
    if (r.swing) { g.sw++; g.wh += r.whiff; }
    if (r.delta_run_exp !== null) { g.re += r.delta_run_exp; g.nre++; }
  }, { cols: ['game_date', 'pitcher', 'pitch_type', 'p_throws', 'ivb', 'hb', 'release_speed', 'release_pos_x', 'release_pos_z', 'plate_x', 'plate_z', 'release_spin_rate', 'swing', 'whiff', 'delta_run_exp', 'pfx_z', 'arm_angle', 'vaa'] });
  const sd = (s, s2, n) => Math.sqrt(Math.max(0, s2 / n - (s / n) ** 2));
  const rows = [];
  for (const g of G.values()) {
    if (g.n < 250 || g.sw < 80) continue;
    const n = g.n;
    rows.push({ key: g.p + '|' + g.t, y: g.y, t: g.t, ivb: g.iv / n, hb: g.hb / n, v: g.v / n, spin: g.sp / Math.max(1, g.nsp),
      ivbSd: sd(g.iv, g.iv2, n), hbSd: sd(g.hb, g.hb2, n), relSd: Math.hypot(sd(g.rx, g.rx2, n), sd(g.rz, g.rz2, n)) * 12,
      locSd: Math.hypot(sd(g.px, g.px2, n), sd(g.pz, g.pz2, n)) * 12, whiff: g.wh / g.sw, pfxz: g.pz12 / Math.max(1, g.npz), aa: g.naa ? g.aa / g.naa : null, vaa: g.va / Math.max(1, g.nva), rv100: -100 * g.re / g.nre, n });
  }
  require('fs').writeFileSync(process.argv[3], JSON.stringify(rows));
  console.log(rows.length + ' pitcher-season-types');
})();
