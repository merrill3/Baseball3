// The ratings overhaul's audit CLI (Phase 1; docs/overhaul/phase1-plan.md section 7). Packet A2 builds two subcommands:
//   node tools/audit.js urls --set=S --dir=D   prints "file<TAB>url" lines for set S (sc2024, sc2025, sc2026, lb, fg, mlbapi,
//                                              smoke; tools/lib/audit/sources.js). Fetch them with the shell, 3 s apart:
//       node tools/audit.js urls --set=smoke --dir=$RAW | while IFS=$'\t' read f u; do
//         [ -s "$f" ] || { curl -s -A Mozilla/5.0 -o "$f" "$u"; sleep 3; }; done
//   node tools/audit.js smoke D [--note=KIND=TEXT ...]  reads the smoke files in D and writes docs/overhaul/briefs/A2-smoke.md: per source,
//                                              its rows, the columns found, and the required columns present or missing.
// Packet A3 adds:
//   node tools/audit.js reduce RAW CACHE [--years=2024,2025] [--report]   raw day files -> CACHE/pitches-YYYY-MM.tsv.gz and
//                                              CACHE/manifest.json (tools/lib/audit/reduce.js); --report writes A3's JSON and
//                                              brief (tools/lib/audit/out/A3.json, docs/overhaul/briefs/A3-reduce.md)
//   node tools/audit.js check                  validates every tools/lib/audit/out/*.json (tools/lib/audit/report.js)
// Packet L1 adds:
//   node tools/audit.js ledger                 reads out/*.json and briefs; writes docs/overhaul/ledger.md and tools/lib/audit/ledger.json
//                                              (check also verifies ledger.json lists every gate)
// Packet A5 adds:
//   node tools/audit.js engine-cache --seasons=N --seed=S --out=ECACHE [--report]   plays N seeded seasons of generated
//                                              leagues (tools/lib/audit/engine.js) and writes their pitches in the cache's
//                                              columns; --report checks the first season against node tools/seasontest.js
//                                              --seed=S (league runs, K %, BB %) and writes A5's JSON and brief
// Node needs no network (curl fetches). The downloads stay outside the repo; the brief keeps only column names and counts.
'use strict';
const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');
const csv = require('./lib/csv');
const { SETS, SMOKE_DAYS } = require('./lib/audit/sources');

const ROOT = path.join(__dirname, '..');
const BRIEF = path.join(ROOT, 'docs', 'overhaul', 'briefs', 'A2-smoke.md');

function usage() {
  process.stderr.write('usage: node tools/audit.js urls --set=' + Object.keys(SETS).join('|') + ' --dir=DIR\n' +
    '       node tools/audit.js smoke DIR [--note=KIND=TEXT ...]\n' +
    '       node tools/audit.js reduce RAW CACHE [--years=Y,Y] [--report]\n' +
    '       node tools/audit.js check\n' +
    '       node tools/audit.js ledger\n' +
    '       node tools/audit.js engine-cache --seasons=N --seed=S --out=ECACHE [--report]\n' +
    '       node tools/audit.js run tables --cache=CACHE\n' +
    '       node tools/audit.js run ID --cache=CACHE [--engine=ECACHE]\n');
  process.exit(1);
}

function opts(args) {
  const o = { _: [] };
  for (const a of args) {
    const m = a.match(/^--([^=]+)=(.*)$/);
    if (!m) o._.push(a); else if (m[1] === 'note') (o.note = o.note || []).push(m[2]); else o[m[1]] = m[2];
  }
  return o;
}

// What one downloaded file holds: { ok, rows, cols, why }. Never returns row contents.
function inspect(s) {
  if (!fs.existsSync(s.file) || fs.statSync(s.file).size === 0) return { ok: false, rows: 0, cols: [], why: 'no file (not fetched, or empty reply)' };
  const text = fs.readFileSync(s.file, 'utf8').replace(/^\uFEFF/, '');
  const head = text.slice(0, 400).trim();
  if (s.fmt === 'html') {
    const tables = (text.match(/<table/g) || []).length;
    return { ok: tables > 0, rows: (text.match(/<tr[ >]/g) || []).length, cols: [], tables, why: tables ? '' : 'no table in the page' };
  }
  if (s.fmt === 'json') {
    let j;
    try { j = JSON.parse(text); } catch (e) {
      const why = /Just a moment/.test(head) ? 'a Cloudflare challenge page, not JSON (the site blocks scripted requests)' : 'not JSON (' + snippet(head) + ')';
      return { ok: false, rows: 0, cols: [], why };
    }
    const list = Array.isArray(j) ? j : j[s.list];
    if (!Array.isArray(list)) return { ok: false, rows: 0, cols: [], why: `no "${s.list}" list in the reply (keys: ${Object.keys(j).slice(0, 8).join(', ')})` };
    const cols = [...new Set(list.slice(0, 200).flatMap((r) => Object.keys(r)))];
    return { ok: list.length > 0, rows: list.length, cols, why: list.length ? '' : 'empty list' };
  }
  if (/^<(!doctype|html)/i.test(head)) return { ok: false, rows: 0, cols: [], why: 'an HTML page, not CSV (' + snippet(head) + ')' };
  const lines = text.trim().split('\n');
  const cols = csv.split(lines[0].replace(/\r$/, '')).map((c) => c.trim());
  return { ok: lines.length > 1, rows: lines.length - 1, cols, why: lines.length > 1 ? '' : 'header only (no rows)' };
}
const snippet = (t) => t.replace(/<[^>]*>/g, ' ').replace(/\s+/g, ' ').trim().slice(0, 60);

