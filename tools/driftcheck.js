// The drift guard (R2.3x; docs/overhaul/phase2-r23.md section 2, "The drift guard"; the form is the architect's, the owner's
// request, Dec 13): compares every row of both ladders and the whole league line of seasontest seeds 1-3 against a pinned base,
// and prints every value that moved past its noise band, largest first, each marked named or not named. A value is named
// when the packet's report gives its row id under "Moved". Exit 1 when an unnamed move exists (or a source the base holds
// wasn't run), 2 on a usage error, 0 otherwise. The logic: tools/lib/audit/drift/drift.js (the band rule is there).
//
// Usage:
//   node tools/driftcheck.js BASE.json AFTER.json [--named=id,id] [--named-file=FILE] [--partial] [--skip-time] [--json=FILE]
//   node tools/driftcheck.js BASE.json --bat=F --pitch=F --season=F,F,F [the same flags]      (AFTER from the tools' JSON)
//   node tools/driftcheck.js make --bat=F --pitch=F --season=F,F,F --out=AFTER.json            (a run file)
//   node tools/driftcheck.js base --bat=F,F,F --pitch=F,F,F --season=F,F,... [--ref-seed=1] [--note=TEXT] [--x=K]
//                                 [--floor-rel=R] [--floor-abs=A] --out=BASE.json
//   node tools/driftcheck.js reshuffle BASE.json RUN.json [RUN.json ...] [--x=K,K,...] [--floor-rel=R,R,...] [--floor-abs=A]
//     (R2.3c1 step 0: RUN files from `make` on seeds the base never played; each is relabelled as the base's seeds and the
//      share of values it flags is printed for every rule asked for; the season's time is left out)
// The files: F from node tools/batladder.js --links=both --json=F, node tools/pitchladder.js --json=F (seed 1 for a packet's
//   run; seeds 1, 2 and 3 for a base), node tools/seasontest.js --seed=S --json=F (seeds 1-3; twice each for a base).
// --named-file: the row ids one a line, or every `backticked` id in the file. --partial: compare only what the run holds.
// --skip-time: a season's time on another machine than the base's is not counted (it is still printed).
// The latest base: tools/lib/audit/drift/base-r23.json (R2.3x's runs; re-pinned in R2.3c1 step 0 with the band 7x the range
// and a 4% floor, on claude/optimistic-rubin-5osy34 at c266f72); the architect re-pins it after each merged packet.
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
  const fromFlags = () => {
    const bat = list('bat'), pitch = list('pitch');
    if (bat.length > 1 || pitch.length > 1) usage('one ladder run each (the base\'s reference seed)');
    return D.makeRun(bat[0], pitch[0], list('season'));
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
    for (const fr of nums('floor-rel', D.RULE.floorRel)) for (const x of nums('x', D.RULE.x)) {
      const r = D.reshuffle(base, runs, { x: x, floorRel: fr, floorAbs: nums('floor-abs', D.RULE.floorAbs)[0] });
      const k = r.kinds, part = (n) => (k[n] ? n + ' ' + pc(k[n].rate) + ' (' + k[n].flagged + '/' + k[n].total + ')' : n + ' -');
      console.log('  x ' + String(x).padEnd(5) + ' floor ' + String(+(fr * 100).toFixed(4) + '%').padEnd(6) + ' flags ' + pc(r.rate).padStart(7) + ' (' + r.flagged + '/' + r.total + ')  runs ' +
        r.runs.map((u) => pc(u.rate)).join(' ') + '  |  ' + ['bat', 'pitch', 'season', 'floor'].map(part).join(', '));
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
