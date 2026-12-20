// R2.4c2 (fork.md 2): one arm, one seeded season, through engine.js's exportSeasons hook, with c2's patched pitch.js (proto.js).
//   node run.js ARM SEED OUT -> OUT/ (an engine cache: one season, 2027), OUT/parts-2027.tsv.gz (one line per contact, fouls in: the
//   exit speed's parts, fork.md 2) and OUT/line.json (the league line, seconds, parity: as c1b's run.js).
// ARM: 'head' (nothing set). Step-2 arms, if any, add keys here.
'use strict';
const fs = require('fs');
const path = require('path');
const zlib = require('zlib');
const { exportSeasons, leagueFromCache } = require('../engine');
const proto = require('./proto');
const LL = require('../../leagueline');

const KEYS = {
  collision: (T, v) => { T.SWING.collision = v; }, barPow: (T, v) => { T.SWING.bar.pow = v; }
};
function applyArm(B3, arm) {
  proto.install(B3);
  if (!arm || arm === 'head') return;
  for (const p of arm.split('+')) {
    const m = p.match(/^([A-Za-z0-9_]+)@([-0-9.e]+)$/);
    if (!m || !KEYS[m[1]]) throw new Error('unknown arm part ' + p);
    KEYS[m[1]](B3.tune, +m[2]);
  }
}
const COLS = ['game_pk', 'at_bat_number', 'pitch_number', 'batter', 'stand', 'r', 'pt', 'rel', 'bat', 'ev', 'la',
  'top', 'along', 'fOff', 'fOff0', 'fBar', 'fTime', 'fLoc', 'dLoss', 'nEv', 'u', 'fair', 'tm', 'outside'];
module.exports = { applyArm, COLS };

if (require.main === module) {
  const [arm, seed, out] = process.argv.slice(2);
  if (!arm || seed === undefined || !out) { console.error('usage: node run.js ARM SEED OUT'); process.exit(1); }
  fs.mkdirSync(out, { recursive: true });
  const lines = [];
  let pending = [], capt = null, w = null, t0 = 0, seconds = null, unmatched = 0;
  const R4 = (x) => Math.round(x * 10000) / 10000;
  const res = exportSeasons({
    seasons: 1, seed: +seed, out, say: (m) => console.log(arm, m),
    hook: (B3) => {
      applyArm(B3, arm);
      const rs = B3.pitch.resolve;
      B3.pitch.resolve = function (g, pitch) {
        const o = rs.apply(this, arguments);
        if (o && (o.r === 'X' || o.r === 'F') && o.bat !== undefined) {
          const P = B3.pitch.c2last();
          const ev = o.contact ? o.contact.ev : o.ev;
          if (P) pending.push({ key: ev + '|' + o.bat + '|' + pitch.type, rel: pitch.speed, P });
        }
        return o;
      };
      const sim = B3.game.sim;
      B3.game.sim = function () { pending = []; return sim.apply(this, arguments); };
      const create = B3.season.create;
      B3.season.create = function (L) { const S = create.apply(this, arguments); capt = { L, S }; return S; };
      const ssim = B3.season.sim;
      B3.season.sim = function () { w = LL.watch(B3); t0 = Date.now(); const r = ssim.apply(this, arguments); seconds = (Date.now() - t0) / 1000; w.stop(); capt.B3 = B3; return r; };
      return (e, r) => {
        if ((e.r === 'X' || e.r === 'F') && e.bat !== undefined && e.bat !== null) {
          const key = e.ev + '|' + e.bat + '|' + e.t;
          const k = pending.findIndex((p) => p.key === key);
          if (k < 0) { unmatched++; return {}; }
          const { rel, P } = pending[k]; pending.splice(k, 1);
          lines.push([r.game_pk, r.at_bat_number, r.pitch_number, r.batter, r.stand, e.r, e.t, R4(rel), e.bat, e.ev, e.la === undefined ? '' : e.la,
            R4(P.top), R4(P.along), R4(P.fOff), R4(P.fOff0), R4(P.fBar), R4(P.fTime), R4(P.fLoc), R4(P.dLoss), R4(P.nEv), R4(P.u), R4(P.fair), P.tm, R4(P.outside)].join('\t'));
        }
        return {};
      };
    }
  });
  fs.writeFileSync(path.join(out, 'parts-2027.tsv.gz'), zlib.gzipSync(COLS.join('\t') + '\n' + lines.join('\n') + '\n'));
  const { B3, L, S } = capt;
  const line = LL.line(B3, L, S, w, seconds * 1000, 0);
  const C = B3.stats.constants(L, S);
  line['league.earned_share'] = C.pit.ER !== undefined && C.pit.R ? C.pit.ER / C.pit.R : null;
  (async () => {
    const cnt = await leagueFromCache(out, 2027);
    const o = { arm, seed: +seed, season: res[0], cacheLeague: cnt, line, unmatched, parts: lines.length };
    fs.writeFileSync(path.join(out, 'line.json'), JSON.stringify(o, null, 1) + '\n');
    console.log(arm, seed, 'done', JSON.stringify(cnt), 'season', JSON.stringify(res[0].league), 'checks', JSON.stringify(res[0].checks), 'unmatched', unmatched, 'parts', lines.length);
  })();
}
