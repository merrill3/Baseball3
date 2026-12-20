// R2.4c2 step 1 (fork.md 3-8): the decomposition on both sides, H1, H2, MLB's conditional order, the counterfactual reach check and
// the fork's answer. MLB's side (cache v2) is computed and written first (out/step1-mlb.json: the conditional order, written before
// any engine file is read, fork.md 6); then the head on 73-75 (c2's runner caches with their parts side files).
//   node step1.js MLB_CACHE ENGINE_DIR...  -> out/step1-mlb.json, out/step1.json, out/step1.md, out/fork1.md
'use strict';
const fs = require('fs'), path = require('path');
const E = require('./ev');
const OUT = path.join(__dirname, 'out');
const C1B = path.join(__dirname, '..', 'r24c1b', 'out');
const fin = Number.isFinite;
const TYPES = ['FF', 'SI', 'FC', 'SL', 'CU', 'CH', 'FS'], TI = TYPES.map((t) => E.PT.indexOf(t));
const WB = Array.from({ length: 13 }, (_, i) => 60 + 2 * i); // 2 mph bat bins 60-86 (fork.md 3)
const bb = (bat) => Math.floor(bat / 2) * 2;
const wbIx = (bat) => { const k = (bb(bat) - 60) / 2; return k >= 0 && k < 13 ? k : -1; };
const PAIRS = [['FF', 'CH'], ['FF', 'FS'], ['FF', 'CU'], ['SI', 'CH'], ['SI', 'FS'], ['SI', 'CU']];
const TERMS = ['ceil', 'offLoc', 'offU', 'bar', 'time', 'loc', 'depth', 'noise'];
const NBOOT = 200;
const ceilMLB = (bat, rel) => 1.23 * bat + 0.23 * rel;
const r2 = (x, d = 2) => (fin(x) ? +x.toFixed(d) : null);

// --- the bootstrap: multiplicities per batter-season, resampled within each label (season or seed) ---
function bootWeights(D, rnd) {
  const byLab = {}; D.bs.forEach((b, i) => { (byLab[b.label] = byLab[b.label] || []).push(i); });
  const w = new Float64Array(D.bs.length);
  for (const l in byLab) { const ix = byLab[l]; for (let k = 0; k < ix.length; k++) w[ix[Math.floor(rnd() * ix.length)]]++; }
  return w;
}
function rng(seed) { let s = seed; return () => { s = (s * 1103515245 + 12345) & 0x7fffffff; return s / 0x7fffffff; }; }
const ones = (D) => new Float64Array(D.bs.length).fill(1);

