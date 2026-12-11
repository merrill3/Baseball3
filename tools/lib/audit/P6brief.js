// Packet P6's JSON and brief (P6.js and P6run.js compute; this file only judges the gates and formats). Nameless: no IDs, no per-pitcher rows.
'use strict';
const cache = require('./cache');
const report = require('./report');
const P6 = require('./P6');
const { r3, r4, GATES, MIN_N, YRS } = P6;

const ci = (c) => (c ? '[' + c.map((x) => (+x.toFixed(2))).join(', ') + ']' : '');
const f2 = (o, d) => (o ? (+o.b.toFixed(d === undefined ? 2 : d)) + ' ' + ci(o.ci) : '—');
const MN = { whiff: 'whiff per swing (pts)', chase: 'chase % (pts)', k: 'K % (pts)', bb: 'BB % (pts)', ev: 'exit speed (mph)', rv: 'run value (runs / 100 pitches)' };

function judge(R) {
  const V = R.V, a = V.across, g = V.game, y2 = V.y2y;
  const c25 = [a[2025].whiff, y2[2024].whiff, g[2025].whiff], c26 = [a[2026].whiff, y2[2025].whiff, g[2026].whiff];
  const nOk = c25.every((o) => o.n >= MIN_N), above = c25.every((o) => o.ci[0] > 0), rep = c26.every((o) => o.b > 0);
  const velo = { verdict: !nOk ? 'inconclusive' : above && rep ? 'pass' : 'fail', nOk, above, rep, views: { across: c25[0], y2y: c25[1], game: c25[2] } };
  const m = a[2025].whiff, eng = R.E ? R.E.years.map((y) => ({ y, b: R.E.v.across[y].whiff.b, n: R.E.v.across[y].whiff.n, inside: R.E.v.across[y].whiff.b >= m.ci[0] && R.E.v.across[y].whiff.b <= m.ci[1] })) : null;
  const engV = { verdict: !eng || m.n < MIN_N ? 'inconclusive' : eng.every((e) => e.inside) ? 'pass' : 'fail', eng };
  const sep = P6.sepVerdict(R.SEP['fe.whiff.2025'], R.SEP['fe.whiff.2026'], R.SEP['fe.whiff.2025'].pooled.n);
  return { velo, engV, sep };
}

