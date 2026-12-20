// R2.4c2m part 2 (fork.md 5): the T1 x T3 grid (and the side read with c1b's knee) on the head's logged balls, 73-75.
// All transforms on logged balls, not engine arms. T1 is a factor transform, not a timing change.
//   node part2.js MLB_CACHE ENGINE_DIR... -> out/part2.json
'use strict';
const fs = require('fs'), path = require('path');
const E = require('../r24c2/ev');
const cache = require('../cache');
const OUT = path.join(__dirname, 'out');
const fin = Number.isFinite;
const TYPES = ['FF', 'SI', 'FC', 'SL', 'CU', 'CH', 'FS'], TI = TYPES.map((t) => E.PT.indexOf(t));
const EVB = [50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115];
const evBin = (e) => { let i = 0; while (i < EVB.length && e >= EVB[i]) i++; return i; };
const lag = (la) => (la < 10 ? 0 : la < 25 ? 1 : la < 50 ? 2 : 3);
const barrel = (e, la) => { if (e < 98) return false; const x = Math.min(e, 116) - 98; return la >= Math.max(8, 26 - x) && la <= Math.min(50, 30 + x * 20 / 18); };
const cellsA = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'r24c1b', 'out', 'head.json'), 'utf8')).cells.A;
const W13 = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'r24c2', 'out', 'step1-mlb.json'), 'utf8')).W.map((x) => x[1]);
const MLBMAX = 111.19349397590354;
const LAMS = [0, 0.25, 0.5, 0.75, 1], MUS = [0, 0.25, 0.5, 0.75, 1];
const CS = [null]; for (let x = 100; x <= 115; x += 0.5) CS.push(x);
const FACT = ['dLoss', 'fTime', 'fBar'];
const bb2 = (v) => Math.floor(v / 2) * 2;

async function events(dirs) { // the engine's event per ball in play, in ev.js's order (same filter)
  const out = [];
  for (const dir of dirs) await cache.each(dir, (r) => {
    const isBunt = r.bunt || /bunt/.test(r.events || '');
    if (r.type !== 'X' || isBunt || !fin(r.launch_speed) || !fin(r.launch_angle)) return;
    out.push(r.events === 'home_run' ? 1 : r.events === 'double' ? 2 : r.events === 'triple' ? 3 : 0);
  }, { cols: ['game_pk', 'game_date', 'at_bat_number', 'pitch_number', 'batter', 'type', 'bunt', 'events', 'description', 'launch_speed', 'launch_angle', 'bat_speed', 'release_speed', 'pitch_type', 'swing'] });
  return out;
}

