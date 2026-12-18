// The drift guard's logic (R2.3x; docs/overhaul/phase2-r23.md section 2, "The drift guard"), for tools/driftcheck.js and its
// tests. Pure functions on the JSON the tools already write: tools/batladder.js --json, tools/pitchladder.js --json and
// tools/seasontest.js --json (tools/lib/leagueline.js). Reads files only in the CLI.
//
// A run   { tool: 'driftrun', bat: <batladder json>, pitch: <pitchladder json>, seasons: { seed: <seasontest json line> } }
// A base  { tool: 'driftbase', ref_seed, rule, values: { key: { base, band, seeds, row, src, field[, machine] } },
//           verdicts: { 'bat|id': verdict }, text: { 'bat|id': engine text of a row with no numbers } }
// Keys: 'bat|<row id>|<field>', 'pitch|<row id>|<field>', 'season<seed>|<measure id>'. A ladder row's fields come from its
// engine text's shape (p5 / p25 / p50 / p75 / p95 / width for a percentile row, est / lo / hi for an interval, value for a
// single number; v1, v2 ... otherwise) plus n.
//
// The noise band: a multiple of the value's spread across the base seeds, the spread being the range (highest less lowest).
// A value that is the same on every seed gets the floor instead: a share of the base value, or 0.001, whichever is larger.
// Ladder values are compared on the base's reference seed (the ladders' gate seed, 1); the league line seed by seed, each
// against the mean of that seed's base runs. A season's time is the machine's: compare it on the same machine.
// The rule's sizes (R2.3c1 step 0, the architect's review of R2.3x: the reshuffle test flags at most 1% of values):
// R2.3x's 2x the range and a 1% floor flagged 9.2% of values when the same code ran on seeds the base never played (three
// reshuffle runs: ladders on seeds 5, 7 and 9, seasons 4-12). 7x the range and a 4% floor flag 0.79% (0.95%, 0.88% and 0.54%
// run by run), the smallest multiple on half steps, then the smallest whole-percent floor, where the pooled rate and every
// run's rate stay at or under 1% (Claude's default). `node tools/driftcheck.js reshuffle` re-runs the test.
'use strict';

const NUM = /-?\d+(?:\.\d+)?(?:e[-+]?\d+)?/gi;
const SHAPES = {
  '# / # / # / # / #  (width #x)': ['p5', 'p25', 'p50', 'p75', 'p95', 'width'],
  '# / # / # / # / #  (max #)': ['p5', 'p25', 'p50', 'p75', 'p95', 'max'],
  '# / # / # / #  (width #x)': ['t10', 't30', 't70', 't90', 'width'],
  '# [#, #]': ['est', 'lo', 'hi'],
  '#': ['value'],
  '# (#)': ['value', 'paren']
};
const FLOOR_REL = 0.04, FLOOR_ABS = 0.001, BAND_X = 7; // R2.3c1 step 0 (R2.3x had 2 and 0.01)
// The league line on more seeds (R2.3c2 step 0; the architect's review of R2.3c1, state.md 200 ruling 2): a base made with a
// league rule keeps the league line as one value per measure ('league|<id>') with every base seed's value and their SD (the
// sample SD across seeds, repeats of a seed averaged first). A run is compared on the run seeds (1-3, the gates' seeds):
// mode 'mean' compares the mean of the run's seeds with the base's mean on the same seeds, band x * SD * sqrt(2 / seeds);
// mode 'seed' compares seed by seed, band x * SD * sqrt(2). A value the same on every base seed gets the floor (as above).
// LEAGUE holds the sizes the reshuffle test set (R2.3c2 step 0, state.md 201): nine runs of three seasons on seeds 10-36,
// relabelled as seeds 1-3. Mode 'mean': 2x flags 5.5%, 2.5x 1.2%, 3x 0.55% (one run 1.98%), 3.5x 0.22% (every run 0.99% or
// less), the smallest multiple on half steps where the pooled rate and every run's stay at or under 1% (Claude's default, the
// R2.3c1 rule). Mode 'seed' needs 3.5x too (0.29%) and its bands are sqrt(3) wider, so 'mean' (Claude's default). No league
// value was the same on all nine seeds, so the floor wasn't reached. Ladders keep RULE (seed 1, three base seeds).
const LEAGUE = { mode: 'mean', x: 3.5, floorRel: 0.04, floorAbs: 0.001, runSeeds: ['1', '2', '3'] };
const MACHINE = { 'league.seconds': 1 };
// The run ledger (R2.3i; phase2-r23.md 6.2, the final review's finding 2): tools/runledger.js's JSON on the engine cache of
// seasons on the run seeds (1-3, `audit.js engine-cache --seasons=3 --seed=1`) against cache v2. Each part is a value
// 'ledger|<row>|<field>' in runs a team-game: total (innings, running, rate, context, advance, gap, and the contact view's
// count, quality, conversion), roll.<K|BB|GB|LD|FB|PU|other|cut> (rate, context, advance, sum; a roll of one class only its
// sum), class.<outcome class>
// (rate, context, advance) and group.<softGB|hardGB|LD|softFB|hardFB|PU|noEVLA> (count, quality, conversion). The base keeps
// each part's value on every base season (one season a seed, seeds 1-9) and their SD; the band is the league line's rule
// (mode 'mean': x * SD * sqrt(2 / the run seeds), a value the same on every seed gets the floor), and the base value is the
// pooled ledger of the run seeds itself when given (what a run of the same code writes), else the mean of those seeds. A part
// that moves more than LEDGER.cap (0.05 runs a team-game, the final review's rule) is flagged even inside its band, unless
// named. A class (or roll, or group) absent from one file is 0 there: an outcome that never happened adds no runs.
// The sizes (R2.3i, state.md 243; Claude's default, the R2.3c1 rule: the smallest multiple on half steps where the pooled rate
// and every run's stay at or under 1%): nine pooled ledgers of other leagues (seeds 10-36 in threes) relabelled as seeds 1-3
// flag 0.84% at 3x (runs up to 1.90%), 0.28% at 3.5x (one run 1.27%), 0.07% at 4x (every run 0.63% or less), so 4x. With the
// cap on top, 0.84% (two runs over 1%: other leagues' players move whole roll-ups past 0.05). Eight re-rolls of the gate
// seeds' own leagues (the games' dice only, tools/lib/audit/r23i/reroll.js: the noise a packet meets) flag 0.00% at 4x and
// 0.08% with the cap (one value: total.gap, 0.071, the league's runs), every run 0.63% or less. So the cap stays 0.05.
const LEDGER = { x: 4, floorRel: 0.04, floorAbs: 0.001, cap: 0.05, runSeeds: ['1', '2', '3'] };
const ROLL = { strikeouts: 'K', 'walks + HBP': 'BB', 'bunts / other': 'other' };
const GROUP = { 'soft grounders (<90 mph, <10 deg)': 'softGB', 'hard grounders (90+, <10)': 'hardGB', 'liners (10-25 deg)': 'LD',
  'fly balls 25-50 deg, <95 mph': 'softFB', 'fly balls 25-50 deg, 95+ mph': 'hardFB', 'pop-ups (50+ deg)': 'PU', 'no EV/LA': 'noEVLA' };
