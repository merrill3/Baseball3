// my malformed copies of y8 through the real loader path (loadCore with B3_TWEAK + LEVERS). counts and messages only.
const R = process.cwd(), fs = require('fs'), { loadCore } = require(R + '/tools/lib/load');
process.env.B3_TWEAK = 'tools/lib/audit/r24arch/tweak.js';
const Y = JSON.parse(fs.readFileSync(R + '/tools/lib/audit/r24-07b2y3d3/arms/y8.json'));
const cp = (x) => JSON.parse(JSON.stringify(x));
const tryRaw = (raw) => { process.env.LEVERS = raw; try { const B3 = loadCore(); return { ok: true, B3 }; } catch (e) { return { ok: false, m: String(e.message).slice(0, 170) }; } };
const run = (f) => { const l = cp(Y); const r = f(l, l['ERR.bases'], l['ERR.steal']); return tryRaw(typeof r === 'string' ? r : JSON.stringify(l)); };
const one = (r) => [[1].concat(r)];
// [name, expected 'refuse' | 'load', mutator]
const T = [
 ['shares sum .98 (dropOut[0][6] first share -.02)', 'refuse', (l, b) => { b.dropOut[0][6][0][0] -= 0.02; }],
 ['shares sum 1.02 (catch[1][5] first share +.02)', 'refuse', (l, b) => { b.catch[1][5][0][0] += 0.02; }],
 ['shares sum 1+2e-6', 'refuse', (l, b) => { b.wild[0][2][0][0] += 2e-6; }],
 ['shares sum 1-2e-6', 'refuse', (l, b) => { b.wild[0][2][0][0] -= 2e-6; }],
 ['shares sum 1+5e-7 (inside tolerance; sound by the rule)', 'load', (l, b) => { b.wild[0][2][0][0] += 5e-7; }],
 ['a share of exactly 0, sum kept at 1 (harmless)', 'load', (l, b) => { const L = b.fumble[0][1]; L[0][0] += L[1][0]; L[1][0] = 0; }],
 ['a share of exactly 1, list of one (sound)', 'load', (l, b) => { b.fumble[1][0] = one([1, null, null, null]); }],
 ['a share of exactly 1 beside the other shares (sum 1.x)', 'refuse', (l, b) => { b.fumble[0][1][0][0] = 1; }],
 ['a negative share, sum kept at 1', 'refuse', (l, b) => { const L = b.catch[0][2]; L[0][0] += 0.01; L[1][0] = L[1][0] - 0.01 - L[1][0] - 0.0; L[0][0] += -L[1][0] - 0.01 + 0; L[0][0] = 1 - L.slice(1).reduce((s, r) => s + r[0], 0); }],
 ['a runner where nobody was (state 0, from third 4)', 'refuse', (l, b) => { b.wild[1][0] = one([1, null, null, 4]); }],
 ['a runner passed by the runner behind (state 6: second to 4... third to 3)', 'refuse', (l, b) => { b.dropIn[0][6] = one([1, null, 4, 3]); }],
 ['the batter passes a runner (state 1: batter 3, runner 2)', 'refuse', (l, b) => { b.dropOut[0][1] = one([3, 2, null, null]); }],
 ['the batter home, runner from third stays (state 4)', 'refuse', (l, b) => { b.wild[0][4] = one([4, null, null, 3]); }],
 ['two players home (state 3: batter 4, both runners 4): legal', 'load', (l, b) => { b.dropOut[1][3] = one([4, 4, 4, null]); }],
 ['two players on third (state 2: batter 3, runner 3)', 'refuse', (l, b) => { b.dropOut[1][2] = one([3, null, 3, null]); }],
 ['two runners on third (state 6: second 3, third 3)', 'refuse', (l, b) => { b.fumble[1][6] = one([1, null, 3, 3]); }],
 ['the eighth base state missing (7 lists)', 'refuse', (l, b) => { b.dropIn[0].length = 7; }],
 ['a ninth base state', 'refuse', (l, b) => { b.dropIn[0].push(b.dropIn[0][0]); }],
 ['three out states', 'refuse', (l, b) => { b.wild.push(b.wild[0]); }],
 ['a kind misspelt (fumbel beside the rest)', 'refuse', (l, b) => { b.fumbel = b.fumble; delete b.fumble; }],
 ['a kind in capitals (DropOut)', 'refuse', (l, b) => { b.DropOut = b.dropOut; delete b.dropOut; }],
 ['ERR.steal.p with four entries', 'refuse', (l, b, s) => { s.p.push(0.04); }],
 ['ERR.steal.p a chance of 1.2', 'refuse', (l, b, s) => { s.p[1] = 1.2; }],
 ['ERR.steal.p a negative chance', 'refuse', (l, b, s) => { s.p[2] = -0.01; }],
 ['ERR.steal.p a string chance', 'refuse', (l, b, s) => { s.p[0] = '0.05'; }],
 ['who with an outfielder (CF, share 0)', 'refuse', (l, b, s) => { s.who[0].CF = 0; }],
 ['who with the right fielder taking the catcher\'s share', 'refuse', (l, b, s) => { s.who[1].RF = s.who[1].C; delete s.who[1].C; }],
 ['who shares sum .9', 'refuse', (l, b, s) => { s.who[0].C -= 0.1; }],
 ['who shares sum 1.0009 (inside 1e-3)', 'load', (l, b, s) => { s.who[0].C += 0.0009; }],
 ['who shares sum .998', 'refuse', (l, b, s) => { s.who[0].C -= 0.002; }],
 ['who[0] an empty map', 'refuse', (l, b, s) => { s.who[0] = {}; }],
 ['who three maps', 'refuse', (l, b, s) => { s.who.push(s.who[0]); }],
 ['who null', 'refuse', (l, b, s) => { s.who = null; }],
 ['alone three shares', 'refuse', (l, b, s) => { s.alone = [0.9, 0.05, 0.05]; }],
 ['alone missing', 'refuse', (l, b, s) => { delete s.alone; }],
 ['third sums 1.02', 'refuse', (l, b, s) => { s.third[0] += 0.02; }],
 ['third a null share', 'refuse', (l, b, s) => { s.third[2] = null; }],
 ['NaN as a share (raw text)', 'refuse', (l, b) => { b.fumble[0][0][0][0] = 'QQQ'; return JSON.stringify(l).replace('"QQQ"', 'NaN'); }],
 ['1e999 as a share (reads as infinity)', 'refuse', (l, b) => { b.fumble[0][0][0][0] = 'QQQ'; return JSON.stringify(l).replace('"QQQ"', '1e999'); }],
 ['a string "0.5" as a share', 'refuse', (l, b) => { b.fumble[0][0] = [['0.5', 1, null, null, null], [0.5, 2, null, null, null]]; }],
 ['true as a share', 'refuse', (l, b) => { b.fumble[0][0] = [[true, 1, null, null, null]]; }],
 ['null in place of a list', 'refuse', (l, b) => { b.catch[1][4] = null; }],
 ['null in place of an ending', 'refuse', (l, b) => { b.catch[1][4][0] = null; }],
 ['null in place of a kind', 'refuse', (l, b) => { b.catch = null; }],
 ['an empty object in place of a list', 'refuse', (l, b) => { b.catch[1][4] = {}; }],
 ['an empty object in place of an ending', 'refuse', (l, b) => { b.catch[1][4][0] = {}; }],
 ['an empty object in place of a kind', 'refuse', (l, b) => { b.wild = {}; }],
 ['ERR.bases an empty object (all kinds left out: the old game by the doc)', 'load', (l) => { l['ERR.bases'] = {}; }],
 ['ERR.bases an array', 'refuse', (l) => { l['ERR.bases'] = []; }],
 ['ERR.bases a string', 'refuse', (l) => { l['ERR.bases'] = 'y8'; }],
 ['ERR.steal an empty object', 'refuse', (l) => { l['ERR.steal'] = {}; }],
 ['ERR.steal true', 'refuse', (l) => { l['ERR.steal'] = true; }],
 ['ERR.steal an array', 'refuse', (l) => { l['ERR.steal'] = []; }],
 ['the batter ends at 2.5', 'refuse', (l, b) => { b.fumble[0][0] = one([2.5, null, null, null]); }],
 ['the batter ends at "2"', 'refuse', (l, b) => { b.fumble[0][0] = one(['2', null, null, null]); }],
 ['a runner ends at 5', 'refuse', (l, b) => { b.fumble[0][4] = one([1, null, null, 5]); }],
 ['a runner out (0)', 'refuse', (l, b) => { b.fumble[0][4] = one([1, null, null, 0]); }],
 ['nobody where the runner on third was (state 7)', 'refuse', (l, b) => { b.fumble[0][7] = one([1, 2, 3, null]); }],
 ['an ending six long', 'refuse', (l, b) => { b.wild[0][1][0].push(null); }],
 ['the same ending twice in a list (harmless)', 'load', (l, b) => { const L = b.wild[0][1]; const h = L[0][0] / 2; L[0][0] = h; L.push([L[0][0] + (1 - L.reduce((s, r) => s + r[0], 0) - L[0][0]), L[0][1], L[0][2], L[0][3], L[0][4]]); }],
 // ways round the check
 ['BYPASS key "ERR.bases.fumble" after ERR.bases, shares sum .5', 'refuse', (l, b) => { l['ERR.bases.fumble'] = cp(b.fumble); l['ERR.bases.fumble'][0][0] = [[0.5, 1, null, null, null]]; }],
 ['BYPASS key "ERR.steal.p" after ERR.steal, four entries', 'refuse', (l, b, s) => { l['ERR.steal.p'] = [0.05, 0.05, 0.05, 0.05]; }],
 ['BYPASS key "ERR.steal.who" after ERR.steal, an outfielder', 'refuse', (l, b, s) => { l['ERR.steal.who'] = [{ CF: 1 }, { LF: 1 }]; }],
 ['BYPASS key "ERR.bases " (a space after)', 'refuse', (l, b) => { l['ERR.bases '] = b; delete l['ERR.bases']; }],
 ['BYPASS key "ERR" whole, bases malformed', 'refuse', (l, b) => { const B3 = loadCoreOff(); const E = cp(B3.tune.ERR); E.bases = { fumble: 3 }; l.ERR = E; delete l['ERR.bases']; delete l['ERR.steal']; for (const k of Object.keys(l)) if (/^ERR\./.test(k)) delete l[k]; }],
];
function loadCoreOff() { const a = process.env.LEVERS; process.env.LEVERS = '{}'; const B = loadCore(); process.env.LEVERS = a; return B; }
let wrong = 0, n = 0;
const base = tryRaw(JSON.stringify(Y)); console.log('y8 unchanged: ' + (base.ok ? 'loads' : base.m));
for (const [name, want, f] of T) { const r = run(f); n++; const got = r.ok ? 'load' : 'refuse'; if (got !== want) wrong++; console.log((got === want ? '   ' : '!! ') + name + ' -> ' + (r.ok ? 'LOADS' : r.m)); }
console.log('cases ' + n + ', not as I expected ' + wrong);
