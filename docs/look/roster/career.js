// The career check (M3's planning session (d4), roster player development, Session 55): a generated league's 30
// organizations, each with its 40 and its Prospects group, run N years with the (d2) growth draft, the (d3) farm (the draft,
// promotions, the cap) and this session's draft (roster-core.js): the veterans' lasting changes (the cliff, steps forward
// and back), injuries' lasting costs, the staffs' asks (positions for good, starters to the bullpen), retirements, and a
// stand-in free-agent pool (players let go wait there; a veteran nobody signs by Opening Day retires). It prints the 40s' age
// mix against MLB's rough figures, who retires and when, the veterans' changes, and how honest the decline's read is
// ("next year about N" and the three-year range). Node only; it checks nothing (exit 0). It plays no games: the 26 are each
// organization's best by overall, and injuries come by a year's chance from the built tables' rates.
//   node docs/look/roster/career.js [--years=20] [--seed=1] [--retire=1] [--vet=1] [--asks=1] [--lasting=1]
// --retire=0 uses (d2)'s stand-in retirements instead; --vet=0, --asks=0, --lasting=0 turn the other parts off.
// Every number here is Claude's default for the draft (notes.md), for M6 to calibrate.
'use strict';
const fs = require('fs');
const path = require('path');
const vm = require('vm');
const { sandbox, coreFiles, ROOT } = require('../../../tools/lib/load');

const arg = (k, d) => { const x = process.argv.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
const YEARS = +arg('years', 20), SEED = arg('seed', '1'), ROUNDS = 10, CAP = 30, MINORS = 0.5;
const RETIRE = arg('retire', '1') === '1', VETS = arg('vet', '1') === '1', ASKS = arg('asks', '1') === '1', LASTING = arg('lasting', '1') === '1';

const ctx = sandbox();
for (const rel of coreFiles()) vm.runInContext(fs.readFileSync(path.join(ROOT, rel), 'utf8'), ctx, { filename: rel });
for (const f of ['../develop/growth.js', '../prospects/prospects-core.js', 'roster-core.js']) vm.runInContext(fs.readFileSync(path.join(__dirname, f), 'utf8'), ctx, { filename: f });
const B3 = ctx.B3, G = B3.growthDraft, PR = B3.prospectsDraft, RD = B3.rosterDraft;
for (const k of ['noJob', 'hurt']) if (arg(k)) RD.RETIRE[k] = +arg(k);
if (arg('ageScale')) for (const a in RD.RETIRE.age) RD.RETIRE.age[a] = Math.min(0.95, RD.RETIRE.age[a] * +arg('ageScale'));

const rng = B3.rng.create('career:' + SEED), gctx = B3.players.context();
const mean = (xs) => xs.reduce((a, b) => a + b, 0) / (xs.length || 1);
const q = (xs, f) => { const v = xs.slice().sort((a, b) => a - b); return v[Math.min(v.length - 1, Math.floor(f * v.length))]; };
const pct = (a, b) => (b ? (100 * a / b).toFixed(1) : '–') + '%';
const grp = (p) => (p.pos !== 'P' ? 'H' : p.role === 'SP' ? 'SP' : 'RP');
let TICK = 0;
const ovr = (p) => { if (!p._o || p._o[0] !== TICK) p._o = [TICK, B3.overall.of(p)]; return p._o[1]; };
const score = (p) => { if (!p._s || p._s[0] !== TICK) p._s = [TICK, PR.score(p)]; return p._s[1]; };

const orgs = [];
for (let i = 0; i < 30; i++) {
  const s = B3.players.squad(rng, gctx);
  orgs.push({ id: i, forty: [].concat(s.regulars, s.bench, s.starters, s.relievers, s.reserves), farm: PR.startFarm(rng, gctx, 0) });
}
let POOL = []; // the free-agent stand-in: { p, since }
const everyone = () => [].concat(...orgs.map((o) => o.forty.concat(o.farm)), POOL.map((x) => x.p));
for (const o of orgs) { for (const p of o.forty) G.setup(p, rng); for (const p of o.farm) PR.setupAmateur(p, rng); }
for (const o of orgs) for (const p of o.forty) { p.seasons = Math.max(0, p.age - 23 - rng.int(3)); }

function best26(org) {
  const by = (g) => org.forty.filter((p) => grp(p) === g && !p.out).sort((a, b) => ovr(b) - ovr(a));
  const h = by('H'), sp = by('SP'), rp = by('RP');
  return { regulars: h.slice(0, 9), active: new Set(h.slice(0, 13).concat(sp.slice(0, 5), rp.slice(0, 8))), rotation: sp.slice(0, 5) };
}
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
  const LS = levels(), all = everyone();
  for (const k in LS.m) {
    const f = LS.sd[k] > 0 ? BASE.sd[k] / LS.sd[k] : 1;
    const fix = (v) => Math.max(20, Math.min(99, Math.round(BASE.m[k] + (v - LS.m[k]) * f)));
    for (const p of all) {
      if (k === '@grade') { if (p.pos === 'P') for (const t of p.pitches) p.arsenal[t].grade = fix(p.arsenal[t].grade); }
      else if (p.ratings[k] !== undefined && G.keys(p).indexOf(k) >= 0) p.ratings[k] = fix(p.ratings[k]);
    }
  }
}
function newVeteran(g) {
  // Players from outside the league's 40s (the stand-in for international and independent signings): 27-31, reserve-level.
  const age = 27 + rng.int(5);
  const p = g === 'H' ? B3.players.hitter(rng, gctx, { tier: 'reserve', age: age }) : B3.players.pitcher(rng, gctx, { role: g === 'SP' ? 'SP' : 'MR', tier: 'reserve', age: age });
  G.setup(p, rng);
  p.seasons = 2 + rng.int(4);
  return p;
}

