'use strict';
// R2.3n1 (c), (d): MLB's own ground balls with men on base, replayed through the engine with the same runners and outs.
//   node tools/lib/audit/r23n1/rr.js CACHE --ledger=ledger.json [--points=off] [--tweak-key=BALL.pivot] [--years=2024,2025,2026]
//        [--types=ground_ball,line_drive] [--tweak=file.js (applied at every point)] [--json=FILE]
// Every 2024-26 non-bunt ball of the given Statcast types in play with a runner on (Denver out), each with its batter's side,
// average test teams (replay.js's games), one play a ball from its own generator (common random numbers), through
// B3.ball.inPlay with the runners on the real bases and the real outs. The engine's end state and runs against what really
// happened on the same ball, valued with MLB's RE24 (the ledger's matrix); by state, the double plays, the lead-runner forces,
// the extra bases. The run effect of a point in ledger units: the change in the mean RE24 per ball times the engine's balls of
// those types with men on a team-game (from the engine cache, --per-tg). Tag-ups on caught balls are left to the engine's
// default (a caught ball's runners stay), which is why grounders and liners are the scope.
const path = require('path');
const fs = require('fs');
const ROOT = path.join(__dirname, '..', '..', '..', '..');
const { loadCore } = require(path.join(ROOT, 'tools/lib/load'));
const R = require(path.join(ROOT, 'tools/replay'));
const P = require('./pas');
const argv = process.argv.slice(2);
const opt = (k, d) => { const x = argv.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
const dir = argv.find((s) => !s.startsWith('--'));
const RE = JSON.parse(fs.readFileSync(opt('ledger'), 'utf8')).re_matrix.concat([0]);
const types = opt('types', 'ground_ball').split(',');
const key = opt('key', null), points = opt('points', 'off').split(',');
const perTG = +opt('per-tg', '0');
const BASES = ['---', '1--', '-2-', '12-', '--3', '1-3', '-23', '123'];
const GBS = 0.95;

function endOf(s, play) {
  let outs = s >> 3, runs = 0, b = 0;
  const rs = play.runners || [];
  for (let i = 0; i < 3; i++) { const d = rs[i]; if (d === null || d === undefined) continue; if (d === 0) outs++; else if (d === 4) runs++; else b |= 1 << (d - 1); }
  if (play.batter === 0) outs++; else if (play.batter === 4) runs++; else if (play.batter) b |= 1 << (play.batter - 1);
  if (outs >= 3) return { s1: 24, runs: play.code === 'HR' ? runs : (play.batter === 0 || rs.some((x) => x === 0)) && /DP|GO|FC/.test(play.code) ? 0 : runs };
  return { s1: outs * 8 + b, runs };
}

(async () => {
  const balls = [];
  await P.each(dir, (p) => {
    if (p.bunt || !types.includes(p.bb) || p.home === 'COL' || !(p.s & 7) || p.ls === null || p.la === null || p.sp === null) return;
    if (p.row.description && p.row.description !== 'hit_into_play') return;
    balls.push({ s: p.s, s1: p.s1, runs: p.runs, ev: p.ls, la: p.la, sp: p.sp * (p.la < 10 ? GBS : 1), stand: p.stand, res: p.ev });
  }, { years: opt('years', '2024,2025,2026').split(',').map(Number) });
  const rows = [];
  for (const pt of points) {
    const B3 = loadCore(); B3.tune.BALL.live = 1;
    if (opt('tweak', null)) require(path.resolve(opt('tweak')))(B3);
    if (pt !== 'off' && key) { const [g, k] = key.split('.'); B3.tune[g][k] = +pt; }
    const games = { R: R.gameAt(B3, 'R', 'replay'), L: R.gameAt(B3, 'L', 'replay-L') };
    const T = {}; let vE = 0, vM = 0, n = 0;
    const tab = (k) => T[k] || (T[k] = { n: 0, vE: 0, vM: 0, endE: {}, endM: {}, dpE: 0, dpM: 0 });
    for (let bi = 0; bi < balls.length; bi++) {
      const b = balls[bi], g = b.stand === 'L' ? games.L : games.R;
      const ids = g.teams[g.half].lineup.filter((id) => id !== g.teams[g.half].lineup[g.teams[g.half].spot]);
      g.bases = [0, 1, 2].map((i) => (b.s & (1 << i) ? { id: ids[i], resp: null, earned: true } : null));
      g.outs = b.s >> 3; g.rng = B3.rng.create('rr:' + bi);
      const pull = b.stand === 'L' ? b.sp : -b.sp;
      const play = B3.ball.inPlay(g, { ev: b.ev, la: b.la, sp: b.sp, pull, spinZ: 0, airZ: 0 }, null);
      if (play.foul) continue;
      const e = endOf(b.s, play);
      const re = (s, s1, r) => RE[s1] - RE[s] + r;
      const ve = re(b.s, e.s1, e.runs), vm = re(b.s, b.s1, b.runs);
      vE += ve; vM += vm; n++;
      const k = (b.s >> 3) + ' ' + BASES[b.s & 7], t = tab(k);
      t.n++; t.vE += ve; t.vM += vm;
      const ek = (s1, r) => (s1 === 24 ? '3 out' : (s1 >> 3) + ' ' + BASES[s1 & 7]) + ' +' + r;
      t.endE[ek(e.s1, e.runs)] = (t.endE[ek(e.s1, e.runs)] || 0) + 1; t.endM[ek(b.s1, b.runs)] = (t.endM[ek(b.s1, b.runs)] || 0) + 1;
      if (play.code === 'DP' || (e.s1 === 24 ? 3 : e.s1 >> 3) - (b.s >> 3) >= 2) t.dpE++; // two outs on the play (a caught liner's double-up keeps its code)
      if (/double_play|triple_play/.test(b.res)) t.dpM++;
    }
    const row = { point: pt, key, n, vE: vE / n, vM: vM / n, states: T };
    rows.push(row);
    const dp = Object.values(T).reduce((a, t) => [a[0] + t.dpE, a[1] + t.dpM], [0, 0]);
    console.log((key || '') + ' ' + pt + ': ' + n + ' balls; mean RE24 engine ' + row.vE.toFixed(4) + ', real ' + row.vM.toFixed(4) + ' (gap ' + (row.vE - row.vM).toFixed(4) +
      (perTG ? ', ' + ((row.vE - row.vM) * perTG).toFixed(3) + ' runs a team-game' : '') + '); DP ' + dp[0] + ' / real ' + dp[1] +
      (rows.length > 1 && perTG ? '; vs first point ' + ((row.vE - rows[0].vE) * perTG).toFixed(3) + ' runs a team-game' : ''));
  }
  if (argv.includes('--states')) {
    const top = (x, nn) => Object.entries(x).sort((a, b) => b[1] - a[1]).slice(0, 5).map(([k, v]) => k + ' ' + (100 * v / nn).toFixed(0) + '%').join(', ');
    for (const [k, t] of Object.entries(rows[0].states).sort((a, b) => b[1].n - a[1].n)) {
      console.log('  ' + k.padEnd(7) + ' n ' + String(t.n).padStart(6) + '  RE24 eng ' + (t.vE / t.n).toFixed(3) + ' real ' + (t.vM / t.n).toFixed(3) + '  DP ' + (t.dpE / t.n).toFixed(3) + ' / ' + (t.dpM / t.n).toFixed(3));
      console.log('      eng:  ' + top(t.endE, t.n) + '\n      real: ' + top(t.endM, t.n));
    }
  }
  const out = opt('json', null); if (out) fs.writeFileSync(out, JSON.stringify(rows.map((r) => ({ ...r, states: Object.fromEntries(Object.entries(r.states).map(([k, t]) => [k, { n: t.n, vE: t.vE / t.n, vM: t.vM / t.n, dpE: t.dpE / t.n, dpM: t.dpM / t.n, endE: t.endE, endM: t.endM }])) })), null, 1));
})();
