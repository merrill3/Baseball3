// R2.4m part 4, the engine side (phase2-r24.md 3.3a item 1). node engine4.js SCRATCH_DIR [--check]
// One call, seasons 101-103 (engine.js unchanged). The hook aggregates every regular-season pitch per pitcher-season-type:
// ivb (pitch.vz), arm-side hb, VAA, speed, the pitcher's arm angle, swings and whiffs; writes out/engine-YYYY.json.
// --check: stop after the first regular game and print every row's fill count and the four-seamer means.
'use strict';
const fs = require('fs');
const path = require('path');
const engine = require('../engine');

const dir = process.argv[2], check = process.argv.includes('--check');
const tables = [];
const fin = Number.isFinite;

function hook(B3) {
  const T = { n: 0, bad: 0, G: {} };
  tables.push(T);
  let regular = false;
  const res = B3.pitch.resolve;
  B3.pitch.resolve = function (g, pitch, swing) {
    const fld = g.teams[1 - g.half], id = fld.pitcher, pit = fld.inp[id].pit;
    const out = res.apply(this, arguments);
    if (!regular) return out;
    const mirror = pitch.throws === 'L' ? -1 : 1;
    const v = [pitch.vz, -mirror * pitch.hx, pitch.vaa, pitch.speed, pit.armAngle];
    T.n++;
    if (!v.every(fin)) { T.bad++; return out; }
    const k = id + '|' + pitch.type;
    const g_ = T.G[k] || (T.G[k] = { n: 0, ivb: 0, hb: 0, vaa: 0, v: 0, aa: 0, sw: 0, wh: 0 });
    g_.n++; g_.ivb += v[0]; g_.hb += v[1]; g_.vaa += v[2]; g_.v += v[3]; g_.aa += v[4];
    if (swing.swing) { g_.sw++; if (out.r === 'S') g_.wh++; }
    return out;
  };
  const sim = B3.game.sim;
  B3.game.sim = function (opts) {
    regular = opts.type === 'regular';
    const g = sim.apply(this, arguments);
    if (check && regular) {
      const ff = Object.entries(T.G).filter(([k]) => k.endsWith('|FF'));
      const sum = ff.reduce((a, [, x]) => { for (const c in x) a[c] = (a[c] || 0) + x[c]; return a; }, {});
      console.log('one game: pitches', T.n, 'rows with a blank', T.bad, '| FF', sum.n, 'ivb', (sum.ivb / sum.n).toFixed(2), 'hb arm side', (sum.hb / sum.n).toFixed(2),
        'vaa', (sum.vaa / sum.n).toFixed(2), 'velo', (sum.v / sum.n).toFixed(1), 'arm angle', (sum.aa / sum.n).toFixed(1), 'swings', sum.sw, 'whiffs', sum.wh);
      console.log('types', [...new Set(Object.keys(T.G).map((k) => k.split('|')[1]))].join(' '));
      process.exit(0);
    }
    return g;
  };
}

engine.exportSeasons({ seasons: 3, seed: 101, out: dir, say: (s) => console.log(s), hook });
fs.mkdirSync(path.join(__dirname, 'out'), { recursive: true });
tables.forEach((T, k) => {
  const rows = Object.entries(T.G).map(([key, x]) => {
    const [pid, type] = key.split('|');
    const r = (a) => Math.round(a * 1000) / 1000;
    return [pid, type, x.n, r(x.ivb / x.n), r(x.hb / x.n), r(x.vaa / x.n), r(x.v / x.n), r(x.aa / x.n), x.sw, x.wh];
  });
  fs.writeFileSync(path.join(__dirname, 'out', `engine-${2027 + k}.json`),
    JSON.stringify({ seed: 101 + k, pitches: T.n, blankRows: T.bad, cols: ['pitcher', 'type', 'n', 'ivb', 'hb', 'vaa', 'velo', 'armAngle', 'swings', 'whiffs'], rows }) + '\n');
});
