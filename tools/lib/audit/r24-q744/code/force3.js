// Each kind has its own deterministic row; every E play is checked against an independent reading of the rule, by kind (read from the play's script).
'use strict';
const R = '/home/user/Baseball3/';
process.env.B3_TWEAK = R + 'tools/lib/audit/r24arch/tweak.js';
process.env.LEVERS = require('fs').readFileSync(R + 'tools/lib/audit/r24-07b2pt1/arms/joined3.json', 'utf8');
process.chdir(R);
const { loadCore } = require(R + 'tools/lib/load');
const { ratedPair } = require(R + 'tools/lib/testteams');
const { check } = require(R + 'tools/lib/gamecheck');
const one = (n, i) => { const a = new Array(n).fill(0); a[i] = 1; return a; };
// take tables: T[kind] = { bat, first:[stay,went], second:{stay:[f<2,f2,F<2,F2], went}, third:{stay:[...], went} }
const SPEC = {
  fumble: { bat: 1, first: [1, 2], second: { stay: [0, 2, 1, 2], went: 1 }, third: { stay: [0, 1, 0, 1], went: 0 } },
  wild: { bat: 2, first: [1, 3], second: { stay: [1, 1, 0, 0], went: 0 }, third: { stay: [1, 0, 1, 0], went: 0 } },
  catch: { bat: 3, first: [0, 2], second: { stay: [0, 0, 0, 0], went: 0 }, third: { stay: [0, 0, 0, 0], went: 0 } },
  dropOut: { bat: 2, first: [2, 2], second: { stay: [2, 2, 2, 2], went: 1 }, third: { stay: [0, 0, 0, 0], went: 1 } },
  dropIn: { bat: 1, first: [0, 0], second: { stay: [0, 0, 0, 0], went: 0 }, third: { stay: [0, 0, 0, 0], went: 0 } }
};
const rows = {};
for (const k in SPEC) { const s = SPEC[k]; rows[k] = { bat: one(4, s.bat - 1), run: [[one(4, s.first[0]), one(4, s.first[1])], [s.second.stay.map((t) => one(3, t)), one(3, s.second.went)], [s.third.stay.map((t) => one(2, t)), one(2, s.third.went)]] }; }
function want(kind, on, outs) {
  const s = SPEC[kind], bat = s.bat, ends = [null, null, null]; let behind = bat;
  for (let i = 0; i < 3; i++) {
    if (!on[i]) continue;
    const forced = on.slice(0, i).every((x) => x), idx = (forced ? 2 : 0) + (outs === 2 ? 1 : 0);
    const take = i === 0 ? s.first[bat > 1 ? 1 : 0] : bat > 1 ? [s.second, s.third][i - 1].went : [s.second, s.third][i - 1].stay[idx];
    let to = Math.min(4, i + 1 + take); if (to <= behind) to = Math.min(4, behind + 1); if (behind === 4) to = 4;
    ends[i] = to; behind = to;
  }
  return { bat, ends };
}
const B3 = loadCore(), was = B3.ball.inPlay, OUTF = { LF: 1, CF: 1, RF: 1 };
const E = B3.tune.ERR; E.far.floor *= 15; for (const k in E.catch) { if (typeof E.catch[k] === 'number') E.catch[k] *= 10; else for (const p in E.catch[k]) E.catch[k][p] *= 10; } E.drop.out = E.drop.out.map((x) => x * 20); for (const k in E.drop.inf) E.drop.inf[k] *= 20;
E.bases = rows;
const n = {}, wrong = []; let problems = 0;
B3.ball.inPlay = (g, c, go) => {
  const on = g.bases.map((r) => !!r), o = g.outs, p = was(g, c, go);
  if (p.code !== 'E') return p;
  const ev = p.script.events, er = ev.filter((x) => x.e === 'error');
  let kind;
  if (er.length !== 1) kind = 'odd' + er.length;
  else if (er[0].miss) kind = 'catch';
  else if (!ev.some((x) => x.e === 'field')) kind = OUTF[p.fielder] ? 'dropOut' : 'dropIn';
  else if (ev.some((x) => x.e === 'throw' && x.pos === er[0].pos && x.t <= er[0].t) ) kind = 'wildOrFumbleThrown';
  else kind = 'fumble';
  if (kind === 'wildOrFumbleThrown') kind = p.batter === SPEC.wild.bat ? 'wild' : 'fumble'; // a fumble scored at the ground ball's end also has a throw
  n[kind] = (n[kind] || 0) + 1;
  if (!SPEC[kind]) { wrong.push(kind); return p; }
  const w = want(kind, on, o);
  if (p.batter !== w.bat || JSON.stringify(p.runners) !== JSON.stringify(w.ends)) { if (wrong.length < 12) wrong.push(kind + ' on ' + on.map(Number).join('') + ' outs ' + o + ': got ' + p.batter + ' ' + JSON.stringify(p.runners) + ' want ' + w.bat + ' ' + JSON.stringify(w.ends)); n.wrong = (n.wrong || 0) + 1; }
  n[kind + ':' + on.map(Number).join('') + (o === 2 ? ':2' : '')] = (n[kind + ':' + on.map(Number).join('') + (o === 2 ? ':2' : '')] || 0) + 1;
  return p;
};
const games = Number(process.argv[2] || 300);
for (let i = 0; i < games; i++) { const g = B3.game.sim(Object.assign(ratedPair(B3.rng.create('f3-teams:' + i)), { type: 'regular', rng: B3.rng.create('f3:' + i) })); problems += check(g, B3).problems.length; }
const tot = {}; for (const k in n) if (k.indexOf(':') < 0) tot[k] = n[k];
console.log('by kind', JSON.stringify(tot), 'checker problems', problems);
console.log('cells seen', Object.keys(n).filter((k) => k.indexOf(':') > 0).length, 'wrong', wrong);
const cells = Object.keys(n).filter((k) => k.indexOf(':') > 0).sort(); console.log(cells.map((k) => k + '=' + n[k]).join(' '));
