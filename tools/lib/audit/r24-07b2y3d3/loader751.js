// 7b2y3d3 (751): the loader's refusals fired one by one on copies of an arm, and every committed arm under the old loader and the new.   node loader751.js [OLD_TWEAK.js] > out/loader751.txt   (from the repository's root; OLD_TWEAK: git show BASE:tools/lib/audit/r24arch/tweak.js, saved elsewhere)
const fs = require('fs'), path = require('path'), A = path.join(__dirname, '..'), { loadCore } = require(path.join(A, '../load.js')), now = require(path.join(A, 'r24arch/tweak.js')), B3 = loadCore();
const keep = JSON.stringify(B3.tune), load = (f, l) => { process.env.LEVERS = JSON.stringify(l); const t = JSON.parse(keep); try { f({ tune: t }); return 'loads'; } catch (e) { return e.message; } };
const arm = ['y8', 'y7'].map((n) => [__dirname + '/arms/y8.json', A + '/r24-07b2y3d2/arms/y7.json'][n === 'y8' ? 0 : 1]).find((f) => fs.existsSync(f)), Y = JSON.parse(fs.readFileSync(arm)), W = () => JSON.parse(JSON.stringify({ b: Y['ERR.bases'], s: Y['ERR.steal'] }));
const one = (r) => [[1].concat(r)], T = [
  ['a kind nobody knows', (x) => { x.b.throwIn = x.b.wild; }], ['an out state missing', (x) => { x.b.wild.pop(); }], ['a base state missing', (x) => { x.b.fumble[1].pop(); }],
  ['a base state null', (x) => { x.b.catch[0][3] = null; }], ['an empty list', (x) => { x.b.dropIn[1][7] = []; }], ['shares short by .00001', (x) => { x.b.wild[0][1][0][0] -= 1e-5; }], ['a share below none', (x) => { x.b.wild[0][0] = [[1.5, 1, null, null, null], [-0.5, 2, null, null, null]]; }],
  ['an ending four long', (x) => { x.b.wild[0][1][0].pop(); }], ['the batter short of first', (x) => { x.b.fumble[0][0] = one([0, null, null, null]); }], ['a runner going back', (x) => { x.b.fumble[0][4] = one([1, null, null, 2]); }],
  ['a runner passed', (x) => { x.b.fumble[0][3] = one([1, 3, 2, null]); }], ['two men on one base', (x) => { x.b.fumble[0][1] = one([2, 2, null, null]); }], ['a man where nobody was on', (x) => { x.b.dropOut[1][1] = one([1, 2, 3, null]); }], ['nobody where a man was', (x) => { x.b.dropOut[1][2] = one([1, null, null, null]); }],
  ['p one number (744\'s form)', (x) => { x.s.p = 0.0465; }], ['p two numbers', (x) => { x.s.p.pop(); }], ['who one map', (x) => { x.s.who = x.s.who[0]; }], ['who short by .01', (x) => { x.s.who[1].C -= 0.01; }], ['who the first baseman', (x) => { x.s.who[0]['1B'] = 0; }],
  ['alone short', (x) => { x.s.alone = [0.9, 0.05]; }], ['third two shares', (x) => { x.s.third = [0.5, 0.5]; }]];
console.log('unchanged (' + path.basename(arm) + '): ' + load(now, Y)); let quiet = 0;
for (const [n, f] of T) { const x = W(); f(x); const m = load(now, Object.assign({}, Y, { 'ERR.bases': x.b, 'ERR.steal': x.s })); if (m === 'loads') quiet++; console.log('  ' + n + ' -> ' + m); }
console.log('refusals tried ' + T.length + ', not refused ' + quiet);
if (process.argv[2]) {
  const old = require(path.resolve(process.argv[2])), c = {}; let n = 0;
  for (const d of fs.readdirSync(A).sort()) { const p = A + '/' + d + '/arms'; if (!fs.existsSync(p)) continue; for (const f of fs.readdirSync(p).sort()) { if (!/\.json$/.test(f)) continue; const l = JSON.parse(fs.readFileSync(p + '/' + f)), a = load(old, l), b = load(now, l), k = (a === 'loads') + ' to ' + (b === 'loads'); n++; c[k] = (c[k] || 0) + 1; if (a !== b) console.log('  differs: ' + d + '/' + f + ': ' + a + ' -> ' + b); } }
  console.log('committed arms ' + n + ', loads with the old loader to loads with the new: ' + JSON.stringify(c));
}
process.exitCode = quiet ? 1 : 0;
