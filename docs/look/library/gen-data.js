// The Library samples' data (planning session (a), Session 49): plays a real season with the game's own code (nothing in it
// changes) and writes data.js: the franchise as a gzip Export file in base64, which sample.html imports into memory.
//   node docs/look/library/gen-data.js [--seed=1] [--team=NYB] [--day=101]
// Seed 1's New York Bodegas are the seam's sample team; day 101 is Sunday, July 4, 2027 (about 95 games played).
'use strict';
const fs = require('fs');
const path = require('path');
const zlib = require('zlib');
const { loadCore } = require('../../../tools/lib/load.js');

const arg = (k, d) => { const m = process.argv.find((a) => a.startsWith('--' + k + '=')); return m ? m.split('=')[1] : d; };
const seed = +arg('seed', 1), team = arg('team', 'NYB'), day = +arg('day', 101);
const B3 = loadCore();
const t0 = Date.now();
const L = B3.league.create(seed);
const S = B3.season.create(L, { user: team });
B3.season.sim(L, S, { to: day });
const text = B3.save.text(B3.save.pack(L, S)).replace(/"savedAt":"[^"]*"/, '"savedAt":"2026-12-04T12:00:00.000Z"');
const gz = zlib.gzipSync(Buffer.from(text), { level: 9 });
const out = '// Written by gen-data.js (seed ' + seed + ', ' + team + ', day ' + day + '): a franchise Export file, gzip in base64.\n' +
  'window.LIB_SAMPLE = { seed: ' + seed + ', team: ' + JSON.stringify(team) + ', day: ' + day + ', gz: "' + gz.toString('base64') + '" };\n';
fs.writeFileSync(path.join(__dirname, 'data.js'), out);
const t = S.teams[team];
console.log('day ' + S.day + ' · ' + team + ' ' + t.W + '-' + t.L + ' · save ' + (text.length / 1e6).toFixed(2) + ' MB, gzip ' +
  (gz.length / 1e3).toFixed(0) + ' KB · ' + ((Date.now() - t0) / 1000).toFixed(1) + ' s');
