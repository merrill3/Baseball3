'use strict';
// Box scores and play-by-play of league games, for R2.3's final review (the box-score smell test). Plays a generated
// league's season to a set of days and prints chosen games as the game shows them (B3.box.text, B3.box.plays).
//   node tools/boxdump.js [--seeds=4,5,6] [--per=10] [--days=150] [--plays] > out.txt
// Each seed: games are picked from the first --days days, evenly spaced, one per sampled day (Claude's default).
const { loadCore } = require('./lib/load');
const args = Object.fromEntries(process.argv.slice(2).map((a) => { const m = a.match(/^--([^=]+)=?(.*)$/); return m ? [m[1], m[2] === '' ? true : m[2]] : [a, true]; }));
const seeds = String(args.seeds || '4,5,6').split(',');
const per = Number(args.per || 10), days = Number(args.days || 150);
for (const seed of seeds) {
  const B3 = loadCore();
  const L = B3.league.create(/^\d+$/.test(seed) ? Number(seed) : seed);
  const S = B3.season.create(L, {});
  const want = new Set(); for (let k = 0; k < per; k++) want.add(Math.floor(5 + k * (days - 5) / per));
  const sim = B3.game.sim; let grab = false; const got = [];
  B3.game.sim = function (o) { const g = sim.apply(this, arguments); if (grab) { got.push({ day: S.day, g }); grab = false; } return g; };
  while (S.phase === 'regular' && S.day < days) { grab = want.has(S.day); B3.season.playDay(L, S); }
  for (const x of got) {
    console.log('================ seed ' + seed + ', day ' + x.day + ' ================');
    console.log(B3.box.text(x.g));
    if (args.plays) { console.log('--- play-by-play ---'); console.log(B3.box.plays(x.g).join ? B3.box.plays(x.g).join('\n') : B3.box.plays(x.g)); }
    console.log('');
  }
}