// --- the statistics one pass gives (weights per batter-season; ceilOf(i) the side's ceiling for the tail) ---
function core(D, w, ceilOf) {
  const c = D.cols, n = D.n;
  // per type x bat bin: n, sum EV, sum log eff, sum eff; per type x bat bin: S for eff ~ rel; per bat bin: S for EV ~ rel (all, squared-up)
  const T = TYPES.map(() => WB.map(() => ({ n: 0, ev: 0, le: 0, ef: 0, sx: 0, sy: 0, sxx: 0, sxy: 0 })));
  const R = WB.map(() => ({ a: [0, 0, 0, 0, 0], q: [0, 0, 0, 0, 0] })); // n, sx, sy, sxx, sxy
  let tn = 0, t95 = 0, all = 0;
  for (let i = 0; i < n; i++) {
    const ww = w[c.s[i]]; if (!ww || !c.comp[i]) continue;
    const bat = c.bat[i], rel = c.rel[i]; if (!fin(bat) || !fin(rel)) continue;
    const ev = c.ev[i], C = ceilMLB(bat, rel), eff = ev / C;
    const ce = ceilOf(i); if (fin(ce)) { tn += ww; if (ev / ce >= 0.95) t95 += ww; }
    all += ww;
    const k = wbIx(bat); if (k < 0) continue;
    const add = (S, x, y) => { S[0] += ww; S[1] += ww * x; S[2] += ww * y; S[3] += ww * x * x; S[4] += ww * x * y; };
    add(R[k].a, rel, ev); if (ev >= 0.8 * C) add(R[k].q, rel, ev);
    const ti = TI.indexOf(c.pt[i]); if (ti < 0) continue;
    const t = T[ti][k]; t.n += ww; t.ev += ww * ev; t.le += ww * Math.log(eff); t.ef += ww * eff;
    t.sx += ww * rel; t.sy += ww * eff; t.sxx += ww * rel * rel; t.sxy += ww * rel * eff;
  }
  return { T, R, tail95: 100 * t95 / tn, tailN: tn, all };
}
function wbWeights(Tm) { // MLB's pooled share of competitive balls in play by bat bin (all types in R)
  const tot = Tm.R.reduce((s, r) => s + r.a[0], 0); return Tm.R.map((r) => r.a[0] / tot);
}
function stdOf(T, ti, f, W) { // direct standardization over bins with n >= 30
  let s = 0, ws = 0; for (let k = 0; k < 13; k++) { const t = T[ti][k]; if (t.n >= 30) { s += W[k] * f(t); ws += W[k]; } } return ws ? s / ws : NaN;
}
function slopeWithin(cells) { let sxy = 0, sxx = 0; for (const S of cells) { if (S[0] < 2) continue; sxy += S[4] - S[1] * S[2] / S[0]; sxx += S[3] - S[1] * S[1] / S[0]; } return sxy / sxx; }
function derived(K, W) {
  const o = { stdEV: {}, stdLE: {}, stdEff: {}, tail95: K.tail95 };
  TYPES.forEach((t, ti) => { o.stdEV[t] = stdOf(K.T, ti, (x) => x.ev / x.n, W); o.stdLE[t] = stdOf(K.T, ti, (x) => x.le / x.n, W); o.stdEff[t] = stdOf(K.T, ti, (x) => x.ef / x.n, W); });
  o.pairs = {}; for (const [a, b] of PAIRS) o.pairs[a + '-' + b] = o.stdEV[a] - o.stdEV[b];
  o.dLE = o.stdLE.FF - o.stdLE.CH; o.dEff = o.stdEff.FF - o.stdEff.CH;
  o.slopeEV = slopeWithin(K.R.map((r) => r.a)); o.slopeEVsq = slopeWithin(K.R.map((r) => r.q));
  const cellsE = []; K.T.forEach((row) => row.forEach((t) => cellsE.push([t.n, t.sx, t.sy, t.sxx, t.sxy]))); o.slopeEff = slopeWithin(cellsE);
  o.slopeEffType = {}; TYPES.forEach((t, ti) => { o.slopeEffType[t] = slopeWithin(K.T[ti].map((x) => [x.n, x.sx, x.sy, x.sxx, x.sxy])); });
  return o;
}
function withSE(D, ceilOf, W, seed) {
  const K = core(D, ones(D), ceilOf), pt = derived(K, W), rnd = rng(seed), draws = [];
  for (let b = 0; b < NBOOT; b++) draws.push(derived(core(D, bootWeights(D, rnd), ceilOf), W));
  const se = (get) => { const xs = draws.map(get).filter(fin); const m = xs.reduce((a, x) => a + x, 0) / xs.length; return Math.sqrt(xs.reduce((a, x) => a + (x - m) ** 2, 0) / (xs.length - 1)); };
  const S = { tail95: se((d) => d.tail95), dLE: se((d) => d.dLE), dEff: se((d) => d.dEff), slopeEV: se((d) => d.slopeEV), slopeEVsq: se((d) => d.slopeEVsq), slopeEff: se((d) => d.slopeEff), stdEV: {}, pairs: {} };
  TYPES.forEach((t) => { S.stdEV[t] = se((d) => d.stdEV[t]); });
  for (const p in pt.pairs) S.pairs[p] = se((d) => d.pairs[p]);
  return { K, pt, se: S };
}
// T1 (bat x release mean EV, n >= 30) and T3 (p99, max by bat bin), T4's extras
function tables(D, ceilOf) {
  const c = D.cols, t1 = {}, t1q = {}, byBat = {}, over = { n110: 0, above: 0 }, ratios = [];
  for (let i = 0; i < D.n; i++) {
    if (!c.comp[i]) continue; const bat = c.bat[i], rel = c.rel[i]; if (!fin(bat) || !fin(rel)) continue;
    const ev = c.ev[i], C = ceilMLB(bat, rel), key = bb(bat) + '|' + bb(rel);
    (t1[key] = t1[key] || [0, 0]); t1[key][0]++; t1[key][1] += ev;
    if (ev >= 0.8 * C) { (t1q[key] = t1q[key] || [0, 0]); t1q[key][0]++; t1q[key][1] += ev; }
    (byBat[bb(bat)] = byBat[bb(bat)] || []).push(ev);
    const ce = ceilOf(i); if (fin(ce)) { ratios.push(ev / ce); if (ev >= 110) { over.n110++; if (ev > ce) over.above++; } }
  }
  const fmt = (m) => Object.fromEntries(Object.entries(m).filter(([, v]) => v[0] >= 30).map(([k, v]) => [k, [v[0], r2(v[1] / v[0])]]));
  const q = (xs, p) => xs[Math.min(xs.length - 1, Math.floor(p * (xs.length - 1)))];
  const t3 = Object.keys(byBat).map(Number).sort((a, b) => a - b).map((k) => { const xs = byBat[k].sort((a, b) => a - b); return { bat: k, n: xs.length, mean: r2(xs.reduce((a, x) => a + x, 0) / xs.length), p99: xs.length >= 100 ? r2(q(xs, 0.99), 1) : null, max: r2(xs[xs.length - 1], 1) }; });
  ratios.sort((a, b) => a - b);
  return { t1: fmt(t1), t1sq: fmt(t1q), t3, t4: { share110above: 100 * over.above / over.n110, n110: over.n110, p99: q(ratios, 0.99), p999: q(ratios, 0.999) } };
}

