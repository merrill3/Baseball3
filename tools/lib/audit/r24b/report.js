// R2.4bm, Q5-Q7: the six seasons' means, the SD between seasons, head beside build.   node report.js SEASONS_DIR
'use strict';
const fs = require('fs'), path = require('path'), dir = process.argv[2];
const load = (a) => [104, 105, 106, 107, 108, 109].map((s) => JSON.parse(fs.readFileSync(path.join(dir, a + '-' + s + '.json'))));
const H = load('head'), B = load('build');
const ms = (xs) => { const v = xs.filter(Number.isFinite), m = v.reduce((a, b) => a + b, 0) / v.length; return v.length ? { m, sd: Math.sqrt(v.reduce((a, b) => a + (b - m) ** 2, 0) / Math.max(1, v.length - 1)) } : { m: NaN, sd: NaN }; };
const f = (x) => (!Number.isFinite(x) ? '-' : Math.abs(x) < 1 ? x.toFixed(3) : Math.abs(x) < 100 ? x.toFixed(2) : x.toFixed(0));
const row = (name, get) => {
  const h = ms(H.map(get)), b = ms(B.map(get)), d = ms(B.map((s, i) => get(s) - get(H[i])));
  console.log([name.padEnd(28), f(h.m), f(h.sd), f(b.m), f(b.sd), f(d.m), f(d.sd)].map((x, i) => (i ? x.padStart(9) : x)).join(''));
};
const head = (t) => console.log('\n## ' + t + '\n' + ['line'.padEnd(28), 'head', 'sd', 'build', 'sd', 'diff', 'sd diff'].map((x, i) => (i ? x.padStart(9) : x)).join(''));
head('League line (six salted seasons 104-109; sd is between seasons)');
for (const k in H[0].line) if (H[0].line[k] !== null) row(k.replace('league.', ''), (s) => s.line[k]);
const keys = ['n', 'usage', 'whiff', 'swing', 'chase', 'zswing', 'zone', 'cstake', 'rv100', 'ev', 'la', 'hard', 'ground'];
const tys = ['FF', 'SI', 'FC', 'SL', 'ST', 'SL+ST', 'CU', 'CH', 'FS', 'all'];
for (const sfx of ['', '|same', '|opp', '|SP', '|RP']) {
  head('By type' + (sfx ? ', ' + sfx.slice(1) : ''));
  for (const t of tys) for (const k of sfx ? ['usage', 'whiff', 'rv100'] : keys) if (B.some((s) => s.types[t + sfx])) row(t + sfx + ' ' + k, (s) => (s.types[t + sfx] ? s.types[t + sfx][k] : NaN));
}
head('Same less opposite');
for (const t of tys) for (const k of ['whiff', 'rv100']) if (B.some((s) => s.types[t + '|same'])) row(t + ' ' + k, (s) => (s.types[t + '|same'] ? s.types[t + '|same'][k] - s.types[t + '|opp'][k] : NaN));
head('Movement: medians over pitcher-seasons of 100+');
for (const t of tys) for (const k of ['units', 'v', 'ivb', 'hb']) if (B.some((s) => s.move[t])) row(t + ' ' + k, (s) => (s.move[t] ? s.move[t][k] : NaN));
