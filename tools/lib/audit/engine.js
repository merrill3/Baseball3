// The engine's own audit cache (ratings overhaul packet A5; docs/overhaul/phase1-plan.md section 7).
// exportSeasons({ seasons, seed, out }) plays seeded regular seasons of generated leagues (season k: a new league from seed
// S + k, or "S:k" when S is not a number; the first is exactly node tools/seasontest.js --seed=S's season) and writes every
// game's pitches in the MLB cache's columns (tools/lib/audit/reduce.js COLUMNS) plus four engine-only columns, as
// OUT/pitches-YYYY-MM.tsv.gz and OUT/manifest.json (the same layout, so tools/lib/audit/cache.js reads both). Season k is
// dated in year 2027 + k (B3.calendar's dates; Claude's default, so seasons never share a month file). Each season's
// players (ratings, hands, ages; no names) go to OUT/players-YYYY.json for packets that join ratings to the pitches.
// How: in loadCore()'s sandbox only, B3.game.sim (the function B3.season calls for every game) is wrapped so each finished
// game's g.log is read before the season drops it. No core file changes. The log's pitch and pa events map as below
// (mapPitch); MLB-only columns stay blank.
// leagueFromCache(out, year) and leagueFromSeason(B3, L, S): the league's games, runs, PA, K and BB, for the parity check.
'use strict';
const fs = require('fs');
const path = require('path');
const zlib = require('zlib');
const crypto = require('crypto');
const { execSync } = require('child_process');
const { loadCore } = require('../load');
const { PITCH_REQUIRED } = require('./sources');
const reduce = require('./reduce');
const zones = require('./zones');
const cache = require('./cache');

const ENGINE = ['bat_score', 'post_bat_score', 'spray', 'timing']; // engine-only: score before / after the pitch, spray angle, timing
const COLUMNS = reduce.COLUMNS.concat(ENGINE);
const DESC = { B: 'ball', C: 'called_strike', S: 'swinging_strike', F: 'foul', X: 'hit_into_play', H: 'hit_by_pitch', I: 'foul' }; // I: R2.3r6, catcher's interference (Statcast logs a foul)
const TYPE = { B: 'B', H: 'B', C: 'S', S: 'S', F: 'S', X: 'X', I: 'S' };
const BBT = { ground: 'ground_ball', line: 'line_drive', fly: 'fly_ball', popup: 'popup' };
const OUTS = { GO: 1, FO: 1, LO: 1, PO: 1 };

// A plate appearance's result as Statcast's events code.
function event(pa) {
  const r = pa.res;
  if (r === 'K') return 'strikeout';
  if (r === 'BB') return 'walk';
  if (r === 'HBP') return 'hit_by_pitch';
  if (r === '1B') return 'single';
  if (r === '2B') return 'double';
  if (r === '3B') return 'triple';
  if (r === 'HR') return 'home_run';
  if (r === 'SF') return 'sac_fly';
  if (r === 'E') return 'field_error';
  if (r === 'CI') return 'catcher_interf'; // R2.3r6
  if (r === 'DP') return pa.bb === 'ground' ? 'grounded_into_double_play' : 'double_play';
  if (r === 'FC') return pa.out > 0 ? 'fielders_choice_out' : 'fielders_choice';
  if (OUTS[r]) return 'field_out';
  throw new Error('engine export: unknown plate-appearance result ' + r);
}

// The rule-book zone a cache reader pads by the ball's radius (zones.attack): the engine's zone (B3.data.ZONE, which
// already includes the radius) less the radius, so the cache's zones are the engine's own in-zone test.
function ruleZone(B3) {
  const Z = B3.data.ZONE;
  const r4 = (x) => Math.round(x * 1e4) / 1e4;
  return { top: r4(Z.top - zones.BALL_R), bot: r4(Z.bottom + zones.BALL_R) };
}