(async () => {
  const [mlbDir, ...engDirs] = process.argv.slice(2);
  fs.mkdirSync(OUT, { recursive: true });
  const t0 = Date.now();
  // ===== MLB first (fork.md 6) =====
  const M = await E.read([mlbDir]);
  const mc = M.cols, mCeil = (i) => ceilMLB(mc.bat[i], mc.rel[i]);
  const K0 = core(M, ones(M), mCeil), W = wbWeights(K0);
  const MS = withSE(M, mCeil, W, 777);
  const mOrder = TYPES.slice().sort((a, b) => MS.pt.stdEV[b] - MS.pt.stdEV[a]);
  const judged = {}; for (const p in MS.pt.pairs) judged[p] = { mlb: MS.pt.pairs[p], se: MS.se.pairs[p], judged: Math.abs(MS.pt.pairs[p]) > 2 * MS.se.pairs[p], sign: Math.sign(MS.pt.pairs[p]) };
  // by season, beside
  const seasons = {}; for (const lab of [...new Set(M.bs.map((b) => b.label))]) { const w = new Float64Array(M.bs.length); M.bs.forEach((b, i) => { if (b.label === lab) w[i] = 1; }); const d = derived(core(M, w, mCeil), W); seasons[lab] = { stdEV: d.stdEV, dEff: d.dEff, slopeEV: d.slopeEV, tail95: d.tail95 }; }
  const mlbOut = { written: new Date().toISOString(), n: M.n, comp: M.cols.comp.reduce((a, x) => a + x, 0), W: WB.map((b, k) => [b, r2(W[k], 4)]), pt: MS.pt, se: MS.se, order: mOrder, criterion3: judged, seasons, tables: tables(M, mCeil) };
  fs.writeFileSync(path.join(OUT, 'step1-mlb.json'), JSON.stringify(mlbOut, null, 1) + '\n');
  console.log('MLB written', ((Date.now() - t0) / 1000).toFixed(0) + 's', 'order', mOrder.join(' > '), JSON.stringify(judged));
  // ===== the engine (the head on 73-75) =====
  const H = await E.read(engDirs);
  const hc = H.cols;
  if (H.noPart) throw new Error('balls with no parts: ' + H.noPart);
  const hTop = (i) => hc.top[i], hC = (i) => ceilMLB(hc.bat[i], hc.rel[i]);
  const HS = withSE(H, hTop, W, 778);
  const HC = core(H, ones(H), hC); // the engine's EV / C tail, beside
  // H1 (a): noise-free 110+ share over all balls in play; ev_95_105 beside
  let nf110 = 0, nf95 = 0, a110 = 0, a95 = 0;
  for (let i = 0; i < H.n; i++) { const g0 = hc.ev[i] - hc.nEv[i]; if (g0 >= 110) nf110++; if (g0 >= 95 && g0 < 105) nf95++; if (hc.ev[i] >= 110) a110++; if (hc.ev[i] >= 95 && hc.ev[i] < 105) a95++; }
  const H1 = { a: { nf110: 100 * nf110 / H.n, nf95: 100 * nf95 / H.n, head110: 100 * a110 / H.n, head95: 100 * a95 / H.n, band: [1.37, 1.83] } };
  H1.a.holds = H1.a.nf110 >= 1.37 && H1.a.nf110 <= 1.83;
  H1.b = { engine: HS.pt.tail95, engineSE: HS.se.tail95, mlb: MS.pt.tail95, mlbSE: MS.se.tail95, engineEVoverC: HC.tail95 };
  H1.b.diff = H1.b.engine - H1.b.mlb; H1.b.seDiff = Math.sqrt(H1.b.engineSE ** 2 + H1.b.mlbSE ** 2); H1.b.holds = H1.b.diff > 2 * H1.b.seDiff;
  H1.holds = H1.a.holds || H1.b.holds;
  // H2: the attribution (fork.md 5)
  const termOf = (i) => { const G0 = hc.top[i] * hc.fOff[i] * hc.fBar[i] * hc.fTime[i] * hc.fLoc[i] * hc.dLoss[i]; return [Math.log(hc.top[i] / hC(i)), Math.log(hc.fOff[i] / hc.fOff0[i]), Math.log(hc.fOff0[i]), Math.log(hc.fBar[i]), Math.log(hc.fTime[i]), Math.log(hc.fLoc[i]), Math.log(hc.dLoss[i]), Math.log(hc.ev[i] / G0)]; };
  const A = TYPES.map(() => WB.map(() => ({ n: 0, s: new Float64Array(8) }))), U = TYPES.map(() => ({ n: 0, s: new Float64Array(8) }));
  for (let i = 0; i < H.n; i++) {
    if (!hc.comp[i]) continue; const ti = TI.indexOf(hc.pt[i]); if (ti < 0) continue;
    const tr = termOf(i); U[ti].n++; for (let j = 0; j < 8; j++) U[ti].s[j] += tr[j];
    const k = wbIx(hc.bat[i]); if (k < 0) continue; A[ti][k].n++; for (let j = 0; j < 8; j++) A[ti][k].s[j] += tr[j];
  }
  const stdTerm = (ti, j) => { let s = 0, ws = 0; for (let k = 0; k < 13; k++) { const a = A[ti][k]; if (a.n >= 30) { s += W[k] * a.s[j] / a.n; ws += W[k]; } } return s / ws; };
  const attrib = (ta, tb) => {
    const ia = TYPES.indexOf(ta), ib = TYPES.indexOf(tb);
    const d = TERMS.map((_, j) => stdTerm(ia, j) - stdTerm(ib, j)), un = TERMS.map((_, j) => U[ia].s[j] / U[ia].n - U[ib].s[j] / U[ib].n);
    const tot = d.reduce((a, x) => a + x, 0), utot = un.reduce((a, x) => a + x, 0);
    return { terms: Object.fromEntries(TERMS.map((t, j) => [t, d[j]])), total: tot, unstd: utot, selection: utot - tot };
  };
  const FFCH = attrib('FF', 'CH');
  const G = MS.pt.dLE - FFCH.total;
  const shares = Object.fromEntries(TERMS.map((t) => [t, G > 0 ? -FFCH.terms[t] / G : NaN]));
  const dom = TERMS.slice().sort((a, b) => (shares[b] || -1e9) - (shares[a] || -1e9))[0];
  const H2 = { mlbDLE: MS.pt.dLE, mlbDLEse: MS.se.dLE, engDLE: FFCH.total, engDLEse: HS.se.dLE, G, attribution: FFCH, shares, dominant: dom, domShare: shares[dom] };
  H2.holds = G > 0 && shares[dom] >= 0.5;
  H2.eligible = ['time', 'bar', 'depth'].indexOf(dom) >= 0;
  H2.beside = {}; for (const t of ['SI', 'FC', 'SL', 'CU', 'FS']) H2.beside[t + '-CH'] = attrib(t, 'CH');
  for (const t of ['SI', 'FC', 'SL', 'CU', 'CH', 'FS']) H2.beside['FF-' + t] = attrib('FF', t);
  // ===== the reach check (fork.md 7) on all balls in play =====
  const head = JSON.parse(fs.readFileSync(path.join(C1B, 'head.json'), 'utf8')), cellsA = head.cells.A;
  const EVB = [50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115];
  const evBin = (e) => { let i = 0; while (i < EVB.length && e >= EVB[i]) i++; return i; };
  const lag = (la) => (la < 10 ? 0 : la < 25 ? 1 : la < 50 ? 2 : 3);
  const barrel = (e, la) => { if (e < 98) return false; const x = Math.min(e, 116) - 98; return la >= Math.max(8, 26 - x) && la <= Math.min(50, 30 + x * 20 / 18); };
  // M2's ratios r_{t,b}: MLB's mean eff / the engine's, per type and merged bat bins (n >= 200 both sides, merged toward 72 mph)
  const ratio = {};
  TYPES.forEach((t, ti) => {
    const m = MS.K.T[ti], h = HS.K.T[ti];
    let groups = WB.map((b, k) => ({ ks: [k], mn: m[k].n, ms: m[k].ef, hn: h[k].n, hs: h[k].ef }));
    const merge = (i, j) => { const a = groups[i], b = groups[j]; groups[j] = { ks: a.ks.concat(b.ks), mn: a.mn + b.mn, ms: a.ms + b.ms, hn: a.hn + b.hn, hs: a.hs + b.hs }; groups.splice(i, 1); };
    const ok = (g) => g.mn >= 200 && g.hn >= 200;
    let i = 0; while (i < groups.length - 1 && WB[groups[i].ks[0]] < 72) { if (!ok(groups[i])) merge(i, i + 1); else i++; }
    let j = groups.length - 1; while (j > 0 && WB[groups[j].ks[groups[j].ks.length - 1]] >= 72) { if (!ok(groups[j])) { const a = groups[j], b = groups[j - 1]; groups[j - 1] = { ks: b.ks.concat(a.ks), mn: a.mn + b.mn, ms: a.ms + b.ms, hn: a.hn + b.hn, hs: a.hs + b.hs }; groups.splice(j, 1); j--; } else j--; }
    const r = new Float64Array(13); for (const g of groups) for (const k of g.ks) r[k] = (g.ms / g.mn) / (g.hs / g.hn);
    ratio[t] = Array.from(r);
  });
  const rOf = (i) => { const ti = TI.indexOf(hc.pt[i]); if (ti < 0) return 1; let k = (bb(hc.bat[i]) - 60) / 2; k = Math.max(0, Math.min(12, k)); return ratio[TYPES[ti]][k]; };
  const rr = new Float64Array(H.n); for (let i = 0; i < H.n; i++) rr[i] = rOf(i);
  const MLBMAX = 111.19349397590354, B95 = 28.5;
  function point(lam, c) {
    const evh = new Float64Array(60), mx = new Float64Array(H.n ? H.bs.length : 0);
    let e95 = 0, e110 = 0, hard = 0, bar = 0, gb95 = 0;
    const T = TYPES.map(() => WB.map(() => ({ n: 0, ev: 0 })));
    for (let i = 0; i < H.n; i++) {
      let e = hc.ev[i] * (1 + lam * (rr[i] - 1)); if (c !== null && e > c) e = c + 0.5 * (e - c);
      const la = hc.la[i]; evh[lag(la) * 15 + evBin(e)]++;
      if (e >= 95 && e < 105) { e95++; if (la < 10) gb95++; } if (e >= 110) e110++; if (e >= 95) hard++; if (barrel(e, la)) bar++;
      const s = hc.s[i]; if (e > mx[s]) mx[s] = e;
      if (hc.comp[i]) { const ti = TI.indexOf(hc.pt[i]), k = wbIx(hc.bat[i]); if (ti >= 0 && k >= 0) { T[ti][k].n++; T[ti][k].ev += e; } }
    }
    let ms = 0, mk = 0; H.bs.forEach((b, i) => { if (b.pa >= 300 && mx[i] > 0) { ms += mx[i]; mk++; } });
    const n = H.n, sh = (x) => 100 * x / n;
    let RA = 0; for (const cl of cellsA) { const k = +cl.id.split('_')[1]; RA += ((sh(evh[k]) - cl.centre) / cl.w) ** 2; }
    const stdEV = {}; TYPES.forEach((t, ti) => { stdEV[t] = stdOf(T, ti, (x) => x.ev / x.n, W); });
    const o = { lam, c, ev_95_105: sh(e95), ev_110p: sh(e110), maxev_mean: ms / mk, R_A: RA, hard_pct: sh(hard), barrel_pct: sh(bar), gb95_allbip: sh(gb95), stdEV, ffch: stdEV.FF - stdEV.CH };
    o.inBand110 = o.ev_110p >= 1.37 && o.ev_110p <= 1.83; o.maxOK = Math.abs(o.maxev_mean - MLBMAX) <= 2; o.reaches = o.inBand110 && o.maxOK && o.ev_95_105 >= B95;
    return o;
  }
  const grid = [], CS = [null].concat(Array.from({ length: 31 }, (_, i) => 100 + 0.5 * i));
  for (const lam of [0, 0.25, 0.5, 0.75, 1.0]) for (const c of CS) grid.push(point(lam, c));
  const best = (pts) => { const ok = pts.filter((p) => p.inBand110 && p.maxOK); return ok.length ? ok.reduce((a, p) => (p.ev_95_105 > a.ev_95_105 ? p : a)) : null; };
  const bestM1 = best(grid.filter((p) => p.lam === 0)), bestAll = best(grid), bestM2alone = grid.filter((p) => p.c === null).reduce((a, p) => (p.lam > a.lam ? p : a));
  const buildM2 = H2.holds && H2.eligible;
  const buildable = H1.holds ? (buildM2 ? 'M1+M2' : 'M1') : (buildM2 ? 'M2' : 'none');
  const bset = buildable === 'M1' ? grid.filter((p) => p.lam === 0) : buildable === 'M2' ? grid.filter((p) => p.c === null) : buildable === 'M1+M2' ? grid : [];
  const bestB = best(bset);
  const reachStop = !(bestB && bestB.reaches);
  const branch = !H1.holds && !H2.holds ? 'stop: neither H1 nor H2 holds (a measuring packet, no strike)' : reachStop ? 'stop: the reach stop fires (a measuring packet, no strike)' : 'build: ' + buildable;
  const engTables = tables(H, hTop), engTablesC = tables(H, hC);
  const out = { mlb: { pt: MS.pt, se: MS.se, order: mOrder, criterion3: judged, W: mlbOut.W }, engine: { n: H.n, pt: HS.pt, se: HS.se, tail95overC: HC.tail95 },
    H1, H2, ratio, grid, bestM1, bestAll, bestM2alone, buildable, bestBuildable: bestB, reachStop, branch,
    tables: { mlb: mlbOut.tables, engine: engTables, engineOverC: engTablesC.t4 } };
  fs.writeFileSync(path.join(OUT, 'step1.json'), JSON.stringify(out, null, 1) + '\n');
  console.log('branch:', branch, '| H1', JSON.stringify(H1), '| H2 dominant', dom, shares[dom], 'G', G, '| bestM1', JSON.stringify(bestM1), '| bestAll', JSON.stringify(bestAll), '| M2 alone', JSON.stringify(bestM2alone), ((Date.now() - t0) / 1000).toFixed(0) + 's');
})();
