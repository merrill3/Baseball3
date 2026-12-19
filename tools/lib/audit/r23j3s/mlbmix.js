// R2.3j3s: MLB's grounder mix beside mix.js's (cache v2, 2024-26): balls in play (bunts out) with an exit speed and launch angle;
// grounders (under 10 degrees) as a share of them, their mean exit speed, and by band.  node mlbmix.js CACHE
'use strict';
const C = require('../cache');
const c = { n: 0, gb: 0, ev: 0, u70: 0, m: 0, h: 0 };
C.each(process.argv[2], (r) => {
  if (r.type !== 'X' || r.bunt || r.launch_speed === null || r.launch_angle === null) return;
  c.n++; if (r.launch_angle >= 10) return;
  c.gb++; c.ev += r.launch_speed; if (r.launch_speed < 70) c.u70++; else if (r.launch_speed < 90) c.m++; else c.h++;
}, { cols: ['type', 'bunt', 'launch_speed', 'launch_angle'] }).then(() => console.log('mlb ' + JSON.stringify({ bip: c.n, gbShare: c.gb / c.n, gbEv: c.ev / c.gb, gbUnder70: c.u70 / c.n, gb70to90: c.m / c.n, gb90up: c.h / c.n })));
