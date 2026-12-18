// R2.3j3c: one line per point (runs, HR, K, mean LA, the mix a team-game, the opposite fly balls HR and 100+ shares, Lift slope in runs per 600 PA, mean LA by MLB BIP depth fifth). node summ.js PTSDIR POINT...
// summary row per point: runs, HR, K, LA, mix a team-game, oppo HR, 100+ share, lift slope, ledger total gap
const fs=require('fs'),D=process.argv[2];
const pts=process.argv.slice(3);
const g=(t,re)=>{const m=t.match(re);return m?m[1]:'-'};
console.log('point      runs   HR    K%   LA   softGB hardGB  LD   softFB hardFB  PU   oppoHR oppo100+ slope  depthLA(5ths)');
for(const p of pts){const t=fs.readFileSync(`${D}/${p}.txt`,'utf8'),m=fs.readFileSync(`${D}/${p}.mix.txt`,'utf8'),k=fs.readFileSync(`${D}/${p}.ktype.txt`,'utf8');
 const tg=m.match(/a team-game: softGB ([\d.]+)\s+hardGB ([\d.]+)\s+LD ([\d.]+)\s+softFB ([\d.]+)\s+hardFB ([\d.]+)\s+PU ([\d.]+)/);
 const d=[...m.matchAll(/^\s+[-\d.]+\.\.[\d.]+\s+LA\s+([-\d.]+)/mg)].slice(0,5).map(x=>x[1]).join('/');
 const o100=g(t,/opposite EV [\d.]+, 100\+ ([\d.]+) %/);
 console.log(p.padEnd(9),g(t,/runs ([\d.]+)/),g(t,/HR ([\d.]+) a team-game/),g(k,/K % ([\d.]+)/),g(t,/mean LA ([\d.]+)/),tg.slice(1).join('  '),g(t,/oppo .*HR ([\d.]+) %;/),o100,g(t,/all\s+n\s+\d+ mean LA [\d.]+ SD [\d.]+ \| wOBA per SD of mean LA [-\d.]+ \(about ([-\d.]+)/),d);}