function commit() {
  try { return execSync('git rev-parse --short HEAD', { cwd: ROOT, stdio: ['ignore', 'pipe', 'ignore'] }).toString().trim(); } catch (e) { return 'unknown'; }
}

// notes: "kind=text" lines saying why a source failed when the files can't show it (e.g. a refused host).
function smoke(dir, notes) {
  const t0 = Date.now();
  const list = SETS.smoke(dir);
  const res = list.map((s) => Object.assign({ s }, inspect(s), { missing: [] }));
  for (const r of res) r.missing = r.s.required.filter((c) => !r.cols.includes(c));
  for (const n of notes || []) {
    const [kind, ...t] = n.split('='); const text = t.join('=');
    for (const r of res) if (r.s.kind === kind && !r.ok) r.why += '; ' + text;
  }
  const label = (r) => path.basename(r.s.file);
  const sc = res.filter((r) => r.s.kind === 'sc');
  const stop = res.filter((r) => r.s.kind === 'sc' && (!r.ok || r.missing.length));
  const verdict = (kind) => {
    const r = res.find((x) => x.s.kind === kind);
    if (r.ok && !r.missing.length) return `usable (${r.rows} rows; ${r.s.required.join(', ')} present)`;
    return 'not usable: ' + (r.ok ? 'missing ' + r.missing.join(', ') : r.why);
  };
  const out = [];
  out.push('# A2 · The audit CLI, the source registry, and the smoke test');
  out.push(`Packet A2 · built ${new Date().toISOString().slice(0, 10)} · commit ${commit()} · no manifest (raw smoke files) · no seed · runtime ${Math.max(1, Math.round((Date.now() - t0) / 1000))} s to read (the fetch: about 3 s a file)`);
  out.push('');
  out.push('**Answer.** ' + (stop.length
    ? `STOP: pitch-level ${stop.map((r) => label(r) + (r.ok ? ' lacks ' + r.missing.join(', ') : ' ' + r.why)).join('; ')}.`
    : `Every required pitch-level column is present on ${sc.map((r) => r.s.file.match(/\d{4}-\d\d-\d\d/)[0]).join(', ')} (${sc.map((r) => r.rows).join(', ')} pitches).`) +
    ` ${res.filter((r) => r.ok && !r.missing.length).length} of ${res.length} sources usable as fetched.`);
  out.push('');
  out.push(`- **FanGraphs (Stuff+, Location+, Pitching+):** ${verdict('fg')}.`);
  out.push(`- **MLB Stats API (debut dates):** ${verdict('mlbapi')}.`);
  out.push('');
  out.push('| Source | Kind | Rows | Columns | Required | Missing / why |');
  out.push('|---|---|---|---|---|---|');
  for (const r of res) {
    const req = r.s.required.length ? `${r.s.required.length - r.missing.length}/${r.s.required.length}` : '—';
    const why = r.missing.length ? r.missing.join(', ') : (r.ok ? (r.tables ? r.tables + ' tables' : 'ok') : r.why);
    out.push(`| ${label(r)} | ${r.s.kind} | ${r.rows} | ${r.cols.length || '—'} | ${req} | ${why.replace(/\|/g, '/')} |`);
  }
  out.push('');
  out.push('**Columns found** (header names only; the files stay outside the repo).');
  out.push('');
  const seenCols = new Map();
  for (const r of res) {
    if (!r.cols.length) continue;
    const key = r.cols.join(',');
    if (seenCols.has(key)) { out.push(`- \`${label(r)}\`: the same ${r.cols.length} columns as \`${seenCols.get(key)}\`.`); continue; }
    seenCols.set(key, label(r));
    out.push(`- \`${label(r)}\` (${r.cols.length}): ${r.cols.map((c) => '`' + c.replace(/`/g, '') + '`').join(' ')}`);
  }
  out.push('');
  out.push('**What it changes in Phase 2.** Nothing directly: A3 (the reducer) reads the columns confirmed here; a source marked not usable is dropped from the packets that wanted it (X2 runs on its own pitch model without FanGraphs; H3 needs the debut dates).');
  out.push('');
  out.push('**Claude\'s defaults (A2).**');
  out.push('- The sets `sc2024`–`sc2026` name each day `sc_YYYY-MM-DD.csv`, Mar 15 to Oct 5 inclusive (205 days a season), with `realdata.js`\'s pitch-level search (regular season only).');
  out.push('- The smoke set: one midsummer Wednesday a season (' + SMOKE_DAYS.join(', ') + ') for the pitch level, then the 2025 file of every other kind (the first file for the kinds without a year). Movement boards count as one kind (`move_FF`), as do the batted-ball grids and sprays.');
  out.push('- New leaderboard URLs (arm angles by season, active spin by year as `YEAR_spin-based`, the bat-tracking swing-path board by season) copy the query strings of Savant\'s own CSV buttons; the bat-tracking board by season is `realdata.js`\'s `battrack_Y`, reused.');
  out.push('- The swing-path board asks by season with a 100-swing minimum: its date form with `minSwings=q` returned a header only on Dec 10.');
  out.push('- FanGraphs through its leaderboard JSON API (`type=36`, the pitch-model board); MLB Stats API `sports/1/players?season=Y`. Both JSON; their required keys are the pitch-model columns and IDs, and the debut and birth dates.');
  out.push('- Required columns outside the pitch level are only the ones a later packet needs by name (arm angle `ball_angle`, swing path `attack_angle`); the rest are recorded, not required.');
  out.push('');
  out.push('**Caveats.**');
  const bad = res.filter((r) => !r.ok || r.missing.length);
  if (bad.length) for (const r of bad) out.push(`- \`${label(r)}\` (${r.s.kind}): ${r.ok ? 'missing ' + r.missing.join(', ') : r.why}.`);
  else out.push('- None from the files themselves.');
  out.push('- One day a season shows the columns exist, not that they are filled every day (bat tracking and arm angle can be blank on some pitches); A3\'s manifest counts blanks.');
  out.push('');
  out.push('**Reproduce.**');
  out.push('```');
  out.push('RAW=/some/scratch/folder   # outside the repo');
  out.push('node tools/audit.js urls --set=smoke --dir=$RAW | while IFS=$\'\\t\' read f u; do');
  out.push('  [ -s "$f" ] || { curl -s -A Mozilla/5.0 -o "$f" "$u"; sleep 3; }; done');
  out.push('node tools/audit.js smoke $RAW');
  out.push('```');
  fs.mkdirSync(path.dirname(BRIEF), { recursive: true });
  fs.writeFileSync(BRIEF, out.join('\n') + '\n');
  console.log(`wrote ${path.relative(ROOT, BRIEF)}: ${res.length} sources, ${bad.length} not usable as fetched` + (stop.length ? ' — STOP: pitch-level columns missing' : ''));
  if (stop.length) process.exitCode = 2;
}