const num = (id) => {
  if (id === null || id === undefined) return '';
  if (!/^p\d+$/.test(id)) throw new Error('engine export: unexpected player id ' + id);
  return id.slice(1);
};
const blank = (v) => (v === undefined || v === null ? '' : v);

// One game's log -> cache lines (tab-joined, COLUMNS order). ctx: { pk, date, day, last: { bat, pit }, sz, bad }.
function gameLines(g, ctx) {
  const T = g.teams, home = T[1].code || T[1].id, log = g.log;
  const P = (id) => T[0].players[id] || T[1].players[id];
  const rows = [], pc = {}, prior = {}, seen = {}, score = [0, 0], batted = {}, pitched = {};
  let lastRow = -1, inn = 0, half = -1, outs = 0, bases = [null, null, null], ab = 0, pn = 0, open = false;
  for (let i = 0; i < log.length; i++) {
    const e = log[i];
    if (e.i !== inn || e.h !== half) { inn = e.i; half = e.h; outs = 0; bases = [null, null, null]; open = false; lastRow = -1; }
    if (e.e === 'placed') bases[e.base - 1] = e.r;
    else if (e.e === 'sb') {
      if (bases[e.from - 1] !== e.r) ctx.bad.bases++;
      if (e.from < 3) bases[e.from] = e.r;
      bases[e.from - 1] = null;
    } else if (e.e === 'cs') {
      if (bases[e.from - 1] !== e.r) ctx.bad.bases++;
      bases[e.from - 1] = null; outs = e.o;
    } else if (e.e === 'adv') {
      if (bases[e.from - 1] !== e.r) ctx.bad.bases++;
      bases[e.to - 1] = e.r; bases[e.from - 1] = null;
    } else if (e.e === 'wp' || e.e === 'pb' || e.e === 'bk' || e.e === 'poe' || e.e === 'sbe') {
      // R2.4t: the between-pitch events (moveAll / stealError): bases move, runs go on the pitch they followed
      if (JSON.stringify(e.bs) !== JSON.stringify(bases.map((r) => r || null))) ctx.bad.bases++;
      bases = e.to.slice();
      const n = e.sc.length;
      if (n) {
        if (lastRow < 0) ctx.bad.order++;
        else { const row = rows[lastRow], pi = row.length - 3; row[pi] = Number(row[pi]) + n; } // post_bat_score sits before the speed and timing columns
        score[half] += n;
      }
    } else if (e.e === 'pa') {
      if (log[i - 1].e !== 'pitch' || log[i - 1].b !== e.b) ctx.bad.order++;
      for (const s of e.sc) if (s.r !== e.b && bases.indexOf(s.r) < 0) ctx.bad.bases++;
      outs = e.o; bases = e.bs.slice(); score[half] += e.sc.length; open = false;
      prior[e.b] = (prior[e.b] || 0) + 1;
      seen[e.p + '|' + e.b] = (seen[e.p + '|' + e.b] || 0) + 1;
    } else if (e.e === 'pitch') {
      if (!open) { ab++; pn = 0; open = true; }
      pn++;
      const pa = log[i + 1] && log[i + 1].e === 'pa' ? log[i + 1] : null;
      if (pa && pa.out + outs !== pa.o) ctx.bad.outs++;
      const bp = P(e.b), pp = P(e.p), c = e.c.split('-');
      const r = {
        game_pk: ctx.pk, game_date: ctx.date, at_bat_number: ab, pitch_number: pn, inning: e.i, inning_topbot: e.h ? 'Bot' : 'Top',
        batter: num(e.b), pitcher: num(e.p), stand: bp.bats === 'S' ? (pp.throws === 'R' ? 'L' : 'R') : bp.bats, p_throws: pp.throws,
        balls: c[0], strikes: c[1], outs_when_up: outs, on_1b: num(bases[0]), on_2b: num(bases[1]), on_3b: num(bases[2]),
        pitch_type: e.t, release_speed: e.v, plate_x: e.x, plate_z: e.z, sz_top: ctx.sz.top, sz_bot: ctx.sz.bot,
        description: DESC[e.r], type: TYPE[e.r], bb_type: e.r === 'X' && pa ? blank(BBT[pa.bb]) : '', events: pa ? event(pa) : '',
        launch_speed: blank(e.ev), launch_angle: blank(e.la), bat_speed: blank(e.bat),
        n_thruorder_pitcher: (seen[e.p + '|' + e.b] || 0) + 1, n_priorpa_thisgame_player_at_bat: prior[e.b] || 0,
        pitcher_days_since_prev_game: ctx.last.pit[e.p] === undefined ? '' : ctx.day - ctx.last.pit[e.p],
        batter_days_since_prev_game: ctx.last.bat[e.b] === undefined ? '' : ctx.day - ctx.last.bat[e.b],
        home_team: home, age_pit: blank(pp.age), age_bat: blank(bp.age),
      };
      if (!DESC[e.r]) throw new Error('engine export: unknown pitch result ' + e.r);
      if (ctx.extra) Object.assign(r, ctx.extra(e, r, pa)); // R2.2a (tools/batladder.js): extra columns the engine can fill, MLB-named
      const k = e.p;
      const before = score[e.h];
      lastRow = rows.length;
      rows.push(PITCH_REQUIRED.map((col) => String(blank(r[col]))).concat(reduce.derive(r), [pc[k] || 0,
        before, before + (pa ? pa.sc.length : 0), blank(e.sp), blank(e.tm)]));
      pc[k] = (pc[k] || 0) + 1;
      batted[e.b] = true; pitched[e.p] = true;
    }
  }
  for (const id in batted) ctx.last.bat[id] = ctx.day;
  for (const id in pitched) ctx.last.pit[id] = ctx.day;
  return rows.map((r) => r.join('\t'));
}

