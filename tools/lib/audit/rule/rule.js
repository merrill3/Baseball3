// One shared judge for every step's rule (R2.4 step 1b; docs/overhaul/r24/01b-shared-judge.md). The rule is a JSON file; its
// form is written at the top of lib.js, two filled ones are in past/. A step goes: write the rule, lint, play the fitting
// seasons (season.js), chance --freeze, commit, play the judge seasons (season.js --rule), judge.
//
//   node tools/lib/audit/rule/rule.js lint RULE.json [--skip-scripts]
//       Every fault that would waste the step; exit 1 on any. Runs each script guard's "smoke" command on this copy of the repo.
//   node tools/lib/audit/rule/rule.js chance RULE.json [--seeds=104-148] [--head=ARM] [--build=ARM] [--trials=10000] [--dir=D]
//                                              [--reseed=1] [--freeze] [--quick]
//       From the stored fitting seasons: the chance that every line passes at 6, 12 and 24 seasons, and each line alone; then the
//       other way, that today's engine passes, and that a build a stated step off ("off") on each gate passes. --freeze writes the
//       bands in standard errors into the rule file as numbers (fitting seasons only). --quick leaves the other way out.
//   node tools/lib/audit/rule/rule.js judge RULE.json
//       The verdict from the stored judge seasons, once the rule file is shown by git to be older than them. Exit 1 on a miss, 2 if it won't judge.
//       --trial=SEEDS [--head=ARM] [--build=ARM] [--dir=D]   the same table on other stored seasons; never a verdict
//       --replay                                            a past rule written up after its seasons; never a new verdict
//   node tools/lib/audit/rule/rule.js card DIR ARM SEEDS [--head=ARM] [--types=ST,SL] [--by=side|role]
//       The by-pitch card (map rule 9b) of stored seasons beside MLB's, 2021 to 2026.
'use strict';
const fs = require('fs');
const os = require('os');
const path = require('path');
const { spawn, spawnSync } = require('child_process');
const L = require('./lib');
const ROOT = path.resolve(__dirname, '..', '..', '..', '..');
const rel = (f) => path.relative(ROOT, path.resolve(f)).split(path.sep).join('/');
const read = (f) => JSON.parse(fs.readFileSync(f, 'utf8'));


const LENGTHS = [6, 12, 24], GOOD = 85, BAD = 15; // the charter's 85 % for a good build; a bad one should pass at most 15 % (Claude's default)

function load(file) {
  const r = read(file);
  if (r.schema !== 'b3-rule/1' || !Array.isArray(r.lines)) throw new Error(file + ' is not a rule file (schema b3-rule/1)');
  return r;
}
const dirOf = (rule, opt) => path.resolve(ROOT, opt.dir || rule.seasons.dir);

// The lines a reader program works out, for these sets of seasons.
function extern(rule, dir, head, build, seeds, sets) {
  if (!L.seasonLines(rule).some((l) => l.read === 'reader')) return null;
  const r = spawnSync(rule.reader, { cwd: ROOT, shell: true, encoding: 'utf8', maxBuffer: 1 << 30, input: JSON.stringify({ dir, head, build, seeds, sets: sets.map((w) => Array.from(w)) }) });
  if (r.status !== 0) throw new Error('the reader failed: ' + (r.stderr || r.error));
  const o = JSON.parse(r.stdout);
  for (const l of L.seasonLines(rule)) if (l.read === 'reader' && !o[l.id]) throw new Error('the reader gives no "' + l.id + '"');
  return o;
}

// A read the build's seasons don't hold is a wrong file or a wrong rule, not a miss. The head may lack one (a new pitch type), and
// so may the head played as the build: such a line never passes.
function whole(rule, C, S) {
  if (S.build === S.head) return;
  const gone = L.seasonLines(rule).filter((l) => C[l.id] && !C[l.id].b.every(L.fin)).map((l) => l.id);
  if (gone.length) throw new Error('the seasons of ' + S.build + ' do not hold: ' + gone.join(', '));
  const none = L.seasonLines(rule).filter((l) => C[l.id] && L.usesHead(l) && !C[l.id].r.every(L.fin)).map((l) => l.id);
  if (none.length) throw new Error('the seasons of ' + S.head + ' do not hold what these bands need: ' + none.join(', '));
}