// The season-ending injuries' yearly chances for a player on a 26 (from the built tables, js/core/injury.js: about 0.8 IL
// stints a pitcher-season and 0.5 a hitter-season, times each kind's weight share), and for the rest of the 40 a third of it.
const HURT = { P: [['UCL tear (Tommy John surgery)', 0.052], ['torn labrum', 0.010]], H: [['torn ACL', 0.0037], ['torn Achilles tendon', 0.0018], ['torn labrum', 0.0031]] };

const T = { retired: 0, final: 0, unsigned: 0, standIn: 0, ages: [], agesReg: [], cliff: 0, step: 0, back: 0, breakout: 0, bust: 0, inj: {}, injLoss: [], moves: 0, movesTo: {}, refused: 0, pen: 0, rest: 0, signedPool: 0, newVets: 0, promoted: 0 };
const NEXT = [], PROJ = [];
console.log('The career check: seed ' + SEED + ', ' + YEARS + ' years; retirements: ' + (RETIRE ? 'the (d4) draft' : '(d2)\'s stand-in') + ', veterans\' changes: ' + (VETS ? 'yes' : 'no') +
  ', asks: ' + (ASKS ? 'yes' : 'no') + ', injuries\' lasting costs: ' + (LASTING ? 'yes' : 'no'));
function ageMix(label) {
  const forty = [].concat(...orgs.map((o) => o.forty)), regs = [].concat(...orgs.map((o) => best26(o).regulars.concat(best26(o).rotation)));
  const ro = [].concat(...orgs.map((o) => best26(o).regulars)).map(ovr);
  const n = forty.length, ages = forty.map((p) => p.age);
  console.log(label + ' | 40s: mean age ' + mean(ages).toFixed(1) + ', 24-: ' + pct(ages.filter((a) => a <= 24).length, n) + ', 33+: ' + pct(ages.filter((a) => a >= 33).length, n) +
    ', 35+: ' + pct(ages.filter((a) => a >= 35).length, n) + ', 38+: ' + ages.filter((a) => a >= 38).length + ', 40+: ' + ages.filter((a) => a >= 40).length + ', oldest ' + Math.max(...ages) +
    ' | regulars and rotations 33+: ' + pct(regs.filter((p) => p.age >= 33).length, regs.length) + ' | regulars p50 ' + q(ro, 0.5) + ', 70+ ' + pct(ro.filter((x) => x >= 70).length, ro.length));
}
ageMix('year  0');

