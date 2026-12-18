'use strict';
// R2.3n1: MLB's linear weights per batted-ball type x outcome from runledger.js's JSON (w_mlb of its classes), to value a replayed
// play in ledger units (runs a team-game). bipPerTG = the engine's non-bunt balls in play a team-game (its groups).
const fs = require('fs');
function load(file) {
  const j = JSON.parse(fs.readFileSync(file, 'utf8'));
  const w = {}; for (const c of j.classes) w[c.cls] = c.w_mlb;
  return { w, bipPerTG: j.groups.filter((g) => g.group !== 'no EV/LA').reduce((s, g) => s + g.eng_per_tg, 0) };
}
const OUT = { '1B': '1B', '2B': '2B', '3B': '3B', HR: 'HR', E: 'E', DP: 'DP' };
function of(W, la, code) {
  const bb = la < 10 ? 'GB' : la < 25 ? 'LD' : la <= 50 ? 'FB' : 'PU';
  const k = bb + ' ' + (OUT[code] || 'out');
  return W.w[k] !== undefined ? W.w[k] : W.w[bb + ' out'];
}
module.exports = { load, of };