// ---- lint ----
// The engine's lever tables, to see that a lever is there.
function leverThere(name) {
  const B3 = require(path.join(ROOT, 'tools', 'lib', 'load.js')).loadCore();
  const [first, ...rest] = name.split('.');
  let v = first === 'GEN' ? B3.players.GEN : B3.tune[first];
  for (const k of rest) v = v === undefined || v === null ? undefined : v[k];
  return v !== undefined;
}
// A season to look the reads up in: the rule's own fitting build if it is stored, else the sample.
function sample(rule, opt) {
  const S = rule.seasons || {}, f = S.dir && S.fit && fs.existsSync(path.resolve(ROOT, S.dir)) && fs.readdirSync(path.resolve(ROOT, S.dir)).find((x) => new RegExp('^' + S.fit.build + '-\\d+\\.json$').test(x));
  return read(opt.sample ? path.resolve(opt.sample) : f ? path.resolve(ROOT, S.dir, f) : path.join(__dirname, 'sample.json'));
}
function fittingColumns(rule) {
  try {
    const d = dirOf(rule, {}), F = rule.seasons.fit, list = L.seeds(rule.seeds.fit).filter((s) => fs.existsSync(path.join(d, F.head + '-' + s + '.json')) && fs.existsSync(path.join(d, F.build + '-' + s + '.json')));
    return list.length > 1 ? L.columns(rule, L.loadSeasons(d, F.head, list), L.loadSeasons(d, F.build, list)) : null;
  } catch (e) { return null; }
}

// Every fault but the scripts': [{ id, why }]. log: seeds.json. season: one season file's content. there: is this lever in the engine.
function faults(rule, log, season, cols, there) {
  const out = [], bad = (id, why) => out.push({ id, why });
  const ids = new Set(), range = {};
  if (!rule.lines.some((l) => l.kind === 'gate')) bad('the rule', 'has no gate');
  for (const l of rule.lines) {
    if (!l.id || ids.has(l.id)) bad(l.id || '(no id)', 'an id is missing or used twice');
    ids.add(l.id);
    if (!['gate', 'guard', 'read'].includes(l.kind)) bad(l.id, 'its kind is "' + l.kind + '", not gate, guard or read');
    if (l.kind === 'gate') {
      const lev = [].concat(l.lever || []);
      if (!lev.length && !l.reason) bad(l.id, 'a gate with no lever and no measured reason');
      for (const x of lev) {
        const d = (rule.levers || {})[x];
        if (d === undefined) bad(l.id, 'its lever ' + x + ' is not in the rule\'s list of levers');
        else if (!(d && d.new) && !there(x)) bad(l.id, 'its lever ' + x + ' is not in the engine (mark it "new" if the step builds it)');
      }
    }
    if (l.kind !== 'read' && !l.band && !l.script) bad(l.id, 'nothing says when it passes: no band and no script');
    if (l.mlb && l.mlb.seasons && L.seeds(l.mlb.seasons).length === 1) bad(l.id, 'MLB\'s value is from one season alone (' + l.mlb.seasons + ')');
    if (l.mlb && !l.mlb.seasons) bad(l.id, 'MLB\'s value does not say which seasons');
    if (!l.read) continue;
    if (l.read === 'reader') { if (!rule.reader) bad(l.id, 'it is read by a reader, and the rule names none'); }
    else for (const r of [l.read].concat(L.bandReads(l))) if (!L.fin(L.value(season, r))) bad(l.id, 'nothing in a season file gives "' + r + '"');
    for (const W of L.seBands(l)) if (W.at === 'judge') bad(l.id, 'its band narrows as the judge gets longer (standard errors at the judge\'s length)');
    if (Array.isArray(l.band) && l.band[0] !== null && l.band[1] !== null && !(l.band[0] < l.band[1])) bad(l.id, 'its band is empty');
    if (l.band && l.read !== 'reader') {
      let f = null; try { f = L.flat(l, cols && cols[l.id]); } catch (e) { /* no width yet */ }
      if (f) (range[l.read] = range[l.read] || []).push({ id: l.id, lo: f[0], hi: f[1] });
    }
  }
  // Two lines that can't both hold: on one read; a difference against its parts; reads that must add up.
  const inter = {};
  for (const r in range) {
    const a = range[r];
    for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) if (Math.max(a[i].lo, a[j].lo) > Math.min(a[i].hi, a[j].hi)) bad(a[i].id, 'can\'t hold together with "' + a[j].id + '": ' + span(a[i]) + ' against ' + span(a[j]));
    inter[r] = { lo: Math.max(...a.map((x) => x.lo)), hi: Math.min(...a.map((x) => x.hi)), id: a.map((x) => x.id).join(', ') };
  }
  for (const r in inter) {
    const t = L.terms(r); if (t.length < 2 || !t.every((x) => inter[x.path])) continue;
    const lo = t.reduce((s, x) => s + (x.sign > 0 ? inter[x.path].lo : -inter[x.path].hi), 0), hi = t.reduce((s, x) => s + (x.sign > 0 ? inter[x.path].hi : -inter[x.path].lo), 0);
    if (lo > inter[r].hi || hi < inter[r].lo) bad(inter[r].id, 'can\'t hold together with ' + t.map((x) => '"' + inter[x.path].id + '"').join(' and ') + ', which leave ' + span({ lo, hi }));
  }
  for (const s of rule.sums || []) {
    const a = s.of.map((r) => inter[r]); if (a.some((x) => !x)) continue;
    const lo = a.reduce((t, x) => t + x.lo, 0), hi = a.reduce((t, x) => t + x.hi, 0);
    if (lo > s.is || hi < s.is) bad(a.map((x) => x.id).join(', '), 'can\'t hold together: they must add up to ' + s.is + ' and allow ' + span({ lo, hi }));
  }
  // The seeds.
  const J = L.seeds((rule.seeds || {}).judge), F = new Set(L.seeds((rule.seeds || {}).fit)), hit = (list, word) => { for (const x of list) { const s = L.seeds(x.seeds), k = J.filter((j) => s.includes(j)); if (k.length) bad('seeds', 'judge seed ' + L.ranges(k) + ' is ' + word + ': ' + x.by); } };
  if (!J.length) bad('seeds', 'no judge seeds');
  hit(log.spent, 'spent'); hit(log.reserved, 'reserved');
  if (J.some((s) => F.has(s))) bad('seeds', 'judge seed ' + L.ranges(J.filter((s) => F.has(s))) + ' is also a fitting seed');
  const own = L.seeds((rule.seeds || {}).reserved); if (J.some((s) => own.includes(s))) bad('seeds', 'judge seed ' + L.ranges(J.filter((s) => own.includes(s))) + ' is on the rule\'s own reserved list');
  return out;
}
const span = (x) => '[' + (x.lo === -Infinity ? '' : +x.lo.toFixed(4)) + ', ' + (x.hi === Infinity ? '' : +x.hi.toFixed(4)) + ']';

