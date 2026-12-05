// The growth draft's league check (M3's planning session (d2), Session 53): a generated league's 30 organizations grow and
// age for N offseasons with growth.js, with stand-ins for what M6 and M7 build (retirements; young players signed to keep
// each organization at 40), and the league's make-up is printed each few years. Node only; it checks nothing (exit 0).
// It plays no games: playing time is the organization's best 26 by overall, and the season's own results don't count yet.
//   node docs/look/develop/proto.js [--years=20] [--seed=1] [--anchor=0|1] [--focus=0|1]
// --anchor=1 (the draft's rule): after each offseason every rating's league mean is shifted back to year 0's, so the
// calibration (60 = an average big-leaguer) holds. --focus=1 gives every player a random focus (the levers' check).
'use strict';
const fs = require('fs');
const path = require('path');
const vm = require('vm');
const { sandbox, coreFiles, ROOT } = require('../../../tools/lib/load');

const arg = (k, d) => { const x = process.argv.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
const SPREAD = arg('spread', '1') === '1';
const YEARS = +arg('years', 20), SEED = arg('seed', '1'), ANCHOR = arg('anchor', '1') === '1', FOCUS = arg('focus', '0') === '1';

const ctx = sandbox();
for (const rel of coreFiles()) vm.runInContext(fs.readFileSync(path.join(ROOT, rel), 'utf8'), ctx, { filename: rel });
vm.runInContext(fs.readFileSync(path.join(__dirname, 'growth.js'), 'utf8'), ctx, { filename: 'growth.js' });
const B3 = ctx.B3, G = B3.growthDraft;
for (const k of ['common', 'group', 'year', 'rating']) if (arg(k)) G.LUCK[k] = +arg(k);

const rng = B3.rng.create('develop:' + SEED), gctx = B3.players.context();
const orgs = [];
for (let i = 0; i < 30; i++) {
  const s = B3.players.squad(rng, gctx);
  orgs.push([].concat(s.regulars, s.bench, s.starters, s.relievers, s.reserves));
}
const all = () => [].concat(...orgs);
for (const p of all()) G.setup(p, rng);

const mean = (xs) => xs.reduce((a, b) => a + b, 0) / (xs.length || 1);
const sd = (xs) => { const m = mean(xs); return Math.sqrt(mean(xs.map((x) => (x - m) * (x - m)))); };
const q = (xs, f) => { const v = xs.slice().sort((a, b) => a - b); return v[Math.min(v.length - 1, Math.floor(f * v.length))]; };
const ovr = (p) => B3.overall.of(p);

// Each organization's best 26 (13 hitters, 13 pitchers by overall) play; the regulars are its best 9 hitters, the rotation
// its best 5 starters by the starter's overall.
function tiers(org) {
  const hit = org.filter((p) => p.pos !== 'P').sort((a, b) => ovr(b) - ovr(a));
  const sp = org.filter((p) => p.pos === 'P' && p.role === 'SP').sort((a, b) => ovr(b) - ovr(a));
  const rp = org.filter((p) => p.pos === 'P' && p.role !== 'SP').sort((a, b) => ovr(b) - ovr(a));
  return { regulars: hit.slice(0, 9), active: hit.slice(0, 13).concat(sp.slice(0, 5), rp.slice(0, 8)), rotation: sp.slice(0, 5) };
}

// Every rating's league mean (grades as one).
function levels(withSd) {
  const L = {}, n = {}, S2 = {};
  for (const p of all()) {
    for (const k of G.keys(p)) {
      const key = k[0] === '@' ? '@grade' : k, v = k[0] === '@' ? p.arsenal[k.slice(1)].grade : p.ratings[k];
      L[key] = (L[key] || 0) + v; n[key] = (n[key] || 0) + 1; S2[key] = (S2[key] || 0) + v * v;
    }
  }
  for (const k in L) { L[k] /= n[k]; S2[k] = Math.sqrt(Math.max(0, S2[k] / n[k] - L[k] * L[k])); }
  return withSd ? { m: L, sd: S2 } : L;
}
const BASE0 = levels(true), BASE = BASE0.m;

function report(year, extra) {
  const P = all(), T = orgs.map(tiers);
  const reg = [].concat(...T.map((t) => t.regulars)), rot = [].concat(...T.map((t) => t.rotation)), act = [].concat(...T.map((t) => t.active));
  const L = levels();
  const hitR = []; for (const p of P) if (p.pos !== 'P') for (const k of ['contact', 'timing', 'launch', 'rawPower', 'recognition', 'discipline']) hitR.push(p.ratings[k]);
  const ro = reg.map(ovr), so = rot.map(ovr);
  console.log('year ' + String(year).padStart(2) + ' | mean age ' + mean(P.map((p) => p.age)).toFixed(1) + ' (24-: ' + (100 * P.filter((p) => p.age <= 24).length / P.length).toFixed(0) +
    '%, 33+: ' + (100 * P.filter((p) => p.age >= 33).length / P.length).toFixed(0) + '%) | hitting ratings mean ' + mean(hitR).toFixed(1) + ' sd ' + sd(hitR).toFixed(1) +
    ' | speed ' + L.speed.toFixed(1) + ' velo ' + L.velocity.toFixed(1) + ' cmd ' + L.command.toFixed(1) + ' grades ' + L['@grade'].toFixed(1) +
    ' | regulars p50 ' + q(ro, 0.5) + ' p95 ' + q(ro, 0.95) + ' 70+ ' + (100 * ro.filter((x) => x >= 70).length / ro.length).toFixed(1) + '% 80+ ' + (100 * ro.filter((x) => x >= 80).length / ro.length).toFixed(1) +
    '% | rotation p50 ' + q(so, 0.5) + ' 70+ ' + (100 * so.filter((x) => x >= 70).length / so.length).toFixed(1) + '% | active mean ' + mean(act.map(ovr)).toFixed(1) + (extra || ''));
}

// The age curve as people would see it: the regulars' mean overall by age (year YEARS only).
function byAge() {
  const P = all(), rows = [];
  for (let a = 21; a <= 39; a += 2) {
    const g = P.filter((p) => p.age === a || p.age === a + 1);
    if (g.length) rows.push(a + '-' + (a + 1) + ': ' + mean(g.map(ovr)).toFixed(1) + ' (' + g.length + ')');
  }
  console.log('  overall by age, everyone: ' + rows.join(', '));
}

const FOCI = { hitter: Object.keys(G.FOCUS.hitter), pitcher: Object.keys(G.FOCUS.pitcher) };
console.log('The growth draft on a generated league: seed ' + SEED + ', ' + YEARS + ' offseasons, the league keeps its level: ' + (ANCHOR ? (SPREAD ? 'mean and spread' : 'mean') : 'no') + ', random focuses: ' + (FOCUS ? 'yes' : 'no'));
report(0);
byAge();
// The outlook's check: every player 24 or younger now, his shown potential against his best overall in the next 10 years.
const OUTLOOK = [];
for (const p of all()) if (p.age <= 24) { const o = G.outlook(p); OUTLOOK.push({ p: p, pot: o.potential, now: o.now, best: o.now }); }
let events = { breakout: 0, bust: 0, pitch: 0 }, retired = 0, shiftSum = 0;
for (let y = 1; y <= YEARS; y++) {
  for (const org of orgs) {
    const play = new Set(tiers(org).active);
    for (const p of org) {
      if (FOCUS) p.dev.focus = rng.pick(FOCI[p.pos === 'P' ? 'pitcher' : 'hitter']);
      const r = G.step(p, rng, { share: 1, reps: play.has(p) ? 1 : 0, offseason: true });
      if (r.note) events[r.note.kind]++;
      p.age++;
    }
  }
  // Retirements (a stand-in for M6's): 36 and up more each year, everyone at 41; 30 and up below replacement (overall 35)
  // half the time. Each is replaced by a young player of the same kind (a stand-in for the draft and signings, M7).
  for (const org of orgs) {
    for (let i = 0; i < org.length; i++) {
      const p = org[i], o = ovr(p);
      const go = p.age >= 41 || (p.age >= 36 && rng.chance(0.15 + 0.15 * (p.age - 36))) || (p.age >= 30 && o < 35 && rng.chance(0.5));
      if (!go) continue;
      retired++;
      const age = 21 + rng.int(3);
      const np = p.pos === 'P' ? B3.players.pitcher(rng, gctx, { role: p.role, tier: 'reserve', age: age }) : B3.players.hitter(rng, gctx, { pos: p.pos, tier: 'reserve', age: age });
      G.setup(np, rng);
      org[i] = np;
    }
  }
  // The league keeps its level: each rating's mean shifted back to year 0's (whole points, carried in each player's fraction).
  // With --spread=1 each rating's spread is pulled back to year 0's as well (v = mean0 + (v - mean) x sd0 / sd).
  if (ANCHOR) {
    const LS = levels(true), L = LS.m;
    for (const k in L) {
      const s = BASE[k] - L[k], f = SPREAD && LS.sd[k] > 0 ? BASE0.sd[k] / LS.sd[k] : 1;
      shiftSum += Math.abs(s);
      const fix = (v) => Math.max(20, Math.min(99, Math.round(BASE[k] + (v - L[k]) * f)));
      for (const p of all()) {
        if (k === '@grade') { if (p.pos === 'P') for (const t of p.pitches) p.arsenal[t].grade = fix(p.arsenal[t].grade); }
        else if (p.ratings[k] !== undefined && G.keys(p).indexOf(k) >= 0) p.ratings[k] = fix(p.ratings[k]);
      }
    }
  }
  const alive = new Set(all());
  for (const x of OUTLOOK) if (y <= 10 && alive.has(x.p)) x.best = Math.max(x.best, ovr(x.p));
  if (y % 5 === 0 || y === 1) report(y, ' | so far: ' + retired + ' retired, breakouts ' + events.breakout + ', busts ' + events.bust + ', new pitches ' + events.pitch +
    (ANCHOR ? ', mean shift a rating ' + (shiftSum / y / Object.keys(BASE).length).toFixed(2) + ' a year' : ''));
}
byAge();
{
  const bins = [[20, 45], [45, 55], [55, 65], [65, 75], [75, 100]];
  console.log('  the outlook against the next 10 years (players 24 or younger at year 0; best overall reached while still in the league):');
  for (const [lo, hi] of bins) {
    const g = OUTLOOK.filter((x) => x.pot >= lo && x.pot < hi);
    if (g.length) console.log('    potential ' + lo + '-' + (hi - 1) + ': ' + g.length + ' players, now ' + mean(g.map((x) => x.now)).toFixed(1) + ', potential ' + mean(g.map((x) => x.pot)).toFixed(1) + ', best reached ' + mean(g.map((x) => x.best)).toFixed(1));
  }
}
