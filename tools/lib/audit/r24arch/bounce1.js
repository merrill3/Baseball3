// Where MLB's low balls first bounce (Savant's hit_distance_sc) beside our flight of the same balls.   node bounce1.js FB.tsv  (launch_speed, launch_angle, attack_angle, plate_z, pull, hit_distance_sc)
const fs = require('fs'), path = require('path'), src = fs.readFileSync(path.join(__dirname, '../../../../js/core/ball.js'), 'utf8');
const { loadCore } = require('../../load'), B3 = loadCore(), B = B3.tune.BALL, L = -99, rows = fs.readFileSync(process.argv[2], 'utf8').trim().split('\n').slice(1).map((l) => l.split('\t').map(Number));
const cuts = [-15.5, -10.5, -6.5, -3.5, -.5, .5, 2.5, 4.5, 6.5, 8.5, 10.5, 13.5, 16.5, 20.5], kinds = { 'as is': [3, 1], 'no spin': [3, 0], 'own height': [0, 1], 'own height, no spin': [0, 0] };
const land = (r, k) => { const s = B.startHeight, l = B.lift; B.startHeight = k[0] || Math.max(.7, Math.min(4.5, r[3])); if (!k[1]) B.lift = 0; const p = B3.ball.flight({ ev: r[0], la: r[1] + (rnd() - .5), sp: 0, aa: r[2], pull: r[4], L: false }); B.startHeight = s; B.lift = l; return p.land ? p.land.r : p.wall ? 330 : NaN; };
let q = 7; const rnd = () => (q = (q * 16807) % 2147483647) / 2147483647, med = (a) => { a = a.filter((x) => x === x).sort((x, y) => x - y); return a.length ? a[a.length >> 1] : NaN; };
for (const [a, z] of [[70, 80], [88, 95], [95, 102], [102, 120]]) {
  console.log(a + '-' + z + ' mph; launch     ' + cuts.slice(0, -1).map((c, i) => ((c + cuts[i + 1]) / 2).toFixed(0).padStart(5)).join(''));
  const bins = cuts.slice(0, -1).map((c, i) => rows.filter((r) => r[0] >= a && r[0] < z && r[1] > c && r[1] <= cuts[i + 1]).slice(0, 700));
  const say = (n, f) => console.log('  ' + n.padEnd(20) + bins.map((b) => med(b.map(f)).toFixed(0).padStart(5)).join(''));
  say('MLB', (r) => r[5]); for (const n in kinds) say(n, (r) => land(r, kinds[n]));
}