function write(o, R) {
  const J = judge(R), V = R.V, E = R.E, S_ = R.SEP, MV = R.MV, eman = E ? cache.manifestHash(o.engine) : null;
  const pops = [];
  for (const y of YRS) pops.push({ id: 'pit' + String(y).slice(2), unit: 'pitcher-season', filter: y + ', 250+ PA and 100+ pitches of the primary fastball (the more-thrown of FF and SI, else FC)', n: V.sd[y].n });
  for (const y of [2024, 2025]) pops.push({ id: 'pair' + y, unit: 'pitcher-season pair', filter: y + ' -> ' + (y + 1) + ', both seasons qualifying', n: V.y2y[y].n });
  for (const y of YRS) pops.push({ id: 'games' + y, unit: 'pitcher-game', filter: y + ', qualifying pitcher-seasons, games with 10+ pitches of the primary fastball', n: V.sd[y].game_n });
  for (const y of YRS) pops.push({ id: 'sec' + y, unit: 'swing at a secondary pitch (SL, ST, CU, CH, FS)', filter: y + ', qualifying pitcher-seasons (250+ PA), all inputs present, cells of 30+ swings', n: S_['fe.whiff.' + y].pooled.rows });
  if (E) for (const y of E.years) pops.push({ id: 'eng' + y, unit: 'pitcher-season', filter: 'engine ' + y + ', 250+ PA and 100+ pitches of the primary fastball', n: E.v.sd[y].n });
  const targets = [];
  for (const [view, o2, years] of [['across', V.across, YRS], ['game', V.game, YRS]]) for (const y of years) for (const m of Object.keys(o2[y]).filter((k) => MN[k])) {
    const e = o2[y][m]; targets.push({ id: 'P6.' + view + '.' + m + '.' + y, layer: 1, rating: 'velocity', kind: 'slope', stat: MN[m] + ' per mph of primary-fastball speed, ' + view, per: 'mph', value: e.b, ci: e.ci, n: e.n });
  }
  for (const y of [2024, 2025]) for (const m of Object.keys(V.y2y[y]).filter((k) => MN[k])) { const e = V.y2y[y][m]; targets.push({ id: 'P6.y2y.' + m + '.' + y, layer: 1, rating: 'velocity', kind: 'slope', stat: MN[m] + ' per mph, same pitcher ' + y + ' -> ' + (y + 1), per: 'mph', value: e.b, ci: e.ci, n: e.n }); }
  for (const k of ['fe.whiff.2025', 'fe.rv.2025']) targets.push({ id: 'P6.sep.' + k, layer: 1, rating: 'velocity (speed separation)', kind: 'slope', stat: S_[k].outcome === 'whiff' ? 'secondaries\' whiff per swing per mph of the day\'s fastball, own speed held' : 'secondaries\' runs per 100 pitches per mph of the day\'s fastball, own speed held', per: 'mph', value: S_[k].outcome === 'whiff' ? S_[k].pooled.b : r4(S_[k].pooled.b * 100), ci: (S_[k].outcome === 'whiff' ? S_[k].pooled.b_ci : S_[k].pooled.b_ci.map((x) => r4(x * 100))), n: S_[k].pooled.n });
  const sepJ = Object.fromEntries(Object.entries(S_).map(([k, s]) => [k, { variant: s.variant, outcome: s.outcome, year: s.y, pooled: s.pooled, types: s.types }]));
  const gates = [
    { id: 'G-VELO', question: 'Does the primary fastball\'s speed raise whiffs per swing, within the same pitcher (season to season, game to game) and across pitchers?', rule: GATES.velo, value: V.y2y[2024].whiff.b, ci: V.y2y[2024].whiff.ci, n: V.y2y[2024].whiff.n, season: 2025,
      verdict: J.velo.verdict, replicated: { across_2026: V.across[2026].whiff.b, y2y_2025_2026: V.y2y[2025].whiff.b, game_2026: V.game[2026].whiff.b, same_sign: J.velo.rep }, consequence: 'pass: Velocity moves whiffs per swing by about the slopes here (targets P6.*); fail: Velocity\'s per-mph whiff effect is not established in MLB' },
    { id: 'G-VELO-engine', question: 'Is the engine\'s whiff-per-swing slope per mph inside MLB\'s 2025 across-pitcher interval?', rule: GATES.veloEngine, value: J.engV.eng ? J.engV.eng[0].b : 0, ci: V.across[2025].whiff.ci, n: J.engV.eng ? J.engV.eng[0].n : 0, season: 2025,
      verdict: J.engV.verdict, replicated: J.engV.eng, consequence: 'pass: the engine\'s mph is MLB\'s size on whiffs; fail: re-size Velocity\'s effect on whiffs in R2.x (the direction is in the brief)' },
    { id: 'G-SEP', question: 'Does the day\'s fastball speed help the secondary pitches beyond their own physics (the speed gap)?', rule: GATES.sep, value: S_['fe.whiff.2025'].pooled.lift, ci: S_['fe.whiff.2025'].pooled.ci, n: S_['fe.whiff.2025'].pooled.n, season: 2025,
      verdict: J.sep.verdict, replicated: { lift_2026: S_['fe.whiff.2026'].pooled.lift, ci_2026: S_['fe.whiff.2026'].pooled.ci, n_2026: S_['fe.whiff.2026'].pooled.n, excl_1: J.sep.excl, big: J.sep.big, same_sign: J.sep.rep }, consequence: 'pass: the engine needs a fastball-speed term for the secondaries (speed separation, sized by the slope in P6.sep.*); fail: separation is only the secondaries\' own physics' }
  ];
  const metrics = {
    velo_slopes: { def: 'slope of each outcome on the primary fastball\'s mean speed, per mph: across pitchers, the same pitcher season to season (first differences), the same pitcher game to game (weighted within pitcher-season)', unit: 'outcome unit per mph', pop: 'pit25',
      mlb: { across: V.across, y2y: V.y2y, game: V.game, velocity: V.sd }, engine: E ? { years: E.years, across: E.v.across, game: E.v.game, velocity: E.v.sd, note: 'each engine season is a new league, so no season-to-season pairs; no run value' } : null },
    perceived_speed: { def: 'effective minus release speed of the primary fastball per foot of extension, per pitcher-season (100+ pitches with both)', unit: 'mph per ft', pop: 'pit25', mlb: Object.fromEntries(R.PV.map(([y, p]) => [y, p])) },
    multivariate: { def: 'actual run value per 100 pitches (pitcher\'s view) on the primary fastball\'s speed (mph), X2\'s movement term (Stuff with speed and speed gap set to the group center), X2\'s Location term, and a starter dummy (M4); same season and next season', unit: 'runs / 100 pitches per mph', pop: 'pit25', same: MV.same, next: MV.next, speed_part_implied_by_X2: MV.implied },
    speed_separation: { def: 'secondaries\' whiff per swing and run value on own physics, location and the day\'s fastball speed; fe = fixed effect per pitcher-season and type (gate), cross = across pitchers with extension, release height and arm angle added', unit: 'beta per mph; lift = 1 + beta x delta / mean', pop: 'sec2025', delta_mph: R.delta, results: sepJ }
  };
  const obj = { schema: 'b3-audit/1', packet: 'P6', title: 'Velocity and speed separation', built: new Date().toISOString().slice(0, 10), code: { commit: o.commit, command: 'node tools/audit.js run P6 --cache=CACHE --engine=ECACHE' },
    inputs: { sets: ['sc2024', 'sc2025', 'sc2026'], manifest: R.man, engine_manifest: eman, seed: P6.SEED }, populations: pops, metrics, relations: [], tables: [], targets, gates,
    notes: ['Slopes: whiff, chase, K and BB in percentage points per mph; exit speed in mph per mph; run value in runs per 100 pitches per mph (pitcher\'s view, + = better for the pitcher).', 'The engine cache has no run value or break (A5): its slopes are whiff, chase, K, BB and exit speed.'] };
  const brief = text(o, R, J, man8(R));
  const w = report.write('P6', obj, brief); console.log('  -> ' + w.json + ', ' + w.brief);
}
const man8 = (R) => R.man.slice(0, 18) + '…';