for (let y = 1; y <= YEARS; y++) {
  // 1. The draft at the break ((d3)'s farm).
  const cls = PR.draftClass(rng, gctx, 30 * ROUNDS + 60);
  for (const p of cls) PR.setupAmateur(p, rng);
  const board = cls.map((p) => ({ p: p, v: score(p) })).sort((a, b) => b.v - a.v);
  for (let r = 1; r <= ROUNDS; r++) for (const o of orgs) { const p = board.shift().p; p.home = { team: o.id, round: r, year: y, age: p.age }; o.farm.push(p); }
  // 2. The season: injuries (a year's chance; a season-ending one costs him the year's playing time), the growth (the whole
  // year here), the veterans' lasting changes, learning a new position back, then a year older.
  for (const o of orgs) {
    const t = best26(o), every = new Set(t.regulars.concat(t.rotation));
    for (const p of o.forty) {
      p.hurt = null;
      const table = HURT[p.pos === 'P' ? 'P' : 'H'], k = t.active.has(p) ? 1 : 1 / 3;
      for (const [name, c] of table) if (rng.chance(c * k)) { p.hurt = name; T.inj[name] = (T.inj[name] || 0) + 1; break; }
    }
    for (const p of o.forty.concat(o.farm)) {
      const reps = p.hurt ? 0 : every.has(p) ? 1 : t.active.has(p) ? 0.5 : MINORS;
      if (p.age <= 24) PR.walk(p, rng, 1);
      const r = G.step(p, rng, { share: 1, reps: reps, offseason: true });
      if (r.note && T[r.note.kind] !== undefined) T[r.note.kind]++;
      if (VETS && p.age >= 28) { const n = RD.vetEvent(p, rng, 1); if (n) T[n.kind]++; }
      if (p.moved) RD.learn(p, every.has(p) ? 140 : 50);
    }
    // Injuries' lasting costs, on the return (here: the same winter).
    if (LASTING) for (const p of o.forty) if (p.hurt) { const c = RD.injuryCost(p, rng, p.hurt); if (c) { const v = Object.values(c.changes); T.injLoss.push(-v.reduce((a, b) => a + b, 0)); } }
    for (const p of o.forty.concat(o.farm)) { p.age++; if (o.forty.indexOf(p) >= 0) p.seasons = (p.seasons || 0) + 1; }
  }
  for (const x of POOL) x.p.age++;
  anchor();
  TICK++;
  // The outlook's honesty (measured once, at year 10 -> 11): "next year about N" for 30+, and the three-year range.
  if (y === 10) {
    for (const o of orgs) for (const p of o.forty) if (p.age >= 30) {
      const ol = G.outlook(p);
      NEXT.push({ p: p, now: ol.now, next: ol.next, phase: ol.phase });
      if (PROJ.length < 160 && rng.chance(0.4)) PROJ.push({ p: p, rows: RD.project(p, rng, 3, 40), at: y });
    }
  }
  if (y === 11) for (const x of NEXT) x.after = x.p.gone ? null : ovr(x.p);
  for (const x of PROJ) if (y - x.at >= 1 && y - x.at <= 3) { x['y' + (y - x.at)] = x.p.gone ? null : ovr(x.p); }
  // 3. Retirements at the season's end: each player on a 40 decides (the draft) or the (d2) stand-in; unsigned free agents
  // 30+ retire; the pool's younger players wait up to two winters.
  for (const o of orgs) {
    o.forty = o.forty.filter((p) => {
      let go;
      if (RETIRE) {
        const d = RD.decide(p, rng, { ovr: ovr(p), job: true, hurt: !!p.hurt });
        if (d === 'final') { p.finalSeason = true; T.final++; }
        go = d === 'retire';
      } else go = p.age >= 41 || (p.age >= 36 && rng.chance(0.15 + 0.15 * (p.age - 36))) || (p.age >= 30 && ovr(p) < 35 && rng.chance(0.5));
      if (go) { T.retired++; T.ages.push(p.age); if (p.seasons >= 5) T.agesReg.push(p.age); p.gone = true; }
      return !go;
    });
    o.farm = o.farm.filter((p) => { const go = y - p.home.year >= PR.RULES.mlfa; if (go) POOL.push({ p: p, since: y }); return !go; });
    if (o.farm.length > CAP) { o.farm.sort((a, b) => score(b) - score(a)); for (const p of o.farm.slice(CAP)) p.gone = true; o.farm = o.farm.slice(0, CAP); }
  }
  POOL = POOL.filter((x) => {
    const stay = x.p.age < 30 ? y - x.since < 2 : false;
    if (!stay) { x.p.gone = true; if (x.p.age >= 30 && x.p.seasons) { T.unsigned++; T.retired++; T.ages.push(x.p.age); if (x.p.seasons >= 5) T.agesReg.push(x.p.age); } }
    return stay;
  });
  // 4. The staffs' asks at the rollover (the CPU's rule for every team: the moves its staff would ask).
  if (ASKS) for (const o of orgs) for (const p of o.forty) {
    if (p.pos === 'P' && p.role !== 'SP') continue;
    const a = RD.asks(p, null).filter((x) => x.staff && x.kind !== 'rest').sort((u, v) => (v.kind === 'move' ? 1 : 0) - (u.kind === 'move' ? 1 : 0))[0];
    if (!a) continue;
    if (RD.answer(p, a, rng, y) === 'no') { T.refused++; continue; }
    if (a.kind === 'move') { T.moves++; T.movesTo[a.pos] = (T.movesTo[a.pos] || 0) + 1; } else if (a.kind === 'pen') T.pen++;
  }
  TICK++;
  // 5. The 40s filled: from the farm first (35+), then the pool's best (a veteran signed), then a new veteran; a prospect
  // 3+ better than the weakest of his kind comes up (the weakest let go to the pool).
  for (const o of orgs) {
    const need = { H: 20, SP: 7, RP: 13 };
    for (const g of ['H', 'SP', 'RP']) {
      const mine = () => o.forty.filter((p) => grp(p) === g);
      const farmOf = () => o.farm.filter((p) => grp(p) === g).sort((a, b) => ovr(b) - ovr(a));
      while (mine().length < need[g]) {
        const f = farmOf()[0];
        const fa = POOL.filter((x) => grp(x.p) === g).sort((a, b) => ovr(b.p) - ovr(a.p))[0];
        const best = [f && ovr(f) >= PR.RULES.fill ? { k: 'farm', v: ovr(f) } : null, fa && ovr(fa.p) >= 38 ? { k: 'pool', v: ovr(fa.p) } : null].filter(Boolean).sort((a, b) => b.v - a.v)[0];
        if (best && best.k === 'farm') { o.farm.splice(o.farm.indexOf(f), 1); o.forty.push(f); T.promoted++; }
        else if (best) { POOL.splice(POOL.indexOf(fa), 1); o.forty.push(fa.p); T.signedPool++; }
        else { o.forty.push(newVeteran(g)); T.newVets++; }
      }
      for (let guard = 0; guard < 5; guard++) {
        const f = farmOf()[0], w = mine().sort((a, b) => ovr(a) - ovr(b))[0];
        if (!f || !w || ovr(f) < ovr(w) + PR.RULES.margin) break;
        o.farm.splice(o.farm.indexOf(f), 1); o.forty.splice(o.forty.indexOf(w), 1); o.forty.push(f); T.promoted++;
        if (w.home && w.home.year && y - w.home.year < PR.RULES.mlfa && w.age <= 25) o.farm.push(w); else { w.finalSeason = false; POOL.push({ p: w, since: y }); }
      }
    }
  }
  if (y % 5 === 0 || y === 1) {
    ageMix('year ' + String(y).padStart(2));
    console.log('         a year: retired ' + (T.retired / y).toFixed(0) + ' (' + (T.unsigned / y).toFixed(0) + ' unsigned; final seasons announced ' + (T.final / y).toFixed(1) + ')' +
      ', retirement age mean ' + mean(T.ages).toFixed(1) + ' (5+ seasons: mean ' + mean(T.agesReg).toFixed(1) + ', median ' + q(T.agesReg, 0.5) + ')' +
      ' | cliffs ' + (T.cliff / y).toFixed(1) + ', steps forward ' + (T.step / y).toFixed(1) + ', back ' + (T.back / y).toFixed(1) + ', breakouts ' + (T.breakout / y).toFixed(1) + ', busts ' + (T.bust / y).toFixed(1) +
      ' | moved for good ' + (T.moves / y).toFixed(1) + ' (' + Object.keys(T.movesTo).map((k) => k + ' ' + T.movesTo[k]).join(', ') + '), to the bullpen ' + (T.pen / y).toFixed(1) + ', refused ' + (T.refused / y).toFixed(1) +
      ' | signed from the pool ' + (T.signedPool / y).toFixed(0) + ', new veterans ' + (T.newVets / y).toFixed(0) + ', promoted ' + (T.promoted / y).toFixed(0));
  }
}

