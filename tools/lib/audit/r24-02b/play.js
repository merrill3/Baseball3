// R2.4 step 2b: one season of a salted copy of the repo, as the MLB cache's columns (tools/lib/audit/engine.js) and the league line.
// SALT=<seed>- B3_TWEAK=COPY/tools/lib/audit/r24b/tweak.js node play.js COPY SEED OUTDIR [plain]    (plain: no export, to prove the line is the same)
'use strict';
const fs = require('fs'), path = require('path');
const [root, seed, out, mode] = [path.resolve(process.argv[2]), process.argv[3], path.resolve(process.argv[4]), process.argv[5]];
const A = require(path.join(root, 'tools/lib/audit/engine.js')), LL = require(path.join(root, 'tools/lib/leagueline.js'));
const { loadCore } = require(path.join(root, 'tools/lib/load.js'));
fs.mkdirSync(out, { recursive: true });
const t0 = Date.now();
if (mode === 'plain') {
  const B3 = loadCore(), L = B3.league.create(String(seed)), S = B3.season.create(L, { user: null });
  B3.season.sim(L, S);
} else A.exportSeasons({ seasons: 1, seed, out });
const ms = Date.now() - t0, { B3, L, S } = globalThis.__r24b;
const line = LL.line(B3, L, S, null, 0, 0);
delete line['league.seconds']; delete line['league.save_mb'];
for (const k in line) if (k.startsWith('real.') || k.startsWith('league.hr_leader')) delete line[k];
const b = B3.stats.constants(L, S).bat;
line.babip = (b.H - b.HR) / (b.AB - b.K - b.HR + (b.SF || 0));
const use = {}; for (const t in B3.tune.CPU.pitch.use) use[t] = B3.tune.CPU.pitch.use[t];
fs.writeFileSync(path.join(out, mode === 'plain' ? 'plain.json' : 'line.json'), JSON.stringify({ seed, ms, use, line }));
console.log(seed, mode || 'export', (ms / 1000).toFixed(0) + ' s', 'runs', line['league.runs'].toFixed(3));
