// R2.4c2, read only (after the fork's answer): the efficiency distribution, EV / C (C = 1.23 bat + 0.23 release, both sides) and the
// engine's EV / top, competitive balls in play, % by 0.05 bins; and its mean and SD by bat-speed tercile of the swing (60-70, 70-76,
// 76+ mph). Shows where the 80-95 mph pile-up sits in the loss chain.  node effhist.js MLB_CACHE ENGINE_DIR... -> out/effhist.json, .md
'use strict';
const fs = require('fs'), path = require('path');
const E = require('./ev');
const OUT = path.join(__dirname, 'out');
const BINS = []; for (let x = 0.3; x < 1.1001; x += 0.05) BINS.push(+x.toFixed(2));
const bin = (r) => { let i = 0; while (i < BINS.length && r >= BINS[i]) i++; return i; };
(async () => {
  const [mlb, ...eng] = process.argv.slice(2);
  const hist = async (D, top) => {
    const c = D.cols, h = new Float64Array(BINS.length + 1), ht = new Float64Array(BINS.length + 1); let n = 0;
    const g = [[0, 0, 0], [0, 0, 0], [0, 0, 0]];
    for (let i = 0; i < D.n; i++) {
      if (!c.comp[i] || !Number.isFinite(c.bat[i]) || !Number.isFinite(c.rel[i])) continue;
      const r = c.ev[i] / (1.23 * c.bat[i] + 0.23 * c.rel[i]); h[bin(r)]++; if (top) ht[bin(c.ev[i] / c.top[i])]++; n++;
      const k = c.bat[i] < 70 ? 0 : c.bat[i] < 76 ? 1 : 2; g[k][0]++; g[k][1] += r; g[k][2] += r * r;
    }
    return { n, pct: Array.from(h).map((x) => 100 * x / n), pctTop: top ? Array.from(ht).map((x) => 100 * x / n) : null, byBat: g.map(([m, s, ss]) => ({ n: m, mean: s / m, sd: Math.sqrt(ss / m - (s / m) ** 2) })) };
  };
  const M = await hist(await E.read([mlb]), false), H = await hist(await E.read(eng), true);
  fs.writeFileSync(path.join(OUT, 'effhist.json'), JSON.stringify({ BINS, M, H }, null, 1) + '\n');
  const f = (x, d = 2) => x.toFixed(d);
  let md = '# R2.4c2: the efficiency distribution (read only; competitive balls in play; MLB cache v2 against the head on 73–75)\n\n| EV / ceiling | MLB EV / C % | head EV / C % | head EV / top % |\n|---|---|---|---|\n';
  const lab = ['< ' + BINS[0]].concat(BINS.slice(0, -1).map((b, i) => b + '–' + BINS[i + 1]), ['≥ ' + BINS[BINS.length - 1]]);
  for (let i = 0; i <= BINS.length; i++) md += `| ${lab[i]} | ${f(M.pct[i])} | ${f(H.pct[i])} | ${f(H.pctTop[i])} |\n`;
  md += '\n| swing bat speed | MLB mean (SD) | head mean (SD) |\n|---|---|---|\n';
  ['< 70', '70–76', '76+'].forEach((l, k) => { md += `| ${l} | ${f(M.byBat[k].mean, 3)} (${f(M.byBat[k].sd, 3)}) | ${f(H.byBat[k].mean, 3)} (${f(H.byBat[k].sd, 3)}) |\n`; });
  fs.writeFileSync(path.join(OUT, 'effhist.md'), md); console.log(md);
})();
