const R = '/home/user/Baseball3', fs = require('fs');
const { loadCore } = require(R + '/tools/lib/load'), { ratedPair } = require(R + '/tools/lib/testteams'), { MIX } = require(R + '/tools/gametest.js');
const J = JSON.parse(fs.readFileSync(R + '/tools/lib/audit/r24-07b2pt1/arms/joined3.json')), Y = JSON.parse(fs.readFileSync(R + '/tools/lib/audit/r24-07b2y3d/arms/y6.json'));
const seed = '7', N = 1000;
function games(levers) {
  const B3 = loadCore();
  for (const k in levers) { const p = k.split('.'), z = p.pop(); let o = B3.tune; for (const x of p) o = o[x]; o[z] = levers[k]; }
  const was = B3.ball.inPlay; let rec;
  B3.ball.inPlay = (g, c, go) => { const s = g.rng.save().join(), on = g.bases.map((r) => (r ? 1 : 0)).join(''); const p = was(g, c, go); if (p.code === 'E') { const ev = p.script.events, fl = ev.find((e) => e.e === 'field'), er = ev.find((e) => e.e === 'error');
    rec.push({ fielded: !!fl, sameT: !!(fl && er.t === fl.t), miss: !!er.miss, thrown: ev.some((e) => e.e === 'throw'), nErr: ev.filter((e) => e.e === 'error').length, on: on, outs: g.outs, bat: p.batter, run: p.runners.join(), before: s, after: g.rng.save().join(), pos: p.fielder, bb: p.bb }); } return p; };
  const out = [];
  for (let n = 0; n < N; n++) { rec = []; const g = B3.game.sim(Object.assign(ratedPair(B3.rng.create('teams:' + seed + ':' + n)), MIX[n % MIX.length], { rng: B3.rng.create(seed + ':' + n) })); out.push({ s: JSON.stringify(g.log), rec: rec }); }
  return out;
}
const a = games(J), lv = Object.assign({}, J, { 'ERR.bases': { fumble: Y['ERR.bases'].fumble } }), b = games(lv); const c = {};
for (let n = 0; n < N; n++) if (a[n].s === b[n].s) for (let i = 0; i < a[n].rec.length; i++) { const x = a[n].rec[i], y = b[n].rec[i]; if (x.fielded && x.sameT && !x.miss) { const k = JSON.stringify({ thrown: x.thrown, nErr: x.nErr, on: x.on, bb: x.bb, pos: x.pos, sameBefore: x.before === y.before, sameAfter: x.after === y.after, bat: x.bat + '/' + y.bat }); c[k] = (c[k] || 0) + 1; } }
console.log(c);
