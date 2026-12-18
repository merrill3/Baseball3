// R2.3j3b (phase2-r23.md 6.3 item 1h, the pre-set rule's ledger part): every run-ledger part (tools/lib/audit/drift/drift.js
// ledgerParts: row|field, runs a team-game) that moved more than 0.05 between the before (the starting head) and a point. A move is
// allowed only in roll.*, class.GB_DP, class.LD_DP, group.*, total (the rule's named list); any other is a stop.
//   node ledgercheck.js BEFORE.json AFTER.json [--json=FILE]   (runledger.js --json files). Exit 1 when a part off the list moved.
'use strict';
const fs = require('fs');
const { ledgerParts } = require('../drift/drift');
const [bf, af] = process.argv.slice(2).filter((s) => !s.startsWith('--'));
const js = (process.argv.find((s) => s.startsWith('--json=')) || '').slice(7);
const B = ledgerParts(JSON.parse(fs.readFileSync(bf, 'utf8'))), A = ledgerParts(JSON.parse(fs.readFileSync(af, 'utf8')));
const ok = (k) => /^(roll\.|group\.|total\|)/.test(k) || /^class\.(GB_DP|LD_DP)\|/.test(k);
const keys = Array.from(new Set(Object.keys(B).concat(Object.keys(A)))).filter((k) => /^(roll|class|group)\./.test(k) || k.startsWith('total|'));
const moved = keys.map((k) => ({ k, before: B[k] || 0, after: A[k] || 0, d: (A[k] || 0) - (B[k] || 0) })).filter((x) => Math.abs(x.d) > 0.05)
  .sort((a, b) => Math.abs(b.d) - Math.abs(a.d)).map((x) => Object.assign(x, { allowed: ok(x.k) }));
const bad = moved.filter((x) => !x.allowed);
for (const x of moved) console.log((x.allowed ? '  on list  ' : '  OFF LIST ') + x.k.padEnd(28) + ' ' + x.before.toFixed(3).padStart(7) + ' -> ' + x.after.toFixed(3).padStart(7) + '  (' + (x.d >= 0 ? '+' : '') + x.d.toFixed(3) + ')');
console.log(moved.length + ' parts moved more than 0.05; off the list: ' + bad.length + (bad.length ? ' (' + bad.map((x) => x.k).join(', ') + ')' : ''));
if (js) fs.writeFileSync(js, JSON.stringify({ moved, offList: bad.map((x) => x.k) }, null, 1) + '\n');
process.exitCode = bad.length ? 1 : 0;
