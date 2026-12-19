// R2.4c1 (phase2-r24.md 2.1 with 2.2a's fixes): one reader of cache columns for both sides (R1-3). MLB's audit-cache-v2 (by year)
// or one-season engine caches made by run.js (labelled by seed). Reads only.
//   node measure.js [--cuts=FILE] [--json=FILE] CACHE...
// Definitions (fork.md has them with their ids; written before any sweep number):
// - Ball in play (bip): type X, not a bunt, with an exit speed and a launch angle. Its angles: 'sp' = MLB's atan2(hc_x - 125.42,
//   198.27 - hc_y) (where it was fielded or landed), the engine's launch direction (column spray); 'fa' = the fielded point's
//   angle: MLB's hc as above, the engine's from run.js's fielded-*.tsv (the replay's first touch). Toward the pull side: p = sp
//   for stand L, -sp for R. Fair (the % base): bip with |angle| <= 45, on the angle the measure is judged on.
// - gb_dir: grounders (LA < 10) pulled (p > 15) / center / opposite (p < -15), % of fair balls; judged on fa, sp read beside.
// - gb_ev: grounders by exit speed (< 80, 80-95, 95-105, 105+), % of fair balls (fa's fair base).
// - hr_la: home runs a team-game by launch angle (< 20, 20-25, 25-30, 30-35, 35+), label-free; hr_bb (read only): home runs off
//   bb_type line_drive and fly_ball a team-game.
// - hardfb_pull: 95+ mph fly balls (25 <= LA < 50) pulled (p > 15), % of those with an angle (sp: j3b2's measure.js definition;
//   fa beside). opp_fb_hr: fly balls (25 <= LA < 50) to the opposite field (p < -15): HR % (sp; fa beside).
// - weakfb_hit, bloop_hit: the low power tercile's (hitter-seasons with 150+ bip and 300+ PA, cut by EV p90 at --cuts' fixed
//   cut, R1-5; without --cuts, this set's own) weak fly balls (25-50 deg, < 80 mph) and bloops (60-80 mph, 15-35 deg): hit rate.
// - watched: runs (score columns), HR, AVG, OBP, SLG, BABIP, doubles, triples, K %, BB %, GIDP, ROE, double plays, mean LA, LA SD,
//   pop-ups (LA 50+) a team-game, pitches per PA, foul share of pitches, GB / LD / FB / PU mix (LA bands) and each one's BABIP,
//   platoon (same / opposite hand) OBP and SLG, opp100 (j3b2: 25-50 inclusive opposite fly balls, 100+ mph share).
// Bootstrap (R1-6): batter-seasons resampled within each season, 200 draws (seed fixed), SE of the pooled value.
'use strict';
const fs = require('fs'), path = require('path'), zlib = require('zlib');
const cache = require('../cache');
const fin = Number.isFinite;
const KEYS = ('pa ab h d2 d3 hr bb hbp k sf gidp dp roe bip bipH nla la la2 pu fair fairS gP gC gO gPs gCs gOs e1 e2 e3 e4 ' +
  'h0 h1 h2 h3 h4 hLD hFB hfb hfbP hfbF hfbPF opp oppH oppF oppHF oppD opp100 tGB tLD tFB tPU hGB hLD_ hFB_ hPU nGB nLD nFB nPU ' +
  'spa sab sh stb sbb shbp ssf opa oab oh otb obb ohbp osf bl blh wf wfh').split(' ');