function text(o, R, J, man) {
  const V = R.V, S_ = R.SEP, MV = R.MV, E = R.E, a = V.across, g = V.game, y2 = V.y2y, fe = S_['fe.whiff.2025'].pooled, fe6 = S_['fe.whiff.2026'].pooled, cr = S_['cross.whiff.2025'].pooled, rvf = S_['fe.rv.2025'].pooled, rvc = S_['cross.rv.2025'].pooled;
  const ew = (y) => (E ? E.v.across[y].whiff : null), L = [];
  const v = (x) => J[x].verdict;
  L.push('# P6 · Velocity and speed separation');
  L.push(`Packet P6 · built ${new Date().toISOString().slice(0, 10)} · commit ${o.commit} · manifest ${man} · seed ${P6.SEED} · runtime ${R.runtime} s`, '');
  L.push(`**Answer.** **G-VELO ${v('velo')}**: a mph of primary-fastball speed is worth about **${f2(g[2025].whiff)}** points of whiff per swing within a pitcher game to game (n ${g[2025].whiff.n} pitcher-seasons, ${g[2025].whiff.games} games), **${f2(y2[2024].whiff)}** season to season (n ${y2[2024].whiff.n} pairs, 2024 to 2025) and **${f2(a[2025].whiff)}** across pitchers (n ${a[2025].whiff.n}); run value ${f2(g[2025].rv)} runs per 100 pitches per mph within, ${f2(y2[2024].rv)} season to season, ${f2(a[2025].rv)} across. **G-VELO-engine ${v('engV')}**: the engine's across-pitcher whiff slope is ${E ? ew(2027).b + ' and ' + ew(2028).b : 'n/a'} against MLB's ${a[2025].whiff.b} ${ci(a[2025].whiff.ci)}; its K slope (${E ? E.v.across[2027].k.b : '—'}) is about ${E ? (E.v.across[2027].k.b / a[2025].k.b).toFixed(1) : '—'}x MLB's (${a[2025].k.b}), and **the engine has no game-to-game velocity variation to move with** (a pitcher's game-to-game SD of fastball speed is ${E ? E.v.sd[2027].game_sd : '—'} mph against MLB's ${V.sd[2025].game_sd}). **G-SEP ${v('sep')}**: holding a secondary pitch's own speed, break, spin and location, a faster fastball that day raises its whiff per swing by ${(100 * S_['fe.whiff.2025'].pooled.b).toFixed(2)} points per mph within the pitcher-season (lift ${fe.lift} ${ci(fe.ci)} at +${R.delta} mph; 2026 ${fe6.lift} ${ci(fe6.ci)}); run value, noisier, goes the same way (${(100 * rvf.b).toFixed(2)} runs per 100 secondaries per mph within ${ci(rvf.b_ci.map((x) => 100 * x))}; ${(100 * rvc.b).toFixed(2)} across ${ci(rvc.b_ci.map((x) => 100 * x))}).`, '');
  L.push('| Gate | Rule | 2025 | 2026 | Verdict |', '|---|---|---|---|---|');
  L.push(`| G-VELO | whiff per swing on primary-fastball mph, three views, each 95% interval above 0 in 2025 (n floor ${MIN_N}) and the same sign in 2026 | across ${f2(a[2025].whiff)} (n ${a[2025].whiff.n}); season to season 24→25 ${f2(y2[2024].whiff)} (n ${y2[2024].whiff.n}); game to game ${f2(g[2025].whiff)} (n ${g[2025].whiff.n}) | across ${f2(a[2026].whiff)} (n ${a[2026].whiff.n}); 25→26 ${f2(y2[2025].whiff)} (n ${y2[2025].whiff.n}); game ${f2(g[2026].whiff)} (n ${g[2026].whiff.n}) | ${v('velo')} |`);
  L.push(`| G-VELO-engine | the engine's across-pitcher whiff slope inside MLB 2025's interval, both engine seasons | MLB ${f2(a[2025].whiff)}; engine 2027 ${E ? f2(ew(2027)) + ' (n ' + ew(2027).n + ')' : '—'}; 2028 ${E ? f2(ew(2028)) + ' (n ' + ew(2028).n + ')' : '—'} | — | ${v('engV')} |`);
  L.push(`| G-SEP | secondaries' whiff per swing, within pitcher-season and type, on own physics + the day's fastball speed; lift at +${R.delta} mph; interval excludes 1, \\|lift − 1\\| ≥ 0.05, same sign in 2026 (n floor ${MIN_N}) | ${fe.lift} ${ci(fe.ci)} (n ${fe.n} pitcher-seasons, ${fe.rows} swings) | ${fe6.lift} ${ci(fe6.ci)} (n ${fe6.n}, ${fe6.rows} swings) | ${v('sep')} |`, '');
  L.push("**Per-mph slopes of the primary fastball's speed** (pitcher-seasons with 250+ PA and 100+ primary-fastball pitches; whiff, chase, K, BB in percentage points, exit speed in mph, run value in runs per 100 pitches, + = better for the pitcher; 95% bootstrap intervals; n pitcher-seasons / pairs).", '');
  L.push('| Outcome | Across pitchers 2025 | Same pitcher 24→25 | Same pitcher 25→26 | Game to game 2025 | Game to game 2026 | Engine across 2027 / 2028 | Engine game to game 2027 |', '|---|---|---|---|---|---|---|---|');
  for (const m of ['whiff', 'chase', 'k', 'bb', 'ev', 'rv']) {
    const q = (o2) => (o2 && o2[m] ? f2(o2[m]) + ' (n ' + o2[m].n + ')' : '—');
    L.push(`| ${MN[m]} | ${q(a[2025])} | ${q(y2[2024])} | ${q(y2[2025])} | ${q(g[2025])} | ${q(g[2026])} | ${E && E.v.across[2027][m] ? f2(E.v.across[2027][m]) + ' / ' + f2(E.v.across[2028][m]) : 'no run value in the engine cache'} | ${E && E.v.game[2027][m] ? f2(E.v.game[2027][m]) : '—'} |`);
  }
  L.push('', `Across-pitcher whiff slope by role (2025): starters ${f2(a[2025].whiff_sp)} (n ${a[2025].whiff_sp.n}), relievers ${f2(a[2025].whiff_rp)} (n ${a[2025].whiff_rp.n}); engine 2027 starters ${E ? f2(E.v.across[2027].whiff_sp) : '—'}, relievers ${E ? f2(E.v.across[2027].whiff_rp) : '—'}. Fastball speed: mean ${V.sd[2025].mean} mph, SD across pitchers ${V.sd[2025].sd} (engine ${E ? E.v.sd[2027].mean + ', ' + E.v.sd[2027].sd : '—'}); a pitcher's game-to-game SD ${V.sd[2025].game_sd} mph (n ${V.sd[2025].game_n} pitcher-games; engine ${E ? E.v.sd[2027].game_sd + ', n ' + E.v.sd[2027].game_n : '—'}); the season-to-season change SD ${y2[2024].sd_dvel} mph (n ${y2[2024].n} pairs).`, '');
  const pc = R.PV[1][1];
  L.push(`**Perceived speed** (2025, primary fastball, n ${pc.n} pitcher-seasons): effective minus release speed rises **${pc.per_ft.b} mph per foot of extension** ${ci(pc.per_ft.ci)} (r ${pc.per_ft.r}); with release speed held fixed ${pc.controlling_speed.b_ext} (speed's own term ${pc.controlling_speed.b_speed}); the geometry predicts speed ÷ (60.5 − extension) = ${pc.theory} mph per foot at the mean (extension ${pc.mean_ext} ft). Savant's effective speed is measured against a reference extension (mean gain here ${pc.mean_gain} mph), so a foot is worth about ${pc.per_ft.b} mph of perceived speed, one mph of release speed to the batter's eye.`, '');
  L.push('**Velocity in the multivariate cross-section** (actual run value per 100 pitches, pitcher\'s view; regressors in raw units: fastball mph, X2\'s movement term and Location term in runs per 100 pitches; M4 adds a starter dummy; same season, then next season; n pitcher-seasons / pairs).', '');
  L.push('| Model | 2024 | 2025 | 2026 | next: 24→25 | next: 25→26 |', '|---|---|---|---|---|---|');
  const lab = { M1: 'M1 speed alone', M2: 'M2 + movement', M3: 'M3 + Location', M4: 'M4 + starter' };
  for (const m of ['M1', 'M2', 'M3', 'M4']) L.push(`| ${lab[m]} | ${[MV.same[2024], MV.same[2025], MV.same[2026], MV.next[2024], MV.next[2025]].map((q) => f2({ b: q[m].b_vel, ci: q[m].ci }, 3) + ' (n ' + q[m].n + ')').join(' | ')} |`);
  L.push('', `M3's movement and Location coefficients (2025): ${MV.same[2025].M3.coef.ns} and ${MV.same[2025].M3.coef.loc}; the speed part X2's Stuff itself gives a mph (mean over pitcher-seasons of Stuff minus Stuff at the group's speed, per mph): ${MV.implied[2025].b} ${ci(MV.implied[2025].ci)} runs per 100 pitches (n ${MV.implied[2025].n}).`, '');
  L.push('**Speed separation by type** (2025, whiff per swing per mph of the day\'s fastball, own speed held; fe = within pitcher-season, cross = across pitchers; run value in runs per 100 pitches per mph; n pitcher-seasons / swings or pitches).', '');
  L.push('| Type | whiff, within | whiff, across | run value, within | run value, across | X2\'s speed-gap slope (sign flipped) |', '|---|---|---|---|---|---|');
  const x2 = { SL: 0.27, ST: 0.07, CU: 0.06, CH: 0.18, FS: 0.12 };
  for (const t of ['SL', 'ST', 'CU', 'CH', 'FS']) { const q = (k, s) => { const e = S_[k].types[t]; return e ? (s * e.b).toFixed(s === 1 ? 4 : 2) + ' ' + ci(e.ci.map((z) => s * z)).replace(/(\d)\.(\d{4,})/g, '$1.$2') + ' (n ' + e.n + ', ' + e.rows + ')' : '—'; };
    L.push(`| ${t} | ${q('fe.whiff.2025', 1)} | ${q('cross.whiff.2025', 1)} | ${q('fe.rv.2025', 100)} | ${q('cross.rv.2025', 100)} | ${x2[t]} |`); }
  L.push(`| pooled (swing / pitch share) | ${S_['fe.whiff.2025'].pooled.b} ${ci(S_['fe.whiff.2025'].pooled.b_ci)} | ${cr.b} ${ci(cr.b_ci)} (lift ${cr.lift} ${ci(cr.ci)}) | ${(100 * rvf.b).toFixed(2)} ${ci(rvf.b_ci.map((x) => 100 * x))} | ${(100 * rvc.b).toFixed(2)} ${ci(rvc.b_ci.map((x) => 100 * x))} | |`, '');
  L.push('| Key number | MLB | Engine now | Note |', '|---|---|---|---|');
  L.push(`| fastball mph, whiff pts, across pitchers | ${f2(a[2025].whiff)} (n ${a[2025].whiff.n}) | ${E ? f2(ew(2027)) + ' / ' + f2(ew(2028)) : '—'} | engine above MLB's interval: Velocity moves whiffs too much across pitchers |`);
  L.push(`| fastball mph, K pts, across pitchers | ${f2(a[2025].k)} | ${E ? f2(E.v.across[2027].k) : '—'} | |`);
  L.push(`| fastball mph, BB pts, across / within | ${f2(a[2025].bb)} / ${f2(g[2025].bb)} | ${E ? f2(E.v.across[2027].bb) + ' / ' + f2(E.v.game[2027].bb) : '—'} | MLB: faster pitchers walk more across pitchers, fewer game to game |`);
  L.push(`| game-to-game SD of fastball speed, mph | ${V.sd[2025].game_sd} | ${E ? E.v.sd[2027].game_sd : '—'} | |`);
  L.push('', '**What it changes in Phase 2.**');
  L.push(`- Velocity (G-VELO ${v('velo')}): size its per-mph effects to the MLB targets \`P6.*\` (whiff ${f2(a[2025].whiff)} across, ${f2(g[2025].whiff)} within a pitcher's games; K ${f2(g[2025].k)} within; run value ${f2(g[2025].rv)} within, ${f2(a[2025].rv)} across). Engine now: ${v('engV')} on the across-pitcher whiff slope (above MLB), and the K slope is larger still.`);
  L.push(`- Condition: MLB's pitcher moves ${V.sd[2025].game_sd} mph game to game and it matters (the within slopes above); the engine's game-to-game SD is ${E ? E.v.sd[2027].game_sd : '—'} mph with no effect, so a game-day velocity state needs both H2's verdict and a mechanism that lets that day's speed reach the plate (the within slope is the target for it).`);
  L.push(`- Speed separation (G-SEP ${v('sep')}): ${v('sep') === 'pass' ? 'give secondaries a term in the day\'s fastball speed (the speed gap), sized by the slope above, not only their own physics; the effect is larger on whiffs than on run value' : 'no separate term; the secondaries\' own physics is enough'}.`);
  L.push('- `flightMs`: perceived speed is extension geometry (1.7 mph per foot, 60.5 ft ÷ (60.5 − extension)); extension belongs in the speed the batter reacts to, not in the pitch\'s own speed rating.');
  L.push('', '**Caveats.**');
  L.push('- Game-to-game velocity differences are partly role and workload (a reliever\'s short outing, a starter\'s fatigue); the within slopes are descriptive, not a clean experiment. The season-to-season slope also moves with injury, aging and mix changes.');
  L.push(`- G-SEP's lift multiplies a within-pitcher-season slope by ${R.delta} mph, the across-pitcher SD; a pitcher's own game-to-game SD is only ${V.sd[2025].game_sd} mph, so the lift is an extrapolation. Per game-SD the lift is about ${(1 + (fe.lift - 1) * V.sd[2025].game_sd / R.delta).toFixed(3)}. The cross-sectional version (about the same size) adds the confound of arm strength.`);
  L.push('- The whiff measure counts every swing (fouls and balls in play are not whiffs); the gap term holds the secondary\'s own speed fixed, so "a faster fastball" and "a smaller speed gap" are the same statement here, and a pitch that is faster because the arm was faster that day is held to its own speed.');
  L.push('- The multivariate cross-section is 275–288 pitcher-seasons per year (intervals about ±0.05 runs per 100 per mph); next-season outcomes use 162–172 pairs. X2\'s movement and Location terms were fitted on the odd dates of the same three seasons; actual run value is raw (not denoised).');
  L.push('- The engine cache has no run value, break, spin or extension (A5): its exit speed and whiff are the only value-like columns; each engine season is a new league, so no season-to-season pairs; its game slopes rest on almost no velocity variation. Two engine seasons (seed 7) only.');
  L.push('- Not done: the pitch-count and fatigue split of the game-to-game slope (H2, H3); a velocity change slope split by direction (gains against losses).');
  L.push('', '**Claude\'s defaults.**');
  L.push('- Rules written and committed (ffc3edb) before any number: G-VELO (three views, whiff per swing, interval above 0, n ≥ 150, same sign 2026), G-VELO-engine (engine whiff slope inside MLB 2025\'s interval, both seasons) and G-SEP (within pitcher-season and type, lift at one cross-sectional SD of fastball speed, plan 4.4\'s interaction rule). The gated outcome is whiff per swing, the cleanest per-pitch effect; the other outcomes are targets.');
  L.push('- Fastball speed = the pitcher-season\'s primary fastball (more-thrown of FF and SI, else FC); a game needs 10+ of those pitches; qualifying = 250+ PA (P1) and 100+ pitches of it. Starters by P1\'s split. Secondaries: SL, ST, CU, CH, FS (FC counts as a fastball, as X2). Engine: 2 seasons, seed 7.');
  L.push('- Game to game: weighted fixed-effect slope (weights = the metric\'s denominator: swings, out-of-zone pitches, PA, balls in play, pitches), cluster bootstrap over pitcher-seasons; season to season: first differences of pitcher-season values, bootstrap over pairs. Exit speed slopes count balls in play with a speed.');
  L.push('- G-SEP model: linear probability per type (own speed, induced vertical and arm-side break, spin, location polynomial, platoon, fastball speed; standardized except the speed term), not logistic, so the bootstrap stays cheap and the slope reads in points.');
  L.push('- Multivariate: M1–M4 as listed, raw-units coefficients; movement term = X2\'s Stuff with the pitch\'s speed and speed gap at the group\'s center; Location = X2\'s Location score.');
  L.push('', '**Reproduce.**', '```', 'node tools/audit.js run P6 --cache=$CACHE --engine=$ECACHE   # about 2 minutes', 'node tools/audit.js check', 'node tools/test.js', '```');
  return L.join('\n');
}
module.exports = { write };
