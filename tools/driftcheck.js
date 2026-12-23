// The drift guard (R2.3x; docs/overhaul/phase2-r23.md section 2, "The drift guard"; the form is the architect's, the owner's
// request, Dec 13): compares every row of both ladders and the whole league line of seasontest seeds 1-3 against a pinned base,
// and prints every value that moved past its noise band, largest first, each marked named or not named. A value is named
// when the packet's report gives its row id under "Moved". Exit 1 when an unnamed move exists (or a source the base holds
// wasn't run), 2 on a usage error, 0 otherwise. The logic: tools/lib/audit/drift/drift.js (the band rule is there).
//
// Usage:
//   node tools/driftcheck.js BASE.json AFTER.json [--named=id,id] [--named-file=FILE] [--partial] [--skip-time] [--json=FILE]
//   node tools/driftcheck.js BASE.json --bat=F --pitch=F --season=F,F,F --ledger=F [the same flags]   (AFTER from the tools' JSON)
//   node tools/driftcheck.js make --bat=F --pitch=F --season=F,F,F --ledger=F --out=AFTER.json          (a run file)
//     --ledger=F (R2.3i): node tools/runledger.js --mlb=CACHE_V2 --engine=E --json=F, E from
//     node tools/audit.js engine-cache --seasons=3 --seed=1 --out=E (seasons on seeds 1-3, the base's run seeds; --ledger-seeds
//     to say otherwise). A base with a ledger counts a run without one as incomplete.
//   node tools/driftcheck.js base --bat=F,F,F --pitch=F,F,F --season=F,F,... [--ref-seed=1] [--note=TEXT] [--x=K]
//                                 [--floor-rel=R] [--floor-abs=A] --out=BASE.json
//   node tools/driftcheck.js league BASE.json --season=F,F,... [--mode=mean|seed] [--x=K] [--floor-rel=R] [--floor-abs=A]
//                                 [--run-seeds=1,2,3] [--note=TEXT] --out=NEW.json
//     (R2.3c2 step 0: the base's ladders kept, its league line replaced by these seasons, one value per measure with the SD
//      across the seeds; the run is compared on the run seeds, see tools/lib/audit/drift/drift.js, LEAGUE)
//   node tools/driftcheck.js reshuffle BASE.json RUN.json [RUN.json ...] [--x=K,K,...] [--floor-rel=R,R,...] [--floor-abs=A]
//                                 [--league-mode=mean,seed] [--league-x=K,K,...] [--league-floor-rel=R,R,...]
//     (R2.3c1 step 0: RUN files from `make` on seeds the base never played; each is relabelled as the base's seeds and the
//      share of values it flags is printed for every rule asked for; the season's time is left out)
//   node tools/driftcheck.js ledger BASE.json --ledger=F,F,... [--ledger-seeds=1,2,...] [--ledger-ref=F] [--x=K] [--floor-rel=R]
//                                 [--floor-abs=A] [--cap=C] [--run-seeds=1,2,3] [--note=TEXT] --out=NEW.json
//     (R2.3i: the base's ladders and league line kept, its ledger replaced: --ledger one runledger JSON a season, each on one
//      seed (--ledger-seeds in the same order, else read from names like ledger-s4-n1.json); --ledger-ref the pooled ledger of
//      the run seeds (the base value; else the mean of those seasons). tools/lib/audit/r23i/ledgers.sh makes them.)
//   reshuffle also takes [--ledger-x=K,K,...] [--ledger-cap=C,C,...|inf] (RUN files made with --ledger on other seeds)
// The files: F from node tools/batladder.js --links=both --json=F, node tools/pitchladder.js --json=F (seed 1 for a packet's
//   run; seeds 1, 2 and 3 for a base), node tools/seasontest.js --seed=S --json=F (seeds 1-3; twice each for a base).
// --named-file: the row ids one a line, or every `backticked` id in the file. --partial: compare only what the run holds.
// --skip-time: a season's time on another machine than the base's is not counted (it is still printed).
// The latest base: tools/lib/audit/drift/base-r24b.json (R2.4 step 1b, state.md 458: the engine 265673ac, the sweeper in; the seeds and
// the rule of base-r24, its files in kit-265673ac/, made by drift/kit.sh and drift/pin.sh; compare with --skip-time).
// The one before it: tools/lib/audit/drift/base-r24.json (R2.3x2, state.md 379: the head 709832db, r6 + j3b3, on seeds 58-63; ladders
// on all six seeds, reference seed 58, band 4.7 x the range (the 7 x of three seeds, scaled to six); the league line the mean of
// run seeds 58, 59, 60, band 3.5 x SD x sqrt(2/3); the ledger one season a seed, the pooled ledger of 58-60 compared. A packet on
// this head runs the same seeds, or reuses tools/lib/audit/drift/kit-709832db/ as its before; its README says how).
// R2.4t (state.md 384): the ledger rows re-made on the fixed exporter (engine.js replays wp/pb/bk/poe/sbe; the ladders and the
// league line did not move) and the ledger band widened to 7 x the SD x sqrt(2/3) (cap 0.05 and floors the same); the league line
// stays at 3.5 x (no multiplier up to 6 brought its share under 1 % alone: 3.96 % at 3.5, 1.49 % at 5 and 6); the ladders 4.7 x.
// Whole base on seeds 64-69 (never fitted, never judged on): 0.42 %. Ledgers of the base: kit-709832db/ledger-*.json; the old
// ones: kit-709832db/ledger-pre-fix/; the reshuffle's files: kit-709832db/reshuffle/.
// Before that: tools/lib/audit/drift/base-r23.json (kept as history; R2.3x's runs; re-pinned in R2.3c1 step 0 with the band 7x the range
// and a 4% floor, on claude/optimistic-rubin-5osy34 at c266f72; its league line re-based in R2.3c2 step 0 on seasontest seeds
// 1-9, band 3.5x the SD, the mean of seeds 1-3 compared, at 65c2d58); the architect re-pins it after each merged packet.
// A packet still runs seasontest seeds 1-3 only; the base's seeds 4-9 feed the SD. Re-pin the league line with
//   node tools/driftcheck.js league BASE.json --season=s1.json,...,s9.json --out=BASE.json
'use strict';
const fs = require('fs');
const D = require('./lib/audit/drift/drift');

