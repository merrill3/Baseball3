// The audit's outputs (ratings overhaul packet A3; docs/overhaul/phase1-plan.md section 8).
// write(packet, obj, briefText, briefName): checks obj (schema b3-audit/1), then writes tools/lib/audit/out/<packet>.json
//   and docs/overhaul/briefs/<briefName or packet>.md. Throws, writing nothing, when the check finds a problem.
// check(obj): a list of problems (empty when fine). checkAll(): every JSON in tools/lib/audit/out/, { file: problems }.
// The rules (plan 8.1, with Claude's defaults where it leaves room):
//  - required keys: schema "b3-audit/1", packet, title, built, code.commit, code.command, inputs, and populations,
//    metrics, relations, tables, targets, gates, notes (empty is fine);
//  - every number finite (no NaN or Infinity, and no such strings);
//  - no key named like name or player (or mlbam, Savant's player ID);
//  - no array longer than 100 items (per-player rows or raw samples; a table's dimension stays under that);
//  - every gate has id, rule, and a verdict of pass, fail or inconclusive;
//  - every estimate (an object with r, sb, b, mean, lift, r2, value or p) has n: its own, an enclosing object's, or the n
//    of the population its "pop" (or an enclosing object's) names.
'use strict';
const fs = require('fs');
const path = require('path');

const ROOT = path.join(__dirname, '..', '..', '..');
const OUT = path.join(__dirname, 'out');
const BRIEFS = path.join(ROOT, 'docs', 'overhaul', 'briefs');
const TOP = ['schema', 'packet', 'title', 'built', 'code', 'inputs', 'populations', 'metrics', 'relations', 'tables', 'targets', 'gates', 'notes'];
const PERSON = /name|player|mlbam/i;
const ESTIMATE = ['r', 'sb', 'b', 'mean', 'lift', 'r2', 'value', 'p'];
const MAX_ARRAY = 100;

function check(obj) {
  const bad = [];
  if (!obj || typeof obj !== 'object') return ['not an object'];
  for (const k of TOP) if (!(k in obj)) bad.push('missing key: ' + k);
  if (obj.schema !== 'b3-audit/1') bad.push('schema is not b3-audit/1');
  if (!obj.code || !obj.code.commit || !obj.code.command) bad.push('code needs commit and command');
  const pops = new Map((Array.isArray(obj.populations) ? obj.populations : []).map((p) => [p.id, p]));
  const popN = (id) => pops.has(id) && Number.isFinite(pops.get(id).n);

  function walk(v, at, hasN) {
    if (typeof v === 'number') { if (!Number.isFinite(v)) bad.push(at + ': not a finite number'); return; }
    if (typeof v === 'string') { if (/^-?(NaN|Infinity)$/.test(v)) bad.push(at + ': "' + v + '" is not a finite number'); return; }
    if (v === null || typeof v !== 'object') return;
    if (Array.isArray(v)) {
      if (v.length > MAX_ARRAY) bad.push(at + ': array of ' + v.length + ' items (per-player rows are not allowed)');
      v.forEach((x, i) => walk(x, at + '[' + i + ']', hasN));
      return;
    }
    const nOk = Number.isFinite(v.n) || (Array.isArray(v.n) && v.n.flat(Infinity).every((x) => x === null || Number.isFinite(x)));
    if (v.n !== undefined && v.n !== null && !nOk) bad.push(at + '.n: not a finite number (or a table of them)');
    const n = hasN || nOk || (v.pop !== undefined && popN(v.pop));
    if (v.pop !== undefined && !popN(v.pop)) bad.push(at + ': pop "' + v.pop + '" is not a population with n');
    if (!n && ESTIMATE.some((k) => k in v)) bad.push(at + ': an estimate without n');
    for (const k of Object.keys(v)) {
      if (PERSON.test(k)) bad.push(at + '.' + k + ': a key that names or identifies a person');
      walk(v[k], at + '.' + k, n);
    }
  }
  for (const k of Object.keys(obj)) walk(obj[k], k, false);

  (Array.isArray(obj.gates) ? obj.gates : []).forEach((g, i) => {
    if (!g || !g.id) bad.push('gates[' + i + ']: no id');
    if (!g || typeof g.rule !== 'string' || !g.rule.trim()) bad.push('gates[' + i + ']: no rule');
    if (!g || !['pass', 'fail', 'inconclusive'].includes(g.verdict)) bad.push('gates[' + i + ']: verdict must be pass, fail or inconclusive');
  });
  return [...new Set(bad)];
}

function write(packet, obj, briefText, briefName) {
  if (!/^[A-Z]\d[\w-]*$/.test(packet)) throw new Error('bad packet id: ' + packet);
  const bad = check(obj);
  if (bad.length) throw new Error(packet + ': the output fails the check:\n  ' + bad.join('\n  '));
  fs.mkdirSync(OUT, { recursive: true });
  fs.mkdirSync(BRIEFS, { recursive: true });
  const json = path.join(OUT, packet + '.json'), brief = path.join(BRIEFS, (briefName || packet) + '.md');
  fs.writeFileSync(json, JSON.stringify(obj, null, 2) + '\n');
  fs.writeFileSync(brief, briefText.replace(/\s*$/, '\n'));
  return { json, brief };
}

function checkAll(dir) {
  dir = dir || OUT;
  const res = {};
  if (!fs.existsSync(dir)) return res;
  for (const f of fs.readdirSync(dir).filter((x) => x.endsWith('.json')).sort()) {
    let obj;
    try { obj = JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8')); } catch (e) { res[f] = ['not valid JSON: ' + e.message]; continue; }
    res[f] = check(obj);
  }
  return res;
}

module.exports = { check, checkAll, write, OUT, BRIEFS };