const slug = (s) => String(s).replace(/[^A-Za-z0-9]+/g, '_').replace(/^_+|_+$/g, '');
const ZERO_FILL = /^(roll|class|group)\./;
// A runledger JSON's parts: { '<row>|<field>': runs a team-game }.
function ledgerParts(L) {
  const out = {}, put = (row, field, v) => { if (Number.isFinite(v)) out[row + '|' + field] = v; };
  put('total', 'innings', L.innings.part); put('total', 'running', L.running.part);
  put('total', 'rate', L.totals.rate); put('total', 'context', L.totals.ctx); put('total', 'advance', L.totals.adv);
  put('total', 'gap', L.runs.eng_re - L.runs.mlb_re);
  let c = 0, q = 0, v = 0;
  for (const g of L.groups || []) { c += g.count; q += g.quality; v += g.conversion; }
  put('total', 'count', c); put('total', 'quality', q); put('total', 'conversion', v);
  // A roll of one class (strikeouts; the runner-out cut-offs) repeats that class's parts: only its sum is kept, so one move
  // isn't counted twice (runledger.js's roll-up, its key for each class).
  const rollOf = (c) => (c === 'K' ? 'strikeouts' : c === 'BB' || c === 'IBB' || c === 'HBP' ? 'walks + HBP' : c === 'bunt' || c === 'other' ? 'bunts / other' : c.split(' ')[0]);
  const inRoll = {};
  for (const r of L.classes || []) inRoll[rollOf(r.cls)] = (inRoll[rollOf(r.cls)] || 0) + 1;
  for (const k in L.rolled || {}) {
    const r = L.rolled[k], row = 'roll.' + (ROLL[k] || slug(k));
    if (inRoll[k] !== 1) { put(row, 'rate', r.rate); put(row, 'context', r.context); put(row, 'advance', r.advance); }
    put(row, 'sum', r.rate + r.context + r.advance);
  }
  for (const r of L.classes || []) { const row = 'class.' + slug(r.cls); put(row, 'rate', r.rate); put(row, 'context', r.context); put(row, 'advance', r.advance); }
  for (const g of L.groups || []) { const row = 'group.' + (GROUP[g.group] || slug(g.group)); put(row, 'count', g.count); put(row, 'quality', g.quality); put(row, 'conversion', g.conversion); }
  return out;
}
// A run's ledger: the parts, the seeds its engine cache played, the MLB years and the engine's team-games (a size check).
function makeLedger(L, seeds) {
  return { seeds: (seeds || LEDGER.runSeeds).map(String), years: L.inputs && L.inputs.years ? L.inputs.years.slice() : null,
    team_games: L.teamGames ? L.teamGames.engine : null, parts: ledgerParts(L) };
}
const ledgerRuleOf = (base) => (base.ledger_rule ? { x: base.ledger_rule.x, floorRel: base.ledger_rule.floor_rel, floorAbs: base.ledger_rule.floor_abs, cap: base.ledger_rule.cap, runSeeds: base.ledger_rule.run_seeds } : null);
function ledgerBand(v, lr) {
  if (!(v.sd > 0)) return Math.max(lr.floorRel * Math.abs(v.base), lr.floorAbs);
  return lr.x * v.sd * Math.sqrt(2 / Math.max(1, lr.runSeeds.length));
}
const ledgerText = (lr, seeds) => 'run ledger on seasons ' + seeds.join(', ') + ' (one a seed): band = ' + lr.x + ' x the SD across them x sqrt(2 / the run seeds), the pooled ledger of seeds ' +
  lr.runSeeds.join(', ') + ' compared; a value the same on every season: max(' + +(lr.floorRel * 100).toFixed(4) + '% of the base, ' + lr.floorAbs + '); any part moving more than ' + lr.cap + ' runs a team-game is flagged unless named';