// A guard's script: the files it names exist, and its smoke command ends well on this copy. -> a fault's words, or null
function runScript(l, tmp) {
  const cmd = l.smoke || l.script, files = (l.script + ' ' + cmd).split(/\s+/).filter((w) => /\.(js|py|sh)$/.test(w) && !/[*$=]/.test(w));
  const gone = files.filter((f) => !fs.existsSync(path.resolve(ROOT, f)));
  if (gone.length) return Promise.resolve('its script does not exist: ' + [...new Set(gone)].join(', '));
  return new Promise((resolve) => {
    const c = spawn(cmd, { cwd: ROOT, shell: true, detached: true, env: Object.assign({}, process.env, { TMP_OUT: tmp }), stdio: ['ignore', 'pipe', 'pipe'] }), out = [];
    const t = setTimeout(() => { try { process.kill(-c.pid, 'SIGKILL'); } catch (e) { /* it has ended */ } }, (l.smoke_seconds || 180) * 1000);
    c.stdout.on('data', (d) => out.push(d)); c.stderr.on('data', (d) => out.push(d));
    c.on('close', (code, sig) => { clearTimeout(t); resolve(code === 0 ? null : 'its script does not run on today\'s engine (`' + cmd + '`: ' + (sig ? 'stopped after ' + (l.smoke_seconds || 180) + ' s' : 'exit ' + code) + ')\n      ' + Buffer.concat(out).toString().trim().split('\n').slice(-3).join('\n      ')); });
  });
}