function main() {
  const [cmd, ...rest] = process.argv.slice(2);
  const o = opts(rest);
  if (cmd === 'urls') {
    if (!SETS[o.set] || !o.dir) usage();
    for (const s of SETS[o.set](o.dir)) process.stdout.write(s.file + '\t' + s.url + '\n');
    return;
  }
  if (cmd === 'smoke' && o._[0]) return smoke(o._[0], o.note);
  if (cmd === 'reduce' && o._[1]) {
    const t0 = Date.now();
    const years = o.years ? o.years.split(',').map(Number) : null;
    return require('./lib/audit/reduce').reduce(o._[0], o._[1], { years }).then((sum) => {
      const per = (b) => (sum.pitches ? Math.round(b / sum.pitches) : 0);
      console.log(`reduced ${sum.days} days, ${sum.pitches} pitches (${sum.dropped} dropped) into ${sum.months.length} month files; ` +
        `bytes per pitch: raw ${per(sum.rawBytes)}, cache ${per(sum.tsvBytes)} as TSV, ${per(sum.gzBytes)} gzipped`);
      if (o._.includes('--report')) return a3Report(o._[1], sum, Date.now() - t0);
    });
  }
  if (cmd === 'engine-cache' && o.out && o.seed !== undefined) {
    const t0 = Date.now();
    const res = require('./lib/audit/engine').exportSeasons({ seasons: Number(o.seasons || 1), seed: o.seed, out: o.out, say: console.log });
    if (o._.includes('--report')) return a5Report(o, res, Date.now() - t0);
    return;
  }
  if (cmd === 'run' && o._[0] === 'tables' && o.cache) { // packet B1: CACHE/tables/players.json.gz (tools/lib/audit/tables.js)
    return require('./lib/audit/tables').build(o.cache, { say: console.log });
  }
  if (cmd === 'run' && /^[A-Z]\d$/.test(o._[0] || '') && o.cache) { // one analysis: tools/lib/audit/<id>.js exports run(opts)
    const t0 = Date.now();
    return Promise.resolve(require('./lib/audit/' + o._[0]).run(Object.assign({ commit: commit(), t0, argv: process.argv.slice(2) }, o)))
      .then(() => console.log(`${o._[0]} done in ${Math.round((Date.now() - t0) / 1000)} s`));
  }
  if (cmd === 'ledger') return require('./lib/audit/ledger').run(); // packet L1: docs/overhaul/ledger.md and tools/lib/audit/ledger.json
  if (cmd === 'check') {
    const res = require('./lib/audit/report').checkAll();
    const files = Object.keys(res);
    for (const f of files) console.log((res[f].length ? 'FAIL  ' : 'ok    ') + f + res[f].map((x) => '\n      ' + x).join(''));
    const bad = files.filter((f) => res[f].length).length;
    console.log(files.length ? `${files.length - bad} of ${files.length} outputs pass` : 'no outputs in tools/lib/audit/out/');
    const lp = require('./lib/audit/ledger').check();
    for (const x of lp) console.log('FAIL  ledger: ' + x);
    if (bad || lp.length) process.exitCode = 1;
    return;
  }
  usage();
}

