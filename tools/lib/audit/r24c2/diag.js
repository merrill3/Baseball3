// R2.4c2, after the fork's answer (12576db): what would reach, read only (no fork reads it; diagnostic transforms on the logged balls
// of the head on 73-75, as fork.md 7's). Each family shrinks part of the loss chain, then applies c1b's knee (c grid, and none),
// optionally with M2 at λ 1 (step1.json's ratios). Reports, per family and s, the best point with ev_110p in 1.37-1.83 and maxev_mean
// within 2 mph of MLB's.
//   D-off   : fOff' = 1 - s (1 - fOff)           (the off-center loss, all of it)
//   D-offU  : the off-center loss without its location part shrunk (fOff0), the location part kept
//   D-all   : the five factors' product P' = 1 - s (1 - P)
//   D-time  : the timing-driven factors (fBar, fTime, dLoss) shrunk together
//   D-nf    : the noise removed (nEv x s)
//   D-rel   : a soft ceiling relative to the ball's own top: EV / top above a halved (a = 1.05 ... 0.85)
//   node diag.js ENGINE_DIR... -> out/diag.json, out/diag.md
'use strict';
const fs = require('fs'), path = require('path');
const E = require('./ev');
const OUT = path.join(__dirname, 'out');
const S1 = JSON.parse(fs.readFileSync(path.join(OUT, 'step1.json'), 'utf8'));
const cellsA = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'r24c1b', 'out', 'head.json'), 'utf8')).cells.A;
const TYPES = ['FF', 'SI', 'FC', 'SL', 'CU', 'CH', 'FS'], TI = TYPES.map((t) => E.PT.indexOf(t));
const EVB = [50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115];
const evBin = (e) => { let i = 0; while (i < EVB.length && e >= EVB[i]) i++; return i; };
const lag = (la) => (la < 10 ? 0 : la < 25 ? 1 : la < 50 ? 2 : 3);
const barrel = (e, la) => { if (e < 98) return false; const x = Math.min(e, 116) - 98; return la >= Math.max(8, 26 - x) && la <= Math.min(50, 30 + x * 20 / 18); };
const MLBMAX = 111.19349397590354;
const f = (x, d = 2) => (Number.isFinite(x) ? x.toFixed(d) : '—');
(async () => {
  const H = await E.read(process.argv.slice(2)), c = H.cols, n = H.n;
  const rr = new Float64Array(n);
  for (let i = 0; i < n; i++) { const ti = TI.indexOf(c.pt[i]); if (ti < 0) { rr[i] = 1; continue; } let k = (Math.floor(c.bat[i] / 2) * 2 - 60) / 2; k = Math.max(0, Math.min(12, k)); rr[i] = S1.ratio[TYPES[ti]][k]; }
  const fam = {
    off: (i, s) => c.top[i] * (1 - s * (1 - c.fOff[i])) * c.fBar[i] * c.fTime[i] * c.fLoc[i] * c.dLoss[i] + c.nEv[i],
    offU: (i, s) => c.top[i] * (1 - s * (1 - c.fOff0[i])) * (c.fOff[i] / c.fOff0[i]) * c.fBar[i] * c.fTime[i] * c.fLoc[i] * c.dLoss[i] + c.nEv[i],
    all: (i, s) => { const P = c.fOff[i] * c.fBar[i] * c.fTime[i] * c.fLoc[i] * c.dLoss[i]; return c.top[i] * (1 - s * (1 - P)) + c.nEv[i]; },
    time: (i, s) => { const P = c.fBar[i] * c.fTime[i] * c.dLoss[i]; return c.top[i] * c.fOff[i] * c.fLoc[i] * (1 - s * (1 - P)) + c.nEv[i]; },
    nf: (i, s) => c.top[i] * c.fOff[i] * c.fBar[i] * c.fTime[i] * c.fLoc[i] * c.dLoss[i] + s * c.nEv[i],
    // a soft ceiling relative to the swing's own top: EV / top above a is halved (s = a here)
    rel: (i, s) => { const t = c.top[i], e = c.ev[i]; return e <= s * t ? e : s * t + 0.5 * (e - s * t); }
  };
  const CS = [null]; for (let x = 100; x <= 115; x += 0.5) CS.push(x);
  const out = {};
  for (const name in fam) {
    out[name] = [];
    for (const s of (name === 'rel' ? [1.05, 1.0, 0.975, 0.95, 0.925, 0.9, 0.85] : [1, 0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0])) for (const lam of [0, 1]) {
      const base = new Float64Array(n); for (let i = 0; i < n; i++) base[i] = fam[name](i, s) * (1 + lam * (rr[i] - 1));
      let best = null;
      for (const cc of CS) {
        const evh = new Float64Array(60), mx = new Float64Array(H.bs.length); let e95 = 0, e110 = 0, hard = 0, bar = 0, sum = 0;
        for (let i = 0; i < n; i++) {
          let e = base[i]; if (cc !== null && e > cc) e = cc + 0.5 * (e - cc);
          const la = c.la[i]; evh[lag(la) * 15 + evBin(e)]++; sum += e;
          if (e >= 95 && e < 105) e95++; if (e >= 110) e110++; if (e >= 95) hard++; if (barrel(e, la)) bar++;
          if (e > mx[c.s[i]]) mx[c.s[i]] = e;
        }
        let ms = 0, mk = 0; H.bs.forEach((b, i) => { if (b.pa >= 300 && mx[i] > 0) { ms += mx[i]; mk++; } });
        const sh = (x) => 100 * x / n; let RA = 0; for (const cl of cellsA) { const k = +cl.id.split('_')[1]; RA += ((sh(evh[k]) - cl.centre) / cl.w) ** 2; }
        const p = { s, lam, c: cc, ev_95_105: sh(e95), ev_110p: sh(e110), maxev_mean: ms / mk, hard_pct: sh(hard), barrel_pct: sh(bar), ev_mean: sum / n, R_A: RA };
        p.ok = p.ev_110p >= 1.37 && p.ev_110p <= 1.83 && Math.abs(p.maxev_mean - MLBMAX) <= 2; p.reaches = p.ok && p.ev_95_105 >= 28.5;
        if (p.ok && (!best || p.ev_95_105 > best.ev_95_105)) best = p;
      }
      out[name].push(best || { s, lam, none: true });
    }
  }
  fs.writeFileSync(path.join(OUT, 'diag.json'), JSON.stringify(out, null, 1) + '\n');
  let md = '# R2.4c2: what would reach (read only, after the fork\'s answer at 12576db; transforms on the head\'s logged balls, 73–75)\n\n';
  md += 'Each row: the best point (largest ev_95_105) with ev_110p in 1.37–1.83 and maxev_mean within 2 mph of MLB\'s (111.2), over c1b\'s knee c (100–115 by 0.5, or none). s = the share of that loss kept (1 = the head). λ = M2 (0 off, 1 at MLB\'s conditional efficiency). MLB: ev_95_105 30.1–30.9, hard-hit 39.8, barrel 7.3, mean EV 88.6 (c1b). Runs, HR and outcomes are not modelled by a transform (*hypothesis* how the engine would play).\n\n';
  const NAMES = { off: 'the off-center loss (all)', offU: 'the off-center loss, location part kept', all: 'all five factors', time: 'the timing-driven factors (bar, time, depth)', nf: 'the additive noise', rel: 'a soft ceiling on EV / top at a (s = a; above a, halved), then the mph knee' };
  for (const name in out) {
    md += `## ${NAMES[name]}\n\n| s | λ | c | ev_95_105 | ev_110p | maxev | hard-hit | barrel | mean EV | R_A |\n|---|---|---|---|---|---|---|---|---|---|\n`;
    for (const p of out[name]) md += p.none ? `| ${p.s} | ${p.lam} | none qualifies | | | | | | | |\n` : `| ${p.s} | ${p.lam} | ${p.c === null ? 'none' : p.c} | ${p.reaches ? '**' + f(p.ev_95_105) + '**' : f(p.ev_95_105)} | ${f(p.ev_110p)} | ${f(p.maxev_mean, 1)} | ${f(p.hard_pct, 1)} | ${f(p.barrel_pct, 2)} | ${f(p.ev_mean, 1)} | ${f(p.R_A, 0)} |\n`;
    md += '\n';
  }
  fs.writeFileSync(path.join(OUT, 'diag.md'), md);
  console.log(md);
})();