async function lint(file, opt) {
  const rule = load(file), out = faults(rule, read(path.join(__dirname, 'seeds.json')), sample(rule, opt), fittingColumns(rule), leverThere);
  const S = rule.lines.filter((l) => l.script), tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'b3-lint-'));
  for (const l of rule.lines) if (l.kind === 'guard' && !l.read && !l.script) out.push({ id: l.id, why: 'a guard not read from seasons, with no script' });
  if (!opt['skip-scripts']) {
    const q = S.slice(), work = async () => { while (q.length) { const l = q.shift(), t = Date.now(), w = await runScript(l, tmp); console.log((w ? 'FAULT ' : 'runs  ') + l.id + ' (' + ((Date.now() - t) / 1000).toFixed(0) + ' s)'); if (w) out.push({ id: l.id, why: w }); } };
    await Promise.all([work(), work()]);
  }
  fs.rmSync(tmp, { recursive: true, force: true });
  const n = (k) => rule.lines.filter((l) => l.kind === k).length;
  console.log('\n' + rel(file) + ': ' + n('gate') + ' gates, ' + n('guard') + ' guards, ' + n('read') + ' read' + (n('gate') > 8 ? '   (note: more than about eight gates, map rule 1)' : ''));
  for (const l of rule.lines) if (l.kind === 'gate' && !(l.mlb && L.fin(l.mlb.value))) console.log('note: ' + l.id + ' names no MLB value');
  for (const l of rule.lines) if (l.kind === 'gate' && l.mlb && !l.mlb.interval) console.log('note: ' + l.id + ' gives no interval for MLB\'s value');
  for (const l of rule.lines) if (l.kind === 'gate' && !L.fin(l.off)) console.log('note: ' + l.id + ' states no "off": chance can\'t test that a bad build is caught there');
  for (const x of out) console.log('STOP  ' + x.id + ': ' + x.why);
  if (opt['skip-scripts'] && S.length) { console.log('NOT CHECKED: ' + S.length + ' script guards (--skip-scripts)'); if (!out.length) return 1; }
  console.log(out.length ? '\n' + out.length + ' faults: not ready to send' : '\nno fault found');
  return out.length ? 1 : 0;
}