// The league's make-up at the end, by age (everyone on the 40s; the regulars' and rotations' mean overall).
{
  const forty = [].concat(...orgs.map((o) => o.forty)), regs = new Set([].concat(...orgs.map((o) => best26(o).regulars.concat(best26(o).rotation))));
  const rows = [];
  for (let a = 21; a <= 41; a += 2) {
    const g = forty.filter((p) => p.age === a || p.age === a + 1), r = g.filter((p) => regs.has(p));
    if (g.length) rows.push(a + '-' + (a + 1) + ': ' + g.length + ' (' + r.length + ' regulars, ' + (r.length ? mean(r.map(ovr)).toFixed(0) : '–') + ')');
  }
  console.log('\nThe 40s by age at the end (players, regulars and rotations, their mean overall): ' + rows.join(' · '));
  const ages = {}; for (const a of T.ages) ages[a] = (ages[a] || 0) + 1;
  console.log('Retirements by age (all ' + YEARS + ' years): ' + Object.keys(ages).sort((a, b) => a - b).map((a) => a + ': ' + ages[a]).join(', '));
  console.log('Injuries\' lasting costs: ' + Object.keys(T.inj).map((k) => k + ' ' + (T.inj[k] / YEARS).toFixed(1) + ' a year').join(', ') + '; rating points lost each: mean ' + mean(T.injLoss).toFixed(1));
}
// "Next year about N" against what happened (players 30+ at year 10, still on a 40 a year later; the league's shift included).
{
  const g = NEXT.filter((x) => x.after !== null && x.after !== undefined);
  console.log('\n"Next year about N" (players 30+ at year 10, ' + g.length + ' still in the league a year later):');
  for (const [lo, hi, name] of [[-99, -4, 'read -4 or worse'], [-4, -2, 'read -3 or -2'], [-2, 1, 'read -1 to 0'], [1, 99, 'read +1 or better']]) {
    const s = g.filter((x) => x.next >= lo && x.next < hi);
    if (s.length) console.log('  ' + name + ': ' + s.length + ' players, read ' + mean(s.map((x) => x.next)).toFixed(1) + ', happened ' + mean(s.map((x) => x.after - x.now)).toFixed(1));
  }
  const gone = NEXT.filter((x) => x.after === null || x.after === undefined).length;
  console.log('  (' + gone + ' of ' + NEXT.length + ' retired or left in between)');
  let inside = 0, n = 0;
  for (const x of PROJ) for (let k = 1; k <= 3; k++) { const v = x['y' + k]; if (v === null || v === undefined) continue; n++; if (v >= x.rows[k - 1].lo && v <= x.rows[k - 1].hi) inside++; }
  console.log('The three-year range (lo-hi, 40 runs each; ' + PROJ.length + ' players 30+ at year 10): ' + inside + ' of ' + n + ' seasons inside it (' + pct(inside, n) + '; aimed at 80%)');
}
