// The second reader's own recorder: every pitch of a season to a flat file, 44 bytes each. It only reads.
//   node -r ./tools/lib/audit/r24-04b2/hook.js -r ./tools/lib/audit/r24-04b5/reader/rec.js tools/lib/audit/rule/season.js SEED OUT.json --root=COPY ...   -> OUT.rec
// float32 px, z, exit speed, launch angle, the pitcher's scatter (commandSd), the batter's lean (judgeLean); uint32 pitcher, batter; uint16 game;
// bytes: type, balls, strikes, stand L, throws L, starter, flags (swing 1, whiff 2, in play 4, pa 8, walk 16, strikeout 32, hit batter 64), called strike, event, inning
'use strict';
const M = require('module'), fs = require('fs'), T = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'], EV = ['walk', 'hit_by_pitch', 'strikeout', 'single', 'double', 'triple', 'home_run', 'sac_fly', 'field_error'], load = M._load, fin = (x) => (Number.isFinite(x) ? x : NaN);
M._load = function (q, parent) {
  const m = load.apply(this, arguments);
  if (/audit\/gsoft$/.test(q) && m.extra && !m.extra.r5) { const e0 = m.extra; m.extra = function (g, e) { const o = e0.apply(this, arguments), a = g.teams[0].inp, b = g.teams[1].inp, p = a[e.p] || b[e.p], h = a[e.b] || b[e.b]; o.sd5 = p.pit.commandSd; o.jl5 = h.bat ? h.bat.judgeLean : NaN; return o; }; m.extra.r5 = 1; if (e0.b2) m.extra.b2 = 1; }
  if (/\/count$/.test(q) && m.read && parent && /rule\/season\.js$/.test(parent.filename) && !m.read.r5) {
    const r0 = m.read; m.read = function (rows) {
      const N = 44, b = Buffer.alloc(N * rows.length), P = {}, st = {}, id = (x) => (P[x] === undefined ? (P[x] = Object.keys(P).length) : P[x]);
      for (const r of rows) if (r.start) st[r.g + '|' + r.pid] = 1;
      rows.forEach((r, i) => {
        const o = N * i; [r.px, r.z, r.ev, r.la, r.sd5, r.jl5].forEach((v, k) => b.writeFloatLE(fin(v), o + 4 * k)); b.writeUInt32LE(id('p' + r.pid), o + 24); b.writeUInt32LE(id('b' + r.bid), o + 28); b.writeUInt16LE(r.g % 10000, o + 32);
        [T.indexOf(r.type), +r.c[0], +r.c[2], r.stand === 'L' ? 1 : 0, r.throws === 'L' ? 1 : 0, st[r.g + '|' + r.pid] ? 1 : 0, r.swing + 2 * r.whiff + 4 * r.inplay + 8 * r.pa + 16 * r.bb + 32 * r.k + 64 * (r.evt === 'hit_by_pitch' ? 1 : 0), !r.swing && r.res === 'C' ? 1 : 0, r.evt ? (EV.indexOf(r.evt) < 0 ? 10 : 1 + EV.indexOf(r.evt)) : 0, r.inn].forEach((v, k) => { b[o + 34 + k] = v; });
      });
      fs.writeFileSync(process.argv.slice(2).filter((a) => !a.startsWith('--'))[1].replace(/\.json$/, '.rec'), b); return r0.apply(this, arguments);
    }; m.read.r5 = 1; if (r0.b2) m.read.b2 = 1;
  }
  return m;
};
