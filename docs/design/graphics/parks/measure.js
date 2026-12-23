// How varied are the parks? MLB's 30 beside ours. Card 8, step 2.
//   node docs/design/graphics/parks/measure.js [--cache=DIR]        prints the table, writes spread.json (totals only)
// Sources (fetched when run; no real park is named or stored here):
//   A. Baseball Savant, Statcast park factors, "dimensions" view, 2026: distance and wall height at the two lines, the two
//      gaps and center, plus each park's highest wall point.
//   B. GeomMLBStadiums (B. Dilday, GitHub), mlb_stadia_paths.csv: every park's outline in MLB's hit-chart coordinates, traced
//      about 2018, so a few parks have been rebuilt since. Used only for shape: left against right all the way round, and bends.
// B is put in feet by fitting it to A: home at (125.2, 205), 2.38 ft a unit (typical miss at the lines and center: 2 ft).
// A's "gap" falls where B says 18 degrees from center (the same fit), so ours are read at 18 too.
'use strict';
const fs = require('fs'), os = require('os'), path = require('path');
const { execFileSync } = require('child_process');
const root = path.resolve(__dirname, '../../../..');
const HX = 125.2, HY = 205, K = 2.38, GAP = 18, RAD = Math.PI / 180;
const SAVANT = 'https://baseballsavant.mlb.com/leaderboard/statcast-park-factors?type=dimensions&year=2026';
const PATHS = 'https://raw.githubusercontent.com/bdilday/GeomMLBStadiums/master/inst/extdata/mlb_stadia_paths.csv';