// A base with its ledger replaced. ledgers: makeLedger() of one season each (any seeds; the run seeds among them);
// ref: makeLedger() of the pooled run seeds (optional; the base value). lr: LEDGER's fields to change.
function withLedger(base, ledgers, ref, lr, note) {
  lr = Object.assign({}, LEDGER, lr || {});
  const out = JSON.parse(JSON.stringify(base));
  for (const k of Object.keys(out.values)) if (out.values[k].src === 'ledger') delete out.values[k];
  const per = {}, years = JSON.stringify(ledgers.length ? ledgers[0].years : null);
  for (const l of ledgers) {
    if (l.seeds.length !== 1) throw new Error('a base ledger is one season (seeds ' + l.seeds.join(',') + ')');
    if (JSON.stringify(l.years) !== years) throw new Error('the base ledgers use different MLB years');
    if (per[l.seeds[0]]) throw new Error('two base ledgers on seed ' + l.seeds[0]);
    per[l.seeds[0]] = l;
  }
  const seeds = Object.keys(per).sort((a, b) => Number(a) - Number(b));
  for (const s of lr.runSeeds) if (!per[s]) throw new Error('the ledger base has no season on run seed ' + s);
  if (ref && (ref.seeds.join(',') !== lr.runSeeds.join(',') || JSON.stringify(ref.years) !== years)) throw new Error('the pooled ledger is not on the run seeds ' + lr.runSeeds.join(',') + ' with the same MLB years');
  const keys = new Set();
  for (const s of seeds) for (const k in per[s].parts) keys.add(k);
  if (ref) for (const k in ref.parts) keys.add(k);
  const get = (l, k) => (l.parts[k] !== undefined ? l.parts[k] : ZERO_FILL.test(k) ? 0 : undefined);
  for (const k of keys) {
    const vals = {};
    for (const s of seeds) { const x = get(per[s], k); if (x !== undefined) vals[s] = x; }
    const xs = Object.values(vals), [row, field] = k.split('|');
    const own = lr.runSeeds.filter((s) => vals[s] !== undefined);
    const b = ref ? get(ref, k) : own.length === lr.runSeeds.length ? meanOf(own.map((s) => vals[s])) : undefined;
    if (b === undefined) continue;
    out.values['ledger|' + k] = { src: 'ledger', row: row, field: field, base: b, sd: sdOf(xs), seeds: vals };
  }
  const tgs = seeds.map((s) => per[s].team_games).filter(Number.isFinite);
  out.seeds.ledger = seeds;
  out.ledger_rule = { x: lr.x, floor_rel: lr.floorRel, floor_abs: lr.floorAbs, cap: lr.cap, run_seeds: lr.runSeeds, years: ledgers[0].years,
    season_team_games: tgs.length ? meanOf(tgs) : null, ref: ref ? 'pooled' : 'mean', text: ledgerText(lr, seeds) };
  if (note !== undefined) out.note = note;
  return out;
}
// The checks a run's ledger makes: [{ key, after, base, band, cap, field }] or { skip: why }.
function ledgerChecks(base, runLedger) {
  const lr = ledgerRuleOf(base);
  if (!runLedger) return { skip: 'the run ledger not in the run' };
  if (runLedger.seeds.join(',') !== lr.runSeeds.join(',')) return { skip: 'the run ledger is on seeds ' + runLedger.seeds.join(',') + ', the base compares ' + lr.runSeeds.join(',') };
  if (JSON.stringify(runLedger.years) !== JSON.stringify(base.ledger_rule.years)) return { skip: 'the run ledger uses MLB years ' + JSON.stringify(runLedger.years) + ', the base ' + JSON.stringify(base.ledger_rule.years) };
  const tg = base.ledger_rule.season_team_games;
  if (tg && Number.isFinite(runLedger.team_games) && Math.abs(runLedger.team_games / (tg * lr.runSeeds.length) - 1) > 0.02) return { skip: 'the run ledger has ' + runLedger.team_games + ' engine team-games, not ' + lr.runSeeds.length + ' seasons\' (about ' + Math.round(tg * lr.runSeeds.length) + ')' };
  const out = [];
  for (const key in base.values) {
    const v = base.values[key];
    if (v.src !== 'ledger') continue;
    const k = key.slice(7), after = runLedger.parts[k] !== undefined ? runLedger.parts[k] : ZERO_FILL.test(k) ? 0 : undefined;
    out.push({ key: key, field: v.field, after: after, base: v.base, band: ledgerBand(v, lr), cap: lr.cap });
  }
  return out;
}

// A ladder row's numbers by name, or null when its engine text has none ("not built").
function fields(row) {
  const s = String(row.engine === undefined || row.engine === null ? '' : row.engine);
  const nums = (s.match(NUM) || []).map(Number);
  const out = {};
  if (nums.length) {
    const names = SHAPES[s.replace(NUM, '#')] || nums.map((_, i) => 'v' + (i + 1));
    nums.forEach((x, i) => { out[names[i]] = x; });
  }
  if (Number.isFinite(row.n)) out.n = row.n;
  return Object.keys(out).length ? out : null;
}