(async () => {
  const [mlbDir, ...engDirs] = process.argv.slice(2);
  const H = await E.read(engDirs), M = await E.read([mlbDir]);
  if (H.noPart) throw new Error('no parts ' + H.noPart);
  const ev8 = await events(engDirs);
  if (ev8.length !== H.n) throw new Error('event/ball count mismatch ' + ev8.length + ' ' + H.n);
  const c = H.cols, n = H.n, mc = M.cols;
  const ptIx = (p) => { const k = TI.indexOf(p); return k < 0 ? 7 : k; };
  const t8 = new Int8Array(n); for (let i = 0; i < n; i++) t8[i] = ptIx(c.pt[i]);
  // ---------- T1: per release-speed bin and factor, the power p_b(lam)
  const relBin = new Int32Array(n); let sumRel = 0, nRel = 0;
  for (let i = 0; i < n; i++) { relBin[i] = fin(c.rel[i]) ? bb2(c.rel[i]) : -1; if (fin(c.rel[i])) { sumRel += c.rel[i]; nRel++; } }
  const meanRel = sumRel / nRel, refBin = bb2(meanRel);
  const cnt = {}; for (let i = 0; i < n; i++) if (relBin[i] >= 0) cnt[relBin[i]] = (cnt[relBin[i]] || 0) + 1;
  const bins = Object.keys(cnt).map(Number).sort((a, b) => a - b);
  // merge bins with < 200 balls toward the reference bin (step by step, summing counts)
  const grp = {}; bins.forEach((b) => { grp[b] = b; });
  for (let pass = 0; pass < 40; pass++) {
    const tot = {}; for (const b of bins) tot[grp[b]] = (tot[grp[b]] || 0) + cnt[b];
    let changed = false;
    for (const g of Object.keys(tot).map(Number)) if (tot[g] < 200 && g !== refBin) { const to = g < refBin ? g + 2 : g - 2; for (const b of bins) if (grp[b] === g) grp[b] = to; changed = true; break; }
    if (!changed) break;
  }
  const gm = {};
  for (let i = 0; i < n; i++) { if (relBin[i] < 0) continue; const g = grp[relBin[i]]; const o = gm[g] = gm[g] || { n: 0, s: [0, 0, 0] }; o.n++; FACT.forEach((f, j) => { o.s[j] += Math.log(c[f][i]); }); }
  const mRef = FACT.map((_, j) => gm[refBin].s[j] / gm[refBin].n);
  const skip = (g, j) => { const m = gm[g].s[j] / gm[g].n; return Math.abs(m) < 0.003 || Math.sign(m) !== Math.sign(mRef[j]); };
  const pOf = (g, j, lam) => { if (skip(g, j)) return 1; const m = gm[g].s[j] / gm[g].n; return Math.max(0.25, Math.min(4, (1 - lam) + lam * mRef[j] / m)); };
  const t1Info = { refBin, meanRel, groups: Object.keys(gm).map(Number).sort((a, b) => a - b).map((g) => ({ g, n: gm[g].n, meanLog: gm[g].s.map((s) => +(s / gm[g].n).toFixed(4)), p1: FACT.map((_, j) => +pOf(g, j, 1).toFixed(3)) })), skipped: 0, factors: FACT };
  for (const g in gm) FACT.forEach((_, j) => { if (skip(g, j)) t1Info.skipped++; });
  const EV1 = LAMS.map((lam) => {
    const e = new Float64Array(n);
    for (let i = 0; i < n; i++) {
      if (relBin[i] < 0 || lam === 0) { e[i] = c.ev[i]; continue; }
      const g = grp[relBin[i]];
      e[i] = Math.max(20, c.top[i] * c.fOff[i] * c.fLoc[i] * Math.pow(c.fBar[i], pOf(g, 2, lam)) * Math.pow(c.fTime[i], pOf(g, 1, lam)) * Math.pow(c.dLoss[i], pOf(g, 0, lam)) + c.nEv[i]);
    }
    return e;
  });
  // ---------- T3: weights per mu (bat speed 2 mph bins, within pitch type, competitive balls)
  const NB = 14, bbIx = (bat) => Math.max(0, Math.min(NB - 1, (bb2(bat) - 60) / 2));
  const cE = Array.from({ length: 8 }, () => new Float64Array(NB)), cM = Array.from({ length: 8 }, () => new Float64Array(NB));
  for (let i = 0; i < n; i++) if (c.comp[i] && fin(c.bat[i])) cE[t8[i]][bbIx(c.bat[i])]++;
  for (let i = 0; i < M.n; i++) if (mc.comp[i] && fin(mc.bat[i])) cM[ptIx(mc.pt[i])][bbIx(mc.bat[i])]++;
  const wts = MUS.map(() => new Float64Array(n).fill(1));
  const t3Info = [];
  for (let t = 0; t < 8; t++) {
    const gOf = Array.from({ length: NB }, (_, b) => b); // thin bins merge toward bin 6 (72 mph)
    for (let pass = 0; pass < 3 * NB; pass++) {
      const gs = {}; for (let x = 0; x < NB; x++) { const g = gOf[x]; gs[g] = gs[g] || [0, 0]; gs[g][0] += cE[t][x]; gs[g][1] += cM[t][x]; }
      let changed = false;
      for (const g of Object.keys(gs).map(Number)) if (g !== 6 && (gs[g][0] < 30 || gs[g][1] < 30)) { const to = g < 6 ? g + 1 : g - 1; for (let x = 0; x < NB; x++) if (gOf[x] === g) gOf[x] = to; changed = true; break; }
      if (!changed) break;
    }
    const gs = {}; for (let x = 0; x < NB; x++) { const g = gOf[x]; gs[g] = gs[g] || [0, 0]; gs[g][0] += cE[t][x]; gs[g][1] += cM[t][x]; }
    const nE = Object.values(gs).reduce((a, v) => a + v[0], 0), nM = Object.values(gs).reduce((a, v) => a + v[1], 0);
    t3Info.push({ type: t < 7 ? TYPES[t] : 'other', nE, nM, groups: Object.keys(gs).length });
    MUS.forEach((mu, k) => {
      const wg = {}; for (const g in gs) wg[g] = gs[g][0] > 0 ? Math.max(0.2, Math.min(5, Math.pow((gs[g][1] / nM) / (gs[g][0] / nE), mu))) : 1;
      let sw = 0, sn = 0;
      for (let i = 0; i < n; i++) if (t8[i] === t && c.comp[i] && fin(c.bat[i])) { const w = wg[gOf[bbIx(c.bat[i])]]; wts[k][i] = w; sw += w; sn++; }
      if (sw > 0) for (let i = 0; i < n; i++) if (t8[i] === t && c.comp[i] && fin(c.bat[i])) wts[k][i] *= sn / sw;
    });
  }
  // ---------- the read of a point
  const bsN = H.bs.length;
  const ceilC = new Float64Array(n); for (let i = 0; i < n; i++) ceilC[i] = fin(c.bat[i]) && fin(c.rel[i]) ? 1.23 * c.bat[i] + 0.23 * c.rel[i] : NaN;
  // P(HR), P(2B) per ball: the head's own balls by (EV 1 mph, LA 4 deg) cell, smoothed toward the (EV 2 mph, LA 8 deg) parent
  const cell1 = new Map(), par1 = new Map(), cell2 = new Map(), par2 = new Map();
  const ck = (e, la) => Math.round(e) * 1000 + Math.round(la / 4), pk = (e, la) => Math.round(e / 2) * 1000 + Math.round(la / 8);
  const inc = (m, k, h) => { const o = m.get(k) || [0, 0]; o[0]++; o[1] += h; m.set(k, o); };
  for (let i = 0; i < n; i++) { const a = ck(c.ev[i], c.la[i]), p = pk(c.ev[i], c.la[i]); inc(cell1, a, ev8[i] === 1 ? 1 : 0); inc(par1, p, ev8[i] === 1 ? 1 : 0); inc(cell2, a, ev8[i] === 2 ? 1 : 0); inc(par2, p, ev8[i] === 2 ? 1 : 0); }
  const rate = (cm, pm, e, la) => { const a = cm.get(ck(e, la)), p = pm.get(pk(e, la)); const pr = p ? p[1] / p[0] : 0; return a ? (a[1] + 20 * pr) / (a[0] + 20) : pr; };
  const read = (ev, w, cc, wantEff) => {
    const evh = new Float64Array(60), mx = new Float64Array(bsN); let Wt = 0, e95 = 0, e110 = 0, hard = 0, bar = 0, sum = 0, hrs = 0, d2 = 0, effN = 0;
    const effh = wantEff ? new Float64Array(14) : null;
    for (let i = 0; i < n; i++) {
      let e = ev[i]; if (cc !== null && e > cc) e = cc + 0.5 * (e - cc);
      const w1 = w ? w[i] : 1; Wt += w1;
      const la = c.la[i]; evh[lag(la) * 15 + evBin(e)] += w1; sum += w1 * e;
      if (e >= 95 && e < 105) e95 += w1; if (e >= 110) e110 += w1; if (e >= 95) hard += w1; if (barrel(e, la)) bar += w1;
      if (e > mx[c.s[i]]) mx[c.s[i]] = e;
      hrs += w1 * rate(cell1, par1, e, la); d2 += w1 * rate(cell2, par2, e, la);
      if (wantEff && c.comp[i] && fin(ceilC[i])) { const r = e / ceilC[i]; effh[Math.max(0, Math.min(13, Math.floor(r * 10) - 3))] += w1; effN += w1; }
    }
    let ms = 0, mk = 0; H.bs.forEach((b, i) => { if (b.pa >= 300 && mx[i] > 0) { ms += mx[i]; mk++; } });
    const sh = (x) => 100 * x / Wt; let RA = 0; for (const cl of cellsA) { const k = +cl.id.split('_')[1]; RA += ((sh(evh[k]) - cl.centre) / cl.w) ** 2; }
    const o = { ev_95_105: sh(e95), ev_110p: sh(e110), maxev_mean: ms / mk, R_A: RA, hard_pct: sh(hard), barrel_pct: sh(bar), ev_mean: sum / Wt, hr_est: 1000 * hrs / Wt, dbl_est: 1000 * d2 / Wt };
    if (wantEff) o.eff = Array.from(effh).map((x) => 100 * x / effN);
    return o;
  };
  // FF - CH at fixed bat speed (T3 leaves it unchanged by construction), c2's standardization
  const stdGap = (ev) => {
    const A = [0, 1].map(() => Array.from({ length: 13 }, () => [0, 0]));
    for (let i = 0; i < n; i++) { if (!c.comp[i] || !fin(c.bat[i])) continue; const ti = TI.indexOf(c.pt[i]); const j = ti === 0 ? 0 : ti === 5 ? 1 : -1; if (j < 0) continue; const k = (bb2(c.bat[i]) - 60) / 2; if (k < 0 || k > 12) continue; A[j][k][0]++; A[j][k][1] += ev[i]; }
    const std = (a) => { let s = 0, ws = 0; for (let k = 0; k < 13; k++) if (a[k][0] >= 30) { s += W13[k] * a[k][1] / a[k][0]; ws += W13[k]; } return s / ws; };
    return std(A[0]) - std(A[1]);
  };
  // EV on release speed at fixed bat speed: the pooled within-bat-bin OLS slope (c2's T2), competitive balls in play, all types (MLB's +0.214)
  const slopeOf = (ev) => {
    const cells = new Map();
    for (let i = 0; i < n; i++) { if (!c.comp[i] || !fin(c.bat[i]) || !fin(c.rel[i])) continue; const k = bb2(c.bat[i]); let o = cells.get(k); if (!o) cells.set(k, o = [0, 0, 0, 0, 0]); o[0]++; o[1] += c.rel[i]; o[2] += ev[i]; o[3] += c.rel[i] * c.rel[i]; o[4] += c.rel[i] * ev[i]; }
    let sxx = 0, sxy = 0; for (const o of cells.values()) { if (o[0] < 30) continue; sxx += o[3] - o[1] * o[1] / o[0]; sxy += o[4] - o[1] * o[2] / o[0]; }
    return sxy / sxx;
  };
  const grid = [], t0 = Date.now();
  const head = read(EV1[0], null, null, true); head.ffch = stdGap(EV1[0]); head.slope = slopeOf(EV1[0]);
  for (let a = 0; a < LAMS.length; a++) {
    const ffch = stdGap(EV1[a]), slope = slopeOf(EV1[a]);
    for (let b = 0; b < MUS.length; b++) {
      const p = read(EV1[a], b === 0 ? null : wts[b], null, false); p.lam = LAMS[a]; p.mu = MUS[b]; p.ffch = ffch; p.slope = slope;
      p.ok = p.ev_110p >= 1.37 && p.ev_110p <= 1.83 && Math.abs(p.maxev_mean - MLBMAX) <= 2; p.reaches = p.ok && p.ev_95_105 >= 28.5;
      let w115 = 0, wt = 0; for (let i = 0; i < n; i++) { const w1 = b === 0 ? 1 : wts[b][i]; wt += w1; if (ceilC[i] >= 115) w115 += w1; } p.c115 = 100 * w115 / wt;
      grid.push(p);
    }
  }
  // side read: c1b's knee on top of each (lam, mu): the best point with 110+ in band and maxev within 2
  const side = [];
  for (let a = 0; a < LAMS.length; a++) for (let b = 0; b < MUS.length; b++) {
    let best = null;
    for (const cc of CS) {
      const p = read(EV1[a], b === 0 ? null : wts[b], cc, false); p.lam = LAMS[a]; p.mu = MUS[b]; p.c = cc;
      p.ok = p.ev_110p >= 1.37 && p.ev_110p <= 1.83 && Math.abs(p.maxev_mean - MLBMAX) <= 2; p.reaches = p.ok && p.ev_95_105 >= 28.5;
      if (p.ok && (!best || p.ev_95_105 > best.ev_95_105)) best = p;
    }
    side.push(best || { lam: LAMS[a], mu: MUS[b], none: true });
  }
  // MLB's own values and the efficiency distribution
  const mEff = new Float64Array(14); let mN = 0;
  for (let i = 0; i < M.n; i++) if (mc.comp[i] && fin(mc.bat[i]) && fin(mc.rel[i])) { const r = mc.ev[i] / (1.23 * mc.bat[i] + 0.23 * mc.rel[i]); mEff[Math.max(0, Math.min(13, Math.floor(r * 10) - 3))]++; mN++; }
  const mlbEff = Array.from(mEff).map((x) => 100 * x / mN);
  const reach = grid.filter((p) => p.reaches).sort((x, y) => x.mu - y.mu || x.lam - y.lam);
  const okPts = grid.filter((p) => p.ok).sort((x, y) => y.ev_95_105 - x.ev_95_105);
  const chosen = reach[0] || okPts[0] || grid[grid.length - 1];
  const effAt = read(EV1[LAMS.indexOf(chosen.lam)], chosen.mu === 0 ? null : wts[MUS.indexOf(chosen.mu)], null, true).eff;
  const effHigh = read(EV1[4], wts[4], null, true).eff;
  const mlb = (() => { let e95 = 0, e110 = 0, hard = 0, bar = 0, sum = 0; const mx = new Float64Array(M.bs.length); for (let i = 0; i < M.n; i++) { const e = mc.ev[i]; sum += e; if (e >= 95 && e < 105) e95++; if (e >= 110) e110++; if (e >= 95) hard++; if (barrel(e, mc.la[i])) bar++; if (e > mx[mc.s[i]]) mx[mc.s[i]] = e; } let ms = 0, mk = 0; M.bs.forEach((b, i) => { if (b.pa >= 300 && mx[i] > 0) { ms += mx[i]; mk++; } }); return { ev_95_105: 100 * e95 / M.n, ev_110p: 100 * e110 / M.n, hard_pct: 100 * hard / M.n, barrel_pct: 100 * bar / M.n, ev_mean: sum / M.n, maxev_mean: ms / mk, n: M.n }; })();
  const res = { head, grid, side, mlb, t1Info, t3Info, effHead: head.eff, effMLB: mlbEff, effChosen: effAt, chosen: { lam: chosen.lam, mu: chosen.mu, reaches: !!chosen.reaches }, effHigh, seconds: (Date.now() - t0) / 1000, n, meanRel };
  fs.writeFileSync(path.join(OUT, 'part2.json'), JSON.stringify(res, null, 1) + '\n');
  const f = (x, d = 2) => (fin(x) ? x.toFixed(d) : '—');
  console.log('head', JSON.stringify({ ...head, eff: undefined }), '\nMLB', JSON.stringify(mlb));
  for (const p of grid) console.log(`lam ${p.lam} mu ${p.mu} | 95-105 ${f(p.ev_95_105)} 110+ ${f(p.ev_110p)} max ${f(p.maxev_mean, 1)} RA ${f(p.R_A, 0)} hard ${f(p.hard_pct, 1)} bar ${f(p.barrel_pct)} mean ${f(p.ev_mean)} FFCH ${f(p.ffch)} slope ${f(p.slope, 3)} c115 ${f(p.c115)} ${p.reaches ? 'REACHES' : p.ok ? 'ok' : ''}`);
})();
