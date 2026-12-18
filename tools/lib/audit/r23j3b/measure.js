// R2.3j3b (docs/overhaul/phase2-r23.md 6.3 item 1h): the pre-set rule's cache measures, by season (seed) and pooled, on an engine cache
// (node tools/audit.js engine-cache --seasons=3 --seed=1: seasons 2027 / 2028 / 2029 = seeds 1 / 2 / 3) or MLB's (by year).
//   node measure.js CACHE [--json=FILE]
// Per season: team-games, runs and HR a team-game, mean LA (balls in play, no bunts), K % (strikeouts a PA), GIDP a team-game
// (grounded_into_double_play), pop-ups (LA 50+) and 95+ mph fly balls (LA 25-50) a team-game (the run ledger's groups, j3c's mix.js),
// the opposite-field fly balls' HR rate (LA 25-50, 15+ deg toward the opposite field; d4's flydir.js), the 95+ mph fly balls' pull share
// (15+ deg toward the pull side), whiffs a swing by type (ktype.js's fold; bunts as swings). Reads only.
'use strict';
const fs = require('fs');
const cache = require('../cache');
const FOLD = { KC: 'CU', SV: 'CU', CS: 'CU', FO: 'FS', SC: 'FS', ST: 'SL' };
const TYPES = ['FF', 'SI', 'FC', 'SL', 'CU', 'CH', 'FS'];
(async () => {
  const dir = process.argv[2];
  const js = (process.argv.find((s) => s.startsWith('--json=')) || '').slice(7);
  const has = cache.manifest(dir).columns.some((c) => c.name === 'spray');
  const names = cache.manifest(dir).columns.map((c) => c.name);
  const COLS = ['game_pk', 'game_date', 'bat_score', 'post_bat_score', 'events', 'inplay', 'bunt', 'launch_angle', 'launch_speed', 'hc_x', 'hc_y', 'stand', 'pitch_type', 'swing', 'whiff', 'spray'].filter((c) => names.includes(c));
  const S = {};
  const blank = () => ({ games: new Set(), runs: 0, hr: 0, la: 0, nla: 0, pa: 0, k: 0, gidp: 0, pu: 0, hfb: 0, opp: 0, oppHR: 0, hfbPull: 0, hfbDir: 0, sw: {}, wh: {} });
  await cache.each(dir, (r) => {
    const y = String(r.game_date || 'all').slice(0, 4);
    const s = S[y] = S[y] || blank();
    s.games.add(r.game_pk);
    if (r.post_bat_score !== null && r.post_bat_score !== undefined && r.bat_score !== null && r.bat_score !== undefined) s.runs += r.post_bat_score - r.bat_score;
    const t = FOLD[r.pitch_type] || r.pitch_type;
    if (r.swing) { s.sw[t] = (s.sw[t] || 0) + 1; if (r.whiff) s.wh[t] = (s.wh[t] || 0) + 1; }
    if (r.events) {
      s.pa++;
      if (r.events === 'strikeout' || r.events === 'strikeout_double_play') s.k++;
      if (r.events === 'home_run') s.hr++;
      if (r.events === 'grounded_into_double_play') s.gidp++;
    }
    if (!r.inplay || r.bunt || r.launch_angle === null) return;
    s.la += r.launch_angle; s.nla++;
    if (r.launch_speed === null) return;
    const la = r.launch_angle, ev = r.launch_speed;
    if (la >= 50) s.pu++;
    if (la < 25 || la >= 50) return;
    if (ev >= 95) s.hfb++;
    const sp = r.hc_x !== null && r.hc_y !== null ? Math.atan2(r.hc_x - 125.42, 198.27 - r.hc_y) * 180 / Math.PI : has && r.spray !== null ? r.spray : null;
    if (sp === null) return;
    const p = r.stand === 'L' ? sp : -sp; // degrees toward the pull side
    if (p < -15) { s.opp++; if (r.events === 'home_run') s.oppHR++; }
    if (ev >= 95) { s.hfbDir++; if (p > 15) s.hfbPull++; }
  }, { cols: COLS });
  const all = blank();
  for (const y in S) {
    const s = S[y];
    for (const g of s.games) all.games.add(y + ':' + g);
    for (const k of ['runs', 'hr', 'la', 'nla', 'pa', 'k', 'gidp', 'pu', 'hfb', 'opp', 'oppHR', 'hfbPull', 'hfbDir']) all[k] += s[k];
    for (const t in s.sw) { all.sw[t] = (all.sw[t] || 0) + s.sw[t]; all.wh[t] = (all.wh[t] || 0) + (s.wh[t] || 0); }
  }
  const out = {};
  const row = (s) => {
    const tg = 2 * s.games.size;
    const o = { teamGames: tg, runs: s.runs / tg, hr: s.hr / tg, meanLA: s.la / s.nla, kPct: 100 * s.k / s.pa, gidp: s.gidp / tg, popups: s.pu / tg,
      hardFB: s.hfb / tg, oppFBHR: 100 * s.oppHR / s.opp, hardFBPull: 100 * s.hfbPull / s.hfbDir, whiff: {} };
    for (const t of TYPES) if (s.sw[t]) o.whiff[t] = 100 * (s.wh[t] || 0) / s.sw[t];
    return o;
  };
  for (const y of Object.keys(S).sort()) out[y] = row(S[y]);
  out.all = row(all);
  const f = (x, d) => x.toFixed(d);
  console.log('season  team-g  runs    HR     LA     K %   GIDP  pop-ups 95+FB  oppFB HR %  95+FB pull %  whiffs a swing ' + TYPES.join(' / '));
  for (const y in out) {
    const o = out[y];
    console.log(y.padEnd(7) + String(o.teamGames).padStart(7) + ' ' + f(o.runs, 3) + '  ' + f(o.hr, 3) + '  ' + f(o.meanLA, 2) + '  ' + f(o.kPct, 2) + '  ' + f(o.gidp, 3) +
      '  ' + f(o.popups, 2) + '    ' + f(o.hardFB, 2) + '   ' + f(o.oppFBHR, 2).padStart(6) + '      ' + f(o.hardFBPull, 1).padStart(6) + '        ' + TYPES.map((t) => (o.whiff[t] === undefined ? '-' : f(o.whiff[t], 1))).join(' / '));
  }
  if (js) fs.writeFileSync(js, JSON.stringify(out, null, 1) + '\n');
})();