// A run's values: { key: number }, its verdicts { 'src|id': verdict }, and text rows { 'src|id': text }.
function flatten(run) {
  const values = {}, verdicts = {}, text = {}, shape = {};
  for (const src of ['bat', 'pitch']) {
    const lad = run[src];
    if (!lad) continue;
    for (const r of lad.rows || []) {
      if (!r.id) continue;
      const k = src + '|' + r.id;
      if (r.verdict !== undefined) verdicts[k] = r.verdict;
      const f = fields(r);
      const nums = String(r.engine === undefined || r.engine === null ? '' : r.engine).match(NUM);
      if (!nums) text[k] = String(r.engine);
      shape[k] = String(r.engine === undefined || r.engine === null ? '' : r.engine).replace(NUM, '#');
      if (f) for (const name in f) values[k + '|' + name] = f[name];
    }
  }
  for (const seed in run.seasons || {}) {
    const line = run.seasons[seed];
    for (const id in line) if (line[id] !== null && Number.isFinite(line[id])) values['season' + seed + '|' + id] = line[id];
  }
  return { values, verdicts, text, shape };
}

const seedOf = (lad) => String(lad.meta ? lad.meta.seed : lad.seed);

// Builds a run from the tools' JSON: bat and pitch ladders (one each), any number of seasontest files and a run ledger.
function makeRun(bat, pitch, seasons, ledger) {
  const run = { tool: 'driftrun', bat: bat || null, pitch: pitch || null, seasons: {} };
  if (ledger) run.ledger = ledger.parts ? ledger : makeLedger(ledger); // makeLedger() output, or a runledger JSON (the run seeds)
  for (const s of seasons || []) run.seasons[String(s.seed)] = s.line;
  return run;
}

// The band rule: { x, floorRel, floorAbs } (RULE, the default, unless a caller gives another; R2.3c1 step 0 sweeps it).
const RULE = { x: BAND_X, floorRel: FLOOR_REL, floorAbs: FLOOR_ABS };
function band(xs, base, rule) {
  rule = rule || RULE;
  const range = xs.length > 1 ? Math.max.apply(null, xs) - Math.min.apply(null, xs) : 0;
  return range > 0 ? rule.x * range : Math.max(rule.floorRel * Math.abs(base), rule.floorAbs);
}
const sdOf = (xs) => { if (xs.length < 2) return 0; const m = xs.reduce((a, b) => a + b, 0) / xs.length; return Math.sqrt(xs.reduce((a, b) => a + (b - m) * (b - m), 0) / (xs.length - 1)); };
const meanOf = (xs) => xs.reduce((a, b) => a + b, 0) / xs.length;
// A league value's band for a comparison on k run seeds under the league rule lr.
function leagueBand(v, lr, k) {
  const flat = !(v.sd > 0);
  if (flat) return Math.max(lr.floorRel * Math.abs(v.base), lr.floorAbs);
  return lr.x * v.sd * Math.sqrt(2 / (lr.mode === 'seed' ? 1 : Math.max(1, k)));
}
const leagueText = (lr, seeds) => 'league line on seeds ' + seeds.join(', ') + ': band = ' + lr.x + ' x the SD across them x sqrt(2' + (lr.mode === 'seed' ? '' : ' / the run seeds') +
  '), compared ' + (lr.mode === 'seed' ? 'seed by seed' : 'as the mean of the run seeds ' + lr.runSeeds.join(', ')) + '; a value the same on every seed: max(' + +(lr.floorRel * 100).toFixed(4) + '% of the base, ' + lr.floorAbs + ')';
