// R2.4b, the worth guard (phase2-r24.md 3.7a, 6): Mastery's and Spin's worth over generated leagues' own staffs, in runs.
// Two teams' staffs of a league (one starter and the pen each) pitch to average lineups; every pitcher's rating is moved down and up
// 12.2 points and the same plate appearances are replayed (tools/lib/value.js). The plate appearances are the HEAD's for both arms, so
// head and build differ only by the engine and the staffs' own arsenals.
// node staffs.js HEAD_COPY COPY LEAGUE_SEED GAMES OUT.json   (salted copies; COPY = HEAD_COPY gives the head's own numbers)
'use strict';
const path = require('path'), fs = require('fs');
const [headDir, dir] = process.argv.slice(2, 4).map((x) => path.resolve(x)), [seed, games, out] = process.argv.slice(4), D = 12.2;
process.env.B3_TWEAK = path.join(__dirname, 'tweak.js');
const load = (d) => ({ B3: require(path.join(d, 'tools/lib/load.js')).loadCore(), V: require(path.join(d, 'tools/lib/value.js')) });
const lev = process.env.LEVERS; delete process.env.LEVERS; const H = load(headDir); if (lev) process.env.LEVERS = lev;
const N = dir === headDir ? H : load(dir), SLOTS = ['CL', 'SU1', 'SU2', 'MR1', 'MR2', 'MR3', 'MR4', 'LR'];
const staffs = (B3) => B3.league.create(seed).teams.map((t) => t.org || t);
const pick = (o) => ({ st: o.starters, rp: o.relievers });
const clip = (x) => Math.max(1, Math.min(99, x)), LH = staffs(H.B3).map(pick), LN = N === H ? LH : staffs(N.B3).map(pick);
const setOf = (S, i, d, what) => (p, kind) => {
  if (kind !== 'pitcher') return;
  const o = S[p.id.startsWith('AWY') ? i : i + 1], slot = p.id.slice(4), q = slot === 'SP' ? o.st[(i / 2) % o.st.length] : o.rp[SLOTS.indexOf(slot)];
  p.throws = q.throws; p.bats = q.bats; p.pitches = q.pitches.slice(); p.ratings = Object.assign({}, q.ratings); p.tendencies = Object.assign({}, q.tendencies);
  p.arsenal = {}; for (const t in q.arsenal) p.arsenal[t] = Object.assign({}, q.arsenal[t]);
  if (what === 'spin') p.ratings.spin = clip(p.ratings.spin + d); else if (what) for (const t in p.arsenal) p.arsenal[t].mastery = clip(p.arsenal[t].mastery + d);
};
const units = [];
for (let i = 0; i + 1 < LH.length; i += 2) {
  H.B3.SALT = N.B3.SALT = seed + '-' + i + '-';
  const s = H.V.sample(H.B3, +games, 'r24b2-' + seed + '-' + i, setOf(LH, i, 0, null)), u = { pair: i / 2, n: s.snaps.length };
  for (const w of ['mastery', 'spin']) {
    const [a, b] = [-D, D].map((d) => N.V.measure(N.B3, s, setOf(LN, i, d, w), { seed: 'r24b2' }));
    u[w] = (a.value - b.value) / 2 * s.paPerTeamGame; u[w + '_whiff'] = 50 * (b.counts.whiff / b.counts.sw - a.counts.whiff / a.counts.sw);
  }
  units.push(u);
}
const m = (k) => units.reduce((t, u) => t + u[k], 0) / units.length;
fs.writeFileSync(out, JSON.stringify({ seed, games: +games, units }));
console.log(path.basename(dir), seed, 'runs a z: mastery', m('mastery').toFixed(3), 'spin', m('spin').toFixed(3), 'whiff', m('mastery_whiff').toFixed(2), m('spin_whiff').toFixed(2));
