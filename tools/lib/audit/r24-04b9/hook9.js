// Writes B3.s9 (probe9.py: 18 float32 a swing) beside a season as OUT.s9, and B3.q9 (the hitter's Barrel, one a swing) as OUT.q9.   node -r .../r24-04b2/hook.js -r .../rec.js -r .../r24-04b9/hook9.js season.js ...
'use strict';
const M = require('module'), fs = require('fs'), load = M._load;
M._load = function (q, parent) {
  const m = load.apply(this, arguments);
  if (/\/count$/.test(q) && m.read && parent && /rule\/season\.js$/.test(parent.filename) && !m.read.t9) {
    const r0 = m.read; m.read = function () { const p = globalThis.__b3rule.B3.s9; if (p) fs.writeFileSync(process.argv.slice(2).filter((a) => !a.startsWith('--'))[1].replace(/\.json$/, '.s9'), Buffer.from(Float32Array.from(p).buffer)); const w = globalThis.__b3rule.B3.q9; if (w) fs.writeFileSync(process.argv.slice(2).filter((a) => !a.startsWith('--'))[1].replace(/\.json$/, '.q9'), Buffer.from(Float32Array.from(w).buffer)); return r0.apply(this, arguments); }; m.read.t9 = 1; for (const k of ['b2', 'r5', 'b4']) if (r0[k]) m.read[k] = 1;
  }
  return m;
};
