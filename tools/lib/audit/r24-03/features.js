// The pitchers' shapes the draw is fitted on: B3.players' own pitchers of leagues 131-160's make-up (no games), with a placeholder draw.
// node features.js BUILD_COPY OUT.json
'use strict';
const fs = require('fs'), path = require('path'), { loadCore } = require(path.resolve(process.argv[2], 'tools/lib/load.js')), B3 = loadCore(), O = { SP: { R: [], L: [] }, RP: { R: [], L: [] } }, raw = [];
const ROLES = ['SP', 'SP', 'SP', 'SP', 'SP', 'CL', 'SU', 'SU', 'MR', 'MR', 'MR', 'MR', 'LR'], RES = ['SP', 'SP', 'SP', 'MR', 'MR', 'MR', 'LR'];
const flat = { R: {}, L: {} }; for (const h in flat) for (const t of ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS']) flat[h][t] = 1;
const G = B3.players.GEN; G.arsenal = G.arsenal || { size: { SP: { 3: 1 }, RP: { 3: 1 } }, types: { SP: flat, RP: flat }, pairs: { SP: {}, RP: {} }, shape: { at: [94.1, 38.1, 2280], sd: [2.46, 13.1, 146, 1.66], ride: [9.417, 0.154] } };
for (let s = 131; s <= 160; s++) {
  const rng = B3.rng.create('league:' + s), ctx = B3.players.context(); B3.SALT = s + '-';
  for (let t = 0; t < 30; t++) for (const [l, tier] of [[ROLES, 'regular'], [RES, 'reserve']]) for (const r of l) {
    const p = B3.players.pitcher(rng, ctx, { role: r, tier }), x = B3.players.shapeOf(p, (p.arsenal.FF || { mastery: 50 }).mastery);
    if (!p.arsenal.FF) continue; // the ride needs the four-seamer's own Mastery
    O[r === 'SP' ? 'SP' : 'RP'][p.throws].push(x);
  }
}
fs.writeFileSync(process.argv[3], JSON.stringify(O));
for (const r in O) for (const h in O[r]) { const v = O[r][h]; console.log(r, h, v.length, [0, 1, 2, 3].map((i) => { const c = v.map((x) => x[i]), m = c.reduce((a, b) => a + b) / c.length; return m.toFixed(2) + ' sd ' + Math.sqrt(c.reduce((a, b) => a + (b - m) ** 2, 0) / c.length).toFixed(2); }).join(' | ')); }
const all = [...O.SP.R, ...O.SP.L, ...O.RP.R, ...O.RP.L], S = G.arsenal.shape; let sx = 0, sy = 0, xx = 0, xy = 0; // the ride line refitted on our own pitchers
for (const x of all) { const a = x[1] * S.sd[1] + S.at[1], r = x[3] * S.sd[3] + S.ride[0] + S.ride[1] * a; sx += a; sy += r; xx += a * a; xy += a * r; }
const n = all.length, b = (n * xy - sx * sy) / (n * xx - sx * sx); console.log('our ride line', ((sy - b * sx) / n).toFixed(3), b.toFixed(4), 'speed', (all.reduce((a, x) => a + x[0], 0) / n * S.sd[0] + S.at[0]).toFixed(2), 'spin', (all.reduce((a, x) => a + x[2], 0) / n * S.sd[2] + S.at[2]).toFixed(0), 'arm', (sx / n).toFixed(1));
