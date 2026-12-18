'use strict';
// The run ledger (R2.3's final review, phase2-r23.md section 5 item 1). Splits the engine's gap to MLB's runs into parts,
// from an engine cache (node tools/audit.js engine-cache --seasons=3 --seed=1 --out=ECACHE) against an MLB audit cache
// (audit-cache-v2, docs/overhaul/runbook.md "Getting the cache").
//
//   node tools/runledger.js --mlb=CACHE --engine=ECACHE [--years=2024,2025,2026] [--json=FILE]
//
// How (Claude's defaults, the final review):
// - Both caches are read the same way. Each plate appearance's base-out state is its last pitch's (outs_when_up, on_1b..3b),
//   its end state the next PA's first pitch in the same half-inning (else 3 outs). Runs on a PA = runners before + batter
//   - runners after - outs made (an inning's last PA: a home run scores everyone, any other non-out 1, an out 0; walk-offs
//   are rare). Running between pitches (steals, caught stealing, wild pitches, pickoffs) is the change from a PA's first
//   pitch to its last, scored the same way. A check: the engine's runs counted this way against its own score columns.
// - RE24 uses MLB's run-expectancy matrix (24 base-out states), built from the MLB cache itself; both sides are scored with it.
// - Runs a team-game = innings a team-game x RE(empty, 0 out) + the RE24 of every PA and every running event, so the
//   decomposition below is exact up to the walk-off approximations:
//     innings part + for every outcome class c [rate part (n_e - n_m) x w_c + within-class part n_e x (w_e - w_c)]
//     + the running between pitches.
//   w_c is MLB's mean RE24 for class c (its linear weight), w_e the engine's own mean. The within-class part splits into
//   context (the engine's base-out mix for that class, valued at MLB's mean RE24 per state) and advancement (the rest: extra
//   bases, double plays, runners thrown out, sac flies, errors' extra bases).
// - Outcome classes: strikeout, walk (intentional ones apart), HBP, bunt (any result), and every batted-ball type (ground,
//   line, fly, popup) x {out (incl. force, fielder's choice, sac fly), double play, error, 1B, 2B, 3B, HR}.
// - The second view (contact against conversion): every non-bunt ball in play with an exit speed and angle gets x = MLB's
//   mean linear weight in its exit speed (5 mph) x launch angle (4 deg) x direction (pulled / center / opposite, 15 deg)
//   cell. Contact = the engine's sum of x less MLB's (per team-game): what the engine's batted balls would be worth if MLB
//   fielded and flew them. Conversion = the engine's sum of (w_outcome - x): what the engine's fielders, flight and
//   runners do with them beyond MLB's (MLB's own is 0 by construction). Both split by batted-ball type and band.
const cache = require('./lib/audit/cache');

const args = Object.fromEntries(process.argv.slice(2).map((a) => { const m = a.match(/^--([^=]+)=?(.*)$/); return m ? [m[1], m[2]] : [a, true]; }));
const COLS = ['game_pk', 'at_bat_number', 'pitch_number', 'inning', 'inning_topbot', 'outs_when_up', 'on_1b', 'on_2b', 'on_3b',
  'events', 'bb_type', 'launch_speed', 'launch_angle', 'hc_x', 'hc_y', 'stand', 'bunt', 'description'];
const OUTCOME = {
  single: '1B', double: '2B', triple: '3B', home_run: 'HR', field_error: 'E',
  grounded_into_double_play: 'DP', double_play: 'DP', triple_play: 'DP', sac_fly_double_play: 'DP', strikeout_double_play: 'K',
  field_out: 'out', force_out: 'out', fielders_choice: 'out', fielders_choice_out: 'out', sac_fly: 'out', sac_bunt: 'out',
};
const OUTS_ON = { strikeout: 1, strikeout_double_play: 2, field_out: 1, force_out: 1, fielders_choice_out: 1, sac_fly: 1, sac_bunt: 1,
  grounded_into_double_play: 2, double_play: 2, triple_play: 3, sac_fly_double_play: 2 };
const state = (o, b1, b2, b3) => o * 8 + (b1 ? 1 : 0) + (b2 ? 2 : 0) + (b3 ? 4 : 0);
const runners = (s) => (s & 1) + ((s >> 1) & 1) + ((s >> 2) & 1);

