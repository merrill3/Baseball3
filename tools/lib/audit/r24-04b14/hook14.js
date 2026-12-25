// Writes B3.s14 (lever14.py) beside a season as OUT.s14.   node -r hook.js -r rec.js -r hook9.js -r 4b9b/ext.js -r ext12.js -r hook14.js season.js ...
'use strict';
const M = require('module'), fs = require('fs'), load = M._load;
M._load = function (q, parent) {
  const m = load.apply(this, arguments);
  if (/\/count$/.test(q) && m.read && parent && /rule\/season\.js$/.test(parent.filename) && !m.read.x14) {
    const r0 = m.read; m.read = function () { const p = globalThis.__b3rule.B3.s14; if (p) fs.writeFileSync(process.argv.slice(2).filter((a) => !a.startsWith('--'))[1].replace(/\.json$/, '.s14'), Buffer.from(Float32Array.from(p).buffer)); return r0.apply(this, arguments); };
    for (const k of ['b2', 'r5', 't9', 'x9', 'x12']) if (r0[k]) m.read[k] = 1; m.read.x14 = 1;
  }
  return m;
};