// The league values from seasontest JSONs (any number per seed; repeats averaged): { 'league|id': { src, row, field, base, sd, seeds } }.
function leagueValues(seasons) {
  const per = {};
  for (const s of seasons) for (const id in s.line) {
    if (s.line[id] === null || !Number.isFinite(s.line[id])) continue;
    ((per[id] = per[id] || {})[String(s.seed)] = per[id][String(s.seed)] || []).push(s.line[id]);
  }
  const out = {};
  for (const id in per) {
    const seeds = {};
    for (const sd in per[id]) seeds[sd] = meanOf(per[id][sd]);
    const xs = Object.values(seeds);
    const v = { src: 'league', row: id, field: 'mean', base: meanOf(xs), sd: sdOf(xs), seeds: seeds };
    if (MACHINE[id]) v.machine = true;
    out['league|' + id] = v;
  }
  return out;
}
// A base with its league line replaced: the ladders kept as they are, the league line from these seasons under rule lr
// (R2.3c2 step 0: seasons on seeds 1-9).
function withLeague(base, seasons, lr, note) {
  lr = Object.assign({}, LEAGUE, lr || {});
  const out = JSON.parse(JSON.stringify(base));
  for (const k of Object.keys(out.values)) if (out.values[k].src === 'season' || out.values[k].src === 'league') delete out.values[k];
  Object.assign(out.values, leagueValues(seasons));
  out.seeds.season = Array.from(new Set(seasons.map((s) => String(s.seed)))).sort((a, b) => Number(a) - Number(b));
  for (const s of lr.runSeeds) if (out.seeds.season.indexOf(s) < 0) throw new Error('the league base has no season on run seed ' + s);
  out.league_rule = { mode: lr.mode, x: lr.x, floor_rel: lr.floorRel, floor_abs: lr.floorAbs, run_seeds: lr.runSeeds };
  out.rule = ruleText(Object.assign({}, RULE, { x: out.band_rule.x, floorRel: out.band_rule.floor_rel, floorAbs: out.band_rule.floor_abs }), out.ref_seed).split(';').slice(0, 2).join(';') + '; ladders on seed ' + out.ref_seed + '. ' + leagueText(lr, out.seeds.season);
  if (note !== undefined) out.note = note;
  return out;
}
const leagueRuleOf = (base) => (base.league_rule ? { mode: base.league_rule.mode, x: base.league_rule.x, floorRel: base.league_rule.floor_rel, floorAbs: base.league_rule.floor_abs, runSeeds: base.league_rule.run_seeds } : null);
// The checks a league value makes against a run's seeds: [{ key, after, base, band, field }] (after undefined when missing).
function leagueChecks(v, lr, runVals, runSeeds) {
  const S = runSeeds.filter((s) => v.seeds[s] !== undefined);
  if (!S.length) return [];
  const got = S.map((s) => runVals['season' + s + '|' + v.row]);
  if (lr.mode === 'seed') return S.map((s, i) => ({ key: 'league|' + v.row + '|seed ' + s, field: 'seed ' + s, after: got[i], base: v.seeds[s], band: leagueBand(v, lr, 1) }));
  if (got.some((x) => x === undefined)) return [{ key: 'league|' + v.row, field: 'mean of seeds ' + S.join(','), after: undefined }];
  return [{ key: 'league|' + v.row, field: 'mean of seeds ' + S.join(','), after: meanOf(got), base: meanOf(S.map((s) => v.seeds[s])), band: leagueBand(v, lr, S.length) }];
}
const ruleText = (rule, refSeed) => 'band = ' + rule.x + ' x the range across the base seeds; a value the same on every seed: max(' + +(rule.floorRel * 100).toFixed(4) + '% of the base, ' + rule.floorAbs + '); ladders on seed ' + refSeed + ', the league line seed by seed';

// The base from several runs of today's engine. bats / pitches: ladder JSONs, one per seed; seasons: seasontest JSONs, any
// number per seed (repeats where a run isn't deterministic). refSeed: the seed the ladders' gate runs on.
function makeBase(bats, pitches, seasons, refSeed, note, rule) {
  refSeed = String(refSeed || '1');
  rule = rule || RULE;
  const values = {}, out = { tool: 'driftbase', version: 1, ref_seed: refSeed, note: note || '',
    rule: ruleText(rule, refSeed), band_rule: { x: rule.x, floor_rel: rule.floorRel, floor_abs: rule.floorAbs },
    seeds: {}, values: values, verdicts: {}, text: {}, shape: {}, counts: {} };
  for (const [src, list] of [['bat', bats], ['pitch', pitches]]) {
    if (!list || !list.length) continue;
    const bySeed = {};
    for (const lad of list) bySeed[seedOf(lad)] = flatten({ [src]: lad });
    out.seeds[src] = Object.keys(bySeed).sort();
    const ref = bySeed[refSeed];
    if (!ref) throw new Error(src + ' ladder: no run on the reference seed ' + refSeed);
    Object.assign(out.verdicts, ref.verdicts); Object.assign(out.text, ref.text); Object.assign(out.shape, ref.shape);
    out.counts[src] = counts(ref.verdicts, src);
    for (const key in ref.values) {
      const seeds = {};
      for (const s in bySeed) if (bySeed[s].values[key] !== undefined && bySeed[s].shape[key.split('|').slice(0, 2).join('|')] === ref.shape[key.split('|').slice(0, 2).join('|')]) seeds[s] = bySeed[s].values[key];
      const parts = key.split('|');
      values[key] = { src: src, row: parts[1], field: parts[2], base: ref.values[key], band: band(Object.values(seeds), ref.values[key], rule), seeds: seeds };
    }
  }
  if (seasons && seasons.length) {
    const per = {}; // id -> seed -> [values]
    for (const s of seasons) for (const id in s.line) {
      if (s.line[id] === null || !Number.isFinite(s.line[id])) continue;
      ((per[id] = per[id] || {})[String(s.seed)] = per[id][String(s.seed)] || []).push(s.line[id]);
    }
    out.seeds.season = Array.from(new Set(seasons.map((s) => String(s.seed)))).sort();
    for (const id in per) {
      const all = [].concat.apply([], Object.values(per[id]));
      for (const seed in per[id]) {
        const xs = per[id][seed], m = xs.reduce((a, b) => a + b, 0) / xs.length;
        const v = { src: 'season', row: id, field: 'seed ' + seed, base: m, band: band(all, m, rule), seeds: per[id] };
        if (MACHINE[id]) v.machine = true;
        values['season' + seed + '|' + id] = v;
      }
    }
  }
  return out;
}

function counts(verdicts, src) {
  const c = { pass: 0, miss: 0, nb: 0 };
  for (const k in verdicts) {
    if (k.split('|')[0] !== src) continue;
    const v = verdicts[k];
    if (v === 'pass') c.pass++; else if (v === 'miss') c.miss++; else if (/not built|nb/.test(v)) c.nb++;
  }
  return c;
}