function classOf(p) {
  const e = p.events;
  if (/^strikeout/.test(e)) return 'K';
  if (e === 'walk') return 'BB';
  if (e === 'intent_walk') return 'IBB';
  if (e === 'hit_by_pitch') return 'HBP';
  if (e === 'catcher_interf' || e === 'truncated_pa') return 'other';
  if (p.bunt || e === 'sac_bunt') return 'bunt';
  const o = OUTCOME[e];
  const bb = { ground_ball: 'GB', line_drive: 'LD', fly_ball: 'FB', popup: 'PU' }[p.bb_type];
  if (!o || !bb) return 'other';
  return bb + ' ' + o;
}

// One cache -> a list of PAs { cls, s0 (state at the PA's first pitch), s (state at its last), s1 (end state or 24 = 3 outs),
// runs, runRuns (runs between pitches), ev, la, dir, bb } and the number of team-games and innings.
async function readPAs(dir, years) {
  const out = []; const games = new Map(); let halves = 0;
  const man = cache.manifest(dir); const hasSpray = man.columns.some((c) => c.name === 'spray');
  const hasScore = man.columns.some((c) => c.name === 'post_bat_score');
  const cols = COLS.concat(hasSpray ? ['spray'] : [], hasScore ? ['bat_score', 'post_bat_score'] : []);
  let scoreRuns = 0, countRuns = 0;
  for (const f of cache.files(dir, years ? { years } : {})) {
    const G = new Map();
    await cache.each(dir, (r) => { let g = G.get(r.game_pk); if (!g) G.set(r.game_pk, g = []); g.push(r); }, { months: [f.month], cols });
    for (const [pk, rows] of G) {
      rows.sort((a, b) => a.at_bat_number - b.at_bat_number || a.pitch_number - b.pitch_number);
      games.set(pk, true);
      // group into PAs
      const pas = [];
      let cur = null;
      for (const r of rows) {
        if (!cur || cur.ab !== r.at_bat_number) { cur = { ab: r.at_bat_number, first: r, last: r }; pas.push(cur); } else cur.last = r;
      }
      // half-innings
      let hkey = null;
      for (let i = 0; i < pas.length; i++) {
        const P = pas[i], L = P.last, F = P.first;
        const key = L.inning + L.inning_topbot;
        if (key !== hkey) { halves++; hkey = key; }
        const s0 = state(F.outs_when_up, F.on_1b, F.on_2b, F.on_3b);
        const s = state(L.outs_when_up, L.on_1b, L.on_2b, L.on_3b);
        const nx = pas[i + 1];
        if (!L.events) { // a PA cut off: a runner out ended the inning (or the game ended mid-PA)
          const runRuns0 = Math.max(0, runners(s0) - runners(s) - (Math.floor(s / 8) - Math.floor(s0 / 8)));
          out.push({ cls: 'cut off (runner out)', s0, s, s1: 24, runs: 0, runRuns: runRuns0, ev: null, la: null, dir: null, bb: null, half: halves });
          countRuns += runRuns0;
          continue;
        }
        const same = nx && nx.first.inning + nx.first.inning_topbot === key;
        const s1 = same ? state(nx.first.outs_when_up, nx.first.on_1b, nx.first.on_2b, nx.first.on_3b) : 24;
        let runs;
        if (same) runs = runners(s) + 1 - runners(s1) - (Math.floor(s1 / 8) - Math.floor(s / 8));
        else {
          const outsMade = OUTS_ON[L.events] || 0;
          if (L.outs_when_up + outsMade >= 3) runs = 0;
          else runs = L.events === 'home_run' ? runners(s) + 1 : 1; // a walk-off
        }
        // running between the PA's first and last pitch
        const runRuns = Math.max(0, runners(s0) - runners(s) - (Math.floor(s / 8) - Math.floor(s0 / 8)));
        let dir = null;
        const sp = L.hc_x !== null && L.hc_x !== undefined && L.hc_y !== null ? Math.atan2(L.hc_x - 125.42, 198.27 - L.hc_y) * 180 / Math.PI
          : hasSpray && L.spray !== null && L.spray !== undefined ? L.spray : null;
        if (sp !== null) { const pull = L.stand === 'L' ? sp : -sp; dir = pull > 15 ? 0 : pull < -15 ? 2 : 1; }
        const pa = { cls: classOf(L), s0, s, s1, runs: Math.max(0, runs), runRuns, ev: L.launch_speed, la: L.launch_angle, dir, bb: L.bb_type, ev_name: L.events, half: halves };
        out.push(pa);
        countRuns += pa.runs + runRuns;
        if (hasScore && L.post_bat_score !== null) scoreRuns += L.post_bat_score - F.bat_score;
      }
    }
  }
  return { pas: out, teamGames: games.size * 2, halves, scoreRuns, countRuns, hasScore };
}

