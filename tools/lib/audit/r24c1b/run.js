// R2.4c1b: one arm, one seeded season, through engine.js's exportSeasons hook (fork.md section 2). Measuring only.
//   node run.js ARM SEED OUT -> OUT/ (an engine cache: one season, 2027), OUT/fielded-2027.tsv (c1's side file: the fielded angle,
//   so c1's measure.js reads it unchanged), OUT/balls-2027.tsv.gz (one line per fair ball in play: game_pk, at_bat_number,
//   pitch_number, ev, la, sp, the fielded angle, the first-touch fielder, its distance, that fielder's start distance, the height
//   crossing the middle infielders' mean start distance, the hang time at the first touch, the flight's landing distance (B3.ball.flight, caught or not), mis),
//   OUT/contacts-2027.tsv.gz (every contact the swing made, fouls included: r, ev, la, sp, bat, stand side, pitch speed) and
//   OUT/line.json (the league line, seconds, parity).
// ARM: parts joined by '+': c1's levers (r24c1/arms.js, e.g. infReact@0.5), c1b's keys (KEYS below), and the prototypes:
//   pA@k (fork.md 4.3, the contraction; m from out/protoA-means.json), pAcap@c (the top-only cap), pB@s1,s2,s3 (5.2's map, degrees),
//   tC_reachLD@h, tC_infLD@f, tC_ofLD@f (6.2's templates). 'head' sets nothing (the patched pitch.js still runs, its terms off).
'use strict';
const fs = require('fs');
const path = require('path');
const zlib = require('zlib');
const { exportSeasons, leagueFromCache } = require('../engine');
const c1arms = require('../r24c1/arms');
const proto = require('./proto');
const LL = require('../../leagueline');

const OF = ['LF', 'CF', 'RF'];
const KEYS = {
  batSd: (T, v) => { T.SWING.batSd = v; }, collision: (T, v) => { T.SWING.collision = v; }, offLoss: (T, v) => { T.SWING.offLoss = v; },
  offPow: (T, v) => { T.SWING.offPow = v; }, timeLoss: (T, v) => { T.SWING.timeLoss = v; }, evSd: (T, v) => { T.SWING.evSd = v; },
  batCap: (T, v) => { T.SWING.batCap = v; }, barLoss: (T, v) => { T.SWING.bar.loss = v; }, barPow: (T, v) => { T.SWING.bar.pow = v; },
  locLoss: (T, v) => { T.SWING.locLoss = v; }, soft: (T, v) => { T.PIT.soft = v; },
  ballReach: (T, v) => { T.BALL.reach = v; }, diveReach: (T, v) => { T.BALL.diveReach = v; }, first: (T, v) => { T.FLD.first = v; },
  route: (T, v) => { T.FLD.route = v; }, catchAt: (T, v) => { T.BALL.catchAt = v; }, catchSd: (T, v) => { T.BALL.catchSd = v; },
  ofReact: (T, f, H) => { for (const p of OF) T.POS[p][0] = H.POS[p][0] * f; }
};
const clone = (x) => JSON.parse(JSON.stringify(x));
function parseArm(arm) {
  if (!arm || arm === 'head') return [];
  return arm.split('+').map((p) => { const m = p.match(/^([A-Za-z0-9_]+)@([-0-9.,e]+)$/); if (!m) throw new Error('bad arm part ' + p); return [m[1], m[2]]; });
}
function applyArm(B3, arm) {
  proto.install(B3);
  proto.installC(B3);
  const T = B3.tune, H = clone({ POS: T.POS });
  const c1b = {}; const c1parts = [];
  for (const [k, v] of parseArm(arm)) {
    if (KEYS[k]) KEYS[k](T, +v, H);
    else if (k === 'pA') { const M = JSON.parse(fs.readFileSync(path.join(__dirname, 'out', 'protoA-means.json'), 'utf8')); c1b.A = { k: +v, m: M.m, mAll: M.mAll }; }
    else if (k === 'pAcap') c1b.A = { cap: +v };
    else if (k === 'pB') { const s = v.split(',').map(Number); if (s.length !== 3 || s.some((x) => !Number.isFinite(x))) throw new Error('pB needs 3 numbers'); c1b.B = { s }; }
    else if (k.startsWith('tC_')) c1b.C = { t: k.slice(3), v: +v };
    else if (c1arms.LEVERS[k]) c1parts.push(k + '@' + v);
    else throw new Error('unknown arm part ' + k);
  }
  if (c1parts.length) c1arms.apply(B3, c1parts.join('+'));
  if (Object.keys(c1b).length) T._c1b = c1b;
}
module.exports = { applyArm, parseArm, KEYS };