// ---- chance ----
const num = (x, d) => (L.fin(x) ? x.toFixed(d) : x === Infinity || x === -Infinity ? '' : '–');
function chance(file, opt) {
  const rule = load(file), d = dirOf(rule, opt), F = Object.assign({}, rule.seasons.fit), seeds = L.seeds(opt.seeds || rule.seeds.fit), n = seeds.length, T = +opt.trials || 10000;
  if (opt.head) F.head = opt.head; if (opt.build) F.build = opt.build;
  if (n < 6) throw new Error('fewer than six stored seasons can\'t say a chance');
  const H = L.loadSeasons(d, F.head, seeds), B = L.loadSeasons(d, F.build, seeds), C = L.columns(rule, H, B), ls = L.seasonLines(rule);
  whole(rule, C, F);
  if (opt.freeze) {
    const J = new Set(L.seeds(rule.seeds.judge)); if (seeds.some((s) => J.has(s) || !L.seeds(rule.seeds.fit).includes(s))) throw new Error('--freeze reads the rule\'s own fitting seeds only');
    let k = 0;
    for (const l of ls) for (const W of L.seBands(l)) { if (W.at === 'judge') throw new Error(l.id + ': a band at the judge\'s length can\'t be frozen'); delete W.fixed; W.fixed = +L.width(W, C[l.id], 6).toPrecision(5); k++; }
    fs.writeFileSync(file, format(rule)); console.log(k + ' bands written into ' + rel(file) + ' as numbers\n');
  }
  const rand = L.rng(+opt.reseed || 1), W = {}, X = {}, R = {};
  for (const m of LENGTHS) for (const how of ['two-stage', 'direct']) { W[m + how] = L.draw(n, m, T, how === 'two-stage', rand); X[m + how] = extern(rule, d, F.head, F.build, seeds, W[m + how]); R[m + how] = L.chance(rule, C, W[m + how], m, X[m + how]); }
  console.log(n + ' seasons ' + L.ranges(seeds) + ', ' + F.build + ' against ' + F.head + '; ' + T + ' trials. The chance of each line alone, two-stage, at ' + LENGTHS.join(' / ') + ' seasons');
  const at = L.verdict(rule, H, B, extern(rule, d, F.head, F.build, seeds, [new Uint8Array(n).fill(1)]));
  for (const v of at) {
    const l = ls.find((x) => x.id === v.id), c = LENGTHS.map((m) => R[m + 'two-stage'].alone[v.id]);
    console.log(v.id.padEnd(16) + ' ' + num(v.b, v.digits).padStart(8) + '  head ' + num(v.h, v.digits).padStart(8) + '  [' + num(v.lo, v.digits) + ', ' + num(v.hi, v.digits) + ']  ' + (v.ok ? 'in ' : 'OUT') + '  ' + c.map((x) => x.toFixed(1).padStart(5)).join(' ') + (!l.lever && Math.max(...c) < 95 ? '   no lever, under 95' : ''));
  }
  for (const m of LENGTHS) console.log('judge of ' + String(m).padStart(2) + ': every line ' + R[m + 'two-stage'].all.toFixed(1) + ' % two-stage (decides), ' + R[m + 'direct'].all.toFixed(1) + ' % direct');
  const pick = LENGTHS.find((m) => R[m + 'two-stage'].all >= GOOD);
  console.log(pick ? 'A good build passes: ' + pick + ' seasons is the shortest judge with ' + GOOD + ' %.' : 'NOT READY: no length reaches ' + GOOD + ' %. The lines that hold it down: ' + ls.map((l) => [l.id, R['24two-stage'].alone[l.id]]).sort((a, b) => a[1] - b[1]).slice(0, 5).map((x) => x[0] + ' ' + x[1].toFixed(0)).join(', '));
  if (opt.quick) return pick ? 0 : 1;
  // The other way.
  const m = pick || 24, key = m + 'two-stage', C0 = L.columns(rule, H, H), hx = X[key] && extern(rule, d, F.head, F.head, seeds, W[key]), h0 = L.chance(rule, C0, W[key], m, hx);
  const caught = ls.filter((l) => h0.alone[l.id] < 50).map((l) => l.id);
  console.log('\nThe other way, at ' + m + ' seasons (should be under ' + BAD + ' %):');
  console.log('today\'s engine (' + F.head + '): ' + h0.all.toFixed(1) + ' %' + (caught.length ? ', stopped by ' + caught.slice(0, 8).join(', ') + (caught.length > 8 ? ' and ' + (caught.length - 8) + ' more' : '') : ''));
  let loose = h0.all > BAD ? 1 : 0;
  for (const l of ls.filter((x) => x.kind === 'gate')) {
    if (!L.fin(l.off)) { console.log(l.id.padEnd(16) + ' no step stated'); continue; }
    const v = at.find((x) => x.id === l.id), a = L.aim(l, v.h), r = [-1, 1].map((s) => L.chance(rule, C, W[key], m, X[key], { [l.id]: a + s * l.off - v.b }).all), slack = Math.max(...r) > BAD;
    if (slack) loose++;
    console.log(l.id.padEnd(16) + ' ' + num(a - l.off, v.digits) + ' passes ' + r[0].toFixed(1) + ' %, ' + num(a + l.off, v.digits) + ' passes ' + r[1].toFixed(1) + ' %' + (slack ? '   TOO LOOSE' : ''));
  }
  console.log(loose ? loose + ' of these pass too often: the rule lets bad builds through.' : 'All of them are caught.');
  return pick && !loose ? 0 : 1;
}
// One line of the rule a line of the file, so a diff reads.
function format(rule) {
  const o = Object.assign({}, rule, { lines: '@' });
  return JSON.stringify(o, null, 1).replace('"lines": "@"', () => '"lines": [\n' + rule.lines.map((l) => '  ' + JSON.stringify(l)).join(',\n') + '\n ]') + '\n';
}