function reMatrix(m) {
  // runs from each PA's state to the end of its half-inning: walk the PAs in order (they are in order per game).
  const sum = new Array(25).fill(0), n = new Array(25).fill(0);
  // m.pas are in game / PA order; half-inning ends when s1 === 24
  let seg = [];
  const flush = () => {
    let acc = 0;
    for (let i = seg.length - 1; i >= 0; i--) { acc += seg[i].runs + (i + 1 < seg.length ? seg[i + 1].runRuns : 0); sum[seg[i].s] += acc; n[seg[i].s]++; }
    seg = [];
  };
  for (const p of m.pas) { if (seg.length && seg[0].half !== p.half) flush(); seg.push(p); }
  flush();
  const RE = sum.map((s, i) => (n[i] ? s / n[i] : 0)); RE[24] = 0;
  return RE;
}

const bandOf = (p) => {
  if (p.ev === null || p.ev === undefined || p.la === null || p.la === undefined) return null;
  return Math.min(23, Math.max(0, Math.floor((p.ev - 40) / 5))) * 100 + Math.min(44, Math.max(0, Math.floor((p.la + 90) / 4))) + (p.dir === null ? 3 : p.dir) * 10000;
};
const groupOf = (p) => {
  if (p.ev === null || p.la === null || p.ev === undefined) return 'no EV/LA';
  if (p.la < 10) return p.ev < 90 ? 'soft grounders (<90 mph, <10 deg)' : 'hard grounders (90+, <10)';
  if (p.la < 25) return 'liners (10-25 deg)';
  if (p.la < 50) return p.ev < 95 ? 'fly balls 25-50 deg, <95 mph' : 'fly balls 25-50 deg, 95+ mph';
  return 'pop-ups (50+ deg)';
};

