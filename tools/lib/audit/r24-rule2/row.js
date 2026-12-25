// An MLB season's recording (mlbseason.py) to the season file season.js writes for ours: types, arsenals, choice, counts by the same code.   node row.js DIR/MYYYY-SET
'use strict';
const fs = require('fs'), path = require('path'), R = path.join(__dirname, '../rule'), T = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'], EV = ['', 'walk', 'hit_by_pitch', 'strikeout', 'single', 'double', 'triple', 'home_run', 'sac_fly', 'field_error', 'field_out'], RES = ['B', 'C', 'S', 'F', 'O', '1B', '2B', '3B', 'HR', 'E', 'H'];
const src = fs.readFileSync(path.join(R, 'season.js'), 'utf8'), tally = new Function(src.slice(src.indexOf('function tally(')) + '\nreturn tally;')();
const RV = JSON.parse(fs.readFileSync(path.join(__dirname, '../r21f-targets.json'), 'utf8')).rv['2025'], WT = JSON.parse(fs.readFileSync(path.join(R, 'mlb-card.json'), 'utf8')).woba;
globalThis.__b3rule = {}; const B3 = { stats: { players: () => [], constants: () => null } };
for (const f of process.argv.slice(2)) {
  const b = fs.readFileSync(f + '.rec'), x = fs.readFileSync(f + '.row'), n = b.length / 44, rows = [], W = { all: [], pull: {}, best: {}, relief: {} };
  for (let i = 0; i < n; i++) {
    const o = 44 * i, u = (k) => b[o + 34 + k], fl = u(6), px = b.readFloatLE(o), z = b.readFloatLE(o + 4), g = b.readUInt16LE(o + 32), q = 4 * i;
    rows.push({ g, pid: b.readUInt32LE(o + 24), bid: b.readUInt32LE(o + 28), start: x[q + 3] === 1, type: T[u(0)], stand: u(3) ? 'L' : 'R', throws: u(4) ? 'L' : 'R', c: u(1) + '-' + u(2), zone: Math.max(Math.abs(px) - .83, 1.6 - z, z - 3.5) <= 0 ? 1 : 2, px, z, swing: fl & 1, whiff: fl >> 1 & 1, inplay: fl >> 2 & 1, pa: fl >> 3 & 1, bb: fl >> 4 & 1, k: fl >> 5 & 1, ev: b.readFloatLE(o + 8), la: b.readFloatLE(o + 12), res: RES[x[q]], evt: EV[u(8)], v: 0, ivb: 0, hb: 0 });
    W.all.push(x[q + 1] + 4 * x[q + 2] + 16 * (u(3) !== u(4) ? 1 : 0));
  }
  const starter = {}; for (const r of rows) if (r.start) starter[r.g + '|' + r.pid] = 1;
  const side = JSON.parse(fs.readFileSync(f + '.side.json', 'utf8')), types = tally(rows, RV, WT).types; side.line.whiff = types.all.whiff;
  const arsenal = require(path.join(R, 'arsenal')).read(rows, starter, B3, null), arsenal_ = (arsenal.busiest = side.busiest), choice = require(path.join(R, 'choice')).read(rows, W, WT).out, count = require(path.join(R, 'count')).read(rows);
  fs.writeFileSync(f + '.json', JSON.stringify({ align: 0, line: side.line, land: side.land, types, arsenal, choice, count }));
}
