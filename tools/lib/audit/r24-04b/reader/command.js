// Does Command (and Zone Intent) still earn what it did? r24-03/staffs.js's way: a league's own staffs, everyone's rating moved down and up (Command 12.2, Zone Intent 25),
// the same plate appearances replayed, the head's in both arms.   node command.js HEAD_COPY COPY LEAGUE_SEED GAMES OUT.json   (salted copies)
'use strict';
const path = require('path'), fs = require('fs'), [headDir, dir] = process.argv.slice(2, 4).map((x) => path.resolve(x)), [seed, games, out] = process.argv.slice(4), D = { command: 12.2, zoneIntent: 25 };
process.env.B3_TWEAK = path.join(__dirname, '../../r24b2/tweak.js');
const load = (d) => ({ B3: require(path.join(d, 'tools/lib/load.js')).loadCore(), V: require(path.join(d, 'tools/lib/value.js')) }), H = load(headDir), N = dir === headDir ? H : load(dir), SLOTS = ['CL', 'SU1', 'SU2', 'MR1', 'MR2', 'MR3', 'MR4', 'LR'];
const LG = H.B3.league.create(seed).teams.map((t) => t.org || t).map((o) => ({ st: o.starters, rp: o.relievers })), clip = (x) => Math.max(1, Math.min(99, x));
const setOf = (i, d, what) => (p, kind) => {
  if (kind !== 'pitcher') return;
  const o = LG[p.id.startsWith('AWY') ? i : i + 1], slot = p.id.slice(4), q = slot === 'SP' ? o.st[(i / 2) % o.st.length] : o.rp[SLOTS.indexOf(slot)];
  p.throws = q.throws; p.bats = q.bats; p.pitches = q.pitches.slice(); p.ratings = Object.assign({}, q.ratings); p.tendencies = Object.assign({}, q.tendencies); p.arsenal = {}; for (const t in q.arsenal) p.arsenal[t] = Object.assign({}, q.arsenal[t]);
  if (what === 'command') p.ratings.command = clip(p.ratings.command + d); if (what === 'zoneIntent') p.tendencies.zoneIntent = clip((p.tendencies.zoneIntent === undefined ? 50 : p.tendencies.zoneIntent) + d);
};
const units = [];
for (let i = 0; i + 1 < LG.length; i += 2) {
  H.B3.SALT = N.B3.SALT = seed + '-' + i + '-'; const s = H.V.sample(H.B3, +games, 'reader-' + seed + '-' + i, setOf(i, 0, null)), u = {};
  for (const w in D) { const [a, b] = [-D[w], D[w]].map((d) => N.V.measure(N.B3, s, setOf(i, d, w), { seed: 'reader' })); u[w] = (a.value - b.value) / 2 * s.paPerTeamGame; for (const k of ['bb', 'k', 'BB', 'K']) if (a.counts[k] !== undefined) u[w + '_' + k] = 50 * (b.counts[k] - a.counts[k]) / s.snaps.length; }
  units.push(u);
}
fs.writeFileSync(out, JSON.stringify({ seed, units })); console.log(out);
