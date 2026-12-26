// The season review's recorder (docs/overhaul/r24/season-review-1.md; state.md 518): one season of js/ as it is, played once, everything the review reads kept.
//   node play.js SEED OUT_DIR [--reseed=N]     from the repo's root. --reseed: the same league (players, clubs, schedule) with other games' luck (item 5)
// OUT_DIR/SEED/: pitches-YYYY-MM.tsv.gz (tools/audit.js engine-cache's file, with the pitch's movement and release added), players-YYYY.json, games.json.gz (every game: score by inning, each player's box line), season.json.gz (season lines, fielding, WAR, clubs, injuries, moves), hash.txt (all game logs, to prove that recording changes no ball).
// It only reads: it wraps B3.game.sim and B3.pitch.throw in the sandbox, as tools/lib/audit/engine.js and pitchladder.js do. Regular season only, 2,430 games (no tiebreakers).
'use strict';
const fs = require('fs'), path = require('path'), zlib = require('zlib'), crypto = require('crypto'), { loadCore } = require('../../load'), E = require('../engine'), zones = require('../zones');
const [seed, out] = process.argv.slice(2), re = (process.argv.find((a) => a.startsWith('--reseed=')) || '').slice(9), dir = path.join(out, seed + (re ? 'r' + re : '')), year = 2027;
if (fs.existsSync(dir + '/ok')) process.exit(0);
fs.mkdirSync(dir, { recursive: true });
const B3 = loadCore(), Lg = B3.league.create(seed), S = B3.season.create(Lg, { user: null }); if (re) S.seed = 'review' + re + ':' + seed;
const r4 = (x) => (Number.isFinite(x) ? Math.round(x * 1e4) / 1e4 : ''), Z = B3.data.ZONE, sz = { top: r4(Z.top - zones.BALL_R), bot: r4(Z.bottom + zones.BALL_R) };
let thrown = [], at = 0, misaligned = 0, month = null, buf = [], n = 0, teams = []; const players = {}, games = [], hash = crypto.createHash('sha256');
const thr = B3.pitch.throw; B3.pitch.throw = function () { const p = thr.apply(this, arguments); thrown.push(p); return p; };
const gt = B3.staff.gameTeam; B3.staff.gameTeam = function () { const t = gt.apply(this, arguments); teams.push({ id: t.id, lineup: t.lineup.map((x) => x.id || x), info: t.info }); return t; };
const ctx = { last: { bat: {}, pit: {} }, sz, bad: { bases: 0, outs: 0, order: 0 }, extra(e) {
  const p = thrown[at++]; if (!p || p.type !== e.t || p.speed !== e.v) { misaligned++; return {}; }
  const L = p.throws === 'L' ? 1 : -1;                               // hb: inches, + toward the arm side (zones.js); pfx_x: feet, the catcher's right
  return { pfx_x: r4(p.hx / 12), pfx_z: r4(p.vz / 12), release_extension: r4(p.ext), release_pos_z: r4(p.rz), release_pos_x: r4(p.rx), release_spin_rate: Math.round(p.rpm) || '', p_ivb: p.vz, p_hb: p.hx * L, p_vaa: p.vaa, p_haa: p.haa, p_steal: 0 };
} };
const X = ['p_ivb', 'p_hb', 'p_vaa', 'p_haa'], COL = E.COLUMNS, ix = (c) => COL.indexOf(c), reduce = require('../reduce'), der = reduce.derive; let ext = null; const ex0 = ctx.extra; ctx.extra = (e) => (ext = ex0(e));
reduce.derive = function (r) { const d = der.apply(this, arguments); if (ext) X.forEach((k, i) => { d[i] = r4(ext[k]); }); return d; };   // ivb, hb, vaa, haa: the engine's own (the first four derived columns)
const flush = () => { if (month) fs.writeFileSync(`${dir}/pitches-${month}.tsv.gz`, zlib.gzipSync([COL.join('\t')].concat(buf).join('\n') + '\n', { level: 3 })); buf = []; };
const BK = ['PA', 'AB', 'R', 'H', '2B', '3B', 'HR', 'RBI', 'BB', 'HBP', 'K', 'SB', 'CS', 'SF', 'GIDP', 'ROE'], PK = ['outs', 'BF', 'P', 'S', 'H', 'R', 'ER', 'BB', 'HBP', 'K', 'HR', 'W', 'L', 'SV', 'HLD', 'BS', 'GS'];
const strip = (p, team) => { const o = { team }; for (const k in p) if (!/name|^first$|^last$/i.test(k)) o[k] = p[k]; return o; };
const sim = B3.game.sim; B3.game.sim = function (o) {
  thrown = []; at = 0; const g = sim.apply(this, arguments), day = S.day, date = String(year) + B3.calendar.iso(day).slice(4); if (date.slice(0, 7) !== month) { flush(); month = date.slice(0, 7); }
  hash.update(JSON.stringify(g.log)); ctx.pk = year * 10000 + ++n; ctx.date = date; ctx.day = day; for (const l of E.gameLines(g, ctx)) buf.push(l); if (at !== thrown.length) misaligned++;
  for (const t of g.teams) for (const id in t.players) if (!players[id]) players[id] = strip(t.players[id], t.code || t.id);
  const box = B3.box.build(g), two = teams.slice(-2); teams = [];
  games.push({ pk: ctx.pk, day, s: g.score.slice(), inn: g.inning, line: g.line, end: g.result.reason, t: box.teams.map((t, i) => ({ id: t.id, E: t.E, LOB: t.LOB, sat: two[i].info.sat, subs: two[i].info.subs, spot: !!two[i].info.spot, bat: t.batting.map((b) => [b.id, b.pos].concat(BK.map((k) => b[k] || 0))), pit: t.pitching.map((p) => [p.id].concat(PK.map((k) => p[k] || 0))) })) }); return g; };
const t0 = Date.now(); B3.season.sim(Lg, S, { to: S.days }); flush();
const W = B3.war.season(Lg, S), gz = (f, o) => fs.writeFileSync(`${dir}/${f}.json.gz`, zlib.gzipSync(JSON.stringify(o)));
gz('games', { BK, PK, games }); fs.writeFileSync(`${dir}/players-${year}.json`, JSON.stringify({ seed, year, players }));
gz('season', { seed, bat: S.bat, pit: S.pit, fld: S.fld, diag: S.diag, teams: S.teams, inj: S.injLog, moves: S.moves, notes: S.notes, org: S.org, war: { bat: W.bat, pit: W.pit }, clubs: Lg.teams.map((t) => ({ id: t.id, league: t.league, division: t.division, park: t.park && t.park.id, target: t.target, expected: t.expected, overall: t.overall, org: Object.fromEntries(Object.keys(t.org).map((k) => [k, t.org[k].map((p) => p.id)])) })), overall: Object.fromEntries(Lg.teams.flatMap((t) => Object.values(t.org).flat()).map((p) => { const d = B3.overall.detail(p); return [p.id, { pos: p.pos, role: p.role, age: p.age, d }]; })) });
fs.writeFileSync(`${dir}/hash.txt`, hash.digest('hex') + '\n'); fs.writeFileSync(`${dir}/ok`, ''); console.log(seed, re, n, 'games', JSON.stringify(ctx.bad), 'misaligned', misaligned, ((Date.now() - t0) / 1000).toFixed(0) + ' s');
