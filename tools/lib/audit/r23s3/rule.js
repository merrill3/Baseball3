'use strict';
// R2.3s3: the pre-set rule (phase2-r23.md 6.3 item 4), read in one place. Ship if both hanger rows (pitchladder R21f.hanger.SL / FS,
// seeds 1-3's mean) sit inside MLB's intervals, both Spin effects (r23s3/spin.js's engine in / z) are within 0.15 of target (FC +0.62,
// FS -0.37), K and runs (seasontest, the mean of seeds 1-3) move inside their drift bands (base-r23.json's league rule), and no ledger
// part (runledger on seasons 1-3, pooled) moves more than 0.05 runs a team-game from the base's.
//   node tools/lib/audit/r23s3/rule.js --hang=out/hangtab.json --point=NAME --spin=out/spin.json --run=AFTER.json [--json=FILE]
// AFTER.json: node tools/driftcheck.js make ... --season=s1,s2,s3 --ledger=L --out=AFTER.json. Claude's default.
const fs = require('fs');
const path = require('path');
const D = require('../drift/drift');
const arg = (k) => (process.argv.find((s) => s.startsWith('--' + k + '=')) || '').slice(k.length + 3) || null;
const base = require('../drift/base-r23.json');
const hang = JSON.parse(fs.readFileSync(arg('hang'), 'utf8'))[arg('point')];
const mlbI = JSON.parse(fs.readFileSync(arg('hang'), 'utf8')).mlb;
const spin = JSON.parse(fs.readFileSync(arg('spin'), 'utf8'));
const run = JSON.parse(fs.readFileSync(arg('run'), 'utf8'));
const out = { checks: [] };
const add = (name, value, lo, hi, pass) => out.checks.push({ name, value, lo, hi, pass });
for (const t of ['SL', 'FS']) {
  const m = String(mlbI[t]).match(/\[(-?[\d.]+), (-?[\d.]+)\]/);
  const v = hang[t].mean;
  add('hanger ' + t, v, +m[1], +m[2], v >= +m[1] && v <= +m[2]);
}
const target = { FC: 0.62, FS: -0.37 };
for (const t of ['FC', 'FS']) { const v = spin[t].engine.inchesPerZ; add('Spin ' + t + ' in a z', v, target[t] - 0.15, target[t] + 0.15, Math.abs(v - target[t]) <= 0.15); }
// K and runs: the league rule's mean of seeds 1-3 against the base's, inside the band.
const flat = D.flatten(run), lr = base.league_rule;
const rule = { mode: lr.mode, x: lr.x, floorRel: lr.floor_rel, floorAbs: lr.floor_abs, runSeeds: lr.run_seeds };
for (const id of ['league.runs', 'league.k_pct']) {
  const v = base.values['league|' + id], S = rule.runSeeds;
  const after = S.map((s) => flat.values['season' + s + '|' + id]).reduce((a, b) => a + b, 0) / S.length;
  const b = S.map((s) => v.seeds[s]).reduce((a, c) => a + c, 0) / S.length, band = D.leagueBand(v, rule, S.length);
  add(id + ' move (band ' + band.toFixed(3) + ')', after - b, -band, band, Math.abs(after - b) <= band);
  out[id] = { base: b, after: after };
}
// The ledger: every part's move against the base's pooled seeds 1-3, the largest first.
const parts = run.ledger.parts, mv = [];
for (const k in base.values) if (base.values[k].src === 'ledger') { const p = k.slice(7), a = parts[p] !== undefined ? parts[p] : 0; mv.push([p, base.values[k].base, a, a - base.values[k].base]); }
mv.sort((x, y) => Math.abs(y[3]) - Math.abs(x[3]));
out.ledger = mv.slice(0, 12).map((r) => ({ part: r[0], base: r[1], after: r[2], move: r[3] }));
add('largest ledger part move (' + mv[0][0] + ')', mv[0][3], -0.05, 0.05, Math.abs(mv[0][3]) <= 0.05);
out.ship = out.checks.every((c) => c.pass);
const f = (x) => (x >= 0 ? '+' : '') + x.toFixed(3);
for (const c of out.checks) console.log((c.pass ? 'pass ' : 'MISS ') + c.name.padEnd(48) + f(c.value) + '  [' + f(c.lo) + ', ' + f(c.hi) + ']');
console.log('runs ' + out['league.runs'].base.toFixed(3) + ' -> ' + out['league.runs'].after.toFixed(3) + ', K % ' + out['league.k_pct'].base.toFixed(2) + ' -> ' + out['league.k_pct'].after.toFixed(2));
console.log('ledger, largest moves: ' + out.ledger.slice(0, 8).map((r) => r.part + ' ' + f(r.move)).join(', '));
console.log(out.ship ? 'SHIP: every part of the rule passes' : 'SHIP NOTHING: the rule misses');
if (arg('json')) fs.writeFileSync(arg('json'), JSON.stringify(out, (k, v) => (typeof v === 'number' ? Math.round(v * 10000) / 10000 : v), 1) + '\n');
