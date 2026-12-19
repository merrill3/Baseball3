// R2.3j3b2: one-season run ledgers (runledger.js JSON, seeds 1-3) pooled for driftcheck.js make: a made ledger (drift.js makeLedger's
// form) with each part the mean of the seasons' parts, matched by id (equal team-games a season), the team-games summed.
//   node pool-ledger.js OUT.json L1.json L2.json L3.json
'use strict';
const fs = require('fs');
const { ledgerParts } = require('../drift/drift');
const [out, ...fl] = process.argv.slice(2);
const L = fl.map((f) => JSON.parse(fs.readFileSync(f, 'utf8'))), P = L.map(ledgerParts), parts = {};
for (const p of P) for (const k in p) parts[k] = (parts[k] || 0) + p[k] / P.length;
const years = L[0].inputs && L[0].inputs.years ? L[0].inputs.years.slice() : null;
fs.writeFileSync(out, JSON.stringify({ seeds: ['1', '2', '3'], years, team_games: L.reduce((a, x) => a + x.teamGames.engine, 0), parts }) + '\n');