// Is a key named? A name is a row id (a ladder row's id, a league-line id such as league.runs, a ledger row such as roll.GB),
// a ledger part as row.field (roll.GB.rate) or a whole key.
function namedBy(names, key) {
  const parts = key.split('|');
  return names.has(key) || names.has(parts[1]) || names.has(parts.slice(0, 2).join('|')) || (parts[0] === 'ledger' && names.has(parts[1] + '.' + parts[2]));
}

// Compares a run with the base. names: the row ids the packet's report gives under "Moved".
// -> { moves: [{ key, src, row, field, base, after, move, band, x, named, machine }] largest first (by x),
//      missing: [{ key, named }], shape: [{ row, before, after, named }], fresh: [keys], flips: [{ row, before, after }],
//      skipped: [what wasn't compared], counts: { src: { before, after } }, unnamed: count, ok }
// A ledger move inside its band but over the cap has cap: true, and x = the move over the cap.
function compare(base, run, names, opts) {
  names = new Set(names || []);
  opts = opts || {};
  const a = flatten(run), res = { moves: [], missing: [], shape: [], fresh: [], flips: [], skipped: [], counts: {} };
  const srcs = { bat: !!run.bat, pitch: !!run.pitch };
  for (const src of ['bat', 'pitch']) {
    if (!base.seeds[src]) continue;
    if (!srcs[src]) { res.skipped.push(src + ' ladder not in the run'); continue; }
    const s = seedOf(run[src]);
    if (s !== String(base.ref_seed)) { res.skipped.push(src + ' ladder ran on seed ' + s + ', the base compares seed ' + base.ref_seed); srcs[src] = false; continue; }
    res.counts[src] = { before: base.counts[src], after: counts(a.verdicts, src) };
  }
  const seasonSeeds = new Set(Object.keys(run.seasons || {}));
  const lr = leagueRuleOf(base);
  for (const s of (lr ? lr.runSeeds : base.seeds.season || [])) if (!seasonSeeds.has(s)) res.skipped.push('season seed ' + s + ' not in the run');
  const runSeeds = lr ? (base.seeds.season || []).filter((s) => seasonSeeds.has(s)) : [];
  if (base.ledger_rule) {
    const lc = ledgerChecks(base, run.ledger);
    if (lc.skip) res.skipped.push(lc.skip);
    else for (const c of lc) {
      if (c.after === undefined) { res.missing.push({ key: c.key, named: namedBy(names, c.key) }); continue; }
      const move = c.after - c.base, eff = Math.min(c.band, c.cap);
      if (Math.abs(move) > eff) {
        const v = base.values[c.key];
        res.moves.push({ key: c.key, src: 'ledger', row: v.row, field: v.field, base: c.base, after: c.after, move: move, band: c.band, x: Math.abs(move) / eff,
          cap: Math.abs(move) <= c.band, named: namedBy(names, c.key) });
      }
    }
    if (!lc.skip) for (const k in run.ledger.parts) if (base.values['ledger|' + k] === undefined && run.ledger.parts[k] !== 0) res.fresh.push('ledger|' + k);
  }
  // Shapes and verdicts, row by row.
  for (const rk in base.shape) {
    const src = rk.split('|')[0];
    if (!srcs[src]) continue;
    if (a.shape[rk] === undefined) { res.missing.push({ key: rk, named: namedBy(names, rk) }); continue; }
    if (a.shape[rk] !== base.shape[rk]) res.shape.push({ row: rk, before: base.shape[rk], after: a.shape[rk], named: namedBy(names, rk) });
    if (base.verdicts[rk] !== undefined && a.verdicts[rk] !== base.verdicts[rk]) res.flips.push({ row: rk, before: base.verdicts[rk], after: a.verdicts[rk], named: namedBy(names, rk) });
  }
  for (const rk in a.shape) if (base.shape[rk] === undefined && srcs[rk.split('|')[0]]) res.fresh.push(rk);
  for (const key in base.values) {
    const v = base.values[key];
    if (v.src === 'ledger') continue; // above
    if (v.src === 'league') {
      for (const c of leagueChecks(v, lr, a.values, runSeeds)) {
        if (c.after === undefined) { res.missing.push({ key: c.key, named: namedBy(names, c.key) }); continue; }
        const move = c.after - c.base;
        if (Math.abs(move) > c.band) {
          const m = { key: c.key, src: 'league', row: v.row, field: c.field, base: c.base, after: c.after, move: move, band: c.band, x: Math.abs(move) / c.band, named: namedBy(names, c.key) };
          if (v.machine) m.machine = true;
          res.moves.push(m);
        }
      }
      continue;
    }
    if (v.src === 'season') { if (!seasonSeeds.has(key.slice(6, key.indexOf('|')))) continue; } else if (!srcs[v.src]) continue;
    const rk = key.split('|').slice(0, 2).join('|');
    if (v.src !== 'season' && (a.shape[rk] === undefined || a.shape[rk] !== base.shape[rk])) continue; // reported above
    if (a.values[key] === undefined) { res.missing.push({ key: key, named: namedBy(names, key) }); continue; }
    const after = a.values[key], move = after - v.base;
    if (Math.abs(move) > v.band) {
      const m = { key: key, src: v.src, row: v.row, field: v.field, base: v.base, after: after, move: move, band: v.band, x: Math.abs(move) / v.band, named: namedBy(names, key) };
      if (v.machine) m.machine = true;
      res.moves.push(m);
    }
  }
  for (const key in a.values) {
    if (base.values[key] !== undefined) continue;
    const rk = key.split('|').slice(0, 2).join('|');
    if (key.startsWith('season') && lr) { if (seasonSeeds.has(key.slice(6, key.indexOf('|'))) && base.values['league|' + key.slice(key.indexOf('|') + 1)] === undefined) res.fresh.push(key); continue; }
    if (key.startsWith('season') ? seasonSeeds.has(key.slice(6, key.indexOf('|'))) : base.shape[rk] !== undefined && a.shape[rk] === base.shape[rk]) res.fresh.push(key);
  }
  res.moves.sort((p, q) => q.x - p.x);
  res.unnamed = res.moves.filter((m) => !m.named && !(opts.skipTime && m.machine)).length + res.missing.filter((m) => !m.named).length + res.shape.filter((m) => !m.named).length;
  res.ok = res.unnamed === 0 && (opts.partial || res.skipped.length === 0);
  return res;
}

