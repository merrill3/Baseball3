'use strict';
// R2.3j3f: shared loading for the low-power hitters' batted balls. Hitter-seasons exactly as r23-ideas/lift.js builds them (150+ balls
// in play, 300+ PA; wOBA from play results with lift.js's fixed weights; power = the hitter's 90th-percentile exit speed, terciles
// within the cache), plus each hitter's balls in play kept one by one (exit speed, launch angle, direction, result, distance).
// Measuring only.
const cache = require('../cache');

const W = { walk: 0.69, hit_by_pitch: 0.72, single: 0.88, double: 1.25, triple: 1.59, home_run: 2.03 };
const WB = [0, 0.88, 1.25, 1.59, 2.03]; // by bases (0 out, 1 single ... 4 home run)
const BASES = { single: 1, double: 2, triple: 3, home_run: 4 };
const toRuns = (b) => b / 1.25 * 600; // lift.js's unit: a wOBA slope x SD, in runs a 600 PA

// Direction: Savant's spray angle (replay.js's), pull side positive; pull / center / opposite at 15 degrees.
// The engine's cache has no hit coordinates; its own spray column (degrees, plus toward right field, the same sign) stands in.
function sprayOf(r) {
  let sp;
  if (r.hc_x === null || r.hc_y === null || r.hc_x === undefined) {
    if (r.spray === null || r.spray === undefined) return null;
    sp = r.spray;
  } else sp = Math.atan2(r.hc_x - 125.42, 198.27 - r.hc_y) * 180 / Math.PI;
  return r.stand === 'L' ? sp : -sp;
}
const dirOf = (pull) => (pull === null ? 1 : pull > 15 ? 0 : pull < -15 ? 2 : 1); // 0 pull, 1 center, 2 opposite
const DIRS = ['pull', 'center', 'oppo'];

// The decomposition's groups (exclusive; the run ledger's six with the liners and the 25-50 degree balls split by exit speed).
const GROUPS = [
  ['soft GB (<10, <90)', (ev, la) => la < 10 && ev < 90],
  ['hard GB (<10, 90+)', (ev, la) => la < 10 && ev >= 90],
  ['soft LD (10-25, <95)', (ev, la) => la < 25 && ev < 95],
  ['hard LD (10-25, 95+)', (ev, la) => la < 25],
  ['weak FB (25-50, <80)', (ev, la) => la < 50 && ev < 80],
  ['mid FB (25-50, 80-95)', (ev, la) => la < 50 && ev < 95],
  ['hard FB (25-50, 95+)', (ev, la) => la < 50],
  ['pop-up (50+)', () => true]
];
const groupOf = (ev, la) => { for (let i = 0; i < GROUPS.length; i++) if (GROUPS[i][1](ev, la)) return i; return GROUPS.length - 1; };
const isBloop = (ev, la) => ev >= 60 && ev < 80 && la >= 15 && la < 35;

// Load a cache (MLB's or an engine's). Returns { hs: hitter-seasons kept, with .balls and .tercile (0 low, 1 middle, 2 high) }.
async function load(dir, opts) {
  opts = opts || {};
  const man = cache.manifest(dir); const has = (c) => man.columns.some((x) => x.name === c);
  const cols = ['batter', 'game_date', 'launch_angle', 'launch_speed', 'inplay', 'bunt', 'events', 'stand', 'hc_x', 'hc_y',
    'hit_distance_sc', 'home_team', 'spray'].filter(has);
  const H = new Map();
  await cache.each(dir, (r) => {
    const k = r.batter + '|' + String(r.game_date).slice(0, 4); let m = H.get(k);
    if (!m) H.set(k, m = { key: k, la: 0, n: 0, w: 0, d: 0, ev: [], balls: [] });
    if (r.inplay && !r.bunt && r.launch_angle !== null) {
      m.la += r.launch_angle; m.n++;
      if (r.launch_speed !== null) {
        m.ev.push(r.launch_speed);
        const pull = sprayOf(r);
        m.balls.push({ ev: r.launch_speed, la: r.launch_angle, pull: pull, dir: dirOf(pull), stand: r.stand, res: r.events,
          b: BASES[r.events] || 0, w: W[r.events] || 0, hcx: r.hc_x, hcy: r.hc_y, spray: r.spray === undefined ? null : r.spray, dist: r.hit_distance_sc === undefined ? null : r.hit_distance_sc,
          home: r.home_team });
      }
    }
    if (r.events && !/sac_bunt|intent_walk|catcher_interf|truncated/.test(r.events)) { m.w += W[r.events] || 0; m.d += 1; }
  }, { cols, years: opts.years });
  const hs = [...H.values()].filter((m) => m.n >= 150 && m.d >= 300).map((m) => {
    const ev = m.ev.sort((a, b) => a - b);
    const bipW = m.balls.reduce((a, b) => a + b.w, 0);
    return { key: m.key, la: m.la / m.n, w: m.w / m.d, pa: m.d, ev90: ev[Math.floor(0.9 * (ev.length - 1))], balls: m.balls, rest: m.w - bipW };
  });
  const q = hs.map((h) => h.ev90).sort((a, b) => a - b); const t1 = q[Math.floor(q.length / 3)], t2 = q[Math.floor(2 * q.length / 3)];
  for (const h of hs) h.tercile = h.ev90 < t1 ? 0 : h.ev90 < t2 ? 1 : 2;
  return { hs, cuts: [t1, t2] };
}

const mean = (a, f) => a.reduce((x, h) => x + f(h), 0) / a.length;
// lift.js's slope (unweighted OLS of y on mean LA) x the group's own SD of mean LA, in runs a 600 PA.
function slopeRuns(g, y) {
  const ml = mean(g, (h) => h.la), my = mean(g, y);
  const sxx = g.reduce((a, h) => a + (h.la - ml) ** 2, 0), sxy = g.reduce((a, h) => a + (h.la - ml) * (y(h) - my), 0);
  return toRuns(sxy / sxx * Math.sqrt(sxx / g.length));
}
// A hitter's wOBA with each ball in play valued by val(ball) (the rest of his plate appearances as they were).
const wobaWith = (h, val) => (h.rest + h.balls.reduce((a, b) => a + val(b), 0)) / h.pa;

module.exports = { W, WB, BASES, toRuns, sprayOf, dirOf, DIRS, GROUPS, groupOf, isBloop, load, mean, slopeRuns, wobaWith };
