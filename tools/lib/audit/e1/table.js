const fs = require('fs'), D = '' + (process.argv[2] || require('path').join(__dirname, 'out')) + '';
const by = {};
for (const f of fs.readdirSync(D)) { const [n] = f.replace('.json', '').split(/-(?=\d+$)/); (by[n] = by[n] || []).push(JSON.parse(fs.readFileSync(D + '/' + f))); }
const m = (J, g) => J.reduce((s, x) => s + g(x), 0) / J.length, f = (v, d) => v.toFixed(d);
const base = by.base.filter((j) => +j.seed <= 2);
console.log('base seeds 1-3:', by.base.map((j) => j.league.k.toFixed(2) + ' K, ' + j.league.runs.toFixed(3) + ' R, ' + j.league.ba300 + ' .300, pull ' + j.pull.p50.toFixed(1) + ' w' + (j.pull.width / 19.9).toFixed(2)).join(' | '));
for (const n of Object.keys(by).sort((a, b) => (a === 'base' ? -1 : b === 'base' ? 1 : 0))) {
  const J = n === 'base' ? base : by[n], d = (g) => { const v = m(J, g) - m(base, g); return (v >= 0 ? '+' : '') + v.toFixed(3); };
  console.log([n, f(m(J, (j) => j.league.k), 2), d((j) => j.league.k), f(m(J, (j) => j.league.bb), 2), f(m(J, (j) => j.league.ba300), 1), f(m(J, (j) => j.league.avg), 3), f(m(J, (j) => j.league.runs), 3), d((j) => j.league.runs), f(m(J, (j) => j.league.hr), 2),
    f(m(J, (j) => j.k.p5), 1) + '/' + f(m(J, (j) => j.k.p50), 1) + '/' + f(m(J, (j) => j.k.p95), 1) + ' ' + f(m(J, (j) => j.k.width) / 19.7, 2) + 'x',
    f(m(J, (j) => j.avg.p50), 3) + '/' + f(m(J, (j) => j.avg.p95), 3), f(m(J, (j) => j.babip.p50), 3) + '/' + f(m(J, (j) => j.babip.p95), 3) + ' ' + f(m(J, (j) => j.babip.width) / 0.11, 2) + 'x',
    f(m(J, (j) => j.league.whiffSw), 1), f(m(J, (j) => j.league.whiff01), 1) + '/' + f(m(J, (j) => j.league.whiff2), 1), f(m(J, (j) => j.league.foulSw), 1) + '=' + f(m(J, (j) => j.league.glanceSw), 1) + '+' + f(m(J, (j) => j.league.gbFoulSw), 1) + '+' + f(m(J, (j) => j.league.airFoulSw), 1), f(m(J, (j) => j.league.ipSw), 1), f(m(J, (j) => j.league.swing), 1), f(m(J, (j) => j.league.ppa), 2),
    '| pull', f(m(J, (j) => j.pull.p50), 1), f(m(J, (j) => j.pull.width) / 19.9, 2) + 'x', f(m(J, (j) => j.pull.sdTrue), 2), f(m(J, (j) => j.byType.gb.share), 1) + '/' + f(m(J, (j) => j.byType.ld.share), 1) + '/' + f(m(J, (j) => j.byType.fb.share), 1), f(m(J, (j) => j.league.gbFoulShare), 1)].join(' | '));
}
