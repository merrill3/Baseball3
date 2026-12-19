// R2.4c1: shared reads for the steps' summaries (fork.md sections 2-4, 7). Reads out/ and the MLB files; writes nothing.
'use strict';
const fs = require('fs'), path = require('path'), zlib = require('zlib');
const { summarize } = require('./measure');
const OUT = path.join(__dirname, 'out');
const TARGETS = ['gb_pull', 'gb_ctr', 'gb_opp', 'gb_ev_95_105', 'ifh_level', 'ifh_slope', 'hr_la_lt20', 'hr_la_20_25', 'hr_la_25_30', 'hr_la_30_35',
  'hr_la_35p', 'hardfb_pull', 'opp_fb_hr', 'weakfb_hit', 'bloop_hit', 'lg_soft_gb', 'lg_hard_gb', 'lg_liners', 'lg_hard_fb'];
const HELD = ['runs', 'hr', 'k_pct', 'bb_pct', 'doubles', 'triples', 'gidp'];
const READ = ['gb_pull_sp', 'gb_ctr_sp', 'gb_opp_sp', 'gb_ev_lt80', 'gb_ev_80_95', 'gb_ev_105p', 'hr_ld', 'hr_fb', 'hardfb_pull_fa', 'opp_fb_hr_fa',
  'avg', 'obp', 'slg', 'babip', 'pitches_per_pa', 'foul_share', 'errors', 'roe', 'dp', 'earned_share', 'mix_gb', 'mix_ld', 'mix_fb', 'mix_pu',
  'babip_gb', 'babip_ld', 'babip_fb', 'babip_pu', 'obp_same', 'slg_same', 'obp_opp', 'slg_opp', 'mean_la', 'la_sd', 'popups', 'opp100',
  'ifh_dp50', 'seconds', 'lg_gb1b_rate', 'lg_ldhr_rate', 'lg_fbhr_rate', 'lg_ldout_rate'];
const LG = { lg_soft_gb: 'soft grounders (<90 mph, <10 deg)', lg_hard_gb: 'hard grounders (90+, <10)', lg_liners: 'liners (10-25 deg)', lg_hard_fb: 'fly balls 25-50 deg, 95+ mph' };
const LGRATE = { lg_gb1b_rate: 'GB 1B', lg_ldhr_rate: 'LD HR', lg_fbhr_rate: 'FB HR', lg_ldout_rate: 'LD out' };
function ledgerVals(j) {
  const o = {};
  for (const k in LG) { const g = j.groups.find((x) => x.group === LG[k]); o[k] = g ? g.conversion : NaN; }
  for (const k in LGRATE) { const c = (j.classes || []).find((x) => x.class === LGRATE[k] || x.cls === LGRATE[k]); o[k] = c ? (c.rate !== undefined ? c.rate : c.rate_part) : NaN; }
  o.ledger_runs_count = j.runs ? j.runs.eng_count : NaN;
  return o;
}
function speedVals(j) {
  const p = (L) => 100 * j.L[L].ifh / j.L[L].bip;
  return { ifh_level: p(50), ifh_slope: (p(70) - p(30)) / (j.L[70].ft - j.L[30].ft), ifh_dp50: 100 * j.L[50].dp / j.L[50].bip, _ifh: j };
}
const rawOf = (arm, seed) => JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(OUT, 'arms', arm, 's' + seed + '.raw.json.gz'))));
const has = (arm, seed, kind) => fs.existsSync(path.join(OUT, 'arms', arm, kind === 'speed' ? 'speed-s' + seed + '.json' : 's' + seed + '.raw.json.gz'));
// the head's fixed low-tercile cut: pooled 73-75 hitter-seasons (fork.md 2)
function headCut() { const R = { seasons: {} }; for (const s of [73, 74, 75]) Object.assign(R.seasons, rawOf('head', s).seasons); return summarize(R, { boot: 0 }).cut; }
// one arm, one seed: every measure (targets, held, read)
function armSeed(arm, seed, cut) {
  const R = rawOf(arm, seed), S = summarize(R, { cut, boot: 0 }), m = Object.assign({}, S.seasons[S.labels[0]]);
  const L = JSON.parse(fs.readFileSync(path.join(OUT, 'arms', arm, 's' + seed + '.line.json'), 'utf8'));
  m.errors = L.line['league.errors']; m.earned_share = L.line['league.earned_share']; m.seconds = L.line['league.seconds'];
  Object.assign(m, ledgerVals(JSON.parse(fs.readFileSync(path.join(OUT, 'arms', arm, 's' + seed + '.ledger.json'), 'utf8'))));
  if (has(arm, seed, 'speed')) Object.assign(m, speedVals(JSON.parse(fs.readFileSync(path.join(OUT, 'arms', arm, 'speed-s' + seed + '.json'), 'utf8'))));
  return m;
}
const mean = (xs) => xs.reduce((a, b) => a + b, 0) / xs.length;
const sd = (xs) => { const m = mean(xs); return Math.sqrt(xs.reduce((a, b) => a + (b - m) ** 2, 0) / (xs.length - 1)); };
module.exports = { OUT, TARGETS, HELD, READ, LG, LGRATE, ledgerVals, speedVals, rawOf, has, headCut, armSeed, mean, sd };
