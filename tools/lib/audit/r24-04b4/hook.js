// Writes every pitch of a season beside it (r24-04b2/reader2/dump.js's .pit) and, in a probe copy (probe.py), what each swing choice rested on (.probe, 12 float32 a pitch).   node -r .../dump.js -r .../hook.js season.js ...
'use strict';
const M = require('module'), fs = require('fs'), load = M._load;
M._load = function (q, parent) {
  const m = load.apply(this, arguments);
  if (/\/count$/.test(q) && m.read && parent && /rule\/season\.js$/.test(parent.filename) && !m.read.b4) {
    const r0 = m.read; m.read = function () { const p = globalThis.__b3rule.B3.probe; if (p) fs.writeFileSync(process.argv.slice(2).filter((a) => !a.startsWith('--'))[1].replace(/\.json$/, '.probe'), Buffer.from(Float32Array.from(p).buffer)); return r0.apply(this, arguments); }; m.read.b4 = 1; if (r0.r2) m.read.r2 = 1;
  }
  return m;
};