(async () => {
  if (!args.mlb || !args.engine) { console.error('usage: node tools/runledger.js --mlb=CACHE --engine=ECACHE [--years=2024,2025,2026] [--json=FILE]'); process.exit(1); }
  const years = args.years ? String(args.years).split(',').map(Number) : null;
  const M = await readPAs(args.mlb, years), E = await readPAs(args.engine, null);
  const RE = reMatrix(M);
  const re24 = (p) => RE[p.s1] - RE[p.s] + p.runs;
  const runV = (p) => RE[p.s] - RE[p.s0] + p.runRuns;
  // classes
  const cls = {};
  const add = (side, p) => {
    const c = cls[p.cls] || (cls[p.cls] = { m: { n: 0, v: 0 }, e: { n: 0, v: 0 }, mState: new Array(24).fill(0).map(() => ({ n: 0, v: 0 })), eState: new Array(24).fill(0) });
    c[side].n++; c[side].v += re24(p);
    if (side === 'm') { c.mState[p.s].n++; c.mState[p.s].v += re24(p); } else c.eState[p.s]++;
  };
  for (const p of M.pas) add('m', p);
  for (const p of E.pas) add('e', p);
  const tgM = M.teamGames, tgE = E.teamGames;
  const runsPerTG = (X) => (X.halves * RE[0] + X.pas.reduce((a, p) => a + re24(p) + runV(p), 0)) / X.teamGames;
  const countPerTG = (X) => X.countRuns / X.teamGames;
  const rows = [];
  let tot = { rate: 0, ctx: 0, adv: 0 };
  for (const k of Object.keys(cls)) {
    const c = cls[k];
    const w = c.m.n ? c.m.v / c.m.n : 0, we = c.e.n ? c.e.v / c.e.n : 0;
    const nm = c.m.n / tgM, ne = c.e.n / tgE;
    // context: engine's state mix at MLB's per-state mean for this class (states with no MLB balls fall back to w)
    let ctxV = 0;
    for (let s = 0; s < 24; s++) if (c.eState[s]) ctxV += c.eState[s] * (c.mState[s].n >= 5 ? c.mState[s].v / c.mState[s].n : w);
    const wctx = c.e.n ? ctxV / c.e.n : w;
    const r = { cls: k, mlb_per_tg: nm, eng_per_tg: ne, w_mlb: w, w_eng: we, rate: (ne - nm) * w, context: ne * (wctx - w), advance: ne * (we - wctx) };
    tot.rate += r.rate; tot.ctx += r.context; tot.adv += r.advance;
    rows.push(r);
  }
  const innM = M.halves / tgM, innE = E.halves / tgE;
  const runM = runsPerTG(M), runE = runsPerTG(E);
  const runningM = M.pas.reduce((a, p) => a + runV(p), 0) / tgM, runningE = E.pas.reduce((a, p) => a + runV(p), 0) / tgE;
  const innPart = (innE - innM) * RE[0];
  // contact against conversion
  const W = {}; for (const k in cls) W[k] = cls[k].m.n ? cls[k].m.v / cls[k].m.n : 0;
  const lw = (p) => W[p.cls];
  const cell = new Map();
  const inBIP = (p) => p.cls !== 'bunt' && /^(GB|LD|FB|PU) /.test(p.cls) && bandOf(p) !== null;
  for (const p of M.pas) if (inBIP(p)) { const b = bandOf(p); const c = cell.get(b) || { n: 0, v: 0 }; c.n++; c.v += lw(p); cell.set(b, c); }
  // a coarse fallback (EV x LA, any direction) for sparse cells
  const coarse = new Map();
  for (const [b, c] of cell) { const k = b % 10000; const d = coarse.get(k) || { n: 0, v: 0 }; d.n += c.n; d.v += c.v; coarse.set(k, d); }
  const xOf = (p) => { const b = bandOf(p); const c = cell.get(b); if (c && c.n >= 20) return c.v / c.n; const d = coarse.get(b % 10000); return d && d.n ? d.v / d.n : lw(p); };
  const grp = {};
  const gadd = (side, p) => {
    const g = grp[groupOf(p)] || (grp[groupOf(p)] = { m: { n: 0, x: 0, v: 0 }, e: { n: 0, x: 0, v: 0 } });
    g[side].n++; g[side].x += xOf(p); g[side].v += lw(p);
  };
  for (const p of M.pas) if (inBIP(p)) gadd('m', p);
  for (const p of E.pas) if (inBIP(p)) gadd('e', p);
  const groups = Object.keys(grp).map((k) => {
    const g = grp[k];
    return { group: k, mlb_per_tg: g.m.n / tgM, eng_per_tg: g.e.n / tgE, xw_mlb: g.m.n ? g.m.x / g.m.n : 0, xw_eng: g.e.n ? g.e.x / g.e.n : 0,
      w_mlb: g.m.n ? g.m.v / g.m.n : 0, w_eng: g.e.n ? g.e.v / g.e.n : 0,
      count: (g.e.n / tgE - g.m.n / tgM) * (g.m.n ? g.m.x / g.m.n : 0),
      quality: g.e.n / tgE * ((g.e.n ? g.e.x / g.e.n : 0) - (g.m.n ? g.m.x / g.m.n : 0)),
      conversion: g.e.v / tgE - g.e.x / tgE - (g.m.v / tgM - g.m.x / tgM) };
  });
  const res = {
    inputs: { mlb: args.mlb, engine: args.engine, years },
    re_matrix: RE.slice(0, 24).map((x) => +x.toFixed(4)),
    teamGames: { mlb: tgM, engine: tgE },
    runs: { mlb_re: runM, eng_re: runE, mlb_count: countPerTG(M), eng_count: countPerTG(E), eng_score_cols: E.hasScore ? E.scoreRuns / tgE : null },
    innings: { mlb: innM, eng: innE, part: innPart },
    running: { mlb: runningM, eng: runningE, part: runningE - runningM },
    totals: tot, classes: rows, groups,
  };
  // print
  const f3 = (x) => (x >= 0 ? '+' : '') + x.toFixed(3);
  console.log('runs a team-game (RE identity): MLB ' + runM.toFixed(3) + ', engine ' + runE.toFixed(3) + ', gap ' + f3(runE - runM));
  console.log('  counted from transitions: MLB ' + res.runs.mlb_count.toFixed(3) + ', engine ' + res.runs.eng_count.toFixed(3) + (E.hasScore ? '; engine score columns ' + res.runs.eng_score_cols.toFixed(3) : ''));
  console.log('  team-games: MLB ' + tgM + ', engine ' + tgE + '; half-innings a team-game MLB ' + innM.toFixed(3) + ', engine ' + innE.toFixed(3));
  console.log('RE(empty, 0 out) ' + RE[0].toFixed(3) + '; RE24 matrix (outs x bases 0,1,2,12,3,13,23,123):');
  for (let o = 0; o < 3; o++) console.log('  ' + o + ' out: ' + [0, 1, 2, 3, 4, 5, 6, 7].map((b) => RE[o * 8 + b].toFixed(3)).join(' '));
  console.log('\nparts of the gap (runs a team-game):');
  console.log('  innings played               ' + f3(innPart));
  console.log('  running between pitches      ' + f3(res.running.part) + '  (MLB ' + runningM.toFixed(3) + ', engine ' + runningE.toFixed(3) + ')');
  console.log('  outcome rates                ' + f3(tot.rate));
  console.log('  base-out context             ' + f3(tot.ctx));
  console.log('  advancement within class     ' + f3(tot.adv));
  console.log('  sum                          ' + f3(innPart + res.running.part + tot.rate + tot.ctx + tot.adv) + '  (gap ' + f3(runE - runM) + ')');
  console.log('\nby outcome class (per team-game; w = mean RE24):');
  console.log('  class          MLB n    eng n   w MLB   w eng    rate   context  advance');
  rows.sort((a, b) => Math.abs(b.rate + b.context + b.advance) - Math.abs(a.rate + a.context + a.advance));
  for (const r of rows) console.log('  ' + r.cls.padEnd(10) + r.mlb_per_tg.toFixed(3).padStart(9) + r.eng_per_tg.toFixed(3).padStart(9) + r.w_mlb.toFixed(3).padStart(8) + r.w_eng.toFixed(3).padStart(8) + f3(r.rate).padStart(8) + f3(r.context).padStart(9) + f3(r.advance).padStart(9));
  // rolled up
  const roll = {};
  for (const r of rows) {
    const k = r.cls === 'K' ? 'strikeouts' : r.cls === 'BB' || r.cls === 'IBB' || r.cls === 'HBP' ? 'walks + HBP' : r.cls === 'bunt' || r.cls === 'other' ? 'bunts / other' : r.cls.split(' ')[0];
    roll[k] = roll[k] || { rate: 0, context: 0, advance: 0 };
    roll[k].rate += r.rate; roll[k].context += r.context; roll[k].advance += r.advance;
  }
  console.log('\nrolled up (rate / context / advance / sum):');
  for (const k in roll) console.log('  ' + k.padEnd(14) + f3(roll[k].rate).padStart(8) + f3(roll[k].context).padStart(8) + f3(roll[k].advance).padStart(8) + f3(roll[k].rate + roll[k].context + roll[k].advance).padStart(8));
  res.rolled = roll;
  console.log('\ncontact against conversion (non-bunt balls in play with EV and LA; x = MLB value of the EV x LA x direction cell):');
  console.log('  group                                MLB n    eng n   x MLB   x eng   w MLB   w eng   count  quality  convert');
  let sq = 0, sc = 0, sn = 0;
  for (const g of groups) {
    sq += g.quality; sc += g.conversion; sn += g.count;
    console.log('  ' + g.group.padEnd(34) + g.mlb_per_tg.toFixed(3).padStart(8) + g.eng_per_tg.toFixed(3).padStart(9) + g.xw_mlb.toFixed(3).padStart(8) + g.xw_eng.toFixed(3).padStart(8) + g.w_mlb.toFixed(3).padStart(8) + g.w_eng.toFixed(3).padStart(8) + f3(g.count).padStart(8) + f3(g.quality).padStart(9) + f3(g.conversion).padStart(9));
  }
  console.log('  total: count ' + f3(sn) + ', quality ' + f3(sq) + ', conversion ' + f3(sc));
  if (args.json) require('fs').writeFileSync(args.json, JSON.stringify(res, null, 1));
})();
