'use strict';
// R2.3s3: r23s1/spin.js with MOVE.spinType in the engine side (Spin on each type's quality line, MLB against the engine; state.md 252).
//   node tools/lib/audit/r23s3/spin.js CACHE [--json=FILE]
// MLB: pitcher-seasons with 100+ pitches of the type (2024-2026); his mean break less the type's model at his mean speed, arm angle and
// extension (B3.tune.moveModel, P2's), projected on the quality line (moveType dv, dh: + = a better pitch), against his spin less the
// model's rpm, in the league's SDs of that residual. Engine: Spin's inches a z on the line as the hooks read it in all (the rating's q carries
// spinQ a z and moveHook takes it back out, so the net is spinRel x the norm's break on the line), the same at every release (Claude's default: the norm's). Types folded as mlb.js
// except FO (left out, as P2). Claude's defaults.
const fs = require('fs');
const cache = require('../cache');
const { loadCore } = require('../../load');
const B3 = loadCore(), T = B3.tune;
const a = process.argv.slice(2);
const dir = a.find((s) => !s.startsWith('--'));
const jsonOut = (a.find((s) => s.startsWith('--json=')) || '').slice(7) || null;
const MAP = { FF: 'FF', SI: 'SI', FC: 'FC', SL: 'SL', ST: 'SL', SV: 'SL', CU: 'CU', KC: 'CU', CS: 'CU', CH: 'CH', FS: 'FS' };
const acc = {};
cache.each(dir, (r) => {
  const t = MAP[r.pitch_type];
  if (!t || ![r.release_speed, r.arm_angle, r.release_extension, r.release_spin_rate, r.ivb, r.hb].every(Number.isFinite)) return;
  const k = r.pitcher + '|' + String(r.game_date).slice(0, 4) + '|' + t;
  const s = acc[k] || (acc[k] = { t, n: 0, spd: 0, arm: 0, ext: 0, spin: 0, ivb: 0, hb: 0, st: r.pitch_type === 'ST' ? 1 : 0 });
  s.n++; s.spd += r.release_speed; s.arm += r.arm_angle; s.ext += r.release_extension; s.spin += r.release_spin_rate; s.ivb += r.ivb; s.hb += r.hb;
}, { cols: ['game_date', 'pitcher', 'pitch_type', 'release_speed', 'arm_angle', 'release_extension', 'release_spin_rate', 'ivb', 'hb'] }).then(() => {
  const mean = (x) => x.reduce((s, v) => s + v, 0) / x.length;
  const out = {};
  for (const t of ['FF', 'SI', 'FC', 'SL', 'CU', 'CH', 'FS']) {
    const K = T.moveType(t), rows = Object.values(acc).filter((s) => s.t === t && s.n >= 100);
    const pts = rows.map((s) => {
      const f = (k) => s[k] / s.n, m = T.moveModel(t, f('spd'), f('arm'), f('ext'));
      const rv = f('ivb') - m[0], rh = f('hb') - m[1];
      return { q: rv * K.dv + rh * K.dh, v: rv, h: rh, sp: f('spin') - m[2] };
    });
    const sdSp = Math.sqrt(mean(pts.map((p) => p.sp * p.sp)) - mean(pts.map((p) => p.sp)) ** 2);
    const corr = (y) => { const xs = pts.map((p) => p.sp), ys = pts.map(y), mx = mean(xs), my = mean(ys);
      let sxy = 0, sxx = 0, syy = 0; for (let i = 0; i < xs.length; i++) { sxy += (xs[i] - mx) * (ys[i] - my); sxx += (xs[i] - mx) ** 2; syy += (ys[i] - my) ** 2; }
      return { r: sxy / Math.sqrt(sxx * syy), slope: sxy / sxx * sdSp }; };
    const bd = K.norm[0] * K.dv + K.norm[1] * K.dh;
    out[t] = { n: pts.length, mlb: { line: corr((p) => p.q), v: corr((p) => p.v), h: corr((p) => p.h) },
      engine: { inchesPerZ: K.spinRel * bd * T.spinW(t), movePerZ: K.spinRel * bd * T.spinW(t) / K.unit, target: Math.round(corr((p) => p.q).slope * T.MOVE.spinLoad * 1000) / 1000, spinQ: K.spinQ, unit: K.unit },
      mlbMovePerZ: corr((p) => p.q).slope / K.unit };
  }
  const txt = JSON.stringify(out, (k, v) => (typeof v === 'number' ? Math.round(v * 1000) / 1000 : v), 1);
  if (jsonOut) fs.writeFileSync(jsonOut, txt + '\n');
  for (const t in out) { const o = out[t]; console.log(t, 'n', o.n, 'MLB line r', o.mlb.line.r, 'in/z', o.mlb.line.slope, '| v r', o.mlb.v.r, 'h r', o.mlb.h.r, '| engine in/z', o.engine.inchesPerZ, 'spinQ', o.engine.spinQ); }
});
