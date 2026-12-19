// R2.3j3m (a), MLB side. Method (written before any number was read): the cache's balls in play (type X, not a bunt) 2024-26 with an
// exit speed, a launch angle and hit coordinates; spray sp = atan2(hc_x - 125.42, 198.27 - hc_y) in degrees (minus = left field), the
// GBS factor applied to NEITHER side; pull = sp < -15 for a right-handed batter (stand R), sp > 15 for L; opposite the mirror; center
// |sp| <= 15 (the same rule as run.js). Fair = every ball in play (|sp| <= 45 is kept as run.js's, the rare outside rows dropped).
// Cells as run.js: exit speed 5 mph bins (<60 one bin, 110+ one bin) x launch band (<-10, -10..0, 0..10), grounders only (la < 10);
// counts are of all fair balls in play. Per season too, to show the spread. node mlb.js CACHE -> out/mlb.json
'use strict';
const fs = require('fs'), path = require('path'), C = require('../cache');
const evBin = (ev) => (ev < 60 ? 'u60' : ev >= 110 ? '110+' : Math.floor(ev / 5) * 5 + '');
const laBin = (la) => (la < -10 ? 'a<-10' : la < 0 ? 'b-10..0' : 'c0..10');
const o = { fair: 0, cells: {}, bySeason: {} };
C.each(process.argv[2], (r) => {
  if (r.type !== 'X' || r.bunt || r.launch_speed === null || r.launch_angle === null || r.hc_x === null || r.hc_y === null) return;
  const sp = Math.atan2(r.hc_x - 125.42, 198.27 - r.hc_y) * 180 / Math.PI;
  if (Math.abs(sp) > 45) return;
  const yr = String(r.game_date).slice(0, 4), S = o.bySeason[yr] = o.bySeason[yr] || { fair: 0, band7090: 0 };
  o.fair++; S.fair++;
  if (r.launch_angle >= 10) return;
  const s = r.stand === 'L' ? -sp : sp, d = s < -15 ? 'pull' : s > 15 ? 'opp' : 'ctr';
  const k = evBin(r.launch_speed) + '|' + laBin(r.launch_angle) + '|' + d;
  o.cells[k] = (o.cells[k] || 0) + 1;
  if (r.launch_speed >= 70 && r.launch_speed < 90) S.band7090++;
}, { cols: ['type', 'bunt', 'stand', 'game_date', 'launch_speed', 'launch_angle', 'hc_x', 'hc_y'] }).then(() => {
  fs.mkdirSync(path.join(__dirname, 'out'), { recursive: true });
  fs.writeFileSync(path.join(__dirname, 'out/mlb.json'), JSON.stringify(o));
  console.log('mlb fair balls', o.fair);
});
