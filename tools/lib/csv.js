// Reading the downloaded data files (ratings overhaul packet A1, moved out of tools/realskills.js).
// csv.rows(file) reads a whole comma-separated file into objects keyed by its header (as realskills.js always did).
// csv.lines and csv.each stream big files a line at a time (plain or .gz; tab-separated when the name has .tsv).
// Node only (tools/), no network, no packages.
'use strict';
const fs = require('fs');
const zlib = require('zlib');
const readline = require('readline');

// One comma-separated line into fields. A double quote toggles quoting and is dropped (realskills.js's rule,
// kept as it was so its output doesn't change; Savant's files never escape a quote inside a field).
function split(l) {
  const o = []; let c = ''; let q = false;
  for (const ch of l) { if (ch === '"') q = !q; else if (ch === ',' && !q) { o.push(c); c = ''; } else c += ch; }
  o.push(c); return o;
}
const splitter = (file, sep) => ((sep || (/\.tsv(\.gz)?$/.test(file) ? '\t' : ',')) === '\t' ? (l) => l.split('\t') : split);
const read = (file) => { const b = fs.readFileSync(file); return (/\.gz$/.test(file) ? zlib.gunzipSync(b) : b).toString('utf8'); };

// Every row of a file as an object keyed by the header line. A leading byte-order mark is dropped.
function rows(file, sep) {
  const t = read(file).replace(/^﻿/, '').trim().split('\n');
  const sp = splitter(file, sep);
  const h = sp(t[0]);
  return t.slice(1).map((l) => { const v = sp(l); const r = {}; h.forEach((k, i) => { r[k] = v[i]; }); return r; });
}

// Streams a file line by line: onLine(text, index). Resolves with the number of lines. Strips '\r' and a leading BOM.
function lines(file, onLine) {
  let s = fs.createReadStream(file);
  if (/\.gz$/.test(file)) s = s.pipe(zlib.createGunzip());
  const rl = readline.createInterface({ input: s, crlfDelay: Infinity });
  let i = 0;
  return new Promise((resolve, reject) => {
    s.on('error', reject);
    rl.on('line', (l) => { if (i === 0) l = l.replace(/^﻿/, ''); onLine(l, i++); });
    rl.on('close', () => resolve(i));
  });
}

// Streams the data rows: onRow(fields array, header array, row index). Blank lines are skipped. Resolves with the row count.
async function each(file, onRow, sep) {
  const sp = splitter(file, sep); let h = null; let n = 0;
  await lines(file, (l, i) => {
    if (i === 0) { h = sp(l); return; }
    if (l === '') return;
    onRow(sp(l), h, n++);
  });
  return n;
}

module.exports = { split, rows, lines, each };
