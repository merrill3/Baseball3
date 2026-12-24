// Beside rec.js: a pitch's own rise, approach angle, that against its type's usual at its speed and place, and release height -> OUT.x9b (4 float32 a pitch, .rec's order). It only reads.   node -r hook.js -r rec.js -r hook9.js -r ext.js season.js ...
'use strict';
const M = require('module'), fs = require('fs'), load = M._load;
M._load = function (q, parent) {
  const m = load.apply(this, arguments);
  if (/\/count$/.test(q) && m.read && parent && /rule\/season\.js$/.test(parent.filename) && !m.read.x9) {
    const r0 = m.read; m.read = function (rows) { const f = new Float32Array(4 * rows.length); rows.forEach((r, i) => { f[4 * i] = r.ivb; f[4 * i + 1] = r.vaa; f[4 * i + 2] = r.dvaa; f[4 * i + 3] = r.rz; }); fs.writeFileSync(process.argv.slice(2).filter((a) => !a.startsWith('--'))[1].replace(/\.json$/, '.x9b'), Buffer.from(f.buffer)); return r0.apply(this, arguments); };
    for (const k of ['b2', 'r5', 't9']) if (r0[k]) m.read[k] = 1; m.read.x9 = 1;
  }
  return m;
};
