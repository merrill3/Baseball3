// Writes the stored save the tests load (the ratings overhaul's R2.0b, Dec 11, 2026; Claude's default): league 'fixture-v2', the
// Indiana team yours, 3 days played, saved at a fixed time, gzip. Rerun it (node tools/makefixture.js) whenever a Phase 2 step
// changes what a save holds, until the overhaul merges; after that the file stays as it is and a format change adds an upgrade
// step (B3.save.STEPS) so it still loads (ARCHITECTURE.md, "Saving").
//   node tools/makefixture.js [--check]   --check: only report whether the file on disk matches what this would write
'use strict';
const fs = require('fs');
const path = require('path');
const zlib = require('zlib');
const { loadCore } = require('./lib/load');

const FILE = path.join(__dirname, 'tests', 'fixtures', 'save-v2.json.gz');

function build() {
  const B3 = loadCore();
  const L = B3.league.create('fixture-v2');
  const user = L.teams.find((t) => t.id === 'IND') ? 'IND' : L.teams[0].id;
  const S = B3.season.create(L, { user: user, keepDays: 1 });
  B3.season.sim(L, S, { days: 3 });
  const save = B3.save.pack(L, S);
  save.savedAt = '2026-12-11T12:00:00.000Z';
  return { B3: B3, text: B3.save.text(save), save: save };
}

function main() {
  const { B3, text, save } = build();
  if (process.argv.indexOf('--check') >= 0) {
    const old = fs.existsSync(FILE) ? zlib.gunzipSync(fs.readFileSync(FILE)).toString('utf8') : null;
    console.log(old === text ? 'save-v2.json.gz is current' : 'save-v2.json.gz differs from what makefixture.js writes now');
    return;
  }
  const gz = zlib.gzipSync(Buffer.from(text), { level: 9 });
  fs.writeFileSync(FILE, gz);
  console.log('wrote ' + path.relative(process.cwd(), FILE) + ': version ' + save.saveVersion + ', league ' + save.league.seed + ', ' +
    save.season.user + ' yours, day ' + save.season.day + ', ' + (gz.length / 1024).toFixed(0) + ' KB (' + (text.length / 1048576).toFixed(2) +
    ' MB as JSON; game ' + B3.VERSION + ')');
}

main();
