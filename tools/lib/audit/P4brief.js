// Packet P4's JSON (schema b3-audit/1) and brief (plan section 8.2), from tools/lib/audit/P4.js's results. Nameless: tables,
// ratios and distributions only.
'use strict';
const f2 = (x) => (x === null || x === undefined || !Number.isFinite(x) ? '—' : x.toFixed(2));
const f3 = (x) => (x === null || x === undefined || !Number.isFinite(x) ? '—' : x.toFixed(3));
const ci = (c, f) => (c ? ' [' + c.map(f || f2).join(', ') + ']' : '');
const CN = { fb: 'fastball', brk: 'breaking', off: 'off-speed', all: 'all' };

function build(a) {
  const { o, M, E, GATES, g1, g1r, g2, SEED, REPS, ZONES, CLASSES, VBINS, TYPES, cache } = a;
  const ys = M.ys, T = M.tab, ET = E ? E.tab[E.main] : null, A = M.aim, sc = M.scat['2025'], ms = Date.now() - o.t0;
  const zrow = (t, c, z) => t && t['z|' + c + '|' + z];
  const zoneRows = (t) => [...CLASSES, 'all'].flatMap((c) => [...ZONES, 'all'].map((z) => Object.assign({ class: c, zone: z }, zrow(t, c, z) || { n: 0 })));
  const split = (t, kind, ks) => ks.map((k) => Object.assign({ key: k }, (t && t[kind + '|' + k]) || { n: 0 }));
  const COUNTS = ['0-0', '0-1', '0-2', '1-0', '1-1', '1-2', '2-0', '2-1', '2-2', '3-0', '3-1', '3-2'];
  const SPL = [['b', ['low', 'mid', 'high'], 'batter\'s chase tercile'], ['r', ['empty', 'on'], 'runners'], ['w', ['0', '1', '2'], 'walks issued earlier in the game (2 = 2+)']];
  const velo = (t) => ['heart', 'shadow'].flatMap((z) => VBINS.map((v) => Object.assign({ zone: z, mph: v }, (t && t['v|' + z + '|' + v]) || { n: 0 })));
  const g1obj = Object.assign({}, GATES.scat, { value: sc.sd['brk/off'] ? sc.sd['brk/off'].value : null, ci: sc.sd['brk/off'] ? sc.sd['brk/off'].ci : null,
    n: sc.sd['brk/off'] ? sc.sd['brk/off'].n : 0, also: { 'off/fb': sc.sd['off/fb'], 'brk/fb': sc.sd['brk/fb'] }, season: 2025, verdict: g1,
    replicated: g1r === null ? null : g1r === g1, value_2026: M.scat['2026'] ? M.scat['2026'].sd : null });
  const fit = A.fits['2025'];
  const g2obj = Object.assign({}, GATES.aim, { value: A.resid.half ? A.resid.half.r : null, ci: A.resid.half ? A.resid.half.ci : null, n: A.resid.half ? A.resid.half.n : 0,
    residual_share: Number((g2.share).toFixed(3)), y2y: A.resid.y2y, season: 2025, verdict: g2.verdict, replicated: null });
  const EA = E ? E.aim : null, Eraw = E ? EA.raw[E.main] : null;
  const obj = {
    schema: 'b3-audit/1', packet: 'P4', title: 'Command, location and Aim', built: new Date().toISOString().slice(0, 10),
    code: { commit: o.commit, command: 'node tools/audit.js run P4 --cache=$CACHE --engine=$ECACHE' },
    inputs: { sets: ['sc2024', 'sc2025', 'sc2026'], manifest: cache.manifestHash(o.cache), engine: o.engine ? cache.manifestHash(o.engine) : null, seed: SEED, reps: REPS,
      stuff: 'fallback (X2 runs at the same time): fastball speed and whiff % per swing' },
    populations: [
      ...ys.map((y) => ({ id: 'pit' + y, unit: 'pitcher-season', filter: y + ', every pitcher with a pitch in the cache', n: M.scat[y].n })),
      ...ys.map((y) => ({ id: 'q' + y, unit: 'pitcher-season', filter: y + ', 250+ batters faced (G-AIM)', n: A.raw[y].n })),
      ...(E ? [{ id: 'engine', unit: 'pitcher-season', filter: 'engine season ' + E.main + ' (seed 7), every pitcher', n: E.scat[E.main].n }] : []),
    ],
    metrics: {
      adj_zone: { def: 'zone % (heart + shadowIn) minus the league\'s zone % for the same pitch type and count, per pitch, points', unit: 'pts', pop: 'q2025',
        dist: { n: A.raw['2025'].n, sd: A.raw['2025'].sd_adj, p: A.raw['2025'].p_adj }, zone_sd: A.raw['2025'].sd_zone,
        rel: { half: A.raw.half, y2y: A.raw.y2y }, zone_half: A.raw.zone_half,
        engine: E ? { n: Eraw.n, sd: Eraw.sd_adj, zone_sd: Eraw.sd_zone, p: Eraw.p_adj, half: EA.raw.half, zone_half: EA.raw.zone_half } : null },
      spread: { def: 'location spread in strike-intent counts (2-0, 3-0, 3-1, 2-1): pooled within-cell SD per axis, cells pitch type x batter side, feet; by class', unit: 'ft', pop: 'pit2025',
        by_class: sc.lvl, engine: E ? E.scat[E.main].lvl : null },
    },
    relations: [
      ...ys.map((y) => ({ id: 'aim_fit_' + y, pop: 'q' + y, method: 'OLS of adjusted zone % on walk %, location spread (ft), fastball speed (mph), whiff % per swing; b per unit, std = standardized', n: A.fits[y] ? A.fits[y].n : 0, r2: A.fits[y] ? Number(A.fits[y].r2.toFixed(3)) : null, rows: A.fits[y] ? A.fits[y].beta : [] })),
      { id: 'aim_resid', pop: 'q2025', n: A.resid.half ? A.resid.half.n : 0, method: 'the residual\'s split-half (2025, games alternated by date, fitted in each half, Spearman-Brown) and year-to-year r (fitted per season)', half: A.resid.half, y2y: A.resid.y2y },
      ...(E ? [{ id: 'aim_fit_engine', pop: 'engine', n: EA.fits[E.main] ? EA.fits[E.main].n : 0, method: 'the same on the engine (seed 7); split-half only (engine seasons are separate leagues)', r2: EA.fits[E.main] ? Number(EA.fits[E.main].r2.toFixed(3)) : null, rows: EA.fits[E.main] ? EA.fits[E.main].beta : [], resid_half: EA.resid.half }] : []),
      ...ys.map((y) => ({ id: 'scatter_ratios_' + y, pop: 'pit' + y, n: M.scat[y].n, method: 'paired per-pitcher ratios of location spread; value = geometric mean, 95% bootstrap interval over pitchers; sd (G-SCAT), rob = IQR/1.349, sx and sz per axis, every = all counts (intent-confounded)', sd: M.scat[y].sd, rob: M.scat[y].rob, sx: M.scat[y].sx, sz: M.scat[y].sz, every: M.scat[y].every, by_type_over_fb: M.scat[y].byType })),
      ...(E ? [{ id: 'scatter_ratios_engine', pop: 'engine', n: E.scat[E.main].n, method: 'the same on the engine (its Command scatter is the same for every pitch type; the ratio shows target variation inside a cell)', sd: E.scat[E.main].sd, rob: E.scat[E.main].rob, every: E.scat[E.main].every }] : []),
      ...ys.filter((y) => M.ff[y]).map((y) => ({ id: 'ff_height_' + y, pop: 'pit' + y, n: M.ff[y].n, method: 'pitchers with 200+ four-seams: mean height (% of the zone from its bottom) on mean induced vertical break (in), alone and with speed (mph); OLS, bootstrap over pitchers', r: M.ff[y].r, ride: M.ff[y].ride, ride_both: M.ff[y].ride_both, velo_both: M.ff[y].velo_both, height: M.ff[y].height })),
    ],
    tables: [
      ...ys.map((y) => ({ id: 'zones_' + y, pop: 'pit' + y, n: M.scat[y].n, cell: 'by class x attack zone: n pitches, share of the class %, swing %, whiff % per swing, xwOBA on contact, runs per 100 pitches (batting side, delta_run_exp), exit speed on contact; _ci: cluster bootstrap over pitchers (2025)', rows: zoneRows(T[y]) })),
      ...(E ? [{ id: 'zones_engine', pop: 'engine', n: E.scat[E.main].n, cell: 'the same on the engine (no xwOBA or run value there)', rows: zoneRows(ET) }] : []),
      { id: 'ff_velo_heart_2025', pop: 'pit2025', n: M.scat['2025'].n, cell: 'four-seamers in the heart and the shadow by speed: swing, whiff, xwOBA on contact, runs per 100 pitches', rows: velo(T['2025']) },
      ...(E ? [{ id: 'ff_velo_heart_engine', pop: 'engine', n: E.scat[E.main].n, cell: 'the same on the engine', rows: velo(ET) }] : []),
      ...['2025', ...(E ? ['engine'] : [])].map((y) => { const t = y === 'engine' ? ET : T[y]; return { id: 'locating_' + y, pop: y === 'engine' ? 'engine' : 'pit2025', n: y === 'engine' ? E.scat[E.main].n : M.scat['2025'].n,
        cell: 'zone % and its adjustments: adj = minus the league\'s rate for the pitch type x count; within = also minus the pitcher\'s own season offset; by count, by the batter\'s chase tercile (' + (y === 'engine' ? 'cuts ' + E.cuts[E.main].cuts.join(' / ') + ' %, n ' + E.cuts[E.main].n : 'cuts ' + M.cuts['2025'].cuts.join(' / ') + ' %, n ' + M.cuts['2025'].n + ' batters') + '), runners, walks earlier in the game',
        count: split(t, 'c', COUNTS), ...Object.fromEntries(SPL.map(([k, ks, nm]) => [nm.split(' ')[0] === 'batter\'s' ? 'chase' : nm.split(' ')[0], split(t, k, ks)])) }; }),
    ],
    targets: [
      ...CLASSES.flatMap((c) => ZONES.map((z) => { const r = zrow(T['2025'], c, z); return { id: 'L2.command.zone_share.' + c + '.' + z, layer: 2, rating: 'Command / locating layer', kind: 'share', stat: CN[c] + ' share in the ' + z + ', %, 2025', pop: 'pit2025', n: r.n, value: r.share, ci: r.share_ci || null }; })),
      ...COUNTS.map((k) => { const r = T['2025']['c|' + k]; return { id: 'L2.locating.zone_by_count.' + k, layer: 2, rating: 'locating layer (CPU.pitch)', kind: 'share', stat: 'zone % at ' + k + ', 2025', pop: 'pit2025', n: r.n, value: r.zone, ci: r.zone_ci || null }; }),
      { id: 'L1.locating.adj_zone_sd', layer: 1, rating: 'locating layer (zone % spread)', kind: 'ladder', stat: 'zone % adjusted for mix and count, pts, 2025 (SD ' + A.raw['2025'].sd_adj + ')', pop: 'q2025', n: A.raw['2025'].n, p: A.raw['2025'].p_adj },
      ...['brk/fb', 'off/fb', 'brk/off'].filter((k) => sc.sd[k]).map((k) => ({ id: 'L1.command.scatter_ratio.' + k.replace('/', '_'), layer: 1, rating: 'Command', kind: 'ratio (upper bound)', stat: 'location spread ' + k + ', strike-intent counts, 2025', pop: 'pit2025', n: sc.sd[k].n, value: sc.sd[k].value, ci: sc.sd[k].ci })),
      ...CLASSES.filter((c) => sc.lvl[c]).map((c) => ({ id: 'L1.command.spread.' + c, layer: 1, rating: 'Command', kind: 'ladder', stat: CN[c] + ' location spread per axis, ft, strike-intent counts, 2025 (scatter + intent; compare commandSd)', pop: 'pit2025', n: sc.lvl[c].n, p: sc.lvl[c].p })),
    ],
    gates: [g1obj, g2obj],
    notes: ['Every estimate carries n: pitchers or pitcher-seasons for ratios, fits and reliabilities; pitches for table cells (swings and balls in play beside them).',
      'Stuff in G-AIM is the packet\'s fallback (fastball speed and whiff % per swing) because X2 runs at the same time; the architect may re-run the stuff term with X2\'s model.',
      'Engine seasons 2027 and 2028 are separate generated leagues (seeds 7 and 8), so engine year-to-year r is not reported.'],
  };
  return { obj, brief: require('./P4text').brief({ obj, M, E, A, EA, sc, g1, g1r, g2, fit, ms, SEED, ZONES, CLASSES, VBINS, TYPES, COUNTS, SPL, CN, f2, f3, ci, o }) };
}
module.exports = { build };
