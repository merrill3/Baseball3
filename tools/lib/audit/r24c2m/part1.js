// R2.4c2m part 1 (fork.md 4): variance components of the swing ceiling C = 1.23 bat + 0.23 release, both sides.
//   node part1.js MLB_CACHE ENGINE_DIR... -> out/part1.json, out/part1.md      (reads only)
'use strict';
const fs = require('fs'), path = require('path');
const cache = require('../cache');
const fin = Number.isFinite;
const OUT = path.join(__dirname, 'out');
const CONTACT = { foul: 1, hit_into_play: 1, foul_tip: 1 };
const NBOOT = 200;
function rng(seed) { let s = seed; return () => { s = (s * 1103515245 + 12345) & 0x7fffffff; return s / 0x7fffffff; }; }

// --- reader: one record per swing with a bat speed (bunts out), per hitter-season; coverage by description and year
async function read(dirs) {
  const hs = new Map(), cov = {};
  for (const dir of dirs) {
    const man = cache.manifest(dir), eng = man.source === 'engine', label = {};
    if (eng) for (const y in man.seasons) label[y] = 's' + man.seasons[y].seed;
    await cache.each(dir, (r) => {
      const y = String(r.game_date).slice(0, 4), lab = label[y] || y;
      const isBunt = r.bunt || /bunt/.test(r.events || '') || /bunt/.test(r.description || '');
      if (r.swing && !isBunt) {
        const k = lab + '|' + r.description, c = cov[k] = cov[k] || [0, 0]; c[0]++; if (fin(r.bat_speed)) c[1]++;
      }
      if (!r.swing || isBunt || !fin(r.bat_speed)) return;
      const key = lab + '|' + r.batter; let h = hs.get(key);
      if (!h) hs.set(key, h = { lab, sw: [] });
      const bip = r.type === 'X' && fin(r.launch_speed) && fin(r.launch_angle) && fin(r.release_speed);
      // [bat, ev, contact(0/1), bip(0/1), rel, pitch type]
      h.sw.push([r.bat_speed, fin(r.launch_speed) ? r.launch_speed : NaN, CONTACT[r.description] || r.type === 'X' ? 1 : 0, bip ? 1 : 0, bip ? r.release_speed : NaN, r.pitch_type]);
    }, { cols: ['game_date', 'batter', 'type', 'bunt', 'events', 'description', 'launch_speed', 'launch_angle', 'bat_speed', 'release_speed', 'pitch_type', 'swing'] });
  }
  return { hs: [...hs.values()], cov };
}
const cutOf = (sw) => { const q = sw.map((x) => x[0]).sort((a, b) => a - b); return q[Math.floor(0.1 * (q.length - 1))]; };
const compOK = (x, cut) => x[0] >= cut || (x[0] >= 60 && x[1] >= 90);

