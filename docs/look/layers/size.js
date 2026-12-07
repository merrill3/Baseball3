// Sizing for the layers brainstorm (Session 68; docs only, not a test). node docs/look/layers/size.js [games=150]
const path = __dirname + '/../../../tools/lib/';
const { loadCore } = require(path + 'load');
const v = require(path + 'value');
const B3 = loadCore();
const games = +(process.argv[2] || 300);
const t0 = Date.now();
const s = v.sample(B3, games, 7);
const hit = (f) => (p, kind) => { if (kind === 'hitter') { p.sim = p.sim || {}; p.sim.bat = Object.assign({}, p.sim.bat || {}, f()); } };
const base = v.measure(B3, s, null);
function row(name, set, tweak) {
  let undo;
  if (tweak) undo = tweak();
  const m = v.measure(B3, s, set);
  if (undo) undo();
  const c = m.counts;
  console.log(name.padEnd(34), 'runs/team-game', v.runs(s, base, m).toFixed(3), ' K%', (100 * c.K / c.pa).toFixed(1), ' BB%', (100 * c.BB / c.pa).toFixed(1), ' HR%', (100 * c.HR / c.pa).toFixed(2));
}
const bc = base.counts;
console.log('base'.padEnd(34), 'PAs', bc.pa, ' K%', (100 * bc.K / bc.pa).toFixed(1), ' BB%', (100 * bc.BB / bc.pa).toFixed(1), ' HR%', (100 * bc.HR / bc.pa).toFixed(2));
row('reads every pitch (rec 0.98)', hit(() => ({ recognition: 0.98 })));
row('reads 90% (rec 0.9)', hit(() => ({ recognition: 0.9 })));
row('reads 70% (rec 0.7)', hit(() => ({ recognition: 0.7 })));
row('leg kick: bat +1.5 mph, timing sd x1.25', hit(() => ({ batSpeed: 71.7 + 1.5, timingSd: 25 })));
row('no stride: bat -1.5 mph, timing sd x0.8', hit(() => ({ batSpeed: 71.7 - 1.5, timingSd: 16 })));
const two = (a) => () => { const o = B3.tune.SWING.twoStrike; B3.tune.SWING.twoStrike = a; return () => { B3.tune.SWING.twoStrike = o; }; };
row('two strikes: no shortening [1, 0]', null, two([1, 0]));
row('two strikes: shorten more [0.65, 4]', null, two([0.65, 4]));
console.log('seconds', ((Date.now() - t0) / 1000).toFixed(0));
