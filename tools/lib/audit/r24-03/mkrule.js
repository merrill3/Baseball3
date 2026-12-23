// Writes rule.json from fork.md's sections 4 to 6 (run once; `chance --freeze` then writes the bands' numbers into it).
'use strict';
const fs = require('fs'), path = require('path'), card = JSON.parse(fs.readFileSync(path.join(__dirname, '../rule/mlb-card.json'))).seasons, front = JSON.parse(fs.readFileSync(path.join(__dirname, '../r24-02/out/part3.json')));
const T = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'], Y = ['2024', '2025', '2026'], m = (k, f) => +(Y.reduce((a, y) => a + card[y][k][f], 0) / 3).toFixed(2), D = 'tools/lib/audit/r24-03', lines = [];
const gate = (id, what, o) => lines.push(Object.assign({ id, kind: 'gate', what }, o)), guard = (id, read, band, o) => lines.push(Object.assign({ id, kind: 'guard', read, seasons: 'judge', band }, o)), se = (min) => ({ se: 3, at: 6, min });
gate('1-5 arsenals', 'sizes, ownership, pairs and shape on 30 generated leagues (101-130, no games): 43 numbers, each inside its band (fork.md 4)', { script: `node ${D}/gates.js .`, smoke: `node ${D}/gates.js . --quiet --smoke`, smoke_seconds: 240, lever: ['GEN.arsenal.size', 'GEN.arsenal.types', 'GEN.arsenal.pairs', 'GEN.arsenal.shape'], mlb: { value: 4.91, seasons: [2024, 2025, 2026], interval: [4.82, 5.0] } });
const RANK = { SP: [[38.9, 37.9, 39.7], [25.3, 24.8, 25.8], [17.1, 16.8, 17.4]], RP: [[46.0, 45.0, 47.0], [29.4, 28.8, 30.1], [15.1, 14.6, 15.7]] };
for (const r of ['SP', 'RP']) RANK[r].forEach((x, k) => gate(`6 ${r} #${k + 1}`, `${r === 'SP' ? 'starters' : 'relievers'}' mean share of the pitch thrown ${['most', 'second', 'third'][k]}, %`, { read: `arsenal/${r}/rank/${k}`, seasons: 'judge', band: [+(x[0] - 2.5).toFixed(1), +(x[0] + 2.5).toFixed(1)], lever: 'CPU.pitch.liking', mlb: { value: x[0], seasons: r === 'SP' && k === 2 ? '2021-2026' : [2024, 2025, 2026], interval: [x[1], x[2]] }, off: 5 }));
guard('g runs', 'line/league.runs', [4.285, 4.615]); guard('g HR', 'line/league.hr', [1.0399, 1.2401], { digits: 3 }); guard('g K%', 'line/league.k_pct', [21.785, 23.215]);
guard('g BB%', 'line/league.bb_pct', { head: se(0.3025) }); guard('g whiff', 'line/whiff', { head: 0.98483 }); guard('g BABIP', 'line/babip', { head: 0.00572 }, { digits: 4 });
for (const t of T) if (t !== 'ST' && t !== 'SL') guard('g whiff ' + t, `types/${t}/whiff`, { head: se(0.5) });
for (const t of T) guard('g RP whiff ' + t, `types/${t}|RP/whiff`, { mlb: m(t + '|RP', 'whiff'), no_farther: se(0.5) }, t === 'ST' ? { lever: 'TYPE.ST.reach' } : {});
for (const r of ['SP', 'RP']) for (const t of T) guard(`g use ${r} ${t}`, `types/${t}|${r}/usage`, { mlb: m(`${t}|${r}`, 'usage'), no_farther: 0.5, or_within: 1 }, { lever: (r === 'RP' ? 'CPU.pitch.relief.' : 'CPU.pitch.use.') + t });
guard('g K% spread', 'arsenal/k_sd', { head: se(0.3) });
guard('g ST speed', 'move/ST/v', [81.49, 83.55]); guard('g ST ride', 'move/ST/ivb', [0.15, 1.6]); guard('g ST side', 'move/ST/hb', [-16.32, -11.3]);
guard('g ST whiff', 'types/ST/whiff', [30.46, 32.86], { lever: 'TYPE.ST.reach' }); guard('g SL whiff', 'types/SL/whiff', [32.05, 34.12]); guard('g ST platoon', 'types/ST|same/whiff - types/ST|opp/whiff', [4.61, 8.35]);
guard('g rv SL', 'types/SL/rv100', { mlb: [-0.27, 0.04], no_farther: { se: 3, at: 6 } }, { digits: 3 }); guard('g rv ST', 'types/ST/rv100', { mlb: [-0.28, 0.15], no_farther: { se: 3, at: 6 }, head_read: 'types/SL/rv100', head_mlb: [-0.27, 0.04] }, { digits: 3 });
guard('g SP innings', 'line/league.starter_ip_per_start', { head: se(0.1) }); guard('g RP busiest', 'arsenal/busiest', { head: se(3) }, { digits: 1 });
const s = (id, what, script, smoke, o) => lines.push(Object.assign({ id, kind: 'guard', what, script, smoke }, o));
s('g worth', 'Mastery\'s and Velocity\'s worth, build / head: not wholly outside 0.80 to 1.20 (then worth.py)', `${D}/staffs.js`, `node ${D}/staffs.js . . 104 2 $TMP_OUT/w.json`);
s('g ladders', 'batladder.js and pitchladder.js on seed 58 against drift/base-r24b.json, --skip-time: at most 1 % of the values outside', `${D}/ladders.sh`, `node tools/driftcheck.js tools/lib/audit/drift/base-r24b.json --bat=tools/lib/audit/drift/kit-265673ac/bat-s58.json --pitch=tools/lib/audit/drift/kit-265673ac/pitch-s58.json --skip-time --partial`);
s('g time', 'a season\'s time, median of three, alternating with the head: at most +5 %', `node ${D}/cost.js . . 3`, `node ${D}/cost.js . . 0`);
s('g save', 'the finished season\'s save, MB: under 5 (the browser\'s store); an old save opens and plays on with its pitchers unchanged', `node ${D}/oldsave.js . .`, `node ${D}/oldsave.js . . quick`);
s('g tests', 'all pass', 'node tools/test.js --jobs=4', 'node tools/test.js pitch'); s('g gametest', 'all checks pass', 'node tools/gametest.js 1000 7', 'node tools/gametest.js 20 7'); s('g seasontest', 'seeds 1 to 3 pass (without the 90 s cap when several run at once)', 'node tools/seasontest.js', 'node tools/seasontest.js --seed=1', { smoke_seconds: 300 }); s('g boot-check', 'the page loads with no error', 'node tools/e2e/boot-check.js');
const rule = { schema: 'b3-rule/1', step: 'r24-03', title: 'Arsenals: as many pitches as MLB\'s, and the ones that suit the pitcher, by role', note: 'fork.md is the plan it was written from. ' + 'Gates 1 to 5 and the script guards aren\'t in chance.',
  levers: { 'GEN.arsenal.size': { new: true, for: 'sizes' }, 'GEN.arsenal.types': { new: true, for: 'ownership' }, 'GEN.arsenal.pairs': { new: true, for: 'the five pairs' }, 'GEN.arsenal.shape': { new: true, for: 'shape\'s pull' }, 'TYPE.ST.reach': 'sweepers\' whiffs', 'CPU.pitch.liking': { new: true, for: 'each pitcher\'s own order of use' } },
  seeds: { fit: '104-115', judge: '161-172', reserved: '79-90, 97-99' }, seasons: { dir: D + '/out/seasons', fit: { head: 'head', build: 'build' }, judge: { head: 'jhead', build: 'jbuild' } },
  sums: ['SP', 'RP'].map((r) => ({ of: T.map((t) => `types/${t}|${r}/usage`), is: 100 })), lines };
for (const t of T) { rule.levers['CPU.pitch.use.' + t] = 'use of ' + t; rule.levers['CPU.pitch.relief.' + t] = { new: true, for: 'a reliever\'s factor on use of ' + t }; }
fs.writeFileSync(path.join(__dirname, 'rule.json'), require('../rule/rule').format(rule));
console.log(lines.length, 'lines');