// The base with its bands worked out again under another rule, from the seed values it keeps (no re-run).
// rule.league (optional): the league rule's sizes to use instead of the base's (R2.3c2 step 0 sweeps them); rule.ledger the
// ledger's (x, floorRel, floorAbs, cap; R2.3i).
function rebanded(base, rule) {
  const out = Object.assign({}, base, { values: {}, rule: ruleText(rule, base.ref_seed), band_rule: { x: rule.x, floor_rel: rule.floorRel, floor_abs: rule.floorAbs } });
  if (base.league_rule) {
    const lr = Object.assign(leagueRuleOf(base), rule.league || {});
    out.league_rule = { mode: lr.mode, x: lr.x, floor_rel: lr.floorRel, floor_abs: lr.floorAbs, run_seeds: lr.runSeeds };
  }
  if (base.ledger_rule) {
    const g = Object.assign(ledgerRuleOf(base), rule.ledger || {});
    out.ledger_rule = Object.assign({}, base.ledger_rule, { x: g.x, floor_rel: g.floorRel, floor_abs: g.floorAbs, cap: g.cap });
  }
  for (const key in base.values) {
    if (base.values[key].src === 'league' || base.values[key].src === 'ledger') { out.values[key] = base.values[key]; continue; }
    const v = base.values[key], xs = [].concat.apply([], Object.values(v.seeds).map((x) => (Array.isArray(x) ? x : [x])));
    out.values[key] = Object.assign({}, v, { band: band(xs, v.base, rule) });
  }
  return out;
}

// A run of other seeds relabelled as the base's: its ladders as the reference seed, its seasons in order as the base's season
// seeds (R2.3c1 step 0: the reshuffle test, a change that only re-rolls the dice, is the same code on seeds the base never played).
function relabel(base, run) {
  const out = { tool: 'driftrun', bat: null, pitch: null, seasons: {} };
  for (const src of ['bat', 'pitch']) {
    if (!run[src]) continue;
    const lad = JSON.parse(JSON.stringify(run[src]));
    if (lad.meta) lad.meta.seed = String(base.ref_seed); else lad.seed = String(base.ref_seed);
    out[src] = lad;
  }
  const mine = Object.keys(run.seasons || {}).sort((a, b) => Number(a) - Number(b)), theirs = (base.league_rule ? base.league_rule.run_seeds : base.seeds.season || []).slice();
  mine.forEach((s, i) => { if (i < theirs.length) out.seasons[theirs[i]] = run.seasons[s]; });
  if (run.ledger && base.ledger_rule) out.ledger = Object.assign({}, run.ledger, { seeds: base.ledger_rule.run_seeds.slice() });
  return out;
}