function get(url, name) {
  const arg = process.argv.find((s) => s.startsWith('--cache=')), dir = arg ? arg.slice(8) : path.join(os.tmpdir(), 'parks-cache');
  fs.mkdirSync(dir, { recursive: true });
  const f = path.join(dir, name);
  if (!fs.existsSync(f)) execFileSync('curl', ['-fsSL', '-m', '40', '-o', f, url]);
  return fs.readFileSync(f, 'utf8');
}
function lerp(pts, x) {
  if (typeof pts === 'number') return pts;
  if (x <= pts[0][0]) return pts[0][1];
  for (let i = 1; i < pts.length; i++) if (x <= pts[i][0]) {
    const a = pts[i - 1], b = pts[i];
    return b[0] === a[0] ? b[1] : a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]);
  }
  return pts[pts.length - 1][1];
}
// The distance along a ray to a closed outline.
function ray(p, a) {
  const dx = Math.sin(a * RAD), dy = -Math.cos(a * RAD);
  let best = 0;
  for (let i = 0; i < p.length; i++) {
    const [x1, y1] = p[i], [x2, y2] = p[(i + 1) % p.length], ex = x2 - x1, ey = y2 - y1, D = ex * dy - ey * dx;
    if (Math.abs(D) < 1e-9) continue;
    const s = ((HX - x1) * dy - (HY - y1) * dx) / D;
    if (s < 0 || s > 1) continue;
    best = Math.max(best, (x1 + s * ex - HX) * dx + (y1 + s * ey - HY) * dy);
  }
  return best * K;
}
// Bends: the fence walked at every degree, simplified to straight pieces (4 ft tolerance); a bend turns 20 degrees or more.
function bends(at) {
  const p = [];
  for (let a = -43; a <= 43; a++) { const r = at(a); p.push([r * Math.sin(a * RAD), r * Math.cos(a * RAD)]); }
  const keep = [0, p.length - 1];
  (function cut(i, j) {
    let m = 0, k = -1; const L = Math.hypot(p[j][0] - p[i][0], p[j][1] - p[i][1]);
    for (let q = i + 1; q < j; q++) {
      const d = Math.abs((p[j][0] - p[i][0]) * (p[i][1] - p[q][1]) - (p[i][0] - p[q][0]) * (p[j][1] - p[i][1])) / L;
      if (d > m) { m = d; k = q; }
    }
    if (m > 4) { keep.push(k); cut(i, k); cut(k, j); }
  })(0, p.length - 1);
  keep.sort((x, y) => x - y);
  const turns = [];
  for (let i = 1; i < keep.length - 1; i++) {
    const [a, b, c] = [p[keep[i - 1]], p[keep[i]], p[keep[i + 1]]];
    let t = (Math.atan2(c[1] - b[1], c[0] - b[0]) - Math.atan2(b[1] - a[1], b[0] - a[0])) / RAD;
    t = Math.abs(((t + 540) % 360) - 180);
    if (t >= 20) turns.push(t);
  }
  return turns;
}
function mlb() {
  const h = get(SAVANT, 'dim.html'), i = h.indexOf('var data = ') + 11;
  const all = JSON.parse(h.slice(i, h.indexOf('];', i) + 1)).filter((r) => r.name_display_club);
  const five = all.map((r) => ({
    d: ['lf_line', 'lf_gap', 'cf', 'rf_gap', 'rf_line'].map((k) => r['distance_' + k]),
    w: ['lf_line', 'lf_gap', 'cf', 'rf_gap', 'rf_line'].map((k) => r['height_' + k]), top: r.height_highest
  }));
  const by = {};
  get(PATHS, 'paths.csv').split('\n').slice(1).forEach((l) => {
    const c = l.replace(/"/g, '').trim().split(',');
    if (c[3] === 'outfield_outer' && c[0] !== 'generic') (by[c[0]] = by[c[0]] || []).push([+c[1], +c[2]]);
  });
  return { five: five, rays: Object.values(by).map((p) => (a) => ray(p, a)) };
}
function ours(parks) {
  const at = [-45, -GAP, 0, GAP, 45];
  return {
    five: parks.map((p) => {
      let top = 0; for (let a = -45; a <= 45; a++) top = Math.max(top, lerp(p.wall, a));
      return { d: at.map((a) => lerp(p.fence, a)), w: at.map((a) => lerp(p.wall, a)), top: top };
    }),
    rays: parks.map((p) => (a) => lerp(p.fence, a))
  };
}
const mean = (v) => v.reduce((a, b) => a + b, 0) / v.length;
const sd = (v) => { const m = mean(v); return Math.sqrt(mean(v.map((x) => (x - m) * (x - m)))); };
const med = (v) => { v = v.slice().sort((a, b) => a - b); return (v[(v.length - 1) >> 1] + v[v.length >> 1]) / 2; };
function spread(s) {
  const o = { parks: s.five.length };
  ['left line', 'left gap', 'center', 'right gap', 'right line'].forEach((n, i) => {
    const v = s.five.map((f) => f.d[i]);
    o[n] = [Math.min(...v), mean(v), Math.max(...v), sd(v)].map(Math.round);
  });
  const L = s.five.map((f) => Math.abs(f.d[0] - f.d[4])), G = s.five.map((f) => Math.abs(f.d[1] - f.d[3]));
  o['lines, left vs right (typical, most)'] = [med(L), Math.max(...L)].map(Math.round);
  o['gaps, left vs right (typical, most)'] = [med(G), Math.max(...G)].map(Math.round);
  // At 43, not 45: the outlines turn into foul ground right at the pole.
  const U = s.rays.map((r) => { let m = 0; for (const a of [5, 10, 15, 20, 25, 30, 35, 40, 43]) m = Math.max(m, Math.abs(r(-a) - r(a))); return m; });
  o['most uneven spot in a park (typical, most)'] = [med(U), Math.max(...U)].map(Math.round);
  o['parks even within 6 ft all round'] = U.filter((x) => x <= 6).length;
  o['parks 20+ ft uneven somewhere'] = U.filter((x) => x >= 20).length;
  const hi = s.five.map((f) => f.top), lo = s.five.map((f) => Math.min(...f.w)), all = [].concat(...s.five.map((f) => f.w));
  o['wall height at the 5 points (low, typical, high)'] = [Math.min(...all), med(all), Math.max(...all)].map((x) => Math.round(x * 10) / 10);
  o['parks with one wall height (within 2 ft)'] = hi.filter((x, i) => x - lo[i] <= 2).length;
  o['parks with a wall 12+ ft somewhere'] = hi.filter((x) => x >= 12).length;
  o['parks with a wall 20+ ft somewhere'] = hi.filter((x) => x >= 20).length;
  const T = s.rays.map(bends);
  o['bends of 20+ degrees a park (typical, most)'] = [med(T.map((t) => t.length)), Math.max(...T.map((t) => t.length))];
  o['parks with a sharp corner (45+ degrees)'] = T.filter((t) => t.some((x) => x >= 45)).length;
  return o;
}
module.exports = { spread, ours, mlb, lerp };
if (require.main === module) {
  require(path.join(root, 'js/core/teams.js'));
  const cols = { MLB: spread(mlb()), 'ours now': spread(ours(globalThis.B3.teams.list.map((t) => t.park))) };
  const f = path.join(__dirname, 'shapes.json');
  if (fs.existsSync(f)) {
    const v = Object.values(JSON.parse(fs.readFileSync(f, 'utf8')).parks);
    if (v.length === 30) cols['ours new'] = spread(ours(v));
  }
  // Never a copy: how close each new park comes to the nearest real one, or its mirror (average gap, ft, every 3 degrees).
  if (fs.existsSync(f)) {
    const R = mlb().rays, P = JSON.parse(fs.readFileSync(f, 'utf8')).parks;
    for (const id in P) {
      let best = 1e9;
      for (const r of R) for (const s of [1, -1]) { let t = 0, n = 0; for (let a = -42; a <= 42; a += 3) { t += Math.abs(r(s * a) - lerp(P[id].fence, a)); n++; } best = Math.min(best, t / n); }
      console.log(id.padEnd(5) + 'nearest real park: ' + best.toFixed(1) + ' ft away on average');
    }
  }
  const names = Object.keys(cols);
  console.log(''.padEnd(52) + names.map((n) => n.padEnd(24)).join('') + '\n(distances: least, average, most, spread as SD; ft)');
  for (const k of Object.keys(cols.MLB)) console.log(k.padEnd(52) + names.map((n) => [].concat(cols[n][k]).join(' / ').padEnd(24)).join(''));
  fs.writeFileSync(path.join(__dirname, 'spread.json'), JSON.stringify(cols, null, 1) + '\n');
}
