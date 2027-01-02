const R = process.cwd(), fs = require('fs'), path = require('path'), { loadCore } = require(R + '/tools/lib/load');
process.env.B3_TWEAK = 'tools/lib/audit/r24arch/tweak.js';
const A = R + '/tools/lib/audit'; let n = 0, withL = 0, sub = 0; const res = {};
const st = fs.readFileSync(R + '/state.md', 'utf8');
for (const d of fs.readdirSync(A).sort()) { const p = A + '/' + d + '/arms'; if (!fs.existsSync(p)) continue;
  for (const f of fs.readdirSync(p).sort()) { if (!/\.json$/.test(f)) continue; n++; const raw = fs.readFileSync(p + '/' + f, 'utf8'); let l; try { l = JSON.parse(raw); } catch (e) { continue; }
    const ks = Object.keys(l); if (ks.some((k) => /^ERR\.(bases|steal)\./.test(k) || k === 'ERR')) sub++;
    if (!ks.some((k) => k === 'ERR.bases' || k === 'ERR.steal')) continue; withL++;
    process.env.LEVERS = raw; let m = 'loads'; try { loadCore(); } catch (e) { m = e.message.slice(0, 90); }
    // largest |sum-1|
    let mb = 0, ms = 0; const B = l['ERR.bases'], S = l['ERR.steal'];
    try { if (B) for (const k in B) for (const o of B[k]) for (const L of o) mb = Math.max(mb, Math.abs(L.reduce((s, r) => s + r[0], 0) - 1)); } catch (e) { mb = 'n/a'; }
    try { if (S) for (const v of [S.alone, S.third].concat(S.who.map((w) => Object.values(w)))) ms = Math.max(ms, Math.abs(v.reduce((s, x) => s + x, 0) - 1)); } catch (e) { ms = 'n/a'; }
    console.log(d + '/' + f + ' : ' + m + ' | bases ' + (B === null ? 'null' : B ? 'set' : '-') + ' steal ' + (S === null ? 'null' : S ? 'set' : '-') + ' | max|sum-1| endings ' + (typeof mb === 'number' ? mb.toExponential(2) : mb) + ' steal ' + (typeof ms === 'number' ? ms.toExponential(2) : ms));
  } }
console.log('arms ' + n + ', with ERR.bases or ERR.steal ' + withL + ', with a sub-key of them or ERR whole ' + sub);
