// Player Development planning, the premise check (gameplay overhaul; reads only, changes no core file).
// Which single changes to one player visibly move results? Each condition changes one thing by about one SD
// (12 points of a rating or tendency, or a shape's full step) on every pitcher or every hitter of two average
// teams, and replays the SAME plate appearances with the same random numbers (tools/lib/value.js), so the
// difference is the change alone. Prints runs per 600 PA (for a pitcher's change: runs allowed, below 0 is
// better), the visible stat lines, and how big the change is against one player's season of noise.
// Usage: node docs/gameplay/dev/premise.js [--games=1000]
'use strict';
const path = require('path');
const { loadCore } = require(path.join(__dirname, '../../../tools/lib/load'));
const V = require(path.join(__dirname, '../../../tools/lib/value'));
function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }

const P = (f) => (p, kind) => { if (kind === 'pitcher') f(p); };
const H = (f) => (p, kind) => { if (kind === 'hitter') f(p); };
const drop = (t) => P((p) => { p.pitches = p.pitches.filter((x) => x !== t); delete p.arsenal[t]; });
const CONDS = [
  ['P  Spin +12', P((p) => { p.ratings.spin = 62; })],
  ['P  Velocity +12 (growth, for scale)', P((p) => { p.ratings.velocity = 62; })],
  ['P  Command +12 (growth, for scale)', P((p) => { p.ratings.command = 62; })],
  ['P  Mastery +12, every pitch', P((p) => { for (const t in p.arsenal) p.arsenal[t].mastery = 62; })],
  ['P  Mastery +12, slider only', P((p) => { if (p.arsenal.SL) p.arsenal.SL.mastery = 62; })],
  ['P  Arm Slot +12 (higher)', P((p) => { p.tendencies.armSlot = 62; })],
  ['P  Arm Slot -12 (lower)', P((p) => { p.tendencies.armSlot = 38; })],
  ['P  Extension +12', P((p) => { p.ratings.extension = 62; })],
  ['P  Shape +1 every pitch (ground-ball)', P((p) => { for (const t in p.arsenal) p.arsenal[t].shape = 1; })],
  ['P  Shape -1 every pitch (fly-ball)', P((p) => { for (const t in p.arsenal) p.arsenal[t].shape = -1; })],
  ['P  Change-up gap 8 -> 11 mph', P((p) => { if (p.arsenal.CH) p.arsenal.CH.gap = 11; })],
  ['P  Mix: drop the curve', drop('CU')],
  ['P  Mix: drop the sinker', drop('SI')],
  ['P  Zone Intent +12 (attack)', P((p) => { p.tendencies.zoneIntent = 62; })],
  ['H  Swing Path +12 (lift)', H((p) => { p.tendencies.swingPath = 62; })],
  ['H  Swing Path -12 (ground-ball)', H((p) => { p.tendencies.swingPath = 38; })],
  ['H  Aggressiveness +12', H((p) => { p.tendencies.aggressiveness = 62; })],
  ['H  Aggressiveness -12', H((p) => { p.tendencies.aggressiveness = 38; })],
  ['H  Contact +12 (growth, for scale)', H((p) => { p.ratings.contact = 62; })],
  ['H  Raw Power +12 (growth, for scale)', H((p) => { p.ratings.rawPower = 62; })],
  ['H  Discipline +12 (growth, for scale)', H((p) => { p.ratings.discipline = 62; })]
];

function main() {
  const games = parseInt(arg('games', '1000'), 10);
  const B3 = loadCore(), t0 = Date.now();
  const s = V.sample(B3, games, 'devpremise');
  const base = V.measure(B3, s, null);
  const sd = Math.sqrt(base.sumSq / base.n - base.value * base.value);
  const r = (x, d) => (x >= 0 ? '+' : '') + x.toFixed(d === undefined ? 1 : d);
  const pct = (m, a, b) => 100 * m.counts[a] / m.counts[b];
  const la = (m) => m.counts.la / m.counts.laN;
  console.log(games + ' games, ' + base.n + ' PA replayed; one PA\'s run value SD ' + sd.toFixed(3) +
    ', so one player\'s noise is about ' + (sd * Math.sqrt(600)).toFixed(1) + ' runs per 600 PA, ' + (sd * Math.sqrt(150)).toFixed(1) + ' per 150 PA');
  console.log('base: K ' + pct(base, 'K', 'pa').toFixed(1) + '%, BB ' + pct(base, 'BB', 'pa').toFixed(1) + '%, HR ' + pct(base, 'HR', 'pa').toFixed(2) + '%, whiff/swing ' +
    pct(base, 'whiff', 'sw').toFixed(1) + '%, mean LA ' + la(base).toFixed(1) + ', hard-hit ' + pct(base, 'hard', 'bip').toFixed(1) + '%');
  console.log('condition'.padEnd(40) + 'runs/600  x season noise  K pts  BB pts  HR pts  whiff pts  LA deg  hard pts');
  for (const [name, set] of CONDS) {
    const m = V.measure(B3, s, set);
    const d600 = (m.value - base.value) * 600;
    const row = [r(d600).padStart(8), (Math.abs(d600) / (sd * Math.sqrt(600))).toFixed(2).padStart(15),
      r(pct(m, 'K', 'pa') - pct(base, 'K', 'pa')).padStart(6), r(pct(m, 'BB', 'pa') - pct(base, 'BB', 'pa')).padStart(7),
      r(pct(m, 'HR', 'pa') - pct(base, 'HR', 'pa'), 2).padStart(7), r(pct(m, 'whiff', 'sw') - pct(base, 'whiff', 'sw')).padStart(10),
      r(la(m) - la(base)).padStart(7), r(pct(m, 'hard', 'bip') - pct(base, 'hard', 'bip')).padStart(9)];
    console.log(name.padEnd(40) + row.join(''));
  }
  console.log(Math.round((Date.now() - t0) / 1000) + ' s');
}
main();