// --- per hitter-season sufficient statistics
// set stats: n, s1, s2 (bat). P also: sr, sr2, sbr (release), and counts of C bins
const CB = (c) => (c >= 115 ? 3 : c >= 110 ? 2 : c >= 105 ? 1 : 0);
function stats(h, cf) {
  const sw = h.sw, cut = cutOf(sw);
  const z = () => ({ n: 0, s1: 0, s2: 0 });
  const o = { lab: h.lab, nTracked: sw.length, All: z(), S: z(), K: z(), P: z(), sr: 0, sr2: 0, sbr: 0, cb: [0, 0, 0, 0], cf: cf ? cf.map(() => [0, 0, 0, 0]) : null, cfn: 0 };
  for (const x of sw) {
    const b = x[0];
    o.All.n++; o.All.s1 += b; o.All.s2 += b * b;
    if (!compOK(x, cut)) continue;
    o.S.n++; o.S.s1 += b; o.S.s2 += b * b;
    if (x[2]) { o.K.n++; o.K.s1 += b; o.K.s2 += b * b; }
    if (x[3]) {
      o.P.n++; o.P.s1 += b; o.P.s2 += b * b; o.sr += x[4]; o.sr2 += x[4] * x[4]; o.sbr += b * x[4];
      o.cb[CB(1.23 * b + 0.23 * x[4])]++;
    }
  }
  if (cf) { // counterfactual C' on P balls: bat' = G + sb (m_S - G) + sw (b - m_S)
    const mS = o.S.s1 / o.S.n;
    for (const x of sw) if (x[3] && compOK(x, cut)) cf.forEach((c, i) => { const b2 = c.G + c.sb * (mS - c.G) + c.sw * (x[0] - mS); o.cf[i][CB(1.23 * b2 + 0.23 * x[4])]++; });
  }
  return o;
}
function sum(list, f) { let t = 0; for (const h of list) t += f(h); return t; }
// components from hitter-season stats (n-weighted): between = sum S^2/n /N - m^2 ; within = s2/N - sum S^2/n /N
function comp(list, set) {
  const N = sum(list, (h) => h[set].n), S1 = sum(list, (h) => h[set].s1), S2 = sum(list, (h) => h[set].s2);
  const SB = sum(list, (h) => (h[set].n ? h[set].s1 * h[set].s1 / h[set].n : 0)), m = S1 / N;
  const between = SB / N - m * m, within = S2 / N - SB / N;
  return { N, mean: m, between, within, total: between + within, sampling: within / (N / list.length) };
}
function resultOf(list) {
  const o = {}; for (const s of ['All', 'S', 'K', 'P']) o[s] = comp(list, s);
  const N = o.P.N, mb = o.P.mean, sr = sum(list, (h) => h.sr) / N, sr2 = sum(list, (h) => h.sr2) / N, sbr = sum(list, (h) => h.sbr) / N;
  const varRel = sr2 - sr * sr, cov = sbr - mb * sr;
  o.pitch = { relMean: sr, relVar: varRel, cov, partRel: 0.23 * 0.23 * varRel, partCov: 2 * 1.23 * 0.23 * cov };
  o.varC = 1.23 * 1.23 * o.P.total + o.pitch.partRel + o.pitch.partCov;
  o.meanC = 1.23 * mb + 0.23 * sr;
  const tot = [0, 0, 0, 0]; for (const h of list) h.cb.forEach((c, i) => { tot[i] += c; });
  o.cShare = tot.map((c) => 100 * c / N);
  if (list[0] && list[0].cf) o.cf = list[0].cf.map((_, i) => { const t = [0, 0, 0, 0]; for (const h of list) h.cf[i].forEach((c, j) => { t[j] += c; }); return t.map((c) => 100 * c / N); });
  o.hitters = list.length;
  return o;
}
function boot(list, rnd, fn) {
  const by = {}; list.forEach((h) => { (by[h.lab] = by[h.lab] || []).push(h); });
  const out = [];
  for (let b = 0; b < NBOOT; b++) { const rs = []; for (const l in by) for (let k = 0; k < by[l].length; k++) rs.push(by[l][Math.floor(rnd() * by[l].length)]); out.push(fn(rs)); }
  return out;
}
const sd = (a) => { const m = a.reduce((x, y) => x + y, 0) / a.length; return Math.sqrt(a.reduce((x, y) => x + (y - m) ** 2, 0) / (a.length - 1)); };

// --- contact rate by bat speed: absolute (2 mph) and within hitter (b - m_S of the hitter-season, 2 mph); competitive swings
function rates(hsList) {
  const A = {}, W = {};
  for (const h of hsList) {
    const sw = h.sw, cut = cutOf(sw), keep = sw.filter((x) => compOK(x, cut)); if (!keep.length) continue;
    const m = keep.reduce((a, x) => a + x[0], 0) / keep.length;
    for (const x of keep) {
      const a = Math.max(56, Math.min(86, Math.floor(x[0] / 2) * 2)), w = Math.max(-12, Math.min(10, Math.floor((x[0] - m) / 2) * 2));
      for (const [T, k] of [[A, a], [W, w]]) { const c = T[k] = T[k] || [0, 0, 0]; c[0]++; c[1] += x[2]; c[2] += x[3]; }
    }
  }
  return { abs: A, within: W };
}

