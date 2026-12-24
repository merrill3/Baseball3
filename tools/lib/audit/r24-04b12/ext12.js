// Writes B3.s12 (probe12.py) beside a season as OUT.s12.   node -r hook.js -r rec.js -r hook9.js -r 4b9b/ext.js -r ext12.js season.js ...
'use strict';
const M = require('module'), fs = require('fs'), load = M._load;
M._load = function (q, parent) {
  const m = load.apply(this, arguments);
  if (/\/count$/.test(q) && m.read && parent && /rule\/season\.js$/.test(parent.filename) && !m.read.x12) {
    const r0 = m.read; m.read = function () { const p = globalThis.__b3rule.B3.s12; if (p) fs.writeFileSync(process.argv.slice(2).filter((a) => !a.startsWith('--'))[1].replace(/\.json$/, '.s12'), Buffer.from(Float32Array.from(p).buffer)); return r0.apply(this, arguments); };
    for (const k of ['b2', 'r5', 't9', 'x9']) if (r0[k]) m.read[k] = 1; m.read.x12 = 1;
  }
  return m;
};