// The reshuffle test: the share of the base's values that runs of other seeds flag under a rule (the season's time left out:
// it is the machine's). A row whose shape changed or that went missing flags every value it holds. -> { flagged, total,
// rate, runs: [{ flagged, total, rate }], kinds: { bat, pitch, season, league, ledger, floor, cap } } (cap: ledger values flagged
// only by the 0.05 cap; its total is the ledger's)
function reshuffle(base, runs, rule) {
  const b = rule ? rebanded(base, rule) : base, res = { flagged: 0, total: 0, runs: [], kinds: {} };
  const kind = (k) => (res.kinds[k] = res.kinds[k] || { flagged: 0, total: 0 });
  for (const run0 of runs) {
    const run = relabel(b, run0), r = compare(b, run, [], { skipTime: true, partial: true }), hit = new Set();
    for (const m of r.moves) if (!m.machine) hit.add(m.key);
    for (const m of r.missing) { hit.add(m.key); for (const k in b.values) if (k === m.key || k.startsWith(m.key + '|')) hit.add(k); }
    for (const m of r.shape) for (const k in b.values) if (k.startsWith(m.row + '|')) hit.add(k);
    const one = { flagged: 0, total: 0 };
    const lr = leagueRuleOf(b), runSeeds = lr ? (b.seeds.season || []).filter((s) => run.seasons[s]) : [], rv = lr ? flatten(run).values : null;
    for (const k in b.values) {
      const v = b.values[k];
      if (v.machine) continue;
      if (v.src === 'ledger') {
        if (!run.ledger) continue;
        const flat = !(v.sd > 0);
        for (const kk of ['ledger', flat ? 'floor' : null]) if (kk) { kind(kk).total++; if (hit.has(k)) kind(kk).flagged++; }
        if (hit.has(k) && r.moves.some((m) => m.key === k && m.cap)) kind('cap').flagged++;
        one.total++; if (hit.has(k)) one.flagged++;
        continue;
      }
      if (v.src === 'league') {
        const flat = !(v.sd > 0);
        for (const c of leagueChecks(v, lr, rv, runSeeds)) {
          for (const kk of ['league', flat ? 'floor' : null]) if (kk) { kind(kk).total++; if (hit.has(c.key)) kind(kk).flagged++; }
          one.total++; if (hit.has(c.key)) one.flagged++;
        }
        continue;
      }
      if (v.src === 'season' ? !run.seasons[k.slice(6, k.indexOf('|'))] : !run[v.src]) continue;
      const xs = [].concat.apply([], Object.values(v.seeds).map((x) => (Array.isArray(x) ? x : [x])));
      const flat = Math.max.apply(null, xs) === Math.min.apply(null, xs);
      for (const kk of [v.src, flat ? 'floor' : null]) if (kk) { kind(kk).total++; if (hit.has(k)) kind(kk).flagged++; }
      one.total++; if (hit.has(k)) one.flagged++;
    }
    one.rate = one.total ? one.flagged / one.total : 0;
    res.runs.push(one); res.flagged += one.flagged; res.total += one.total;
  }
  res.rate = res.total ? res.flagged / res.total : 0;
  if (res.kinds.cap) res.kinds.cap.total = res.kinds.ledger.total;
  for (const k in res.kinds) res.kinds[k].rate = res.kinds[k].total ? res.kinds[k].flagged / res.kinds[k].total : 0;
  return res;
}

const fmt = (x) => (Number.isFinite(x) ? (Math.abs(x) >= 100 ? x.toFixed(1) : Math.abs(x) >= 1 ? x.toFixed(3) : x.toPrecision(3)) : String(x));

function text(res, base, opts) {
  opts = opts || {};
  const L = [];
  L.push('Drift check against the base (' + (base.note || base.rule) + ')');
  for (const src in res.counts) {
    const c = res.counts[src];
    L.push('  ' + src + ' ladder: before ' + c.before.pass + ' / ' + c.before.miss + ' / ' + c.before.nb + ', after ' + c.after.pass + ' / ' + c.after.miss + ' / ' + c.after.nb + ' (pass / miss / not built)');
  }
  if (base.ledger_rule) L.push('  ' + base.ledger_rule.text);
  for (const s of res.skipped) L.push('  NOT COMPARED: ' + s);
  L.push('');
  L.push(res.moves.length + ' value(s) moved past their noise band' + (res.moves.length ? ', largest first (x = the move over its band):' : '.'));
  for (const m of res.moves) {
    L.push('  ' + (m.named ? 'named   ' : 'UNNAMED ') + (m.x.toFixed(1) + 'x').padStart(7) + '  ' + m.src + ' ' + m.row + ' ' + m.field + ': ' + fmt(m.base) + ' -> ' + fmt(m.after) +
      ' (' + (m.move >= 0 ? '+' : '') + fmt(m.move) + ', band ' + fmt(m.band) + ')' + (m.cap ? '  [inside its band, over the ' + base.ledger_rule.cap + ' runs cap]' : '') + (m.machine ? '  [the machine\'s time: compare on the same machine' + (opts.skipTime ? '; not counted (--skip-time)' : '') + ']' : ''));
  }
  if (res.missing.length) { L.push(''); L.push('Missing in the run (' + res.missing.length + '):'); for (const m of res.missing) L.push('  ' + (m.named ? 'named   ' : 'UNNAMED ') + m.key); }
  if (res.shape.length) { L.push(''); L.push('Rows whose shape changed (' + res.shape.length + '):'); for (const m of res.shape) L.push('  ' + (m.named ? 'named   ' : 'UNNAMED ') + m.row + ': "' + m.before + '" -> "' + m.after + '"'); }
  if (res.flips.length) { L.push(''); L.push('Verdicts that changed (' + res.flips.length + '; each pass -> miss needs a line in the report):'); for (const f of res.flips) L.push('  ' + f.row + ': ' + f.before + ' -> ' + f.after + (f.named ? ' (named)' : '')); }
  if (res.fresh.length) { L.push(''); L.push('New in the run, not in the base (' + res.fresh.length + '; not checked): ' + res.fresh.slice(0, 20).join(', ') + (res.fresh.length > 20 ? ' ...' : '')); }
  L.push('');
  L.push(res.ok ? 'no unnamed drift' : res.unnamed ? res.unnamed + ' unnamed move(s): explain each in the report or report it as a miss' : 'incomplete: run every source the base holds (or pass --partial)');
  return L.join('\n');
}

module.exports = { fields, flatten, makeRun, makeBase, compare, text, band, rebanded, relabel, reshuffle, leagueValues, withLeague, leagueBand,
  ledgerParts, makeLedger, withLedger, ledgerBand, RULE, LEAGUE, LEDGER, BAND_X, FLOOR_REL, FLOOR_ABS };
