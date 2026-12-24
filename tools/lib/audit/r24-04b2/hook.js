// Every pitch's place, added up by cell beside a season (fork2.md 2).   node -r ./tools/lib/audit/r24-04b2/hook.js tools/lib/audit/rule/season.js SEED OUT.json --root=COPY ...
// Writes OUT.cells.json too. It only reads: gsoft.extra (called once a pitch by pitchladder.js) gets the spray angle and the game's wild pitches, count.js's read gets the rows.
'use strict';
const M = require('module'), fs = require('fs'), T = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'], load = M._load, seen = new WeakSet(), log = { wp: 0, pb: 0, games: 0 }, t0 = Date.now();
const W = 8.5 / 12 + 1.45 / 12, BOT = 1.6 + 1.45 / 12, TOP = 3.5 - 1.45 / 12, MID = 2.55, HALF = .95, cut = (u) => (u < -1 ? 0 : u < -1 / 3 ? 1 : u < 1 / 3 ? 2 : u < 1 ? 3 : 4);
const group = (b, s) => (s === 2 ? 3 : b === 3 && s === 0 ? 4 : s > b ? 0 : s === b ? 1 : 2);
const F = ['n', 'x', 'h', 'zone', 'heart', 'cw', 'waste', 'hbp', 'sw', 'wh', 'bip', 'gb', 'hr', 'pull', 'nL', 'xL', 'hL', 'up'], mk = (k) => Array.from({ length: k }, () => Object.fromEntries(F.map((f) => [f, 0])));
function read(rows) {
  const cells = mk(80), beh = mk(8), cnt = mk(12), map = Array.from({ length: 80 }, () => new Array(25).fill(0)), P = {}; let edge = 0;
  for (const r of rows) {
    const b = +r.c[0], s = +r.c[2], t = T.indexOf(r.type), arm = r.throws === 'L' ? 1 : -1, x = arm * r.px, u = Math.max(Math.abs(r.px) / W, Math.abs(r.z - MID) / HALF), i = t * 10 + (r.stand === r.throws ? 0 : 5) + group(b, s), h = (r.z - BOT) / (TOP - BOT), z = r.zone === 1 ? 1 : 0;
    if (z !== (u <= 1 ? 1 : 0)) edge++; // the engine's own flag against the attack zones'
    for (const o of [cells[i], cnt[3 * b + s]].concat(b > s ? [beh[t]] : [])) {
      o.n++; o.x += 12 * x; o.h += h; o.zone += z; o.heart += u <= .67 ? 1 : 0; o.cw += u > 1.33 ? 1 : 0; o.waste += u > 2 ? 1 : 0; o.hbp += r.evt === 'hit_by_pitch' ? 1 : 0; o.sw += r.swing; o.wh += r.whiff; o.hr += r.evt === 'home_run' ? 1 : 0; o.up += (r.z - MID) / HALF > 1 / 3 ? 1 : 0;
      if (r.inplay && Number.isFinite(r.la)) { o.bip++; if (r.la < 10) o.gb++; if (Number.isFinite(r.sp) && (r.stand === 'R' ? -r.sp : r.sp) > 15) o.pull++; }
      if (r.throws === 'L') { o.nL++; o.xL += 12 * x; o.hL += h; }
    }
    map[i][cut(x / W) * 5 + cut((r.z - MID) / HALF)]++; const p = P[r.pid] || (P[r.pid] = [0, 0, 0, 0]); p[0]++; p[1] += r.pa; p[2] += r.bb; p[3] += r.evt === 'hit_by_pitch' ? 1 : 0;
  }
  const out = process.argv.slice(2).filter((a) => !a.startsWith('--'))[1]; fs.writeFileSync(out.replace(/\.json$/, '.cells.json'), JSON.stringify({ edge, pitches: rows.length, seconds: (Date.now() - t0) / 1000, log, cells, beh, cnt, map, pit: Object.values(P) }));
}
M._load = function (q, parent) {
  const m = load.apply(this, arguments);
  if (/audit\/gsoft$/.test(q) && m.extra && !m.extra.b2) { const e0 = m.extra; m.extra = function (g, e) { const o = e0.apply(this, arguments); o.sp = e.sp; if (!seen.has(g)) { seen.add(g); log.games++; for (const v of g.log) if (v.e === 'wp') log.wp++; else if (v.e === 'pb') log.pb++; } return o; }; m.extra.b2 = 1; }
  if (/\/count$/.test(q) && m.read && parent && /rule\/season\.js$/.test(parent.filename) && !m.read.b2) { const r0 = m.read; m.read = function (rows) { read(rows); return r0.apply(this, arguments); }; m.read.b2 = 1; }
  return m;
};