function commit() {
  try { return execSync('git rev-parse --short HEAD', { cwd: __dirname, stdio: ['ignore', 'pipe', 'ignore'] }).toString().trim(); } catch (e) { return 'unknown'; }
}
const sha256 = (buf) => crypto.createHash('sha256').update(buf).digest('hex');
const seedOf = (seed, k) => (/^-?\d+$/.test(String(seed)) ? String(Number(seed) + k) : k ? seed + ':' + k : String(seed));

// The league's totals from a season's own lines (what seasontest.js's league line is built from: B3.stats.constants).
function leagueFromSeason(B3, L, S) {
  const C = B3.stats.constants(L, S), games = Object.keys(S.results).length;
  return { games, R: C.bat.R, PA: C.bat.PA, K: C.bat.K, BB: C.bat.BB };
}

// The same totals counted from the cache's pitches (runs from the score columns, PAs from events).
async function leagueFromCache(out, year) {
  const t = { games: 0, R: 0, PA: 0, K: 0, BB: 0 };
  const games = new Set();
  await cache.each(out, (r) => {
    games.add(r.game_pk);
    t.R += r.post_bat_score - r.bat_score;
    if (r.events) { t.PA++; if (/^strikeout/.test(r.events)) t.K++; if (r.events === 'walk') t.BB++; }
  }, { years: [year], verify: true, cols: ['game_pk', 'bat_score', 'post_bat_score', 'events'] });
  t.games = games.size;
  return t;
}