function main() {
  const argv = process.argv.slice(2);
  const opt = (k) => { const x = argv.find((s) => s === '--' + k || s.startsWith('--' + k + '=')); return x === undefined ? null : x.includes('=') ? x.slice(k.length + 3) : true; };
  const pos = argv.filter((s) => !s.startsWith('--'));
  const read = (f) => JSON.parse(fs.readFileSync(f, 'utf8'));
  const list = (k) => (opt(k) && opt(k) !== true ? String(opt(k)).split(',').filter(Boolean).map(read) : []);
  const usage = (m) => { console.error(m + '\nusage: see the header of tools/driftcheck.js'); process.exit(2); };

  const nums = (k, d) => (opt(k) && opt(k) !== true ? String(opt(k)).split(',').map(Number) : [d]);
  if (pos[0] === 'base') {
    if (!opt('out')) usage('base needs --out=FILE');
    const rule = { x: nums('x', D.RULE.x)[0], floorRel: nums('floor-rel', D.RULE.floorRel)[0], floorAbs: nums('floor-abs', D.RULE.floorAbs)[0] };
    if (![rule.x, rule.floorRel, rule.floorAbs].every((v) => Number.isFinite(v) && v >= 0)) usage('--x, --floor-rel and --floor-abs take numbers');
    const b = D.makeBase(list('bat'), list('pitch'), list('season'), opt('ref-seed') || '1', opt('note') || '', rule);
    // One value a line, so the base reads in a diff when the architect re-pins it.
    const vals = Object.keys(b.values).map((k) => ' ' + JSON.stringify(k) + ': ' + JSON.stringify(b.values[k])).join(',\n');
    const rest = Object.assign({}, b, { values: '@' });
    fs.writeFileSync(opt('out'), JSON.stringify(rest, null, 1).replace('"values": "@"', '"values": {\n' + vals + '\n }') + '\n');
    console.log('base written: ' + opt('out') + ' (' + Object.keys(b.values).length + ' values; seeds ' + JSON.stringify(b.seeds) + ')');
    return;
  }
  const ledgerFile = (f, seeds) => D.makeLedger(read(f), seeds);
  if (pos[0] === 'ledger') {
    if (!pos[1] || !opt('out') || !opt('ledger') || opt('ledger') === true) usage('ledger needs BASE.json, --ledger=F,F,... and --out=FILE');
    const old = read(pos[1]);
    if (old.tool !== 'driftbase') usage(pos[1] + ' is not a drift base');
    const files = String(opt('ledger')).split(',').filter(Boolean);
    const seeds = opt('ledger-seeds') && opt('ledger-seeds') !== true ? String(opt('ledger-seeds')).split(',') : files.map((f) => { const m = /ledger-s(\d+)-n1\b/.exec(f); return m ? m[1] : null; });
    if (seeds.length !== files.length || seeds.some((x) => !x)) usage('give --ledger-seeds, one seed per file');
    const lr = { x: nums('x', D.LEDGER.x)[0], floorRel: nums('floor-rel', D.LEDGER.floorRel)[0], floorAbs: nums('floor-abs', D.LEDGER.floorAbs)[0], cap: nums('cap', D.LEDGER.cap)[0],
      runSeeds: opt('run-seeds') ? String(opt('run-seeds')).split(',') : D.LEDGER.runSeeds };
    const ref = opt('ledger-ref') && opt('ledger-ref') !== true ? ledgerFile(opt('ledger-ref'), lr.runSeeds) : null;
    const b = D.withLedger(old, files.map((f, i) => ledgerFile(f, [seeds[i]])), ref, lr, opt('note') || old.note);
    const vals = Object.keys(b.values).map((k) => ' ' + JSON.stringify(k) + ': ' + JSON.stringify(b.values[k])).join(',\n');
    const rest = Object.assign({}, b, { values: '@' });
    fs.writeFileSync(opt('out'), JSON.stringify(rest, null, 1).replace('"values": "@"', '"values": {\n' + vals + '\n }') + '\n');
    console.log('base written: ' + opt('out') + ' (' + Object.keys(b.values).filter((k) => b.values[k].src === 'ledger').length + ' ledger values; seasons ' + b.seeds.ledger.join(', ') + ')');
    return;
  }
  if (pos[0] === 'league') {
    if (!pos[1] || !opt('out')) usage('league needs BASE.json and --out=FILE');
    const old = read(pos[1]);
    if (old.tool !== 'driftbase') usage(pos[1] + ' is not a drift base');
    const lr = { mode: opt('mode') || D.LEAGUE.mode, x: nums('x', D.LEAGUE.x)[0], floorRel: nums('floor-rel', D.LEAGUE.floorRel)[0], floorAbs: nums('floor-abs', D.LEAGUE.floorAbs)[0],
      runSeeds: opt('run-seeds') ? String(opt('run-seeds')).split(',') : D.LEAGUE.runSeeds };
    if (['mean', 'seed'].indexOf(lr.mode) < 0) usage('--mode is mean or seed');
    const b = D.withLeague(old, list('season'), lr, opt('note') || old.note);
    const vals = Object.keys(b.values).map((k) => ' ' + JSON.stringify(k) + ': ' + JSON.stringify(b.values[k])).join(',\n');
    const rest = Object.assign({}, b, { values: '@' });
    fs.writeFileSync(opt('out'), JSON.stringify(rest, null, 1).replace('"values": "@"', '"values": {\n' + vals + '\n }') + '\n');
    console.log('base written: ' + opt('out') + ' (' + Object.keys(b.values).length + ' values; league seeds ' + b.seeds.season.join(', ') + ')');
    return;
  }
  const fromFlags = () => {
    const bat = list('bat'), pitch = list('pitch');
    if (bat.length > 1 || pitch.length > 1) usage('one ladder run each (the base\'s reference seed)');
    const lf = opt('ledger') && opt('ledger') !== true ? String(opt('ledger')) : null;
    if (lf && lf.includes(',')) usage('one run ledger (the pooled seasons on the run seeds)');
    const ls = opt('ledger-seeds') && opt('ledger-seeds') !== true ? String(opt('ledger-seeds')).split(',') : undefined;
    return D.makeRun(bat[0], pitch[0], list('season'), lf ? ledgerFile(lf, ls) : null);
  };
  if (pos[0] === 'make') {
    if (!opt('out')) usage('make needs --out=FILE');
    fs.writeFileSync(opt('out'), JSON.stringify(fromFlags()) + '\n');
    console.log('run written: ' + opt('out'));
    return;
  }
  if (pos[0] === 'reshuffle') {
    if (pos.length < 3) usage('reshuffle needs BASE.json and at least one RUN.json');
    const base = read(pos[1]), runs = pos.slice(2).map(read);
    if (base.tool !== 'driftbase') usage(pos[1] + ' is not a drift base');
    const pc = (x) => (100 * x).toFixed(2) + '%';
    console.log('Reshuffle test: ' + runs.length + ' run(s) of other seeds against ' + pos[1] + ' (the season\'s time left out)');
    const own = base.band_rule ? { x: base.band_rule.x, floorRel: base.band_rule.floor_rel, floorAbs: base.band_rule.floor_abs } : D.RULE;
    const rules = [];
    const capOf = (x) => (/^inf/.test(x) ? Infinity : Number(x));
    if (opt('ledger-x') || opt('ledger-cap')) {
      if (!base.ledger_rule) usage(pos[1] + ' has no ledger (make one with driftcheck.js ledger)');
      const caps = opt('ledger-cap') && opt('ledger-cap') !== true ? String(opt('ledger-cap')).split(',').map(capOf) : [base.ledger_rule.cap];
      for (const cap of caps) for (const x of nums('ledger-x', base.ledger_rule.x)) {
        rules.push({ label: 'ledger x ' + String(x).padEnd(5) + ' cap ' + String(cap).padEnd(8), rule: Object.assign({}, own, { ledger: { x: x, cap: cap } }) });
      }
    } else if (opt('league-x') || opt('league-mode') || opt('league-floor-rel')) {
      if (!base.league_rule) usage(pos[1] + ' has no league rule (make one with driftcheck.js league)');
      const modes = opt('league-mode') && opt('league-mode') !== true ? String(opt('league-mode')).split(',') : [base.league_rule.mode];
      for (const md of modes) for (const fr of nums('league-floor-rel', base.league_rule.floor_rel)) for (const x of nums('league-x', base.league_rule.x)) {
        rules.push({ label: 'league ' + md.padEnd(4) + ' x ' + String(x).padEnd(5) + ' floor ' + String(+(fr * 100).toFixed(4) + '%').padEnd(6), rule: Object.assign({}, own, { league: { mode: md, x: x, floorRel: fr } }) });
      }
    } else {
      for (const fr of nums('floor-rel', own.floorRel)) for (const x of nums('x', own.x)) rules.push({ label: 'x ' + String(x).padEnd(5) + ' floor ' + String(+(fr * 100).toFixed(4) + '%').padEnd(6), rule: { x: x, floorRel: fr, floorAbs: nums('floor-abs', own.floorAbs)[0] } });
    }
    for (const { label, rule } of rules) {
      const r = D.reshuffle(base, runs, rule);
      const k = r.kinds, part = (n) => (k[n] ? n + ' ' + pc(k[n].rate) + ' (' + k[n].flagged + '/' + k[n].total + ')' : n + ' -');
      console.log('  ' + label + ' flags ' + pc(r.rate).padStart(7) + ' (' + r.flagged + '/' + r.total + ')  runs ' +
        r.runs.map((u) => pc(u.rate)).join(' ') + '  |  ' + ['bat', 'pitch', 'season', 'league', 'ledger', 'cap', 'floor'].map(part).join(', '));
    }
    return;
  }
  if (!pos[0]) usage('give BASE.json');
  const base = read(pos[0]);
  if (base.tool !== 'driftbase') usage(pos[0] + ' is not a drift base');
  const run = pos[1] ? read(pos[1]) : fromFlags();
  const names = [];
  if (opt('named') && opt('named') !== true) names.push.apply(names, String(opt('named')).split(',').map((s) => s.trim()).filter(Boolean));
  if (opt('named-file')) {
    const t = fs.readFileSync(opt('named-file'), 'utf8'), ticks = t.match(/`[^`]+`/g);
    if (ticks) names.push.apply(names, ticks.map((s) => s.slice(1, -1)));
    else names.push.apply(names, t.split('\n').map((s) => s.trim()).filter(Boolean));
  }
  const opts = { partial: !!opt('partial'), skipTime: !!opt('skip-time') };
  const res = D.compare(base, run, names, opts);
  console.log(D.text(res, base, opts));
  if (opt('json') && opt('json') !== true) fs.writeFileSync(opt('json'), JSON.stringify(res, null, 1) + '\n');
  process.exit(res.ok ? 0 : 1);
}

main();
