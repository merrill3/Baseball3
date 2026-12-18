// R2.3j3c (phase2-r23.md 6.3 item 1b (a), (b)): the batted-ball mix on either cache. node mix.js CACHE [--edges=a,b,c,d,e,f] [--json=FILE] [--years=...]
// Balls in play (no bunts, with exit speed and launch angle), in the run ledger's groups (tools/runledger.js groupOf): grounders under
// 10 deg (soft <90 mph, hard 90+), liners 10-25, fly balls 25-50 (soft <95 mph, 95+), pop-ups 50+.
//   - all: per team-game and as shares of balls in play; mean launch angle;
//   - by contact depth fifth (intercept_ball_minus_batter_pos_y_inches; default: this cache's own balls-in-play fifths; pass MLB's
//     edges to read the engine like with like): share, mean and SD of the launch angle, each group's share, mean EV;
//   - by exit speed band: share, mean launch angle, pop-up and fly-ball shares;
//   - by pitch type (MLB's folded as r23j3a/ktype.js): pop-ups a ball in play, soft fly balls, mean launch angle.
// Measuring only (Claude's defaults: the ledger's bands, so these read as its groups; fifths of all balls in play, not of fly balls).
'use strict';
const fs = require('fs');
const cache = require('../cache');

const dir = process.argv[2];
const arg = (k, d) => { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; };
const years = arg('years', null) ? arg('years').split(',').map(Number) : undefined;
const D = 'intercept_ball_minus_batter_pos_y_inches';
const FOLD = { KC: 'CU', SV: 'CU', CS: 'CU', FO: 'FS', SC: 'FS', ST: 'SL' };
const fin = Number.isFinite;
const Q = (a, p) => { const i = p * (a.length - 1), lo = Math.floor(i), hi = Math.ceil(i); return a[lo] + (a[hi] - a[lo]) * (i - lo); };
const pct = (x) => (100 * x).toFixed(1);
const G = ['softGB', 'hardGB', 'LD', 'softFB', 'hardFB', 'PU'];
const grp = (ev, la) => (la < 10 ? (ev < 90 ? 0 : 1) : la < 25 ? 2 : la < 50 ? (ev < 95 ? 3 : 4) : 5);
const EVB = [0, 70, 80, 90, 95, 100, 105, 999];

(async () => {
  const bip = [], games = new Set();
  await cache.each(dir, (r) => {
    games.add(r.game_pk);
    if (!r.inplay || r.bunt || !fin(r.launch_angle) || !fin(r.launch_speed)) return;
    bip.push({ ev: r.launch_speed, la: r.launch_angle, g: grp(r.launch_speed, r.launch_angle), depth: fin(r[D]) ? r[D] : null, t: FOLD[r.pitch_type] || r.pitch_type });
  }, { cols: ['game_pk', 'inplay', 'bunt', 'launch_angle', 'launch_speed', 'pitch_type', D], years });
  const tg = 2 * games.size;
  const summ = (a) => {
    const n = a.length, c = G.map(() => 0); let la = 0, la2 = 0, ev = 0;
    for (const o of a) { c[o.g]++; la += o.la; la2 += o.la * o.la; ev += o.ev; }
    const m = la / Math.max(1, n);
    return { n, la: m, laSd: Math.sqrt(Math.max(0, la2 / Math.max(1, n) - m * m)), ev: ev / Math.max(1, n), share: Object.fromEntries(G.map((k, i) => [k, c[i] / Math.max(1, n)])) };
  };
  const O = { teamGames: tg, all: summ(bip) };
  O.all.perGame = Object.fromEntries(G.map((k) => [k, O.all.share[k] * bip.length / tg]));
  const line = (lab, s) => lab.padEnd(16) + ' LA ' + s.la.toFixed(2).padStart(6) + ' (SD ' + s.laSd.toFixed(1) + ')  EV ' + s.ev.toFixed(1) + '  ' +
    G.map((k) => k + ' ' + pct(s.share[k]).padStart(4)).join('  ');
  console.log('balls in play ' + bip.length + ', team-games ' + tg + ' (' + (bip.length / tg).toFixed(2) + ' a team-game)');
  console.log(line('all', O.all));
  console.log('  a team-game: ' + G.map((k) => k + ' ' + O.all.perGame[k].toFixed(3)).join('  '));
  const fd = bip.filter((o) => o.depth !== null).sort((a, b) => a.depth - b.depth);
  let E = arg('edges', null) ? arg('edges').split(',').map(Number) : null;
  if (!E && fd.length) E = [0, 0.2, 0.4, 0.6, 0.8, 1].map((p) => Math.round(Q(fd.map((o) => o.depth), p) * 100) / 100);
  if (E && fd.length) {
    O.edges = E; O.depth = [];
    console.log('by contact depth fifth, deep -> out front (edges ' + E.join(' / ') + '; ' + fd.length + ' with depth): share, then as above');
    for (let i = 0; i < 5; i++) {
      const a = fd.filter((o) => (i === 0 || o.depth >= E[i]) && (i === 4 || o.depth < E[i + 1]));
      const b = Object.assign({ lo: E[i], hi: E[i + 1], of: a.length / fd.length }, summ(a)); O.depth.push(b);
      console.log(line('  ' + E[i] + '..' + E[i + 1], b) + '  (' + pct(b.of) + ' %)');
    }
  }
  O.evb = [];
  console.log('by exit speed (mph): share, then as above');
  for (let i = 0; i + 1 < EVB.length; i++) {
    const a = bip.filter((o) => o.ev >= EVB[i] && o.ev < EVB[i + 1]);
    const b = Object.assign({ lo: EVB[i], hi: EVB[i + 1], of: a.length / bip.length }, summ(a)); O.evb.push(b);
    console.log(line('  ' + EVB[i] + '-' + (EVB[i + 1] > 200 ? '' : EVB[i + 1]), b) + '  (' + pct(b.of) + ' %)');
  }
  O.type = {};
  console.log('by pitch type: share of balls in play, then as above');
  for (const t of ['FF', 'SI', 'FC', 'SL', 'CU', 'CH', 'FS']) {
    const a = bip.filter((o) => o.t === t); if (!a.length) continue;
    O.type[t] = Object.assign({ of: a.length / bip.length, perGame: G.map((k, i) => a.filter((o) => o.g === i).length / tg) }, summ(a));
    console.log(line('  ' + t, O.type[t]) + '  (' + pct(O.type[t].of) + ' %)  PU a team-game ' + O.type[t].perGame[5].toFixed(3));
  }
  const j = arg('json', null); if (j) fs.writeFileSync(j, JSON.stringify(O, null, 1) + '\n');
})();
