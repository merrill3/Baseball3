// The farm check (M3's planning session (d3), prospect development, Session 54): a generated league's 30 organizations,
// each with its 40 and a Prospects group outside the 40, run N years with the (d2) growth draft (../develop/growth.js),
// a 10-round draft a year, promotions to the 40, the protection rule's draft (exposed prospects claimed in the winter),
// minor-league free agency after 7 seasons and the group's cap. It prints how many draftees reach the 40, the 26 and a
// regular's job by round, how long it takes, the group's size and age, the homegrown share of the 40s, and the (d2)
// league check (the regulars' median and stars), so the draft's numbers are checked against MLB's rough figures.
// Node only; it checks nothing (exit 0). It plays no games: the 26 are each organization's best by overall.
//   node docs/look/prospects/farm.js [--years=20] [--seed=1] [--cap=30] [--rounds=10] [--level=-9] [--rule5=1] [--minors=0.5]
// Every number here is Claude's default for the draft (notes.md), for M6 and M7 to calibrate.
'use strict';
const fs = require('fs');
const path = require('path');
const vm = require('vm');
const { sandbox, coreFiles, ROOT } = require('../../../tools/lib/load');

const arg = (k, d) => { const x = process.argv.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
const YEARS = +arg('years', 20), SEED = arg('seed', '1'), CAP = +arg('cap', 30), ROUNDS = +arg('rounds', 10);
const RULE5 = arg('rule5', '1') === '1', MINORS = +arg('minors', 0.5);

const ctx = sandbox();
for (const rel of coreFiles()) vm.runInContext(fs.readFileSync(path.join(ROOT, rel), 'utf8'), ctx, { filename: rel });
vm.runInContext(fs.readFileSync(path.join(__dirname, '..', 'develop', 'growth.js'), 'utf8'), ctx, { filename: 'growth.js' });
vm.runInContext(fs.readFileSync(path.join(__dirname, 'prospects-core.js'), 'utf8'), ctx, { filename: 'prospects-core.js' });
const B3 = ctx.B3, G = B3.growthDraft, PR = B3.prospectsDraft;
for (const k of ['level', 'spread', 'err', 'walk']) if (arg(k)) PR.CLASS[k] = +arg(k);
for (const k of ['margin', 'fill']) if (arg(k)) PR.RULES[k] = +arg(k);

const rng = B3.rng.create('farm:' + SEED), gctx = B3.players.context();
const mean = (xs) => xs.reduce((a, b) => a + b, 0) / (xs.length || 1);
const q = (xs, f) => { const v = xs.slice().sort((a, b) => a - b); return v[Math.min(v.length - 1, Math.floor(f * v.length))]; };
const pct = (a, b) => (b ? (100 * a / b).toFixed(0) : '–') + '%';

// value: a player's overall as what he is (a starter as a starter, a reliever on the relievers' scale); grp: hitters,
// starters and relievers are compared only among themselves.
const grp = (p) => (p.pos !== 'P' ? 'H' : p.role === 'SP' ? 'SP' : 'RP');
// Cached until the ratings next change (TICK moves after the growth and the anchor), since the overall and the outlook are
// the slow parts.
let TICK = 0;
const ovr = (p) => { if (!p._o || p._o[0] !== TICK) p._o = [TICK, B3.overall.of(p)]; return p._o[1]; };
const score = (p) => { if (!p._s || p._s[0] !== TICK) p._s = [TICK, PR.score(p)]; return p._s[1]; };

const orgs = [];
for (let i = 0; i < 30; i++) {
  const s = B3.players.squad(rng, gctx);
  const forty = [].concat(s.regulars, s.bench, s.starters, s.relievers, s.reserves);
  orgs.push({ id: i, forty: forty, farm: PR.startFarm(rng, gctx, 0) });
}
const everyone = () => [].concat(...orgs.map((o) => o.forty.concat(o.farm)));
for (const o of orgs) { for (const p of o.forty) G.setup(p, rng); for (const p of o.farm) PR.setupAmateur(p, rng); }
for (const o of orgs) for (const p of o.forty) p.home = { team: o.id, round: 0 }; // round 0: not drafted in this run

function best26(org) {
  const by = (g) => org.forty.filter((p) => grp(p) === g).sort((a, b) => ovr(b) - ovr(a));
  const h = by('H'), sp = by('SP'), rp = by('RP');
  return { regulars: h.slice(0, 9), active: new Set(h.slice(0, 13).concat(sp.slice(0, 5), rp.slice(0, 8))), rotation: sp.slice(0, 5) };
}

// The league's level (the (d2) anchor), measured on the 40s and applied to everyone, the farms included.
function levels() {
  const L = {}, n = {}, S2 = {};
  for (const o of orgs) for (const p of o.forty) for (const k of G.keys(p)) {
    const key = k[0] === '@' ? '@grade' : k, v = k[0] === '@' ? p.arsenal[k.slice(1)].grade : p.ratings[k];
    L[key] = (L[key] || 0) + v; n[key] = (n[key] || 0) + 1; S2[key] = (S2[key] || 0) + v * v;
  }
  for (const k in L) { L[k] /= n[k]; S2[k] = Math.sqrt(Math.max(0, S2[k] / n[k] - L[k] * L[k])); }
  return { m: L, sd: S2 };
}
const BASE = levels();
function anchor() {
  const LS = levels();
  for (const k in LS.m) {
    const f = LS.sd[k] > 0 ? BASE.sd[k] / LS.sd[k] : 1;
    const fix = (v) => Math.max(20, Math.min(99, Math.round(BASE.m[k] + (v - LS.m[k]) * f)));
    for (const p of everyone()) {
      if (k === '@grade') { if (p.pos === 'P') for (const t of p.pitches) p.arsenal[t].grade = fix(p.arsenal[t].grade); }
      else if (p.ratings[k] !== undefined && G.keys(p).indexOf(k) >= 0) p.ratings[k] = fix(p.ratings[k]);
    }
  }
}

// Every drafted player's record: { p, year, round, age, team, forty: year or null, active: year, regular: year, best }.
const DRAFTED = [];
const totals = { retired: 0, signed: 0, released: 0, mlfa: 0, capped: 0, protected: 0, exposed: 0, claimed: 0, kept: 0, promoted: 0 };
const yearly = [];

function signVeteran(org, g) {
  // A stand-in for free agency (M7): a reserve-level player aged 27-31 of the kind the 40 lacks.
  const age = 27 + rng.int(5);
  const p = g === 'H' ? B3.players.hitter(rng, gctx, { tier: 'reserve', age: age }) : B3.players.pitcher(rng, gctx, { role: g === 'SP' ? 'SP' : 'MR', tier: 'reserve', age: age });
  G.setup(p, rng);
  p.home = { team: org.id, round: -1 };
  totals.signed++;
  return p;
}

for (let y = 1; y <= YEARS; y++) {
  // 1. The draft at the All-Star break (owner's choice, Session 52): a class, 10 rounds, each pick the best left by the
  // scouts' outlook (the CPU sees true ratings, section 5, but the potential has the scouts' range); order random here.
  const cls = PR.draftClass(rng, gctx, 30 * ROUNDS + 60);
  for (const p of cls) PR.setupAmateur(p, rng);
  const board = cls.map((p) => ({ p: p, v: score(p) })).sort((a, b) => b.v - a.v);
  for (let r = 1; r <= ROUNDS; r++) {
    for (const o of orgs) {
      const pick = board.shift().p;
      pick.home = { team: o.id, round: r, year: y, age: pick.age };
      o.farm.push(pick);
      DRAFTED.push({ p: pick, year: y, round: r, age: pick.age, forty: null, active: null, regular: null, best: ovr(pick), pot: PR.outlook(pick).potential });
    }
  }
  // 2. The offseason's growth (the whole year here; in the game half comes in season). Playing time: the best 26 play
  // (regulars and the rotation every day); everyone else under 27, the reserves and the Prospects group, at --minors.
  for (const o of orgs) {
    const t = best26(o), every = new Set(t.regulars.concat(t.rotation));
    for (const p of o.forty.concat(o.farm)) {
      const reps = every.has(p) ? 1 : t.active.has(p) ? 0.5 : MINORS;
      PR.walk(p, rng, 1);
      G.step(p, rng, { share: 1, reps: reps, offseason: true });
      p.age++;
    }
  }
  anchor();
  TICK++;
  // 3. Retirements (the (d2) stand-in) and the Prospects group's departures: minor-league free agency after 7 seasons in the
  // organization (DESIGN.md section 5, team control), then the cap (the weakest by the scouts' score released).
  for (const o of orgs) {
    o.forty = o.forty.filter((p) => {
      const go = p.age >= 41 || (p.age >= 36 && rng.chance(0.15 + 0.15 * (p.age - 36))) || (p.age >= 30 && ovr(p) < 35 && rng.chance(0.5));
      if (go) totals.retired++;
      return !go;
    });
    o.farm = o.farm.filter((p) => { const go = y - p.home.year >= PR.RULES.mlfa; if (go) totals.mlfa++; return !go; });
    if (o.farm.length > CAP) {
      o.farm.sort((a, b) => score(b) - score(a));
      totals.capped += o.farm.length - CAP;
      o.farm = o.farm.slice(0, CAP);
    }
  }
  // 4. The 40 filled and improved from the farm (the CPU's rule in the draft: a prospect comes up when he is better than the
  // weakest of his kind on the 40 by PR.RULES.margin, or to fill a hole when he is at least PR.RULES.fill overall); holes left
  // are filled by veterans (a stand-in for free agency).
  for (const o of orgs) {
    const need = { H: 20, SP: 7, RP: 13 };
    for (const g of ['H', 'SP', 'RP']) {
      const mine = () => o.forty.filter((p) => grp(p) === g);
      const farmOf = () => o.farm.filter((p) => grp(p) === g).sort((a, b) => ovr(b) - ovr(a));
      while (mine().length < need[g]) {
        const f = farmOf()[0];
        if (f && ovr(f) >= PR.RULES.fill) { o.farm.splice(o.farm.indexOf(f), 1); o.forty.push(f); totals.promoted++; }
        else o.forty.push(signVeteran(o, g));
      }
      for (let guard = 0; guard < 5; guard++) {
        const f = farmOf()[0], w = mine().sort((a, b) => ovr(a) - ovr(b))[0];
        if (!f || !w || ovr(f) < ovr(w) + PR.RULES.margin) break;
        o.farm.splice(o.farm.indexOf(f), 1); o.forty.splice(o.forty.indexOf(w), 1); o.forty.push(f); totals.promoted++;
        if (w.home && w.home.year && y - w.home.year < PR.RULES.mlfa && w.age <= 25) o.farm.push(w); else totals.released++;
      }
    }
  }
  // 5. The protection rule (a draft of MLB's Rule 5, open question 3): a prospect in his 4th winter outside the 40 (5th if
  // drafted at 18) is exposed unless his team adds him; every other team may claim him if he would make its 26 now (he must
  // stay on its 26 all season or go back). Teams protect their exposed prospects whose outlook beats their weakest 40-man
  // player of his kind (that player is released).
  if (RULE5) {
    for (const o of orgs) {
      const due = o.farm.filter((p) => PR.due(p, y));
      for (const p of due.sort((a, b) => score(b) - score(a))) {
        const w = o.forty.filter((x) => grp(x) === grp(p) && !(x.home && x.home.year)).sort((a, b) => score(a) - score(b))[0] ||
          o.forty.filter((x) => grp(x) === grp(p)).sort((a, b) => score(a) - score(b))[0];
        if (w && score(p) > score(w) + 2) {
          o.farm.splice(o.farm.indexOf(p), 1); o.forty.splice(o.forty.indexOf(w), 1); o.forty.push(p); totals.protected++; totals.released++;
        } else { p.exposed = y; totals.exposed++; }
      }
    }
    for (const o of orgs) {
      for (const p of o.farm.filter((x) => x.exposed === y)) {
        for (const c of orgs) {
          if (c === o) continue;
          const t = best26(c), worst = [...t.active].filter((x) => grp(x) === grp(p)).sort((a, b) => ovr(a) - ovr(b))[0];
          if (worst && ovr(p) >= ovr(worst)) {
            o.farm.splice(o.farm.indexOf(p), 1);
            const out = c.forty.filter((x) => grp(x) === grp(p)).sort((a, b) => ovr(a) - ovr(b))[0];
            c.forty.splice(c.forty.indexOf(out), 1); c.forty.push(p); totals.claimed++; totals.released++;
            break;
          }
        }
      }
    }
  }
  // 6. The records: who reached the 40, the 26 and a regular's job (the best 9 hitters or 5 starters, or a reliever among
  // his team's best 4).
  const on40 = new Set(), act = new Set(), reg = new Set();
  for (const o of orgs) {
    const t = best26(o);
    for (const p of o.forty) on40.add(p);
    for (const p of t.active) act.add(p);
    for (const p of t.regulars.concat(t.rotation)) reg.add(p);
    for (const p of o.forty.filter((x) => grp(x) === 'RP').sort((a, b) => ovr(b) - ovr(a)).slice(0, 4)) reg.add(p);
  }
  for (const d of DRAFTED) {
    if (on40.has(d.p) && d.forty === null) d.forty = y;
    if (act.has(d.p) && d.active === null) d.active = y;
    if (reg.has(d.p) && d.regular === null) d.regular = y;
    if (on40.has(d.p) || orgs.some((o) => o.farm.indexOf(d.p) >= 0)) d.best = Math.max(d.best, ovr(d.p));
  }
  if (y % 5 === 0 || y === 1) {
    const regs = [].concat(...orgs.map((o) => best26(o).regulars)).map(ovr);
    const forty = [].concat(...orgs.map((o) => o.forty)), farm = [].concat(...orgs.map((o) => o.farm));
    const home = forty.filter((p) => p.home && p.home.year).length;
    console.log('year ' + String(y).padStart(2) + ' | regulars p50 ' + q(regs, 0.5) + ' 70+ ' + pct(regs.filter((x) => x >= 70).length, regs.length) +
      ' | 40s: mean age ' + mean(forty.map((p) => p.age)).toFixed(1) + ', drafted in this run ' + pct(home, forty.length) +
      ' | farms: ' + (farm.length / 30).toFixed(1) + ' a team, mean age ' + mean(farm.map((p) => p.age)).toFixed(1) +
      ' | a year: promoted ' + (totals.promoted / y / 30).toFixed(1) + ', veterans signed ' + (totals.signed / y / 30).toFixed(1) +
      ' a team; protected ' + (totals.protected / y).toFixed(0) + ', exposed ' + (totals.exposed / y).toFixed(0) + ', claimed ' + (totals.claimed / y).toFixed(1) +
      ', minor-league FA ' + (totals.mlfa / y).toFixed(0) + ', cut at the cap ' + (totals.capped / y).toFixed(0) + ' (league)');
  }
}

// By round, for the classes with 8+ years to show (MLB's rough figures: about two thirds of first-rounders reach the
// majors, about half of second-rounders, a third of rounds 3-5 and a fifth of rounds 6-10; it takes about 3 years from
// college and 4-5 from high school).
console.log('\nDraftees of years 1-' + (YEARS - 8) + ', by round (reached within the run): the 40 · the 26 · a regular · 70+ overall · median years to the 40');
const old = DRAFTED.filter((d) => d.year <= YEARS - 8);
const bands = [[1, 1], [2, 2], [3, 5], [6, 10]];
for (const [a, b] of bands) {
  const g = old.filter((d) => d.round >= a && d.round <= b);
  const yrs = g.filter((d) => d.forty !== null).map((d) => d.forty - d.year);
  console.log('  round ' + (a === b ? a : a + '-' + b) + ': ' + g.length + ' drafted · ' + pct(g.filter((d) => d.forty !== null).length, g.length) + ' · ' +
    pct(g.filter((d) => d.active !== null).length, g.length) + ' · ' + pct(g.filter((d) => d.regular !== null).length, g.length) + ' · ' +
    pct(g.filter((d) => d.best >= 70).length, g.length) + ' · ' + (yrs.length ? q(yrs, 0.5) : '–') + ' years');
}
for (const [name, f] of [['drafted at 18', (d) => d.age <= 18], ['drafted at 21-22', (d) => d.age >= 21]]) {
  const g = old.filter(f), yrs = g.filter((d) => d.forty !== null).map((d) => d.forty - d.year);
  console.log('  ' + name + ': ' + g.length + ' · the 40 ' + pct(yrs.length, g.length) + ' · median years to the 40 ' + (yrs.length ? q(yrs, 0.5) : '–'));
}
// The scouts' potential at the draft against the best overall reached.
console.log('  the potential at the draft against the best overall reached:');
for (const [lo, hi] of [[20, 40], [40, 50], [50, 60], [60, 70], [70, 100]]) {
  const g = old.filter((d) => d.pot >= lo && d.pot < hi);
  if (g.length) console.log('    potential ' + lo + '-' + (hi - 1) + ': ' + g.length + ', potential ' + mean(g.map((d) => d.pot)).toFixed(1) + ', best reached ' + mean(g.map((d) => d.best)).toFixed(1));
}
