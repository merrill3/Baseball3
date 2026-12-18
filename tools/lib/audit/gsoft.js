// The G-SOFT row on the engine's own pitch log (ratings overhaul R2.3b; docs/overhaul/phase2-r23.md section 2): P5's definition, each
// pitcher-season's exit-speed residual against the full model (D: the batter's own level and the count, physics, location and approach
// angles; ridge fits per pitch type x platoon on the odd days), on pitcher-seasons with 250+ batters faced and 30+ balls in play in each
// half (P5's halves: the pitcher's games alternated by date), through P5's own code (gather, prep, aggregate, stats). Its split-half SB and
// the true SD of the residual (the halves' covariance, noise removed) stand beside MLB's from out/P5.json (2025: 0.269 [0.044, 0.432],
// n 289; true SD 0.51 mph), re-read there, not refitted. Claude's defaults (R2.3b):
//   rows       tools/pitchladder.js's (every pitch as thrown, with its physics), turned into the cache's fields; the engine's bunts are
//              none (its log has no bunt results), xwOBA and delta_run_exp are blank (P5's engine mode needs neither for these two numbers)
//   days       the engine's games carry no calendar date, so each game gets one in its season's order (15 games a day from April 1): P5's
//              fit days (odd day of the month) and its halves (alternate games by date) run on those
//   seasons    every season the ladder played is pooled as one sample of pitcher-seasons (ids kept apart by season): the default one
//              season gives about 250 qualified pitcher-seasons, beside MLB's 289 in 2025
'use strict';
const P5 = require('./P5');
const zones = require('./zones');
const { event } = require('./engine');

const BBT = { ground: 'ground_ball', line: 'line_drive', fly: 'fly_ball', popup: 'popup' };
const PER_DAY = 15, YEAR = 2025;
const fin = Number.isFinite;
const idOf = (s, id) => s * 1e6 + Number(String(id).replace(/^p/, ''));
function dateOf(k) { const d = new Date(Date.UTC(YEAR, 3, 1) + Math.floor(k / PER_DAY) * 864e5); return d.toISOString().slice(0, 10); }

// pitchladder.js's rows (each with its game g = year x 10000 + game, inning, stand, plate x, the PA's event and batted-ball type) into
// the cache's fields P5 reads, game by game in order.
function toCache(rows, B3) {
  const Z = B3.data.ZONE, top = Z.top - zones.BALL_R, bot = Z.bottom + zones.BALL_R, years = [...new Set(rows.map((r) => r.y))].sort();
  const out = [], pc = new Map(); let lastG = null;
  for (const r of rows) {
    if (r.g !== lastG) { pc.clear(); lastG = r.g; }
    const s = years.indexOf(r.y), k = pc.get(r.pid) || 0; pc.set(r.pid, k + 1);
    const c = String(r.c).split('-'), hf = r.throws === 'R' ? 1 : -1;
    out.push({
      game_pk: r.g, game_date: dateOf(r.g % 10000), inning: r.inn, pc: k, pitcher: idOf(s, r.pid), batter: idOf(s, r.bid), stand: r.stand, p_throws: r.throws,
      balls: +c[0], strikes: +c[1], pitch_type: r.type, release_speed: r.v, ivb: r.ivb, hb: r.hb, release_extension: r.ext, release_pos_z: r.rz, arm_angle: r.ang,
      release_spin_rate: fin(r.rpm) ? r.rpm : null, plate_x: r.px, plate_z: r.z, sz_top: top, sz_bot: bot, delta_run_exp: null, events: r.evt || null,
      inplay: r.inplay, bunt: 0, launch_speed: fin(r.ev) ? r.ev : null, bb_type: r.bbt || null, estimated_woba_using_speedangle: null,
      vaa: fin(r.vaa) ? r.vaa : null, haa: fin(r.haa) ? hf * r.haa : null // P5 flips haa for left-handers itself; the engine's is flipped already
    });
  }
  return out;
}

// { half: { r, ci, n }, sdTrue, n, pitcherSeasons, seasons } for the pooled engine seasons.
async function measure(rows, B3, rng, say) {
  const C = toCache(rows, B3), quiet = say || (() => {});
  const D = await P5.gather(null, true, quiet, async (onRow) => { for (const r of C) onRow(r); return C.length; });
  const L = P5.prep(D, quiet, ['ev'], ['D'], null), V = P5.aggregate(D, L.R, () => true, null), st = P5.stats(V, D, rng, 'ev_D', { noY2y: true });
  const h = st.half[YEAR], v = st.val[YEAR];
  return { half: h || null, sdTrue: v ? v.sd_true : NaN, n: h ? h.n : 0, pitcherSeasons: Object.keys(V[YEAR] || {}).length, seasons: new Set(rows.map((r) => r.y)).size };
}

// The rows' extra fields, filled by pitchladder.js's record(): the batter's side, plate x, the inning, the PA's event and batted-ball type
// (bbt: the row's bb is already the walk flag).
function extra(g, e, pa, p) {
  const T = g.teams, bp = T[0].inp[e.b] || T[1].inp[e.b];
  const stand = !bp ? null : bp.bats === 'S' ? (p.throws === 'R' ? 'L' : 'R') : bp.bats;
  return { stand, px: p.x, inn: e.i, evt: pa ? event(pa) : '', bbt: e.r === 'X' && pa ? BBT[pa.bb] || '' : '' };
}

module.exports = { measure, toCache, extra, YEAR };