// A3's output: bytes per pitch raw against the cache, the cache read back (hashes, row counts), and the derived columns'
// sanity numbers against real.attack (tools/lib/real.js) and a four-seamer's known shape. Nameless: shares and means only.
async function a3Report(dir, sum, ms) {
  const cache = require('./lib/audit/cache');
  const S = require('./lib/stats');
  const man = cache.manifest(dir);
  const z = {}, ff = { vaa: [], ivb: [], hb: [] };
  let n = 0, nz = 0, sw = 0, wh = 0, pcMax = 0;
  const read = await cache.each(dir, (r) => {
    n++; if (r.pc > pcMax) pcMax = r.pc;
    if (r.zone && !r.bunt) { z[r.zone] = (z[r.zone] || 0) + 1; nz++; }
    if (r.swing && !r.bunt) { sw++; wh += r.whiff; }
    if (r.pitch_type === 'FF') for (const k in ff) if (r[k] !== null) ff[k].push(r[k]);
  }, { verify: true, cols: ['zone', 'bunt', 'swing', 'whiff', 'pc', 'pitch_type', 'vaa', 'ivb', 'hb'] });
  const rows = Object.values(man.months).reduce((s, m) => s + m.rows, 0);
  if (read !== rows) throw new Error(`read ${read} rows, the manifest says ${rows}`);
  const r1 = (x) => Math.round(x * 10) / 10, r2 = (x) => Math.round(x * 100) / 100, per = (b) => Math.round(b / sum.pitches);
  const realZ = require('./lib/real').attack.zones;
  const ZONES = ['heart', 'shadowIn', 'shadowOut', 'chase', 'waste'];
  const share = Object.fromEntries(ZONES.map((k) => [k, r1(100 * (z[k] || 0) / nz)]));
  const days = Object.keys(man.days);
  const blank = (c) => r1(100 * Object.values(man.months).reduce((s, m) => s + m.blanks[c], 0) / rows);
  const fsum = (k) => ({ n: ff[k].length, mean: r2(S.mean(ff[k])), sd: r2(S.sd(ff[k])) });
  const obj = {
    schema: 'b3-audit/1', packet: 'A3', title: 'The reducer, the cache, and the report writer', built: man.built,
    code: { commit: man.code.commit, command: 'node tools/audit.js reduce $RAW $CACHE --report' },
    inputs: { sets: ['smoke (pitch level)'], days, manifest: cache.manifestHash(dir), seed: null },
    populations: [{ id: 'smoke', unit: 'pitch', filter: 'every regular-season pitch of the smoke days (' + days.join(', ') + ')', n: rows },
      { id: 'smokez', unit: 'pitch', filter: 'the smoke days\' pitches with a location, bunts left out (as attackOnly)', n: nz }],
    metrics: {
      bytes_raw: { def: 'raw Savant CSV bytes per pitch', unit: 'bytes', pop: 'smoke', mean: per(sum.rawBytes) },
      bytes_tsv: { def: 'cache bytes per pitch, uncompressed TSV', unit: 'bytes', pop: 'smoke', mean: per(sum.tsvBytes) },
      bytes_gz: { def: 'cache bytes per pitch, gzipped (as stored)', unit: 'bytes', pop: 'smoke', mean: per(sum.gzBytes) },
      ff_vaa: Object.assign({ def: 'four-seam vertical approach angle at the front of the plate', unit: 'deg' }, fsum('vaa')),
      ff_ivb: Object.assign({ def: 'four-seam induced vertical break (12 x pfx_z)', unit: 'in' }, fsum('ivb')),
      ff_hb: Object.assign({ def: 'four-seam arm-side break (12 x pfx_x, arm side positive)', unit: 'in' }, fsum('hb')),
      whiff: { def: 'whiffs per swing, bunts left out', unit: '%', n: sw, mean: r1(100 * wh / sw) },
    },
    relations: [],
    tables: [{ id: 'zone_share', cell: '% of located pitches by Savant attack zone', pop: 'smokez', rows: { label: 'zone', keys: ZONES },
      cols: { label: 'source', keys: ['smoke days (cache)', 'real.attack (12 days, 2024-2025)'] },
      values: ZONES.map((k) => [share[k], realZ[k].share]), n: ZONES.map((k) => [z[k] || 0, null]) }],
    targets: [], gates: [],
    notes: ['Plumbing packet: no gates. The cache read back matches the manifest (rows and SHA-256 per file).',
      `Blank shares (all pitches): arm_angle ${blank('arm_angle')} %, release_spin_rate ${blank('release_spin_rate')} %, vaa ${blank('vaa')} %, zone ${blank('zone')} %, bat_speed ${blank('bat_speed')} % (blank on takes).`,
      `The highest pitch count before a pitch: ${pcMax}.`],
  };
  const m = obj.metrics;
  const brief = `# A3 · The reducer, the cache, and the report writer
Packet A3 · built ${man.built} · commit ${man.code.commit} · manifest ${obj.inputs.manifest.slice(0, 19)}… · no seed · runtime ${Math.max(1, Math.round(ms / 1000))} s (${days.length} smoke days)

**Answer.** Done. \`node tools/audit.js reduce RAW CACHE\` turns raw Statcast days into monthly \`pitches-YYYY-MM.tsv.gz\` files and a \`manifest.json\`; \`tools/lib/audit/cache.js\` reads them back typed; \`report.write\` and \`node tools/audit.js check\` write and police every packet's outputs. The smoke days (${days.join(', ')}; ${rows} pitches) reduce from **${m.bytes_raw.mean} bytes a pitch raw to ${m.bytes_tsv.mean} as TSV and ${m.bytes_gz.mean} gzipped** (${r1(m.bytes_raw.mean / m.bytes_gz.mean)}× smaller). No gates in this packet.

| Key number | Smoke days (cache) | Reference | Note |
|---|---|---|---|
${ZONES.map((k) => `| ${k} share | ${share[k]} % | ${realZ[k].share} % | real.attack, 12 days |`).join('\n')}
| four-seam VAA | ${m.ff_vaa.mean}° (sd ${m.ff_vaa.sd}, n ${m.ff_vaa.n}) | about −4.5 to −5° | approximate public figure, not checked here |
| four-seam IVB | ${m.ff_ivb.mean} in (sd ${m.ff_ivb.sd}) | about 15–16 in | approximate public figure, not checked here |
| four-seam arm-side break | ${m.ff_hb.mean} in (sd ${m.ff_hb.sd}) | about 6–8 in | approximate public figure; both hands positive |
| whiffs per swing | ${m.whiff.mean} % (n ${m.whiff.n}) | about 24–25 % | approximate public figure, not checked here |

**The cache.** ${reduceCols().length} columns: the ${require('./lib/audit/sources').PITCH_REQUIRED.length} required pitch-level columns of A2 (numeric IDs and categorical codes; every name and free-text field dropped), then ${require('./lib/audit/reduce').DERIVED.join(', ')}. The manifest holds rows, raw bytes and dropped rows per day, rows, bytes, SHA-256 and blanks per column per month file, each column's type, and the commit. ${obj.notes[1]}

**Tests** (\`tools/tests/audit.test.js\`, on \`tools/tests/fixtures/audit/\`: 3 invented games over two days and an empty day, every ID made up): the rows come out sorted with the text fields dropped; IVB, arm-side break, VAA and HAA match a hand calculation; every attack zone and the blank one; pitch counts per pitcher and game, through a pitching change; the swing flags and count code; the manifest's rows per day (the empty day as 0), blanks and SHA-256; the reader's round trip; \`check\` passing a good output and refusing each kind of bad one.

**What it changes in Phase 2.** Nothing directly: every later packet reads this cache through \`cache.each\` and writes through \`report.write\`.

**Claude's defaults (A3).**
- Arm-side break is positive on the arm side for both hands: −12 × pfx_x for right-handers, +12 × pfx_x for left-handers (Savant's pfx_x is the catcher's view; this matches Savant's \`api_break_x_arm\`). The packet's "mirrored for left-handers" read as "arm side positive".
- VAA and HAA at the front of the plate (y = 17/12 ft) from the fit at y = 50 ft: vy_f = −√(vy0² − 2·ay·(50 − 17/12)), t = (vy_f − vy0)/ay, VAA = −atan(vz_f/vy_f), HAA = −atan(vx_f/vy_f), in degrees; HAA in the catcher's view (positive toward first base), not mirrored by hand.
- The swing flags keep attackOnly's description rules (swing: swinging_strike, foul or hit_into_play; whiff: swinging_strike or foul_tip), plus foul (any foul but the tip), contact (a swing but not a whiff), inplay and bunt (any bunt description; attackOnly drops those). Zones are stored for every located pitch, bunts included; readers drop bunts as attackOnly does.
- Raw values are stored as Savant writes them (no rounding); derived ones rounded (breaks 0.01 in, angles 0.001°). Rows with another game type or no game, at-bat or pitch number are dropped and counted. The categorical codes (pitch type, description, events, bb_type, home team, hands, half-inning) are kept; they are codes, not names.
- \`pc\` counts the pitcher's pitches in the game before this one, in sorted order, carried across months within one run (a game resumed the next month keeps counting). The count code is "balls-strikes".
- \`check\`'s rules where the plan leaves room: keys named like name, player or mlbam are refused; any array over 100 items is refused; a gate needs an id, a rule and a verdict of pass, fail or inconclusive; an estimate (an object with r, sb, b, mean, lift, r2, value or p) needs n of its own, an enclosing object's, or its population's (through \`pop\`).

**Caveats.**
- The plan's example JSON (section 8.1) gives a gate and a ladder target no n; under the rule "every estimate has n" they need one (an \`n\` or a \`pop\`), so later packets should add it.
- The smoke days are one day a season; A4's full reduce is the real test of memory and time (a month is held in memory as joined lines, about 130,000 rows).
- \`pc\` relies on Savant listing every pitch; a pitch missing from the file would undercount the rest of that pitcher's game. It carries across months only within one \`reduce\` run, so reduce a season in one run.
- Size: the four library files are 295 lines; \`tools/audit.js\` grew by about 120, most of it this brief's text. That is past the packets' "about 300 lines" budget by the brief's prose, not by logic.
- This packet's branch starts from A2's (\`claude/wizardly-babbage-knxvu4\`), which lacks main's later docs-only commit (backlog item 9, docs version 227); nothing here touches those docs.
- The smoke files and the cache lived in this session's scratch folder (gone when the session ends); A4 builds the real cache.

**Reproduce.**
\`\`\`
RAW=/some/scratch/folder; CACHE=/another/folder   # both outside the repo
node tools/audit.js urls --set=smoke --dir=$RAW | grep '/sc_' | while IFS=$'\\t' read f u; do
  [ -s "$f" ] || { curl -s -A Mozilla/5.0 -o "$f" "$u"; sleep 3; }; done
node tools/audit.js reduce $RAW $CACHE --report
node tools/audit.js check
node tools/test.js audit
\`\`\``;
  const w = require('./lib/audit/report').write('A3', obj, brief, 'A3-reduce');
  console.log('wrote ' + path.relative(ROOT, w.json) + ' and ' + path.relative(ROOT, w.brief));
}
// A5's output: the first season's league line from the cache against node tools/seasontest.js --seed=S (run here as its
// own process, its season saved to a scratch file), plus the columns the engine fills. Nameless: league totals only.
async function a5Report(o, res, ms) {
  const os = require('os');
  const E = require('./lib/audit/engine');
  const cache = require('./lib/audit/cache');
  const first = res[0], seed = first.seed;
  const tmp = path.join(os.tmpdir(), 'b3-a5-season-' + process.pid + '.json');
  const t1 = Date.now();
  const text = execSync(`node tools/seasontest.js --seed=${seed} --save=${tmp}`, { cwd: ROOT, maxBuffer: 1 << 26 }).toString();
  const stMs = Date.now() - t1;
  const saved = JSON.parse(fs.readFileSync(tmp, 'utf8')).season;
  fs.unlinkSync(tmp);
  const st = { games: Object.keys(saved.results).length, R: 0, PA: 0, K: 0, BB: 0 };
  for (const id in saved.bat) for (const k of ['R', 'PA', 'K', 'BB']) st[k] += saved.bat[id][k];
  const line = (text.match(/^League: runs ([\d.]+) a team-game/m) || [])[1];
  const ec = await E.leagueFromCache(o.out, first.year);
  const f2 = (x) => x.toFixed(2), pc1 = (a, b) => Math.round(1000 * a / b) / 10;
  const rate = (t) => ({ runs: f2(t.R / (2 * t.games)), K: pc1(t.K, t.PA), BB: pc1(t.BB, t.PA) });
  const rc = rate(ec), rs = rate(st);
  const same = ['games', 'R', 'PA', 'K', 'BB'].every((k) => ec[k] === st[k]) && line === rc.runs;
  const checksOk = res.every((s) => !s.checks.bases && !s.checks.outs && !s.checks.order);
  // Every season: the cache against the season's own lines in the exporter's process (the same sums seasontest.js prints).
  const each = [];
  for (const s of res) {
    const c = await E.leagueFromCache(o.out, s.year);
    each.push({ year: s.year, seed: s.seed, ok: ['games', 'R', 'PA', 'K', 'BB'].every((k) => c[k] === s.league[k]), c });
  }
  const eachOk = each.every((x) => x.ok);
  // The filled columns and some engine shares, read back from the first season.
  const man = cache.manifest(o.out);
  const months = Object.keys(man.months).filter((m) => m.startsWith(first.year + '-'));
  const rows = months.reduce((s, m) => s + man.months[m].rows, 0);
  const filled = man.columns.filter((c) => months.some((m) => man.months[m].blanks[c.name] < man.months[m].rows));
  const empty = man.columns.filter((c) => !filled.includes(c)).map((c) => c.name);
  const z = {}; let nz = 0, sw = 0, wh = 0;
  await cache.each(o.out, (r) => { if (r.zone) { z[r.zone] = (z[r.zone] || 0) + 1; nz++; } if (r.swing) { sw++; wh += r.whiff; } },
    { years: [first.year], cols: ['zone', 'swing', 'whiff'] });
  const ZONES = ['heart', 'shadowIn', 'shadowOut', 'chase', 'waste'];
  const realZ = require('./lib/real').attack.zones;
  const share = Object.fromEntries(ZONES.map((k) => [k, Math.round(1000 * (z[k] || 0) / nz) / 10]));
  const cmd = `node tools/audit.js engine-cache --seasons=${o.seasons || 1} --seed=${o.seed} --out=$ECACHE --report`;
  const obj = {
    schema: 'b3-audit/1', packet: 'A5', title: 'The engine\'s own cache', built: man.built,
    code: { commit: man.code.commit, command: cmd },
    inputs: { sets: ['engine'], manifest: cache.manifestHash(o.out), seed: Number(seed), seasons: res.length },
    populations: [{ id: 'eng1', unit: 'pitch', filter: `the first season (seed ${seed}, dated ${first.year}), every regular-season and tiebreaker game`, n: rows }],
    metrics: {
      runs: { def: 'league runs a team-game', unit: 'runs', pop: 'eng1', value: Number(rc.runs), seasontest: Number(line) },
      k_pct: { def: 'strikeouts per plate appearance', unit: '%', n: ec.PA, value: rc.K, seasontest: rs.K },
      bb_pct: { def: 'walks per plate appearance', unit: '%', n: ec.PA, value: rc.BB, seasontest: rs.BB },
      whiff: { def: 'whiffs per swing', unit: '%', n: sw, value: Math.round(1000 * wh / sw) / 10 },
      seconds: { def: 'seconds to export one season (sim and write)', unit: 's', n: 1, value: Math.round(first.ms / 100) / 10 },
    },
    relations: [],
    tables: [{ id: 'zone_share', cell: '% of pitches by Savant attack zone', pop: 'eng1', rows: { label: 'zone', keys: ZONES },
      cols: { label: 'source', keys: ['engine (cache)', 'real.attack (12 days, 2024-2025)'] },
      values: ZONES.map((k) => [share[k], realZ[k].share]), n: ZONES.map((k) => [z[k] || 0, null]) }],
    targets: [],
    gates: [{ id: 'A5-parity', question: 'Does the engine cache reproduce seasontest.js\'s league line for the same seed?',
      rule: 'games, runs, PA, K and BB totals equal; the printed runs a team-game equal', value: same ? 1 : 0, n: ec.PA, season: first.year,
      verdict: same && checksOk && eachOk ? 'pass' : 'fail', consequence: 'pass: later packets may read the engine cache as the engine now; fail: stop' }],
    notes: [`Cache totals: ${ec.games} games, ${ec.R} runs, ${ec.PA} PA, ${ec.K} K, ${ec.BB} BB; seasontest.js: ${st.games}, ${st.R}, ${st.PA}, ${st.K}, ${st.BB}.`,
      `Every season against its own lines in the exporting process: ${each.map((x) => x.year + ' (seed ' + x.seed + ', ' + (100 * x.c.R / (2 * x.c.games) / 100).toFixed(2) + ' runs, K ' + pc1(x.c.K, x.c.PA) + ' %, BB ' + pc1(x.c.BB, x.c.PA) + ' %) ' + (x.ok ? 'equal' : 'DIFFERS')).join('; ')}.`,
      `The log's own consistency checks (runners on base, outs, a PA right after its pitch): ${res.map((s) => s.checks.bases + s.checks.outs + s.checks.order).join(', ')} problems by season.`],
  };
  const brief = a5Brief({ obj, res, ec, st, rc, rs, line, same: same && eachOk, checksOk, ms, stMs, filled, empty, share, realZ, ZONES, rows, cmd });
  const w = require('./lib/audit/report').write('A5', obj, brief, 'A5-engine');
  console.log((same && checksOk && eachOk ? 'parity holds' : 'STOP: parity fails') + '; wrote ' + path.relative(ROOT, w.json) + ' and ' + path.relative(ROOT, w.brief));
  if (!same || !checksOk || !eachOk) process.exitCode = 2;
}

