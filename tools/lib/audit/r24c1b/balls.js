// R2.4c1b: the new measures (fork.md 4.1, 5.1, 6.1), one reader for both sides: MLB's audit-cache-v2 (by year) or one-season engine
// caches made by run.js (labelled by seed; with its balls-*.tsv.gz side file). Reads only.
//   node balls.js [--json=FILE] [--boot=N] CACHE...
// Per batter-season it keeps one count vector (layout V below) and its swings (competitive filter, fork.md 4.1), so the MLB bands
// can be bootstrapped by batter-season (200 draws) like c1's.
// Definitions: ball in play = type X, not a bunt, with EV and LA. Angle: MLB atan2(hc_x - 125.42, 198.27 - hc_y); the engine's
// fielded angle (the side file's fa). Pull side: p = angle for stand L, -angle for R; pulled p > 15, opposite p < -15; fair |angle| <= 45.
'use strict';
const fs = require('fs'), path = require('path'), zlib = require('zlib');
const cache = require('../cache');
const fin = Number.isFinite;

// --- the layout ---
const EVB = [50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115]; // 15 bins: <50, 50-55, ..., 110-115, 115+
const evBin = (e) => { let i = 0; while (i < EVB.length && e >= EVB[i]) i++; return i; };
const LAG = (la) => (la < 10 ? 0 : la < 25 ? 1 : la < 50 ? 2 : 3);
const GBB = [55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110]; // 13 grounder bins: <55, 55-60, ..., 105-110, 110+
const gbBin = (e) => { let i = 0; while (i < GBB.length && e >= GBB[i]) i++; return i; };
const LDB = [80, 90, 95, 100, 105, 110]; // 7 liner bins: <80, 80-90, 90-95, 95-100, 100-105, 105-110, 110+
const ldBin = (e) => { let i = 0; while (i < LDB.length && e >= LDB[i]) i++; return i; };
const TER = [80, 95, 105, 110]; // tercile EV bins: <80, 80-95, 95-105, 105-110, 110+
const terBin = (e) => { let i = 0; while (i < TER.length && e >= TER[i]) i++; return i; };
const DB = 30, ND = 16; // distance bins of 30 ft, 0..480
const PT = ['FF', 'SI', 'FC', 'SL', 'ST', 'SV', 'CU', 'KC', 'CH', 'FS'];
const CATS = ['over', 'inf', 'front', 'behind', 'at', 'other']; // engine-only liner categories (fork.md 6.1)
const INF = { P: 1, C: 1, '1B': 1, '2B': 1, '3B': 1, SS: 1 }, OFP = { LF: 1, CF: 1, RF: 1 };

const L = [];
const add = (name, n) => { const o = L.length; for (let i = 0; i < n; i++) L.push(name + (n > 1 ? '_' + i : '')); return o; };
const O = {
  bip: add('bip', 1), evsum: add('evsum', 1), hard: add('hard', 1), barrel: add('barrel', 1),
  evh: add('evh', 60), e95: add('e95', 1), e110: add('e110', 1),
  gbFair: add('gbFair', 1), gbP: add('gbP', 13), gbC: add('gbC', 13), gbO: add('gbO', 13),
  glP: add('glP', 3), glC: add('glC', 3), glO: add('glO', 3),
  ldN: add('ldN', 21), ldH: add('ldH', 21), ldAllN: add('ldAllN', 1), ldAllH: add('ldAllH', 1),
  dN: add('dN', ND), dH: add('dH', ND),
  ptN: add('ptN', PT.length), ptS: add('ptS', PT.length),
  // contacts (fouls in) for squared-up %: n, squared
  sqN: add('sqN', 1), sqY: add('sqY', 1), fN: add('fN', 1), fS: add('fS', 1), f95: add('f95', 1),
  // engine-only: liner hits by category per cell (21 x 6), and the head-count of liners by category (6), mis
  catH: add('catH', 21 * CATS.length), catN: add('catN', CATS.length), misN: add('misN', 1), misS: add('misS', 1), mis30: add('mis30', 1),
  pa: add('pa', 1)
};
const NV = L.length;
const HITS = { single: 1, double: 1, triple: 1 };
function barrel(e, la) {
  if (e < 98) return false;
  const x = Math.min(e, 116) - 98;
  return la >= Math.max(8, 26 - x) && la <= Math.min(50, 30 + x * 20 / 18);
}