const IX = Object.fromEntries(KEYS.map((k, i) => [k, i]));
const TB = { single: 1, double: 2, triple: 3, home_run: 4 };
function readFielded(dir) {
  const m = new Map();
  for (const f of fs.readdirSync(dir).filter((x) => /^fielded-\d+\.tsv$/.test(x))) {
    const lines = fs.readFileSync(path.join(dir, f), 'utf8').split('\n');
    for (let i = 1; i < lines.length; i++) { if (!lines[i]) continue; const [pk, ab, pn, a] = lines[i].split('\t'); m.set(pk + '|' + ab + '|' + pn, a === '' ? null : +a); }
  }
  return m;
}
async function readCache(dir) {
  const man = cache.manifest(dir), engine = man.source === 'engine', has = (c) => man.columns.some((x) => x.name === c);
  const label = {}; if (engine) for (const y in man.seasons) label[y] = 's' + man.seasons[y].seed;
  const FA = engine ? readFielded(dir) : null;
  const COLS = ['game_pk', 'game_date', 'at_bat_number', 'pitch_number', 'batter', 'stand', 'p_throws', 'type', 'bunt', 'events', 'bb_type',
    'launch_speed', 'launch_angle', 'hc_x', 'hc_y', 'foul', 'bat_score', 'post_bat_score'].concat(has('spray') ? ['spray'] : []);
  const S = {}; let noFA = 0;
  await cache.each(dir, (r) => {
    const y = String(r.game_date).slice(0, 4), L = label[y] || y;
    const s = S[L] = S[L] || { games: new Set(), runs: 0, pitches: 0, fouls: 0, B: new Map() };
    s.games.add(r.game_pk); s.pitches++;
    if (r.foul) s.fouls++;
    if (r.events && fin(r.post_bat_score) && fin(r.bat_score)) { /* runs counted per pitch below */ }
    if (fin(r.post_bat_score) && fin(r.bat_score)) s.runs += r.post_bat_score - r.bat_score;
    let b = s.B.get(r.batter); if (!b) s.B.set(r.batter, b = { v: new Float64Array(KEYS.length), ev: [] });
    const v = b.v, ev = r.events;
    if (ev && !/truncated/.test(ev)) {
      const same = r.stand === r.p_throws, P = same ? 's' : 'o';
      v[IX.pa]++; v[IX[P + 'pa']]++;
      const isAB = !/^(walk|intent_walk|hit_by_pitch|sac_fly|sac_bunt|catcher_interf|sac_fly_double_play|sac_bunt_double_play)$/.test(ev);
      if (isAB) { v[IX.ab]++; v[IX[P + 'ab']]++; }
      if (TB[ev]) { v[IX.h]++; v[IX[P + 'h']]++; v[IX[P + 'tb']] += TB[ev]; }
      if (ev === 'double') v[IX.d2]++; if (ev === 'triple') v[IX.d3]++; if (ev === 'home_run') v[IX.hr]++;
      if (ev === 'walk' || ev === 'intent_walk') { v[IX.bb]++; v[IX[P + 'bb']]++; }
      if (ev === 'hit_by_pitch') { v[IX.hbp]++; v[IX[P + 'hbp']]++; }
      if (/^strikeout/.test(ev)) v[IX.k]++;
      if (ev === 'sac_fly' || ev === 'sac_fly_double_play') { v[IX.sf]++; v[IX[P + 'sf']]++; }
      if (ev === 'grounded_into_double_play') v[IX.gidp]++;
      if (/double_play|triple_play/.test(ev)) v[IX.dp]++;
      if (ev === 'field_error') v[IX.roe]++;
    }
    if (r.type !== 'X' || r.bunt || /bunt/.test(ev || '') || !fin(r.launch_speed) || !fin(r.launch_angle)) return;
    const la = r.launch_angle, e = r.launch_speed, hit = !!TB[ev], hr = ev === 'home_run';
    v[IX.nla]++; v[IX.la] += la; v[IX.la2] += la * la; b.ev.push(e);
    if (la >= 50) v[IX.pu]++;
    const t = la < 10 ? 'GB' : la < 25 ? 'LD' : la < 50 ? 'FB' : 'PU';
    v[IX['n' + t]]++; if (!hr) { v[IX['t' + t]]++; if (hit) v[IX['h' + (t === 'LD' ? 'LD_' : t === 'FB' ? 'FB_' : t)]]++; }
    if (!hr) { v[IX.bip]++; if (hit) v[IX.bipH]++; }
    if (hr) { v[IX['h' + (la < 20 ? 0 : la < 25 ? 1 : la < 30 ? 2 : la < 35 ? 3 : 4)]]++; if (r.bb_type === 'line_drive') v[IX.hLD]++; if (r.bb_type === 'fly_ball') v[IX.hFB]++; }
    if (e >= 60 && e < 80 && la >= 15 && la < 35) { v[IX.bl]++; if (hit) v[IX.blh]++; }
    if (la >= 25 && la < 50 && e < 80) { v[IX.wf]++; if (hit) v[IX.wfh]++; }
    const hc = fin(r.hc_x) && fin(r.hc_y) ? Math.atan2(r.hc_x - 125.42, 198.27 - r.hc_y) * 180 / Math.PI : null;
    let sp, fa;
    if (engine) { sp = fin(r.spray) ? r.spray : null; const k = r.game_pk + '|' + r.at_bat_number + '|' + r.pitch_number; if (!FA.has(k)) noFA++; fa = FA.has(k) ? FA.get(k) : null; } else { sp = hc; fa = hc; }
    const pull = (a) => (a === null ? null : r.stand === 'L' ? a : -a);
    const ps = pull(sp), pf = pull(fa);
    if (fa !== null && Math.abs(fa) <= 45) {
      v[IX.fair]++;
      if (la < 10) {
        v[IX[pf > 15 ? 'gP' : pf < -15 ? 'gO' : 'gC']]++;
        v[IX[e < 80 ? 'e1' : e < 95 ? 'e2' : e < 105 ? 'e3' : 'e4']]++;
      }
    }
    if (sp !== null && Math.abs(sp) <= 45) { v[IX.fairS]++; if (la < 10) v[IX[ps > 15 ? 'gPs' : ps < -15 ? 'gOs' : 'gCs']]++; }
    if (la >= 25 && la <= 50 && ps !== null && ps < -15) { v[IX.oppD]++; if (e >= 100) v[IX.opp100]++; }
    if (la >= 25 && la < 50) {
      if (ps !== null) { if (e >= 95) { v[IX.hfb]++; if (ps > 15) v[IX.hfbP]++; } if (ps < -15) { v[IX.opp]++; if (hr) v[IX.oppH]++; } }
      if (pf !== null) { if (e >= 95) { v[IX.hfbF]++; if (pf > 15) v[IX.hfbPF]++; } if (pf < -15) { v[IX.oppF]++; if (hr) v[IX.oppHF]++; } }
    }
  }, { cols: COLS });
  const out = {};
  for (const L in S) {
    const s = S[L], hs = [];
    for (const [id, b] of s.B) {
      const ev = b.ev.sort((x, z) => x - z);
      hs.push({ id, v: Array.from(b.v), ev90: ev.length ? ev[Math.floor(0.9 * (ev.length - 1))] : null });
    }
    out[L] = { games: s.games.size, runs: s.runs, pitches: s.pitches, fouls: s.fouls, hs };
  }
  return { seasons: out, noFA, engine };
}
// measures from summed vectors; tg = team-games; cut = the low tercile's EV p90 cut (null: no tercile reads)
function measures(V, ctx) {
  const g = (k) => V[IX[k]], d = (a, b) => (b ? a / b : NaN), tg = ctx.tg;
  const pct = (a, b) => 100 * d(a, b);
  const perTG = (a) => d(a, g('pa')) * ctx.paTG; // per team-game through PA (fixed PA a team-game)
  const o = {
    gb_pull: pct(g('gP'), g('fair')), gb_ctr: pct(g('gC'), g('fair')), gb_opp: pct(g('gO'), g('fair')),
    gb_pull_sp: pct(g('gPs'), g('fairS')), gb_ctr_sp: pct(g('gCs'), g('fairS')), gb_opp_sp: pct(g('gOs'), g('fairS')),
    gb_ev_lt80: pct(g('e1'), g('fair')), gb_ev_80_95: pct(g('e2'), g('fair')), gb_ev_95_105: pct(g('e3'), g('fair')), gb_ev_105p: pct(g('e4'), g('fair')),
    hr_la_lt20: perTG(g('h0')), hr_la_20_25: perTG(g('h1')), hr_la_25_30: perTG(g('h2')), hr_la_30_35: perTG(g('h3')), hr_la_35p: perTG(g('h4')),
    hr_ld: perTG(g('hLD')), hr_fb: perTG(g('hFB')),
    hardfb_pull: pct(g('hfbP'), g('hfb')), hardfb_pull_fa: pct(g('hfbPF'), g('hfbF')),
    opp_fb_hr: pct(g('oppH'), g('opp')), opp_fb_hr_fa: pct(g('oppHF'), g('oppF')),
    hr: perTG(g('hr')), avg: d(g('h'), g('ab')), obp: d(g('h') + g('bb') + g('hbp'), g('ab') + g('bb') + g('hbp') + g('sf')),
    slg: d(g('h') + g('d2') + 2 * g('d3') + 3 * g('hr'), g('ab')), babip: d(g('bipH'), g('bip')),
    doubles: perTG(g('d2')), triples: perTG(g('d3')), k_pct: pct(g('k'), g('pa')), bb_pct: pct(g('bb'), g('pa')),
    gidp: perTG(g('gidp')), dp: perTG(g('dp')), roe: perTG(g('roe')), mean_la: d(g('la'), g('nla')),
    la_sd: Math.sqrt(d(g('la2'), g('nla')) - d(g('la'), g('nla')) ** 2), popups: perTG(g('pu')),
    mix_gb: pct(g('nGB'), g('nla')), mix_ld: pct(g('nLD'), g('nla')), mix_fb: pct(g('nFB'), g('nla')), mix_pu: pct(g('nPU'), g('nla')),
    babip_gb: d(g('hGB'), g('tGB')), babip_ld: d(g('hLD_'), g('tLD')), babip_fb: d(g('hFB_'), g('tFB')), babip_pu: d(g('hPU'), g('tPU')),
    obp_same: d(g('sh') + g('sbb') + g('shbp'), g('sab') + g('sbb') + g('shbp') + g('ssf')), slg_same: d(g('stb'), g('sab')),
    obp_opp: d(g('oh') + g('obb') + g('ohbp'), g('oab') + g('obb') + g('ohbp') + g('osf')), slg_opp: d(g('otb'), g('oab')),
    opp100: pct(g('opp100'), g('oppD'))
  };
  if (ctx.low) { o.bloop_hit = d(ctx.low.blh, ctx.low.bl); o.weakfb_hit = d(ctx.low.wfh, ctx.low.wf); o.low_n = ctx.low.n; }
  if (ctx.runs !== undefined) { o.runs = ctx.runs / tg; o.pitches_per_pa = d(ctx.pitches, g('pa')); o.foul_share = pct(ctx.fouls, ctx.pitches); }
  return o;
}
const eligible = (h) => h.v[IX.nla] >= 150 && h.v[IX.pa] >= 300;
function lowOf(hs, cut) {
  const L = { bl: 0, blh: 0, wf: 0, wfh: 0, n: 0 };
  for (const h of hs) if (eligible(h) && h.ev90 < cut) { L.bl += h.v[IX.bl]; L.blh += h.v[IX.blh]; L.wf += h.v[IX.wf]; L.wfh += h.v[IX.wfh]; L.n++; }
  return L;
}
function cutOf(hs) { const q = hs.filter(eligible).map((h) => h.ev90).sort((a, b) => a - b); return q[Math.floor(q.length / 3)]; }
// one set of seasons -> { label: measures } and pooled, with bootstrap SEs of the pooled (batter-seasons within season)
function summarize(R, opt) {
  const labels = Object.keys(R.seasons).sort();
  const allHs = labels.flatMap((l) => R.seasons[l].hs);
  const cut = opt.cut !== undefined && opt.cut !== null ? opt.cut : cutOf(allHs);
  const sumV = (hs) => { const v = new Float64Array(KEYS.length); for (const h of hs) for (let i = 0; i < KEYS.length; i++) v[i] += h.v[i]; return v; };
  const ctxOf = (ls, pick) => {
    let games = 0, runs = 0, pitches = 0, fouls = 0, pa = 0; const hs = [];
    for (const l of ls) { const s = R.seasons[l]; games += s.games; runs += s.runs; pitches += s.pitches; fouls += s.fouls; const H = pick ? pick(l) : s.hs; for (const h of H) hs.push(h); for (const h of s.hs) pa += h.v[IX.pa]; }
    return { hs, ctx: { tg: 2 * games, paTG: pa / (2 * games), runs, pitches, fouls, low: lowOf(hs, cut) } };
  };
  const seasons = {};
  for (const l of labels) { const c = ctxOf([l]); seasons[l] = measures(sumV(c.hs), c.ctx); }
  const c = ctxOf(labels), pooled = measures(sumV(c.hs), c.ctx);
  // bootstrap: resample batter-seasons within each season; PA a team-game and the team-games held fixed
  let rs = 12345; const rnd = () => { rs = (rs * 1103515245 + 12345) & 0x7fffffff; return rs / 0x7fffffff; };
  const B = opt.boot === undefined ? 200 : opt.boot, draws = [];
  for (let k = 0; k < B; k++) {
    const pick = (l) => { const H = R.seasons[l].hs, o = []; for (let i = 0; i < H.length; i++) o.push(H[Math.floor(rnd() * H.length)]); return o; };
    const cc = ctxOf(labels, pick); cc.ctx.runs = undefined; draws.push(measures(sumV(cc.hs), cc.ctx));
  }
  const se = {};
  for (const m in pooled) { const xs = draws.map((x) => x[m]).filter(fin); if (xs.length < 2) continue; const mu = xs.reduce((a, b) => a + b, 0) / xs.length; se[m] = Math.sqrt(xs.reduce((a, b) => a + (b - mu) ** 2, 0) / (xs.length - 1)); }
  return { labels, cut, seasons, pooled, se, noFA: R.noFA };
}
async function measureDirs(dirs) {
  const R = { seasons: {}, noFA: 0 };
  for (const d of dirs) { const r = await readCache(d); Object.assign(R.seasons, r.seasons); R.noFA += r.noFA; }
  return R;
}
module.exports = { readCache, measures, summarize, measureDirs, cutOf, KEYS };
if (require.main === module) {
  (async () => {
    const a = process.argv.slice(2), dirs = a.filter((s) => !s.startsWith('--'));
    const opt = (k) => { const x = a.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : null; };
    const R = await measureDirs(dirs);
    const cut = opt('cuts') ? JSON.parse(fs.readFileSync(opt('cuts'), 'utf8')).cut : null;
    const S = summarize(R, { cut, boot: opt('boot') === null ? undefined : +opt('boot') });
    if (opt('json')) fs.writeFileSync(opt('json'), JSON.stringify(S) + '\n');
    else console.log(JSON.stringify(S, null, 1).slice(0, 4000));
  })();
}
