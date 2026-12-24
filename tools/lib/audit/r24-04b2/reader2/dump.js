// Every pitch of a season to a flat file (24 bytes each), beside hook.js.   node -r ./.../hook.js -r ./.../reader2/dump.js season.js SEED OUT.json --root=COPY ...   -> OUT.pit
// float32 px, z; uint32 pitcher no., batter no.; bytes: type, balls, strikes, stand L, throws L, swing + 2 whiff + 4 in play + 8 pa + 16 bb + 32 k + 64 hit batter + 128 zone, taken strike, 0. It only reads.
'use strict';
const M = require('module'), fs = require('fs'), T = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'], load = M._load;
M._load = function (q, parent) {
  const m = load.apply(this, arguments);
  if (/\/count$/.test(q) && m.read && parent && /rule\/season\.js$/.test(parent.filename) && !m.read.r2) {
    const r0 = m.read; m.read = function (rows) {
      const b = Buffer.alloc(24 * rows.length), P = {}, id = (x) => (P[x] === undefined ? (P[x] = Object.keys(P).length) : P[x]);
      rows.forEach((r, i) => {
        const o = 24 * i, h = r.evt === 'hit_by_pitch'; b.writeFloatLE(r.px, o); b.writeFloatLE(r.z, o + 4); b.writeUInt32LE(id('p' + r.pid), o + 8); b.writeUInt32LE(id('b' + r.bid), o + 12);
        b[o + 16] = T.indexOf(r.type); b[o + 17] = +r.c[0]; b[o + 18] = +r.c[2]; b[o + 19] = r.stand === 'L' ? 1 : 0; b[o + 20] = r.throws === 'L' ? 1 : 0;
        b[o + 21] = r.swing + 2 * r.whiff + 4 * r.inplay + 8 * r.pa + 16 * r.bb + 32 * r.k + 64 * (h ? 1 : 0) + 128 * (r.zone === 1 ? 1 : 0); b[o + 22] = !r.swing && r.res === 'C' ? 1 : 0;
      });
      fs.writeFileSync(process.argv.slice(2).filter((a) => !a.startsWith('--'))[1].replace(/\.json$/, '.pit'), b); return r0.apply(this, arguments);
    }; m.read.r2 = 1; if (r0.b2) m.read.b2 = 1;
  }
  return m;
};