function readSide(dir) {
  const m = new Map();
  for (const f of fs.readdirSync(dir).filter((x) => /^balls-\d+\.tsv\.gz$/.test(x))) {
    const lines = zlib.gunzipSync(fs.readFileSync(path.join(dir, f))).toString().split('\n');
    const h = lines[0].split('\t');
    for (let i = 1; i < lines.length; i++) {
      if (!lines[i]) continue; const v = lines[i].split('\t'), o = {};
      for (let j = 3; j < h.length; j++) o[h[j]] = v[j];
      m.set(v[0] + '|' + v[1] + '|' + v[2], o);
    }
  }
  return m;
}

async function readCache(dir) {
  const man = cache.manifest(dir), engine = man.source === 'engine';
  const label = {}; if (engine) for (const y in man.seasons) label[y] = 's' + man.seasons[y].seed;
  const SIDE = engine ? readSide(dir) : null;
  const COLS = ['game_pk', 'game_date', 'at_bat_number', 'pitch_number', 'batter', 'stand', 'type', 'bunt', 'events', 'description',
    'launch_speed', 'launch_angle', 'hc_x', 'hc_y', 'hit_distance_sc', 'bat_speed', 'release_speed', 'pitch_type', 'swing'];
  const S = {}; let noSide = 0;
  await cache.each(dir, (r) => {
    const y = String(r.game_date).slice(0, 4), lab = label[y] || y;
    const s = S[lab] = S[lab] || { B: new Map() };
    let b = s.B.get(r.batter); if (!b) s.B.set(r.batter, b = { v: new Float64Array(NV), sw: [], maxEv: 0 });
    const v = b.v, ev = r.events;
    if (ev && !/truncated/.test(ev)) v[O.pa]++;
    const isBunt = r.bunt || /bunt/.test(ev || '');
    // swings with a bat speed (the competitive filter is applied at summary time)
    if (r.swing && fin(r.bat_speed) && !isBunt) b.sw.push([r.bat_speed, r.type === 'X' && fin(r.launch_speed) ? r.launch_speed : NaN, r.type === 'X' && fin(r.launch_speed) && fin(r.launch_angle) ? r.launch_angle : NaN]);
    // contacts for squared-up and fouls' exit speeds
    if (!isBunt && fin(r.launch_speed) && fin(r.bat_speed) && fin(r.release_speed) && (r.type === 'X' || r.description === 'foul')) {
      v[O.sqN]++; if (r.launch_speed >= 0.8 * (1.23 * r.bat_speed + 0.23 * r.release_speed)) v[O.sqY]++;
    }
    if (!isBunt && r.description === 'foul' && fin(r.launch_speed)) { v[O.fN]++; v[O.fS] += r.launch_speed; if (r.launch_speed >= 95) v[O.f95]++; }
    if (r.type !== 'X' || isBunt || !fin(r.launch_speed) || !fin(r.launch_angle)) return;
    const e = r.launch_speed, la = r.launch_angle, hr = ev === 'home_run', hit = !!HITS[ev];
    v[O.bip]++; v[O.evsum] += e; if (e >= 95) v[O.hard]++; if (barrel(e, la)) v[O.barrel]++;
    if (e > b.maxEv) b.maxEv = e;
    v[O.evh + LAG(la) * 15 + evBin(e)]++;
    if (e >= 95 && e < 105) v[O.e95]++; if (e >= 110) v[O.e110]++;
    const pi = PT.indexOf(r.pitch_type); if (pi >= 0) { v[O.ptN + pi]++; v[O.ptS + pi] += e; }
    let ang, side = null;
    if (engine) {
      side = SIDE.get(r.game_pk + '|' + r.at_bat_number + '|' + r.pitch_number); if (!side) { noSide++; return; }
      ang = side.fa === '' ? null : +side.fa;
      if (side.mis !== '' && side.mis !== undefined) { v[O.misN]++; v[O.misS] += +side.mis; if (+side.mis >= 0.3) v[O.mis30]++; }
    } else ang = fin(r.hc_x) && fin(r.hc_y) ? Math.atan2(r.hc_x - 125.42, 198.27 - r.hc_y) * 180 / Math.PI : null;
    const p = ang === null ? null : r.stand === 'L' ? ang : -ang, dir = p === null ? -1 : p > 15 ? 0 : p < -15 ? 2 : 1;
    const fair = ang !== null && Math.abs(ang) <= 45;
    if (la < 10 && fair) {
      v[O.gbFair]++; const gb = gbBin(e);
      v[(dir === 0 ? O.gbP : dir === 1 ? O.gbC : O.gbO) + gb]++;
      const gl = la < -10 ? 0 : la < 0 ? 1 : 2; v[(dir === 0 ? O.glP : dir === 1 ? O.glC : O.glO) + gl]++;
    }
    if (la >= 10 && la < 25 && !hr) {
      v[O.ldAllN]++; if (hit) v[O.ldAllH]++;
      const dist = engine ? (side.land === '' ? NaN : +side.land) : r.hit_distance_sc;
      if (fin(dist)) { const di = Math.min(ND - 1, Math.max(0, Math.floor(dist / DB))); v[O.dN + di]++; if (hit) v[O.dH + di]++; }
      if (fair) {
        const c = ldBin(e) * 3 + dir; v[O.ldN + c]++; if (hit) v[O.ldH + c]++;
        if (engine) {
          // the engine-only category (fork.md 6.1/6.2, amendment 1): over the infield (8.3-9.8 ft, above BALL.reach, crossing the middle infielders'
          // depth, no infield touch), infield touch, outfield in front / behind / at (5 ft), else other
          let k = 5;
          const fl = side.fl, hm = side.hmid === '' ? NaN : +side.hmid, dd = +side.dist, st = side.start === '' ? NaN : +side.start;
          if (INF[fl]) k = 1; else if (fin(hm) && hm > 8.3 && hm <= 9.8) k = 0; else if (OFP[fl] && fin(dd) && fin(st)) k = dd < st - 5 ? 2 : dd > st + 5 ? 3 : 4;
          v[O.catN + k]++; if (hit) v[O.catH + c * CATS.length + k]++;
        }
      }
    }
  }, { cols: COLS });
  const out = {};
  for (const lab in S) {
    const hs = [];
    for (const [id, b] of S[lab].B) hs.push({ id, v: Array.from(b.v), sw: b.sw, maxEv: b.maxEv });
    out[lab] = { hs };
  }
  return { seasons: out, noSide, engine };
}