function exportSeasons(o) {
  const out = o.out, say = o.say || (() => {});
  fs.mkdirSync(out, { recursive: true });
  const mPath = path.join(out, 'manifest.json');
  const man = fs.existsSync(mPath) ? JSON.parse(fs.readFileSync(mPath, 'utf8')) : { schema: 'b3-cache/1', source: 'engine', months: {}, days: {}, seasons: {} };
  const res = [];
  for (let k = 0; k < o.seasons; k++) {
    const t0 = Date.now(), seed = seedOf(o.seed, k), year = 2027 + k;
    for (const key of Object.keys(man.days)) if (key.startsWith(year + '-')) delete man.days[key]; // a re-run replaces the year
    for (const key of Object.keys(man.months)) if (key.startsWith(year + '-')) delete man.months[key];
    const B3 = loadCore();
    const extra = o.hook ? o.hook(B3) : null; // R2.2a: a caller's sandbox hook (wrap engine functions, set tune values); may return ctx.extra
    const L = B3.league.create(seed);
    const S = B3.season.create(L, { user: null });
    const ctx = { pk: 0, n: 0, last: { bat: {}, pit: {} }, sz: ruleZone(B3), bad: { bases: 0, outs: 0, order: 0 }, extra: extra || null };
    const players = {};
    let month = null, buf = [], pitches = 0;
    const flush = () => {
      if (!month) return;
      const blanks = Object.fromEntries(COLUMNS.map((c) => [c, 0]));
      for (const l of buf) l.split('\t').forEach((v, i) => { if (v === '') blanks[COLUMNS[i]]++; });
      const tsv = Buffer.from([COLUMNS.join('\t')].concat(buf).join('\n') + '\n');
      const gz = zlib.gzipSync(tsv, { level: 6 });
      const name = 'pitches-' + month + '.tsv.gz';
      fs.writeFileSync(path.join(out, name), gz);
      const days = Object.keys(man.days).filter((d) => d.startsWith(month)).length;
      man.months[month] = { file: name, rows: buf.length, days, bytes: gz.length, tsvBytes: tsv.length, sha256: sha256(gz), blanks };
      buf = [];
    };
    const sim = B3.game.sim;
    B3.game.sim = function (opts) {
      const g = sim.apply(this, arguments);
      if (opts.type !== 'regular') return g;
      const day = S.day, date = String(year) + B3.calendar.iso(day).slice(4);
      if (date.slice(0, 7) !== month) { flush(); month = date.slice(0, 7); }
      ctx.pk = year * 10000 + ++ctx.n; ctx.date = date; ctx.day = day;
      const lines = gameLines(g, ctx);
      for (const l of lines) buf.push(l);
      pitches += lines.length;
      const d = man.days[date] = man.days[date] || { rows: 0, games: 0 };
      d.rows += lines.length; d.games++;
      for (const t of g.teams) for (const id in t.players) if (!players[id]) players[id] = strip(t.players[id], t.code || t.id);
      return g;
    };
    B3.season.sim(L, S);
    B3.game.sim = sim;
    flush();
    if (S.phase !== 'done') throw new Error('engine export: season ' + seed + ' did not finish');
    fs.writeFileSync(path.join(out, 'players-' + year + '.json'), JSON.stringify({ seed, year, players }) + '\n');
    const lg = leagueFromSeason(B3, L, S);
    man.seasons[year] = { seed, pitches, league: lg, checks: ctx.bad, ms: Date.now() - t0 };
    res.push(Object.assign({ year }, man.seasons[year]));
    say(`season ${year} (seed ${seed}): ${lg.games} games, ${pitches} pitches, ${((Date.now() - t0) / 1000).toFixed(1)} s`);
  }
  man.columns = COLUMNS.map((c) => ({ name: c, type: reduce.TEXT.has(c) ? 'text' : 'number', derived: reduce.DERIVED.includes(c), engine: ENGINE.includes(c) }));
  man.code = { commit: commit(), exporter: 'tools/lib/audit/engine.js' };
  man.built = new Date().toISOString().slice(0, 10);
  man.months = Object.fromEntries(Object.entries(man.months).sort());
  man.days = Object.fromEntries(Object.entries(man.days).sort());
  fs.writeFileSync(mPath, JSON.stringify(man, null, 1) + '\n');
  return res;
}

// A player for the join: everything but the name fields, plus the team that used the player first.
function strip(p, team) {
  const o = { team };
  for (const k in p) if (!/name|^first$|^last$/i.test(k)) o[k] = p[k];
  return o;
}

module.exports = { exportSeasons, gameLines, leagueFromCache, leagueFromSeason, event, seedOf, COLUMNS, ENGINE };
