// R2.3m (docs/overhaul/phase2-r23.md 6.2): zone intent's one lever, RATE.zoneK, fitted so the engine's per-pitcher zone %
// beyond mix, count, walks, location spread and stuff (P4's G-AIM residual, tools/lib/audit/P4.js) has MLB's spread.
// Measuring only: nothing here goes into tune.js.
//
//   node tools/lib/audit/r23m/zonefit.js mlb --cache=CACHE [--json=F]
//       MLB's G-AIM numbers per season (2024-2026): pitchers (250+ batters faced), the SD of zone % adjusted for mix and count,
//       the SD of its residual after walks, spread, fastball speed and whiff, R².
//   node tools/lib/audit/r23m/zonefit.js engine --k=K --seasons=N --seed=S --out=ECACHE [--json=F] [--keep]
//       plays N generated seasons (tools/lib/audit/engine.js; season k from seed S + k) with RATE.zoneK = K, and reads the same
//       numbers off them with P4's own code, plus the league's zone % and BB %, and r(residual, Zone Intent) per season.
//       ECACHE is deleted afterwards unless --keep.
//   node tools/lib/audit/r23m/zonefit.js table F F ...   one line per run file (the fit's table)
'use strict';
const fs = require('fs');
const path = require('path');
const P4 = require('../P4');
const S = require('../../stats');

const r3 = (x) => (Number.isFinite(x) ? Math.round(x * 1000) / 1000 : null);
const arg = (k) => { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : null; };

async function measure(dir, players) {
  const G = await P4.gather(dir, () => {}), V = P4.aimRows(G.out), out = {};
  for (const y of Object.keys(V).sort()) {
    const rows = Object.fromEntries(Object.entries(V[y]).map(([id, v]) => [id, v.all])), f = P4.fitResid(rows);
    const adj = Object.values(rows).map((v) => v.adjz).filter(Number.isFinite), zone = Object.values(rows).map((v) => v.zone).filter(Number.isFinite);
    const o = { n: adj.length, n_fit: f.ids.length, sd_adj: r3(S.sd(adj)), sd_zone: r3(S.sd(zone)), resid_sd: r3(S.sd(f.res)), r2: f.fit ? r3(f.fit.r2) : null };
    // The league's zone % and BB % (every pitch / PA in the season, from the per-pitcher sums).
    let zN = 0, zIn = 0, pa = 0, bb = 0;
    for (const id in G.out[y]) { const a = G.out[y][id].all; zN += a.zN; zIn += a.zIn; pa += a.pa; bb += a.bb; }
    o.lg_zone = r3(100 * zIn / zN); o.lg_bb = r3(100 * bb / pa);
    if (players && players[y]) { // the engine: does the residual follow the hidden tendency?
      const P = players[y], zi = f.ids.map((id) => { const p = P['p' + id]; return p && p.tendencies ? p.tendencies.zoneIntent : NaN; });
      const ok = zi.map((v, i) => i).filter((i) => Number.isFinite(zi[i]));
      o.r_resid_zi = r3(S.corr(ok.map((i) => f.res[i]), ok.map((i) => zi[i])));
      o.r_adj_zi = r3(S.corr(ok.map((i) => rows[f.ids[i]].adjz), ok.map((i) => zi[i])));
    }
    out[y] = o;
  }
  return out;
}

function summary(per) {
  const ys = Object.keys(per), m = (k) => r3(ys.reduce((s, y) => s + per[y][k], 0) / ys.length);
  const sum = {};
  for (const k of ['n', 'sd_adj', 'resid_sd', 'r2', 'lg_zone', 'lg_bb', 'r_resid_zi', 'r_adj_zi']) if (ys.every((y) => Number.isFinite(per[y][k]))) sum[k] = m(k);
  sum.resid_sd_range = [Math.min(...ys.map((y) => per[y].resid_sd)), Math.max(...ys.map((y) => per[y].resid_sd))];
  return sum;
}

async function main() {
  const cmd = process.argv[2], json = arg('json'), t0 = Date.now();
  let res;
  if (cmd === 'mlb') {
    const per = await measure(arg('cache'));
    res = { source: 'mlb', per, mean: summary(per) };
  } else if (cmd === 'engine') {
    const k = Number(arg('k')), out = arg('out'), seasons = Number(arg('seasons') || 1), seed = arg('seed') || '11';
    if (!Number.isFinite(k) || !out) throw new Error('usage: engine --k=K --seasons=N --seed=S --out=ECACHE');
    require('../engine').exportSeasons({ seasons, seed: /^\d+$/.test(seed) ? Number(seed) : seed, out, say: (s) => console.log('  ' + s), hook: (B3) => { B3.tune.RATE.zoneK = k; } });
    const players = {};
    for (const f of fs.readdirSync(out)) { const m = /^players-(\d{4})\.json$/.exec(f); if (m) players[m[1]] = JSON.parse(fs.readFileSync(path.join(out, f), 'utf8')).players; }
    const per = await measure(out, players);
    res = { source: 'engine', zoneK: k, seed, seasons, per, mean: summary(per) };
    if (!process.argv.includes('--keep')) fs.rmSync(out, { recursive: true, force: true });
  } else if (cmd === 'table') {
    for (const f of process.argv.slice(3)) {
      const r = JSON.parse(fs.readFileSync(f, 'utf8')), s = r.mean;
      console.log([r.source === 'mlb' ? 'MLB' : 'zoneK ' + r.zoneK, 'n ' + s.n, 'adj SD ' + s.sd_adj, 'resid SD ' + s.resid_sd + ' [' + s.resid_sd_range.join(', ') + ']',
        'R² ' + s.r2, 'zone % ' + s.lg_zone, 'BB % ' + s.lg_bb, s.r_resid_zi !== undefined ? 'r(resid, ZI) ' + s.r_resid_zi : ''].join('  '));
    }
    return;
  } else throw new Error('usage: see the header of tools/lib/audit/r23m/zonefit.js');
  res.seconds = Math.round((Date.now() - t0) / 1000);
  console.log(JSON.stringify(res, null, 1));
  if (json) fs.writeFileSync(json, JSON.stringify(res, null, 1) + '\n');
}

main().catch((e) => { console.error(e.stack || e); process.exit(1); });