if (require.main === module) {
  const [arm, seed, out] = process.argv.slice(2);
  if (!arm || seed === undefined || !out) { console.error('usage: node run.js ARM SEED OUT'); process.exit(1); }
  fs.mkdirSync(out, { recursive: true });
  const fielded = [], balls = [], contacts = [];
  let pending = [], capt = null, w = null, t0 = 0, seconds = null, midR = null, B3ref = null;
  const R1 = (x) => Math.round(x * 10) / 10;
  function readPlay(script) {
    // the first touch, its fielder and point; the fielder's start; the height crossing midR; the landing distance
    const o = { fa: null, fl: '', dist: '', start: '', hmid: '', hang: '', land: '' };
    if (!script || !script.ball || !script.ball.length) return o;
    const B = script.ball, ev = script.events.find((e) => e.e === 'field' || e.e === 'catch');
    let x, y;
    if (!ev) { const p = B[B.length - 1]; x = p[1]; y = p[2]; } else {
      let i = 0; while (i < B.length - 1 && B[i + 1][0] <= ev.t) i++;
      const a = B[i], b = B[Math.min(i + 1, B.length - 1)], u = b[0] > a[0] ? Math.max(0, Math.min(1, (ev.t - a[0]) / (b[0] - a[0]))) : 0;
      x = a[1] + u * (b[1] - a[1]); y = a[2] + u * (b[2] - a[2]);
      o.fl = ev.pos || ''; o.hang = ev.t;
      const tr = ev.pos && script.fielders && script.fielders[ev.pos];
      if (tr && tr.length) o.start = R1(Math.hypot(tr[0][1], tr[0][2]));
    }
    if (!(x === 0 && y === 0)) { o.fa = Math.round(Math.atan2(x, y) * 1800 / Math.PI) / 10; o.dist = R1(Math.hypot(x, y)); }
    // the middle infielders' mean start distance (this play's)
    const f = script.fielders || {}, rs = ['2B', 'SS'].map((p) => f[p] && f[p].length ? Math.hypot(f[p][0][1], f[p][0][2]) : null).filter((v) => v !== null);
    const mr = rs.length ? rs.reduce((s, v) => s + v, 0) / rs.length : null;
    if (mr !== null) for (let i = 1; i < B.length; i++) {
      const r0 = Math.hypot(B[i - 1][1], B[i - 1][2]), r1 = Math.hypot(B[i][1], B[i][2]);
      if (r0 < mr && r1 >= mr) { const u = (mr - r0) / (r1 - r0); o.hmid = R1((B[i - 1][3] || 0) + u * ((B[i][3] || 0) - (B[i - 1][3] || 0))); break; }
    }
    return o;
  }
  const res = exportSeasons({
    seasons: 1, seed: +seed, out, say: (m) => console.log(arm, m),
    hook: (B3) => {
      B3ref = B3;
      applyArm(B3, arm);
      // contacts (fouls included), recorded from the swing's result
      const rs = B3.pitch.resolve;
      B3.pitch.resolve = function (g, pitch) {
        const o = rs.apply(this, arguments);
        if (o && (o.r === 'X' || o.r === 'F') && o.bat !== undefined) {
          const c = o.contact;
          contacts.push([o.r, c ? c.ev : (o.ev === undefined ? '' : o.ev), c ? c.la : '', c ? c.sp : '', o.bat, B3.pitch.who(g).bats, R1(pitch.speed), c ? c.mis : ''].join('\t'));
        }
        return o;
      };
      const ip = B3.ball.inPlay;
      B3.ball.inPlay = function (g, c) {
        const play = ip.apply(this, arguments);
        if (c && play && !play.foul) {
          const o = readPlay(play.script);
          const fp = B3.ball.flight(c, g.park); // the flight alone (no draw): its landing distance, caught or not
          o.land = fp && fp.land ? R1(fp.land.r) : '';
          pending.push([c.ev, c.la, c.sp, c.mis, o]);
        }
        return play;
      };
      const sim = B3.game.sim;
      B3.game.sim = function () { pending = []; return sim.apply(this, arguments); };
      const create = B3.season.create;
      B3.season.create = function (L) { const S = create.apply(this, arguments); capt = { L, S }; return S; };
      const ssim = B3.season.sim;
      B3.season.sim = function () { w = LL.watch(B3); t0 = Date.now(); const r = ssim.apply(this, arguments); seconds = (Date.now() - t0) / 1000; w.stop(); capt.B3 = B3; return r; };
      return (e, r) => {
        if (e.r === 'X') {
          const k = pending.findIndex((p) => p[0] === e.ev && p[1] === e.la && p[2] === e.sp);
          if (k >= 0) {
            const [ev, la, sp, mis, o] = pending[k]; pending.splice(k, 1);
            fielded.push([r.game_pk, r.at_bat_number, r.pitch_number, o.fa === null ? '' : o.fa].join('\t'));
            balls.push([r.game_pk, r.at_bat_number, r.pitch_number, ev, la, sp, o.fa === null ? '' : o.fa, o.fl, o.dist, o.start, o.hmid, o.hang, o.land, mis].join('\t'));
          }
        }
        return {};
      };
    }
  });
  fs.writeFileSync(path.join(out, 'fielded-2027.tsv'), 'game_pk\tat_bat_number\tpitch_number\tfielded\n' + fielded.join('\n') + '\n');
  fs.writeFileSync(path.join(out, 'balls-2027.tsv.gz'), zlib.gzipSync('game_pk\tat_bat_number\tpitch_number\tev\tla\tsp\tfa\tfl\tdist\tstart\thmid\thang\tland\tmis\n' + balls.join('\n') + '\n'));
  fs.writeFileSync(path.join(out, 'contacts-2027.tsv.gz'), zlib.gzipSync('r\tev\tla\tsp\tbat\tbats\tspeed\tmis\n' + contacts.join('\n') + '\n'));
  const { B3, L, S } = capt;
  const line = LL.line(B3, L, S, w, seconds * 1000, 0);
  const C = B3.stats.constants(L, S);
  line['league.earned_share'] = C.pit.ER !== undefined && C.pit.R ? C.pit.ER / C.pit.R : null;
  (async () => {
    const cnt = await leagueFromCache(out, 2027);
    const o = { arm, seed: +seed, season: res[0], cacheLeague: cnt, line };
    fs.writeFileSync(path.join(out, 'line.json'), JSON.stringify(o, null, 1) + '\n');
    console.log(arm, seed, 'done', JSON.stringify(cnt), 'season', JSON.stringify(res[0].league), 'checks', JSON.stringify(res[0].checks));
  })();
}
