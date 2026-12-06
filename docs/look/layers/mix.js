// Sizing for the layers brainstorm (Session 68): more breaking balls against weak, average and strong hitters. node docs/look/layers/mix.js [games=150] [breakRead=1.3]
const path = __dirname + '/../../../tools/lib/';
const { loadCore } = require(path + 'load');
const v = require(path + 'value');
const B3 = loadCore();
const games = +(process.argv[2] || 300);
const s = v.sample(B3, games, 11);
const weak = (p, kind) => { if (kind === 'hitter') { p.sim = p.sim || {}; p.sim.bat = Object.assign({}, p.sim.bat || {}, { breakRead: +(process.argv[3] || 1.3) }); } };
const strong = (p, kind) => { if (kind === 'hitter') { p.sim = p.sim || {}; p.sim.bat = Object.assign({}, p.sim.bat || {}, { breakRead: 2 - +(process.argv[3] || 1.3) }); } };
const more = (k) => () => { const u = B3.tune.CPU.pitch.use, o = Object.assign({}, u); u.SL *= k; u.CU *= k; return () => { Object.assign(u, o); }; };
function m(set, tw) { const undo = tw ? tw() : null; const r = v.measure(B3, s, set); if (undo) undo(); return r; }
const base = m(null), b2 = m(null, more(1.6));
const w = m(weak), w2 = m(weak, more(1.6));
const st = m(strong), st2 = m(strong, more(1.6));
console.log('average hitters: breaking x1.6 changes runs/team-game by', v.runs(s, base, b2).toFixed(3));
console.log('weak vs breaking (breakRead ' + (process.argv[3] || 1.3) + '): hitters lose', v.runs(s, base, w).toFixed(3), '; breaking x1.6 then changes runs by', v.runs(s, w, w2).toFixed(3));
console.log('strong vs breaking: hitters gain', v.runs(s, base, st).toFixed(3), '; breaking x1.6 then changes runs by', v.runs(s, st, st2).toFixed(3));
