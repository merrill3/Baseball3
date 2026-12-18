// R2.3g: the roster check failure, traced. Prints one team's 40-man roster (active, reserves, injured lists, signed players)
// before and after each morning in a day range, with the moves made.
// Usage: node tools/lib/audit/r23g/trace.js REPO SEED TEAM FROMDAY TODAY (e.g. . 8 ORL 104 131)
const [repoArg, seed, team, d0, d1] = process.argv.slice(2);
const repo = require("path").resolve(repoArg);
process.chdir(repo);
const { loadCore } = require(repo + '/tools/lib/load');
const B3 = loadCore();
const L = B3.league.create(seed);
const S = B3.season.create(L, {});
const sd = B3.staff.startDay, ag = B3.staff.afterGame;
const P = (id) => B3.staff.player(L, id);
function snap(tag, day) {
  const o = S.org[team];
  const n = o.active.length + o.reserves.length;
  const il = o.il.map((id) => id + (S.inj[id] ? ':' + S.inj[id].list : ':healed') + (o.active.includes(id) ? 'A' : o.reserves.includes(id) ? 'R' : '?'));
  const n60 = o.il.filter((id) => S.inj[id] && S.inj[id].list === 'IL60').length;
  const resInj = o.reserves.filter((id) => S.inj[id]).map((id) => id + ':' + S.inj[id].list);
  const signed = o.active.concat(o.reserves).filter((id) => P(id).signed !== undefined).map((id) => id + (o.il.includes(id) ? '(il)' : '') + (o.fill[id] ? '(fill)' : ''));
  console.log(tag, 'day', day, 'act', o.active.length, 'res', o.reserves.length, 'n', n, 'n60', n60, 'forty', n - n60, 'dupes', n - new Set(o.active.concat(o.reserves)).size, '\n   il', il.join(' '), '\n   resInj', resInj.join(' '), '\n   signed', signed.join(' '));
}
let cur = 0;
B3.staff.startDay = function (L0, S0, day) {
  cur = day;
  const on = day >= +d0 && day <= +d1;
  if (on) snap('before', day);
  const m0 = S0.moves.length;
  const r = sd(L0, S0, day);
  if (on) { for (const m of S0.moves.slice(m0)) if (m.team === team) console.log('   move', JSON.stringify(m)); snap('after ', day); }
  return r;
};
B3.season.sim(L, S);