// ---- judge ----
// Is the committed rule older than every judge season? -> null, or why not.
function older(file, files, root) {
  root = root || ROOT;
  const git = (...a) => { const r = spawnSync('git', a, { cwd: root, encoding: 'utf8' }); return { ok: r.status === 0, out: (r.stdout || '').trim() }; };
  const rel = (x) => path.relative(root, path.resolve(x)).split(path.sep).join('/');
  const f = rel(file), a = git('status', '--porcelain', '--', f), c = git('log', '-1', '--format=%H %ct', '--', f);
  if (!a.ok || !c.ok || !c.out) return 'the rule file was never committed';
  if (a.out) return 'the rule file has changes that aren\'t committed';
  const [commit, when] = c.out.split(' '), blob = git('hash-object', f).out;
  for (const s of files) {
    const p = rel(s), stamp = read(s).rule, added = git('log', '--diff-filter=A', '--format=%H', '--', p).out.split('\n').filter(Boolean).pop();
    if (!stamp && !added) return p + ' carries no stamp of the rule and isn\'t in git, so nothing shows it is younger than the rule';
    if (stamp && stamp.blob !== blob) return p + ' was played under another version of the rule';
    if (stamp && Date.parse(stamp.made) < when * 1000) return p + ' was played before the rule was committed';
    if (added && (added === commit || !git('merge-base', '--is-ancestor', commit, added).ok)) return p + ' was committed before the rule, or with it' + (git('rev-parse', '--is-shallow-repository').out === 'true' ? ' (this clone is shallow: fetch more history if the rule is older)' : '');
  }
  return null;
}
function judge(file, opt) {
  const rule = load(file), trial = opt.trial !== undefined, S = Object.assign({}, trial ? rule.seasons.fit : rule.seasons.judge), d = dirOf(rule, opt);
  if (!trial && (opt.head || opt.build || opt.dir)) throw new Error('--head, --build and --dir only go with --trial: a verdict reads the rule\'s own arms');
  if (opt.head) S.head = opt.head; if (opt.build) S.build = opt.build;
  const seeds = L.seeds(trial ? (opt.trial === true ? rule.seeds.fit : opt.trial) : rule.seeds.judge), files = seeds.flatMap((s) => [S.head, S.build].map((a) => path.join(d, a + '-' + s + '.json')));
  if (!trial) {
    for (const l of L.seasonLines(rule)) for (const W of L.seBands(l)) if (!L.fin(W.fixed)) throw new Error(l.id + ': its band is not a number yet (chance --freeze)');
    const gone = files.filter((f) => !fs.existsSync(f)); if (gone.length) throw new Error('not every judge season is stored: ' + rel(gone[0]) + (gone.length > 1 ? ' and ' + (gone.length - 1) + ' more' : ''));
    const why = older(file, files);
    if (why && !opt.replay) { console.log('NOT JUDGED: ' + why + '.'); return 2; }
    if (opt.replay) console.log('A REPLAY of a past rule, not a verdict' + (why ? ' (' + why + ')' : '') + '\n');
  } else console.log('A TRIAL on ' + S.build + ' against ' + S.head + ', seasons ' + L.ranges(seeds) + ': not a verdict\n');
  const H = L.loadSeasons(d, S.head, seeds), B = L.loadSeasons(d, S.build, seeds);
  for (const [n, js] of [['head', H], ['build', B]]) if (new Set(js.map((j) => (j.engine || '') + (j.levers || ''))).size > 1) throw new Error('the ' + n + '\'s seasons are not all of one engine and one set of levers');
  whole(rule, L.columns(rule, H, B), S);
  const V = L.verdict(rule, H, B, extern(rule, d, S.head, S.build, seeds, [new Uint8Array(seeds.length).fill(1)])), miss = V.filter((v) => !v.ok && v.kind !== 'read');
  for (const v of V) console.log(v.id + ' | ' + num(v.b, v.digits) + ' | head ' + num(v.h, v.digits) + ' | [' + num(v.lo, v.digits) + ', ' + num(v.hi, v.digits) + '] | ' + (v.ok ? 'pass' : 'MISS') + (v.kind === 'read' ? ' (read only)' : ''));
  const S2 = rule.lines.filter((l) => l.script);
  console.log('\n' + seeds.length + ' seasons ' + L.ranges(seeds) + ', ' + V.length + ' lines. MISSED: ' + (miss.map((v) => v.id).join('; ') || 'none'));
  if (S2.length) console.log('Still to run, not read from seasons: ' + S2.map((l) => l.id + ' (`' + l.script + '`)').join('; '));
  if (!trial && !opt.replay) console.log('Now add ' + L.ranges(seeds) + ' to seeds.json as spent.');
  return miss.length ? 1 : 0;
}

module.exports = { faults, format, older, runScript, load };
if (require.main === module) {
  const a = process.argv.slice(2), pos = a.filter((x) => !x.startsWith('--')), opt = {};
  for (const x of a) if (x.startsWith('--')) { const i = x.indexOf('='); opt[i < 0 ? x.slice(2) : x.slice(2, i)] = i < 0 ? true : x.slice(i + 1); }
  const run = { lint, chance, judge, card: (d) => require('./card').main(d, pos.slice(2), opt) }[pos[0]];
  if (!run || !pos[1]) { console.log('usage: see the top of tools/lib/audit/rule/rule.js'); process.exit(2); }
  Promise.resolve().then(() => run(pos[1], opt)).then((c) => process.exit(c || 0), (e) => { console.log('STOPPED: ' + e.message); process.exit(2); });
}
