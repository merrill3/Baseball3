// The rule with one or two guards read another way, for the architect to choose (fork.md 10).   node variants.js OUTDIR   writes rule-NAME.json there
'use strict';
const fs = require('fs'), path = require('path'), f = require('../rule/rule').format, r0 = fs.readFileSync(path.join(__dirname, 'rule.json')), W = JSON.parse(fs.readFileSync(path.join(__dirname, 'bands.json'))).fps.width;
const L = JSON.parse(fs.readFileSync(path.join(__dirname, 'out/mlb.json'))).line, mlb = +((L[2024].fps + L[2025].fps) / 2).toFixed(2), first = { mlb, no_farther: W }, ff = JSON.parse(fs.readFileSync(path.join(__dirname, '../r24-04/rule.json'))).lines.find((l) => l.id === 'g use RP FF').band;
const V = { 'first-mlb': { 'g first pitch': first }, 'first-mlb-ff-step4': { 'g first pitch': first, 'g use RP FF': ff } };
for (const v in V) { const r = JSON.parse(r0); for (const id in V[v]) r.lines.find((x) => x.id === id).band = V[v][id]; fs.writeFileSync(path.join(process.argv[2], 'rule-' + v + '.json'), f(r)); }