function a5Brief(a) {
  const m = a.obj.metrics, f = a.res[0];
  const engineCols = a.filled.filter((c) => c.engine).map((c) => c.name), core = a.filled.filter((c) => !c.engine && !c.derived).map((c) => c.name);
  const derived = a.filled.filter((c) => c.derived).map((c) => c.name);
  return `# A5 · The engine's own cache
Packet A5 · built ${a.obj.built} · commit ${a.obj.code.commit} · manifest ${a.obj.inputs.manifest.slice(0, 19)}… · seed ${f.seed} · runtime ${Math.round(a.ms / 1000)} s for ${a.res.length} season(s) (seasontest.js ${Math.round(a.stMs / 1000)} s)

**Answer.** ${a.same && a.checksOk ? 'Parity holds' : '**STOP: parity fails**'}. For seed ${f.seed} the engine cache gives the league ${m.runs.value} runs a team-game, K ${m.k_pct.value} % and BB ${m.bb_pct.value} %; \`node tools/seasontest.js --seed=${f.seed}\` prints runs ${a.line} and its saved season gives K ${a.rs.K} %, BB ${a.rs.BB} %. The totals ${a.same ? 'are equal' : 'differ'} (${a.obj.notes[0].replace(/^Cache totals/, 'cache').replace(/\.$/, '')}). ${a.obj.notes[1]} ${a.obj.notes[2]} One season exports in ${m.seconds.value} s (the budget is 2 minutes): ${f.pitches} pitches.

| Gate | Rule | ${f.year} | Verdict |
|---|---|---|---|
| A5-parity | ${a.obj.gates[0].rule} | ${a.same ? 'equal' : 'differ'} | ${a.obj.gates[0].verdict} |

| Key number | Engine cache | seasontest.js / MLB | Note |
|---|---|---|---|
| runs a team-game | ${m.runs.value} | ${a.line} | seasontest.js's league line |
| K % | ${m.k_pct.value} | ${a.rs.K} | seasontest.js's saved season (it prints no K %) |
| BB % | ${m.bb_pct.value} | ${a.rs.BB} | the same |
| whiffs per swing | ${m.whiff.value} % | about 24–25 % (A3's smoke days) | engine now |
${a.ZONES.map((k) => `| ${k} share | ${a.share[k]} % | ${a.realZ[k].share} % | real.attack, 12 days |`).join('\n')}

**The columns the engine fills** (${a.filled.length} of ${require('./lib/audit/engine').COLUMNS.length}). From the log: ${core.map((c) => '\`' + c + '\`').join(' ')}. Derived as the MLB cache derives them: ${derived.map((c) => '\`' + c + '\`').join(' ')}. Engine-only, after them: ${engineCols.map((c) => '\`' + c + '\`').join(' ')} (the batting side's score before and after the pitch, the spray angle in degrees with plus toward right field, the swing's timing in ms). Always blank (MLB-only): ${a.empty.map((c) => '\`' + c + '\`').join(' ')}. Each season's players (ratings, tendencies, hands, ages, positions; names dropped) are in \`ECACHE/players-YYYY.json\` for the packets that join ratings (E2).

**What it changes in Phase 2.** Nothing directly: every later packet can run with \`--engine=$ECACHE\` and report "engine now" from the same columns, and Phase 2's Layer 3 re-exports the new engine the same way.

**Claude's defaults (A5).**
- Season k is a new league from seed S + k (or "S:k" when S is not a number), so season k is exactly \`seasontest.js --seed=S+k\`; it is dated in year 2027 + k (B3.calendar's dates), so seasons never share a month file. \`game_pk\` is year × 10000 + the game's order of play.
- The wrapper captures games B3.season plays with type 'regular' (the schedule and any tiebreakers, which seasontest.js also counts); no postseason games are played by \`B3.season.sim\`.
- Player IDs are the engine's without the "p" (p524 → 524). A switch-hitter's \`stand\` is the side opposite the pitcher's hand.
- Results map to Statcast descriptions B ball, C called_strike, S swinging_strike, F foul, X hit_into_play, H hit_by_pitch (\`type\` B, S or X; hit batters B); PA results to events (K strikeout, BB walk, HBP hit_by_pitch, 1B–HR, GO/FO/LO/PO field_out, DP grounded_into_double_play on a grounder else double_play, FC fielders_choice_out or fielders_choice, E field_error, SF sac_fly), on the PA's last pitch; batted-ball types ground/line/fly/popup to Statcast's.
- \`sz_top\`, \`sz_bot\` are the engine's zone (B3.data.ZONE, which includes the ball's radius) less the ball's radius, so the cache's attack zones use the engine's own in-zone edge.
- \`n_thruorder_pitcher\` is 1 + the batter's finished PAs against this pitcher in the game (the engine's familiarity count); \`at_bat_number\` counts PAs, a PA cut off by a third out on the bases ending at the half. Days since the previous game count from the last game the player batted (or pitched) in.
- The packet asks for a JSON and a brief (packets' rule 5), so A5 writes \`tools/lib/audit/out/A5.json\` too; its one gate is the parity check.

**Caveats.**
- seasontest.js prints the league's runs but not K % or BB %; those come from the season it saves with \`--save\` (run here as its own process), summed over every batter's line as B3.stats.constants sums them.
- Fouls carry exit speed and, on the engine's tracked fouls, launch angle; Statcast's search leaves most fouls blank, so readers should take launch angle from balls in play only.
- \`bat_speed\` is on every swing (whiffs and fouls included); Savant's is on competitive swings only.
- Every pitch's location is exact, so no pitch lacks a zone (MLB's cache has 0.2 % blank).
- Engine now, not this packet's job: the engine throws more chase-zone pitches (${a.share.chase} %) and fewer waste pitches (${a.share.waste} %) than real.attack (${a.realZ.chase.share} %, ${a.realZ.waste.share} %); P4 reads this.
- Size: \`tools/lib/audit/engine.js\` is about 200 lines and \`tools/audit.js\` grew by about 150, most of it this brief's text; within the packets' budget by logic, past it with the prose (as A3).
- This branch starts from A3's (\`claude/amazing-edison-wkjxu7\`), which lacks main's later docs-only commit (backlog item 9, docs version 227); nothing here touches those docs.
- The cache this brief was built from lived in this session's scratch folder (gone when the session ends); re-run the command to rebuild it (about ${Math.round(f.ms / 1000)} s a season).

**Reproduce.**
\`\`\`
ECACHE=/some/scratch/folder   # outside the repo
${a.cmd}
node tools/audit.js check
node tools/test.js
\`\`\``;
}

const reduceCols = () => require('./lib/audit/reduce').COLUMNS;

if (require.main === module) main();
module.exports = { inspect };
