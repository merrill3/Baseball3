// Heading index for the docs: prints each heading with its file and line number,
// so a session can read only the part it needs (Read with offset/limit).
//   node tools/docs-index.js                 every doc, headings to level 3
//   node tools/docs-index.js DESIGN.md       one file (or several)
//   node tools/docs-index.js --depth=4 state.md
//   node tools/docs-index.js --grep=ratings  only headings that match (case ignored)
// Read-only; no dependencies.
'use strict';
const fs = require('fs');
const path = require('path');

const ROOT = path.join(__dirname, '..');
const DEFAULT_FILES = ['CLAUDE.md', 'docs/plan.md', 'DESIGN.md', 'ARCHITECTURE.md', 'README.md', 'state.md',
  'docs/proposal.md'];

const args = process.argv.slice(2);
let depth = 3, grep = null;
const files = [];
for (const a of args) {
  if (a.startsWith('--depth=')) depth = +a.slice(8) || 3;
  else if (a.startsWith('--grep=')) grep = a.slice(7).toLowerCase();
  else files.push(a);
}
if (!files.length) {
  files.push(...DEFAULT_FILES);
  const arch = path.join(ROOT, 'docs/archive');
  if (fs.existsSync(arch)) for (const f of fs.readdirSync(arch).sort()) if (f.endsWith('.md')) files.push('docs/archive/' + f);
}

for (const f of files) {
  const full = path.isAbsolute(f) ? f : path.join(ROOT, f);
  if (!fs.existsSync(full)) { console.log(f + ': not found'); continue; }
  const lines = fs.readFileSync(full, 'utf8').split('\n');
  const out = [];
  let fence = false;
  lines.forEach((line, i) => {
    if (/^```/.test(line)) fence = !fence;
    if (fence) return;
    const m = /^(#{1,6})\s+(.*)$/.exec(line);
    if (!m || m[1].length > depth) return;
    if (grep && !m[2].toLowerCase().includes(grep)) return;
    out.push(String(i + 1).padStart(5) + '  ' + '  '.repeat(m[1].length - 1) + m[2]);
  });
  if (grep && !out.length) continue;
  console.log(f + ' (' + lines.length + ' lines)');
  for (const o of out) console.log(o);
  console.log('');
}
