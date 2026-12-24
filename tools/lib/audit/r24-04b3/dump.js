// Every pitch of a season to a flat file: r24-04b2/reader2/dump.js's 24 bytes, with the last byte (0 there) now the plate appearance's event, so wOBA can be read. It only reads.
//   node -r ./tools/lib/audit/r24-04b3/dump.js tools/lib/audit/rule/season.js SEED OUT.json --root=COPY ...   -> OUT.pit     event: 0 none, else 1 + its place in EV
'use strict';
const M = require('module'), fs = require('fs'), T = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'], EV = ['walk', 'hit_by_pitch', 'strikeout', 'single', 'double', 'triple', 'home_run', 'sac_bunt', 'catcher_interf', 'field_error'], load = M._load;
M._load = function (q, parent) {
  const m = load.apply(this, arguments);
  if (/\/count$/.test(q) && m.read && parent && /rule\/season\.js$/.test(parent.filename) && !m.read.c3) {
    const r0 = m.read; m.read = function (rows) {
      const b = Buffer.alloc(24 * rows.length), P = {}, id = (x) => (P[x] === undefined ? (P[x] = Object.keys(P).length) : P[x]);
      rows.forEach((r, i) => {
        const o = 24 * i; b.writeFloatLE(r.px, o); b.writeFloatLE(r.z, o + 4); b.writeUInt32LE(id('p' + r.pid), o + 8); b.writeUInt32LE(id('b' + r.bid), o + 12);
        b[o + 16] = T.indexOf(r.type); b[o + 17] = +r.c[0]; b[o + 18] = +r.c[2]; b[o + 19] = r.stand === 'L' ? 1 : 0; b[o + 20] = r.throws === 'L' ? 1 : 0;
        b[o + 21] = r.swing + 2 * r.whiff + 4 * r.inplay + 8 * r.pa + 16 * r.bb + 32 * r.k + 64 * (r.evt === 'hit_by_pitch' ? 1 : 0) + 128 * (r.zone === 1 ? 1 : 0); b[o + 22] = !r.swing && r.res === 'C' ? 1 : 0;
        b[o + 23] = r.evt ? (EV.indexOf(r.evt) < 0 ? 11 : 1 + EV.indexOf(r.evt)) : 0;
      });
      fs.writeFileSync(process.argv.slice(2).filter((a) => !a.startsWith('--'))[1].replace(/\.json$/, '.pit'), b); return r0.apply(this, arguments);
    }; m.read.c3 = 1;
  }
  return m;
};
