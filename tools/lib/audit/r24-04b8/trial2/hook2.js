// Writes B3.swg (probe2.py: 8 float32 a swing) beside a season as OUT.swg.   node -r .../r24-04b2/hook.js -r .../rec.js -r .../r24-04b4/hook.js -r .../trial2/hook2.js season.js ...
'use strict';
const M = require('module'), fs = require('fs'), load = M._load;
M._load = function (q, parent) {
  const m = load.apply(this, arguments);
  if (/\/count$/.test(q) && m.read && parent && /rule\/season\.js$/.test(parent.filename) && !m.read.t2) {
    const r0 = m.read; m.read = function () { const p = globalThis.__b3rule.B3.swg; if (p) fs.writeFileSync(process.argv.slice(2).filter((a) => !a.startsWith('--'))[1].replace(/\.json$/, '.swg'), Buffer.from(Float32Array.from(p).buffer)); return r0.apply(this, arguments); }; m.read.t2 = 1; for (const k of ['b2', 'r5', 'b4']) if (r0[k]) m.read[k] = 1;
  }
  return m;
};