(async () => {
  const [mlbDir, ...engDirs] = process.argv.slice(2);
  const sides = {};
  for (const [name, dirs] of [['MLB', [mlbDir]], ['engine', engDirs]]) {
    const R = await read(dirs);
    const ok = R.hs.filter((h) => h.sw.length >= 300);
    sides[name] = { R, ok };
    console.log(name, 'hitter-seasons', R.hs.length, '>=300 swings', ok.length);
  }
  // counterfactual scales, from the point estimates on S (between and within SD)
  const pre = {}; for (const n of ['MLB', 'engine']) pre[n] = resultOf(sides[n].ok.map((h) => stats(h, null)));
  const cfs = [
    { name: 'between-hitter SD to MLB\'s', G: pre.engine.S.mean, sb: Math.sqrt(pre.MLB.S.between / pre.engine.S.between), sw: 1 },
    { name: 'within-hitter SD to MLB\'s (an upper bound)', G: pre.engine.S.mean, sb: 1, sw: Math.sqrt(pre.MLB.S.within / pre.engine.S.within) },
    { name: 'both', G: pre.engine.S.mean, sb: Math.sqrt(pre.MLB.S.between / pre.engine.S.between), sw: Math.sqrt(pre.MLB.S.within / pre.engine.S.within) }
  ];
  const res = { cfs, coverage: {}, rates: {}, sides: {}, cutNote: {} };
  const lists = {};
  for (const n of ['MLB', 'engine']) {
    lists[n] = sides[n].ok.map((h) => stats(h, n === 'engine' ? cfs : null));
    res.sides[n] = resultOf(lists[n]);
    res.rates[n] = rates(sides[n].ok);
    res.coverage[n] = sides[n].R.cov;
    // within-hitter SD without the competitive cut (all tracked swings), and the sample of hitter-seasons
    res.sides[n].noCut = comp(lists[n], 'All');
    res.sides[n].hitterSeasonsAll = sides[n].R.hs.length;
  }
  // gap components and bootstrap
  const gap = (rm, re) => {
    const g = 1.23 * 1.23;
    const aBetween = g * (rm.S.between - re.S.between), bWithin = g * (rm.S.within - re.S.within);
    const dP = g * (rm.P.total - re.P.total), dS = g * (rm.S.total - re.S.total), cSel = dP - dS;
    const dPitch = (rm.pitch.partRel + rm.pitch.partCov) - (re.pitch.partRel + re.pitch.partCov);
    return { dVar: rm.varC - re.varC, aBetween, bWithin, cSel, dPitch, sumParts: aBetween + bWithin + cSel + dPitch };
  };
  res.gap = gap(res.sides.MLB, res.sides.engine);
  const r1 = rng(7301), r2 = rng(7302);
  const bm = boot(lists.MLB, r1, resultOf), be = boot(lists.engine, r2, resultOf);
  const gs = bm.map((x, i) => gap(x, be[i]));
  res.gapSE = {}; for (const k of Object.keys(res.gap)) res.gapSE[k] = sd(gs.map((g) => g[k]));
  res.shareA = res.gap.aBetween / res.gap.dVar; res.shareASE = sd(gs.map((g) => g.aBetween / g.dVar));
  res.seBetweenSD = {}; for (const [n, b] of [['MLB', bm], ['engine', be]]) res.seBetweenSD[n] = { S_between_sd_se: sd(b.map((x) => Math.sqrt(x.S.between))), S_within_sd_se: sd(b.map((x) => Math.sqrt(x.S.within))), cShare_se: [0, 1, 2, 3].map((j) => sd(b.map((x) => x.cShare[j]))) };
  fs.mkdirSync(OUT, { recursive: true });
  fs.writeFileSync(path.join(OUT, 'part1.json'), JSON.stringify(res, null, 1) + '\n');
  console.log(JSON.stringify({ gap: res.gap, gapSE: res.gapSE, shareA: res.shareA, shareASE: res.shareASE }, null, 1));
})();
