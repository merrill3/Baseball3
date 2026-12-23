// The by-pitch card (r24/map.md rule 9b): stored seasons (season.js) beside MLB's, 2021 to 2026 (mlb-card.json, card_mlb.py).
// Read, never a gate by itself: what a step gates is in its rule file.
'use strict';
const fs = require('fs'), path = require('path'), L = require('./lib');
const TYPES = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'];
const ROWS = [['usage', 'use %', 1], ['whiff', 'whiff / swing %', 1], ['chase', 'chase %', 1], ['ground', 'ground balls %', 1], ['liner', 'liners %', 1], ['fly', 'fly balls %', 1], ['popup', 'popups %', 1],
  ['ev', 'exit speed', 1], ['hard', 'hard-hit %', 1], ['avg', 'average', 3], ['woba', 'wOBA', 3], ['rv100', 'run value / 100', 2]];
const MLB = () => JSON.parse(fs.readFileSync(path.join(__dirname, 'mlb-card.json'), 'utf8')).seasons;
// One cell of the card: the build's and head's means and errors over seasons, MLB's by season. "!" marks a build outside MLB's six seasons.
function rows(B, H, mlb, key) {
  return ROWS.map(([k, name, d]) => {
    const get = (js) => js.map((j) => (j.types[key] || {})[k]), b = get(B), h = H ? get(H) : null, m = Object.keys(mlb).map((y) => (mlb[y][key] || {})[k === 'rv100' ? 'rvt100' : k]);
    if (!b.every(L.fin)) return { name, none: true };
    const v = L.mean(b); return { name, d, v, se: b.length > 1 ? L.sd(b) / Math.sqrt(b.length) : NaN, h: h && h.every(L.fin) ? L.mean(h) : NaN, m, out: v < Math.min(...m) || v > Math.max(...m) };
  });
}
function main(dir, rest, opt) {
  const [arm, range] = rest, seeds = L.seeds(range), B = L.loadSeasons(path.resolve(dir), arm, seeds), H = opt.head ? L.loadSeasons(path.resolve(dir), opt.head, seeds) : null, mlb = MLB(), Y = Object.keys(mlb);
  const cuts = opt.by === 'side' ? ['same', 'opp'] : opt.by === 'role' ? ['SP', 'RP'] : [''], T = opt.types ? opt.types.split(',') : TYPES;
  console.log(arm + ', seasons ' + L.ranges(seeds) + ', beside MLB by season (' + Y[0] + ' to ' + Y[Y.length - 1] + '). ! = outside all of MLB\'s seasons. Run value on one count-and-result table for both.');
  for (const t of T) for (const c of cuts) {
    const key = t + (c ? '|' + c : ''); let none = false;
    console.log('\n' + key.padEnd(18) + arm.padStart(8) + '   (SE)  ' + (H ? opt.head.padStart(8) : '') + '   ' + Y.map((y) => y.padStart(6)).join(' '));
    for (const r of rows(B, H, mlb, key)) {
      if (r.none) { none = true; continue; }
      const f = (x) => (L.fin(x) ? x.toFixed(r.d) : '–');
      console.log(r.name.padEnd(18) + f(r.v).padStart(8) + ' (' + (L.fin(r.se) ? r.se.toFixed(r.d + 1) : '–') + ')' + (r.out ? ' !' : '  ') + (H ? f(r.h).padStart(8) : '') + '   ' + r.m.map((x) => f(x).padStart(6)).join(' '));
    }
    if (none) console.log('(rows these seasons don\'t hold are left out)');
  }
}
module.exports = { rows, main, ROWS, TYPES };
