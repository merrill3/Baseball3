// 7b2p2 (555): the hidden draws of the hitters who came to bat, weighted by times up, v3's fixed deal and d1's own, league by league. (Why launch didn't climb as told.)   node loft55.js SEED ..   (seasons in /root/w/r8)
const fs = require('fs'), path = require('path'), zlib = require('zlib'), { loadCore } = require('../../load.js'), H = __dirname, B3 = loadCore();
const LV = require('./arms/d1.json'); for (const k in LV) { const p = k.split('.'), z = p.pop(); let o = B3.tune; for (const x of p) o = o[x]; o[z] = LV[k]; } if (B3.tune.moveClear) B3.tune.moveClear();
const KS = ['loft', 'highLow', 'steady'], all = {};
for (const a of ['v3', 'd1']) for (const s of process.argv.slice(2)) {
  B3.tune.RATE.deal = a === 'd1'; const deal = B3.players.dealOf(s), d = '/root/w/r8/' + a + '-' + s, n = {};
  for (const f of fs.readdirSync(d).filter((x) => /^pitches-/.test(x))) { const L = zlib.gunzipSync(fs.readFileSync(path.join(d, f))).toString().split('\n'), h = L[0].split('\t'), b = h.indexOf('batter'), e = h.indexOf('events'); for (const l of L.slice(1)) { const c = l.split('\t'); if (c[e]) n[c[b]] = (n[c[b]] || 0) + 1; } }
  const r = {}; let N = 0; for (const i in n) { const p = { id: 'p' + i }; if (deal) p.deal = deal; const t = B3.ratings.timingOf(p), z = { early: t.l, cons: t.c }; for (const k of KS) z[k] = B3.ratings.idZ(p, k); for (const k in z) r[k] = (r[k] || 0) + n[i] * z[k]; N += n[i]; }
  for (const k in r) r[k] /= N; (all[a] = all[a] || []).push(r); console.log(a, s, Object.entries(r).map(([k, v]) => k + ' ' + v.toFixed(3)).join(' '));
}
for (const a in all) console.log(a, 'mean', Object.keys(all[a][0]).map((k) => k + ' ' + (all[a].reduce((x, r) => x + r[k], 0) / all[a].length).toFixed(3)).join(' '));
