// Packet P4's brief text (plan section 8.2's template), from P4brief.js's object and P4.js's results.
'use strict';
function brief(a) {
  const { obj, M, E, A, EA, sc, g1, g1r, g2, fit, ms, SEED, ZONES, CLASSES, VBINS, TYPES, COUNTS, SPL, CN, f2, f3, ci, o } = a;
  const T = M.tab['2025'], ET = E ? E.tab[E.main] : {}, s26 = M.scat['2026'].sd, r = (x, k) => x[k] || {};
  const rat = (x) => (x ? `${f3(x.value)}${ci(x.ci, f3)} (n ${x.n})` : '—');
  const z = (c, zz) => r(T, 'z|' + c + '|' + zz), ez = (c, zz) => r(ET, 'z|' + c + '|' + zz);
  const rh = A.resid.half, ry = A.resid.y2y, Ef = E ? EA.fits[E.main] : null;
  const zt = (c) => ZONES.map((zz) => { const m = z(c, zz), e = ez(c, zz);
    return `| ${CN[c]} | ${zz} | ${f2(m.share)} | ${f2(m.swing)} | ${f2(m.whiff)} | ${f3(m.xwcon)} | ${f2(m.rv100)}${ci(m.rv100_ci)} | ${m.n} / ${m.swings} / ${m.bip} | ${f2(e.share)} / ${f2(e.swing)} / ${f2(e.whiff)} |`; }).join('\n');
  const vt = VBINS.map((v) => { const h = r(T, 'v|heart|' + v), s = r(T, 'v|shadow|' + v);
    return `| ${v} | ${f2(h.whiff)} | ${f3(h.xwcon)}${ci(h.xwcon_ci, f3)} | ${f2(h.rv100)}${ci(h.rv100_ci)} | ${h.n} / ${h.bip} | ${f2(s.whiff)} | ${f3(s.xwcon)} | ${f2(s.rv100)} | ${s.n} |`; }).join('\n');
  const ct = COUNTS.map((k) => { const m = r(T, 'c|' + k), e = r(ET, 'c|' + k); return `| ${k} | ${f2(m.zone)}${ci(m.zone_ci)} | ${m.n} | ${f2(e.zone)} | ${e.n || '—'} |`; }).join('\n');
  const st = SPL.flatMap(([k, ks, nm]) => ks.map((x) => { const m = r(T, k + '|' + x), e = r(ET, k + '|' + x);
    return `| ${nm}: ${x} | ${f2(m.zone)} | ${f2(m.within)}${ci(m.within_ci)} | ${m.n} | ${f2(e.zone)} / ${f2(e.within)} |`; })).join('\n');
  const yr = ['2024', '2025', '2026'].map((y) => { const q = M.scat[y]; return `| ${y} | ${rat(q.sd['brk/off'])} | ${rat(q.sd['off/fb'])} | ${rat(q.sd['brk/fb'])} | ${f3(q.rob['brk/off'] && q.rob['brk/off'].value)} / ${f3(q.rob['off/fb'] && q.rob['off/fb'].value)} / ${f3(q.rob['brk/fb'] && q.rob['brk/fb'].value)} | ${f3(q.every['brk/off'].value)} / ${f3(q.every['off/fb'].value)} / ${f3(q.every['brk/fb'].value)} |`; }).join('\n');
  const es = E ? E.scat[E.main] : null;
  const ty = TYPES.filter((t) => sc.byType[t]).map((t) => `${t} ${f3(sc.byType[t].value)} (n ${sc.byType[t].n})`).join(', ');
  const ff = M.ff['2025'];
  return `# P4 · Command, location and Aim
Packet P4 · built ${obj.built} · commit ${o.commit} · manifest ${obj.inputs.manifest.slice(0, 19)}… · engine ${obj.inputs.engine ? obj.inputs.engine.slice(0, 19) + '…' : 'none'} · seed ${SEED} · runtime ${Math.round(ms / 1000)} s

**Answer.** **G-SCAT ${g1}** (2026 ${g1r}): in the strike-intent counts breaking balls and off-speed pitches scatter about the same (breaking / off-speed ${rat(sc.sd['brk/off'])}), and both about 7 % wider than fastballs (off-speed / fastball ${rat(sc.sd['off/fb'])}; breaking / fastball ${rat(sc.sd['brk/fb'])}), so the owner's "breaking > off-speed > fastball" holds only as "breaking ≈ off-speed > fastball", and even that 7 % is an upper bound (intent is not removed: the engine's own targets alone make a ${f3(es && es.sd['brk/fb'].value)} breaking / fastball ratio with one scatter for every type). **G-AIM ${g2.verdict}**: after mix, count, walk %, location spread and the stuff fallback (fastball speed, whiff %), ${Math.round(100 * g2.share)} % of adjusted zone % is left, and it repeats (split-half ${f2(rh.r)}${ci(rh.ci)}, n ${rh.n}; year to year ${ry.map((x) => f2(x.r) + ci(x.ci) + ', n ' + x.n).join('; ')}), so a hidden per-pitcher zone-intent scalar is needed. The stuff term used the packet's fallback because X2 runs at the same time; the architect may re-run it with X2's model.

| Gate | Rule | 2025 | 2026 | Verdict |
|---|---|---|---|---|
| G-SCAT | ${obj.gates[0].rule} | brk/off ${rat(sc.sd['brk/off'])}; off/fb ${rat(sc.sd['off/fb'])} | brk/off ${rat(s26['brk/off'])}; off/fb ${rat(s26['off/fb'])} | ${g1} (2026 ${g1r}) |
| G-AIM | ${obj.gates[1].rule} | residual share ${f2(g2.share)} (R² ${f2(fit.r2)}, n ${fit.n}); residual SB ${f2(rh.r)}${ci(rh.ci)} (n ${rh.n}); y2y 24→25 ${f2(ry[0].r)}${ci(ry[0].ci)} (n ${ry[0].n}) | y2y 25→26 ${f2(ry[1].r)}${ci(ry[1].ci)} (n ${ry[1].n}); R² ${f2(A.fits['2026'].r2)} (n ${A.fits['2026'].n}) | ${g2.verdict} |

| Key number | MLB 2025 | Engine now | Note |
|---|---|---|---|
| zone % adjusted for mix and count, SD (pts) | ${A.raw['2025'].sd_adj} (n ${A.raw['2025'].n} pitchers) | ${E ? EA.raw[E.main].sd_adj + ' (n ' + EA.raw[E.main].n + ')' : '—'} | 250+ batters faced; raw zone % SD ${A.raw['2025'].sd_zone} / ${E ? EA.raw[E.main].sd_zone : '—'} |
| its split-half SB | ${f2(A.raw.half.r)}${ci(A.raw.half.ci)} | ${E ? f2(EA.raw.half.r) : '—'} | MLB y2y ${A.raw.y2y.map((x) => f2(x.r) + ' (n ' + x.n + ')').join(', ')} |
| R² of mix-adjusted zone % on walks, spread, speed, whiff | ${f2(fit.r2)} | ${Ef ? f2(Ef.r2) : '—'} | residual SB MLB ${f2(rh.r)}, engine ${E && EA.resid.half ? f2(EA.resid.half.r) : '—'} (engine still has Aim) |
| location spread per axis, ft, strike-intent counts, p50 fb / brk / off | ${f3(sc.lvl.fb.p[50])} / ${f3(sc.lvl.brk.p[50])} / ${f3(sc.lvl.off.p[50])} (n ${sc.lvl.fb.n} / ${sc.lvl.brk.n} / ${sc.lvl.off.n}) | ${es ? f3(es.lvl.fb.p[50]) + ' / ' + f3(es.lvl.brk.p[50]) + ' / ' + f3(es.lvl.off.p[50]) : '—'} | scatter + target variation; the engine's commandSd is 0.48 ft at average |
| attack-zone share heart / shadow / chase / waste, % | ${ZONES.map((zz) => f2(z('all', zz).share)).join(' / ')} | ${ZONES.map((zz) => f2(ez('all', zz).share)).join(' / ')} | n ${z('all', 'all').n} / ${ez('all', 'all').n || '—'} pitches |
| swing % in the waste | ${f2(z('all', 'waste').swing)} | ${f2(ez('all', 'waste').swing)} | waste is rarely swung at (fb ${f2(z('fb', 'waste').swing)}, brk ${f2(z('brk', 'waste').swing)}, off ${f2(z('off', 'waste').swing)}) |

**Attack zones by class** (2025, every pitch; share = % of the class's pitches; whiff per swing; xwOBA on contact = Savant's estimate on balls in play, bunts out; runs per 100 pitches from \`delta_run_exp\`, batting side, so negative is good for the pitcher; 95 % intervals by cluster bootstrap over pitchers, the rest in the JSON; engine has no xwOBA or run value).

| Class | Zone | Share | Swing | Whiff | xwOBAcon | Runs/100 | n pitches / swings / BIP | Engine share / swing / whiff |
|---|---|---|---|---|---|---|---|---|
${CLASSES.map(zt).join('\n')}
${zt('all')}

**Four-seamers by speed** (2025; heart against shadow; the owner's "heart is dangerous except high velocity").

| mph | Heart whiff | Heart xwOBAcon | Heart runs/100 | Heart n / BIP | Shadow whiff | Shadow xwOBAcon | Shadow runs/100 | Shadow n |
|---|---|---|---|---|---|---|---|---|
${vt}

**Location spread ratios** (paired inside each pitcher, geometric mean [95 %] (n pitchers); strike-intent counts; robust = IQR / 1.349; every count = intent-confounded, descriptive).

| Season | brk / off (SD) | off / fb (SD) | brk / fb (SD) | Robust brk/off, off/fb, brk/fb | Every count |
|---|---|---|---|---|---|
${yr}
${es ? `| engine | ${rat(es.sd['brk/off'])} | ${rat(es.sd['off/fb'])} | ${rat(es.sd['brk/fb'])} | ${f3(es.rob['brk/off'].value)} / ${f3(es.rob['off/fb'].value)} / ${f3(es.rob['brk/fb'].value)} | ${f3(es.every['brk/off'].value)} / ${f3(es.every['off/fb'].value)} / ${f3(es.every['brk/fb'].value)} |` : ''}

By axis (2025): horizontal brk/fb ${rat(sc.sx['brk/fb'])}, off/fb ${rat(sc.sx['off/fb'])}; vertical brk/fb ${rat(sc.sz['brk/fb'])}, off/fb ${rat(sc.sz['off/fb'])}: the extra spread is mostly vertical. By type, over the same pitcher's fastballs (2025, geometric mean): ${ty}.

**G-AIM's fit** (2025, n ${fit.n} pitchers; b per unit [SE], std = standardized): ${fit.beta.map((b) => `${b.x} ${f3(b.b)} [${f3(b.se)}], std ${f2(b.std)}`).join('; ')}. 2024 R² ${f2(A.fits['2024'].r2)} (n ${A.fits['2024'].n}), 2026 ${f2(A.fits['2026'].r2)} (n ${A.fits['2026'].n}). The residual's SD is ${A.raw['2025'].resid_sd} pts against ${A.raw['2025'].sd_adj} for adjusted zone %.

**Adaptive locating** (zone % = heart + shadowIn; "within" = minus the league's rate for the pitch type and count and minus the pitcher's own season offset, so it is the pitcher's own change; 2025, 95 % interval over pitchers).

| Zone % by count | MLB [95 %] | n pitches | Engine | n |
|---|---|---|---|---|
${ct}

| Split | MLB zone % | MLB within (pts) | n pitches | Engine zone % / within |
|---|---|---|---|---|
${st}

Four-seam height against ride (pitchers with 200+ four-seams; mean height as % of the zone from its bottom, p5 / p50 / p95 ${f2(ff.height[5])} / ${f2(ff.height[50])} / ${f2(ff.height[95])}): ${f3(ff.ride.b)}${ci(ff.ride.ci, f3)} points per inch of induced vertical break (r ${f2(ff.r)}, n ${ff.n}); with speed held: ${f3(ff.ride_both.b)}${ci(ff.ride_both.ci, f3)} per inch, ${f3(ff.velo_both.b)}${ci(ff.velo_both.ci, f3)} per mph. 2024: ${f3(M.ff['2024'].ride.b)}${ci(M.ff['2024'].ride.ci, f3)} (n ${M.ff['2024'].n}); 2026: ${f3(M.ff['2026'].ride.b)}${ci(M.ff['2026'].ride.ci, f3)} (n ${M.ff['2026'].n}).

${require('./P4notes').text(a)}

**Reproduce.**
\`\`\`
CACHE=~/b3-audit/cache   # the Release, runbook.md "Getting the cache"; verify the hashes there
ECACHE=~/b3-audit/engine; node tools/audit.js engine-cache --seasons=2 --seed=7 --out=$ECACHE
node tools/audit.js run P4 --cache=$CACHE --engine=$ECACHE
node tools/audit.js check
\`\`\``;
}
module.exports = { brief };
