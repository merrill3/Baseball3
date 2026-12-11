// The audit cache's reducer (ratings overhaul packet A3; docs/overhaul/phase1-plan.md section 7).
// reduce(raw, cache, opts) streams every raw Statcast day (RAW/sc_YYYY-MM-DD.csv, as tools/audit.js urls names them),
// keeps the required pitch-level columns (sources.js PITCH_REQUIRED: numeric IDs and categorical codes, no names and no
// free text), sorts each month by game_pk, at_bat_number, pitch_number, adds the derived columns below, and writes
// CACHE/pitches-YYYY-MM.tsv.gz plus CACHE/manifest.json (rows per day, columns with types, blanks per column, SHA-256
// per file, the git commit). Re-running merges into an existing manifest month by month.
// Derived: ivb, hb (inches; zones.breaks), vaa, haa (degrees at the front of the plate; zones.approach), zone (Savant's
// attack zone; zones.attack), count ("balls-strikes"), swing / whiff / contact / foul / inplay / bunt (0/1, attackOnly's
// description rules), pc (the pitcher's pitches in this game before this one).
'use strict';
const fs = require('fs');
const path = require('path');
const zlib = require('zlib');
const crypto = require('crypto');
const { execSync } = require('child_process');
const csv = require('../csv');
const zones = require('./zones');
const { PITCH_REQUIRED } = require('./sources');

const TEXT = new Set(['game_date', 'inning_topbot', 'stand', 'p_throws', 'pitch_type', 'description', 'type', 'events',
  'bb_type', 'home_team', 'zone', 'count']);
const DERIVED = ['ivb', 'hb', 'vaa', 'haa', 'zone', 'count', 'swing', 'whiff', 'contact', 'foul', 'inplay', 'bunt', 'pc'];
const COLUMNS = PITCH_REQUIRED.concat(DERIVED);
const DAY_FILE = /^sc_(\d{4})-(\d\d)-(\d\d)\.csv$/;

const fmt = (v, d) => (v === null || !Number.isFinite(v) ? '' : String(Math.round(v * 10 ** d) / 10 ** d));
const num = (s) => (s === undefined || s === '' ? NaN : Number(s));
const clean = (s) => (s === undefined ? '' : s.replace(/[\t\r\n]/g, ' '));

// The swing flags from a Statcast description (tools/lib/realbuild.js attackOnly's rules; fouls of every kind but the tip).
function flags(d) {
  const swing = /swinging_strike|foul|hit_into_play/.test(d);
  const whiff = swing && (/swinging_strike/.test(d) || d === 'foul_tip');
  return { swing: +swing, whiff: +whiff, contact: +(swing && !whiff), foul: +(swing && !whiff && /foul/.test(d)),
    inplay: +(d === 'hit_into_play'), bunt: +/bunt/.test(d) };
}

// One raw row (object of strings) into the cache's fields, without pc (it needs the sorted game).
function derive(r) {
  const n = (k) => num(r[k]);
  const b = zones.breaks(n('pfx_x'), n('pfx_z'), r.p_throws);
  const a = zones.approach({ vx0: n('vx0'), vy0: n('vy0'), vz0: n('vz0'), ax: n('ax'), ay: n('ay'), az: n('az') });
  const f = flags(r.description || '');
  const bs = Number.isFinite(n('balls')) && Number.isFinite(n('strikes')) ? r.balls + '-' + r.strikes : '';
  return [fmt(b.ivb, 2), fmt(b.hb, 2), fmt(a && a.vaa, 3), fmt(a && a.haa, 3),
    zones.attack(n('plate_x'), n('plate_z'), n('sz_top'), n('sz_bot')) || '', bs,
    f.swing, f.whiff, f.contact, f.foul, f.inplay, f.bunt];
}

function commit() {
  try { return execSync('git rev-parse --short HEAD', { cwd: __dirname, stdio: ['ignore', 'pipe', 'ignore'] }).toString().trim(); } catch (e) { return 'unknown'; }
}
const sha256 = (buf) => crypto.createHash('sha256').update(buf).digest('hex');

