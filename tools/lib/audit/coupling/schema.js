'use strict';
/* coupling/schema.js: the shared field rules for coupling.json (T2, state.md 334).
 *
 * METHOD (written first, before any entry was compiled):
 *  - One ROW = one lever change measured on one head, and one gated number it
 *    moved: { lever, number, before, after, delta, per_unit, unit_step, ... }.
 *  - `before` and `after` are the number's values at the sweep's base point and
 *    at the point with the lever changed (as the report prints them; means of
 *    seeds where the report prints per-seed values: the seeds are named).
 *  - `delta` = after - before. `per_unit` = delta / (to - from) ONLY when the
 *    lever is one numeric key moved on its own; for combos, switches and
 *    shapes it is null (the row still carries delta). Never extrapolated.
 *  - `head` = the commit the sweep ran on. A row is STALE when js/ at that head
 *    differs from the head the map is read on (git diff --quiet <head> HEAD -- js),
 *    or, when the head isn't in the repo, when the engine checksum differs.
 *    Stale rows are marked, never dropped. Where two sweeps disagree, both stay.
 *  - `report` = the state.md section that prints the numbers; `source` = the
 *    output file or table in that section.
 *  - Nothing here is re-measured. A number a report didn't print is absent.
 *    `approx: true` marks values read from a range or a plot's text.
 */
const REQUIRED = ['lever', 'number', 'sweep', 'report', 'head'];
const NUM = ['before', 'after', 'delta', 'per_unit'];

function validateRow(r, numbers, levers) {
  const errs = [];
  for (const k of REQUIRED) if (r[k] === undefined || r[k] === null || r[k] === '') errs.push('missing ' + k);
  if (r.number && numbers && !numbers[r.number]) errs.push('unknown gated number "' + r.number + '" (add it to gated_numbers first)');
  if (r.lever && levers && !levers[r.lever]) errs.push('unknown lever "' + r.lever + '" (add it to levers first)');
  for (const k of NUM) if (r[k] !== undefined && r[k] !== null && typeof r[k] !== 'number') errs.push(k + ' must be a number or null');
  if (r.report !== undefined && !/^\d+[a-z]?$/.test(String(r.report))) errs.push('report must be a state.md section number like "287"');
  if (r.head !== undefined && !/^[0-9a-f]{7,40}$/.test(String(r.head))) errs.push('head must be a commit hash (7+ hex)');
  if (r.before != null && r.after != null && r.delta != null && Math.abs((r.after - r.before) - r.delta) > 1e-6 + 0.0006 * Math.max(1, Math.abs(r.delta))) errs.push('delta != after - before');
  if (r.per_unit != null && r.from == null) errs.push('per_unit needs `from` and `to` (a single numeric lever)');
  return errs;
}
module.exports = { REQUIRED, validateRow };