// --- the competitive swings (fork.md 4.1): a batter-season's top 90 % by bat speed, plus every swing >= 60 mph with contact >= 90 mph
function competitive(sw) {
  if (!sw.length) return [];
  const q = sw.map((x) => x[0]).sort((a, b) => a - b), cut = q[Math.floor(0.1 * (q.length - 1))];
  return sw.filter((x) => x[0] >= cut || (x[0] >= 60 && x[1] >= 90));
}
// one set of batter-seasons -> the measures; ter = MLB's tercile cut points on hitter-season mean bat speed
function measures(hs, ter) {
  const V = new Float64Array(NV); for (const h of hs) for (let i = 0; i < NV; i++) V[i] += h.v[i];
  const g = (k, i) => V[O[k] + (i || 0)], d = (a, b) => (b ? a / b : NaN), pct = (a, b) => 100 * d(a, b);
  const bip = g('bip');
  const m = { bip, ev_mean: d(g('evsum'), bip), hard_pct: pct(g('hard'), bip), barrel_pct: pct(g('barrel'), bip),
    ev_95_105: pct(g('e95'), bip), ev_110p: pct(g('e110'), bip), sq_pct: pct(g('sqY'), g('sqN')),
    foul_ev: d(g('fS'), g('fN')), foul_95: pct(g('f95'), g('fN')), babip_ld_all: d(g('ldAllH'), g('ldAllN')),
    mis_mean: d(g('misS'), g('misN')), mis30: pct(g('mis30'), g('misN')) };
  m.evh = []; for (let i = 0; i < 60; i++) m.evh.push(pct(g('evh', i), bip));
  m.gbP = [], m.gbC = [], m.gbO = [], m.gbN = [];
  for (let i = 0; i < 13; i++) { const n = g('gbP', i) + g('gbC', i) + g('gbO', i); m.gbN.push(n); m.gbP.push(pct(g('gbP', i), n)); m.gbC.push(pct(g('gbC', i), n)); m.gbO.push(pct(g('gbO', i), n)); }
  m.glP = [], m.glC = [], m.glO = [];
  for (let i = 0; i < 3; i++) { const n = g('glP', i) + g('glC', i) + g('glO', i); m.glP.push(pct(g('glP', i), n)); m.glC.push(pct(g('glC', i), n)); m.glO.push(pct(g('glO', i), n)); }
  m.ldN = [], m.ldR = [], m.ldH = [];
  for (let i = 0; i < 21; i++) { m.ldN.push(g('ldN', i)); m.ldH.push(g('ldH', i)); m.ldR.push(d(g('ldH', i), g('ldN', i))); }
  m.dN = [], m.dR = []; for (let i = 0; i < ND; i++) { m.dN.push(g('dN', i)); m.dR.push(d(g('dH', i), g('dN', i))); }
  m.pt = {}; PT.forEach((t, i) => { if (g('ptN', i)) m.pt[t] = d(g('ptS', i), g('ptN', i)); });
  m.catN = []; for (let k = 0; k < CATS.length; k++) m.catN.push(g('catN', k));
  m.catH = []; for (let c = 0; c < 21; c++) { const r = []; for (let k = 0; k < CATS.length; k++) r.push(g('catH', c * CATS.length + k)); m.catH.push(r); }
  // max EV a hitter-season (300+ PA), mean
  const mx = hs.filter((h) => h.v[O.pa] >= 300 && h.maxEv > 0).map((h) => h.maxEv);
  m.maxev_mean = mx.length ? mx.reduce((a, b) => a + b, 0) / mx.length : NaN;
  // swings: competitive; hitter-season means (100+); terciles; the swing-level table
  const means = [], tbl = {}, tr = [0, 1, 2].map(() => ({ n: 0, b: [0, 0, 0, 0, 0] }));
  let fast = 0, nsw = 0;
  for (const h of hs) {
    const c = h.comp || (h.comp = competitive(h.sw)); nsw += c.length; for (const x of c) if (x[0] >= 75) fast++;
    for (const x of c) if (fin(x[1])) { const k = Math.floor(x[0] / 2) * 2; const t = tbl[k] = tbl[k] || { n: 0, s: 0, e95: 0, e110: 0 }; t.n++; t.s += x[1]; if (x[1] >= 95 && x[1] < 105) t.e95++; if (x[1] >= 110) t.e110++; }
    if (c.length >= 100) {
      const mu = c.reduce((a, x) => a + x[0], 0) / c.length; means.push(mu);
      if (ter) { const ti = mu < ter[0] ? 0 : mu < ter[1] ? 1 : 2; for (const x of c) if (fin(x[1])) { tr[ti].n++; tr[ti].b[terBin(x[1])]++; } }
    }
  }
  m.fast75 = pct(fast, nsw); m.hitterMeans = means;
  m.swingTable = Object.keys(tbl).map(Number).sort((a, b) => a - b).map((k) => ({ bat: k, n: tbl[k].n, ev: tbl[k].s / tbl[k].n, e95: 100 * tbl[k].e95 / tbl[k].n, e110: 100 * tbl[k].e110 / tbl[k].n }));
  m.terciles = tr.map((t) => ({ n: t.n, sh: t.b.map((x) => (t.n ? 100 * x / t.n : NaN)) }));
  return m;
}
function terCuts(hs) {
  const q = []; for (const h of hs) { const c = h.comp || (h.comp = competitive(h.sw)); if (c.length >= 100) q.push(c.reduce((a, x) => a + x[0], 0) / c.length); }
  q.sort((a, b) => a - b); return [q[Math.floor(q.length / 3)], q[Math.floor(2 * q.length / 3)]];
}
// flatten the scalar and array measures into named values (for SEs, bands, paired differences)
function flat(m) {
  const o = {};
  for (const k of ['ev_mean', 'hard_pct', 'barrel_pct', 'ev_95_105', 'ev_110p', 'sq_pct', 'foul_ev', 'foul_95', 'babip_ld_all', 'mis_mean', 'mis30', 'maxev_mean', 'fast75']) o[k] = m[k];
  m.evh.forEach((x, i) => { o['evh_' + i] = x; });
  m.gbP.forEach((x, i) => { o['gbP_' + i] = x; o['gbO_' + i] = m.gbO[i]; o['gbC_' + i] = m.gbC[i]; });
  m.glP.forEach((x, i) => { o['glP_' + i] = x; o['glO_' + i] = m.glO[i]; o['glC_' + i] = m.glC[i]; });
  m.ldR.forEach((x, i) => { o['ldR_' + i] = x; });
  m.dR.forEach((x, i) => { o['dR_' + i] = x; });
  for (const t in m.pt) o['pt_' + t] = m.pt[t];
  m.terciles.forEach((t, i) => t.sh.forEach((x, j) => { o['ter' + i + '_' + j] = x; }));
  return o;
}
function summarize(R, opt) {
  const labels = Object.keys(R.seasons).sort(), all = labels.flatMap((l) => R.seasons[l].hs);
  const ter = opt.ter || terCuts(all);
  const seasons = {}; for (const l of labels) seasons[l] = measures(R.seasons[l].hs, ter);
  const pooled = measures(all, ter);
  const se = {};
  const B = opt.boot || 0;
  if (B) {
    let rs = 12345; const rnd = () => { rs = (rs * 1103515245 + 12345) & 0x7fffffff; return rs / 0x7fffffff; };
    const draws = [];
    for (let k = 0; k < B; k++) {
      const hs = []; for (const l of labels) { const H = R.seasons[l].hs; for (let i = 0; i < H.length; i++) hs.push(H[Math.floor(rnd() * H.length)]); }
      draws.push(flat(measures(hs, ter)));
    }
    for (const key in draws[0]) { const xs = draws.map((x) => x[key]).filter(fin); if (xs.length < 2) continue; const mu = xs.reduce((a, b) => a + b, 0) / xs.length; se[key] = Math.sqrt(xs.reduce((a, b) => a + (b - mu) ** 2, 0) / (xs.length - 1)); }
  }
  for (const l of labels) delete seasons[l].hitterMeans; delete pooled.hitterMeans;
  return { labels, ter, seasons, pooled, se };
}
async function measureDirs(dirs) {
  const R = { seasons: {}, noSide: 0 };
  for (const d of dirs) { const r = await readCache(d); Object.assign(R.seasons, r.seasons); R.noSide += r.noSide; }
  return R;
}
// a compact per-arm-seed record (no swings, no batter vectors): what batch.js keeps
async function compact(dir, ter) {
  const R = await readCache(dir); const lab = Object.keys(R.seasons)[0];
  const m = measures(R.seasons[lab].hs, ter); delete m.hitterMeans;
  return { label: lab, noSide: R.noSide, m };
}
module.exports = { readCache, measures, summarize, measureDirs, compact, flat, competitive, terCuts, EVB, GBB, LDB, CATS, PT, O };
if (require.main === module) {
  (async () => {
    const a = process.argv.slice(2), dirs = a.filter((s) => !s.startsWith('--'));
    const opt = (k) => { const x = a.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : null; };
    const R = await measureDirs(dirs);
    const S = summarize(R, { boot: opt('boot') === null ? 0 : +opt('boot'), ter: opt('ter') ? JSON.parse(opt('ter')) : null });
    if (opt('json')) fs.writeFileSync(opt('json'), JSON.stringify(S) + '\n'); else console.log(JSON.stringify(S.pooled).slice(0, 3000));
    console.error('noSide', R.noSide);
  })();
}