// opts.years: optional list of seasons to reduce. Resolves with a summary { days, pitches, dropped, rawBytes, tsvBytes, gzBytes, months }.
async function reduce(raw, cache, opts) {
  opts = opts || {};
  const byMonth = new Map();
  for (const f of fs.readdirSync(raw).sort()) {
    const m = f.match(DAY_FILE);
    if (!m || (opts.years && !opts.years.includes(Number(m[1])))) continue;
    const k = m[1] + '-' + m[2];
    if (!byMonth.has(k)) byMonth.set(k, []);
    byMonth.get(k).push(f);
  }
  fs.mkdirSync(cache, { recursive: true });
  const mPath = path.join(cache, 'manifest.json');
  const man = fs.existsSync(mPath) ? JSON.parse(fs.readFileSync(mPath, 'utf8')) : { schema: 'b3-cache/1', months: {}, days: {} };
  const sum = { days: 0, pitches: 0, dropped: 0, rawBytes: 0, tsvBytes: 0, gzBytes: 0, months: [] };
  const seen = new Map(); // game|pitcher -> pitches so far (carried across months for a game resumed later)
  for (const [month, files] of byMonth) {
    const rows = [];
    for (const f of files) {
      const day = f.slice(3, 13), file = path.join(raw, f);
      const d = { rows: 0, dropped: 0, rawBytes: fs.statSync(file).size };
      await csv.each(file, (v, h) => {
        const r = {};
        h.forEach((k, i) => { r[k] = v[i]; });
        const g = num(r.game_pk), ab = num(r.at_bat_number), pn = num(r.pitch_number);
        if ((r.game_type !== undefined && r.game_type !== 'R') || !Number.isFinite(g + ab + pn)) { d.dropped++; return; }
        d.rows++;
        rows.push({ g, ab, pn, key: r.game_pk + '|' + r.pitcher, line: PITCH_REQUIRED.map((k) => clean(r[k])).concat(derive(r)).join('\t') });
      });
      man.days[day] = d;
      sum.days++; sum.pitches += d.rows; sum.dropped += d.dropped; sum.rawBytes += d.rawBytes;
    }
    rows.sort((a, b) => a.g - b.g || a.ab - b.ab || a.pn - b.pn);
    const blanks = Object.fromEntries(COLUMNS.map((c) => [c, 0]));
    const out = [COLUMNS.join('\t')];
    for (const r of rows) {
      const pc = seen.get(r.key) || 0;
      seen.set(r.key, pc + 1);
      const line = r.line + '\t' + pc;
      line.split('\t').forEach((v, i) => { if (v === '') blanks[COLUMNS[i]]++; });
      out.push(line);
    }
    const tsv = Buffer.from(out.join('\n') + '\n');
    const gz = zlib.gzipSync(tsv, { level: 9 });
    const name = `pitches-${month}.tsv.gz`;
    fs.writeFileSync(path.join(cache, name), gz);
    man.months[month] = { file: name, rows: rows.length, days: files.length, bytes: gz.length, tsvBytes: tsv.length, sha256: sha256(gz), blanks };
    sum.tsvBytes += tsv.length; sum.gzBytes += gz.length; sum.months.push(month);
  }
  man.columns = COLUMNS.map((c) => ({ name: c, type: TEXT.has(c) ? 'text' : 'number', derived: DERIVED.includes(c) }));
  man.code = { commit: commit(), reducer: 'tools/lib/audit/reduce.js' };
  man.built = new Date().toISOString().slice(0, 10);
  man.months = Object.fromEntries(Object.entries(man.months).sort());
  man.days = Object.fromEntries(Object.entries(man.days).sort());
  fs.writeFileSync(mPath, JSON.stringify(man, null, 1) + '\n');
  return sum;
}

module.exports = { reduce, derive, flags, COLUMNS, DERIVED, TEXT };
