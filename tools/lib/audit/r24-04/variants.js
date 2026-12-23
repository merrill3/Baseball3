// The rule with the walks' and strikeouts' guards read two ways, for the architect to choose: as written, and "no farther from MLB than today's engine plus the
// width" (MLB 2024-26: K 22.31, BB 8.49 with intentional walks, 8.20 without; the engine has none).   node variants.js OUTDIR   writes rule-*.json there
'use strict';
const fs = require('fs'), path = require('path'), f = require('../rule/rule').format, r0 = fs.readFileSync(path.join(__dirname, 'rule.json')), W = JSON.parse(fs.readFileSync(path.join(__dirname, 'bands.json'))), o = process.argv[2];
const V = { written: {}, 'bb-mlb': { 'g BB%': 8.49 }, 'bb-mlb-unintentional': { 'g BB%': 8.2 }, 'k-mlb': { 'g K%': 22.31 }, 'both-mlb': { 'g BB%': 8.49, 'g K%': 22.31 } };
for (const v in V) { const r = JSON.parse(r0); for (const id in V[v]) { const l = r.lines.find((x) => x.id === id); l.band = { mlb: V[v][id], no_farther: W[l.read].width }; } fs.writeFileSync(path.join(o, 'rule-' + v + '.json'), f(r)); }
