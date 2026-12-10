// The ratings overhaul's audit CLI (Phase 1; docs/overhaul/phase1-plan.md section 7). Packet A2 builds two subcommands:
//   node tools/audit.js urls --set=S --dir=D   prints "file<TAB>url" lines for set S (sc2024, sc2025, sc2026, lb, fg, mlbapi,
//                                              smoke; tools/lib/audit/sources.js). Fetch them with the shell, 3 s apart:
//       node tools/audit.js urls --set=smoke --dir=$RAW | while IFS=$'\t' read f u; do
//         [ -s "$f" ] || { curl -s -A Mozilla/5.0 -o "$f" "$u"; sleep 3; }; done
//   node tools/audit.js smoke D [--note=KIND=TEXT ...]  reads the smoke files in D and writes docs/overhaul/briefs/A2-smoke.md: per source,
//                                              its rows, the columns found, and the required columns present or missing.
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
    '       node tools/audit.js smoke DIR [--note=KIND=TEXT ...]\n');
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
  usage();
}

if (require.main === module) main();
module.exports = { inspect };
