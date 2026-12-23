// The invented parks, as drawn: the plain draft, then its fixes. `node parks.js` writes shapes.json (the data file).
// Points are [degrees from center, feet from home]; walls run straight in space between them, or round when the point ends in 1.
// wall: [[from, to, feet], ...]. Every shape is invented; the reason comes from the city or the building, never the nickname.
'use strict';
const fs = require('fs'), path = require('path'), RAD = Math.PI / 180;
const even = (l, g, c) => [[-45, l], [-25, g, 1], [0, c, 1], [25, g, 1], [45, l, 1]];
const PARKS = {
  MTL: {
    city: 'Montreal', reason: 'an old grain elevator on the harbor stands right behind left field, and nobody may knock it down',
    draft: even(330, 375, 400), draftWall: 8,
    fence: [[-45, 325], [-24, 331], [-22.5, 389], [-8, 408], [8, 399, 1], [25, 361], [45, 320]],
    wall: [[-45, -24, 45], [-24, 8, 9], [8, 45, 7]],
    story: ['The grain elevator can’t move: its concrete face is the left-field wall, 45 ft high.',
      'Past its corner the field runs out into the old rail yard: a deep pocket.',
      'Later: new seats in right bring that fence in, 10 ft at the pole.'],
    yes: null
  },
  ATL: {
    city: 'Atlanta', reason: 'a working rail line cuts straight across center and right field',
    draft: even(330, 378, 400), draftWall: 9,
    fence: [[-45, 342], [-35, 369], [-24, 396], [-6, 405, 1], [31, 371], [45, 324]],
    wall: [[-45, -6, 7], [-6, 31, 15], [31, 45, 5]],
    story: ['The trains can’t move: one long, straight fence from center to right.',
      'Later: the fence by the tracks goes up to 15 ft, to keep balls off the trains.',
      'Later: old seats in left come out, so left-center gets deep.'],
    yes: null
  },
  NM: {
    city: 'New Mexico', reason: 'a flood channel slices off left field, and the thin air keeps the rest big',
    draft: even(338, 384, 406), draftWall: 8,
    fence: [[-45, 332], [-13, 390], [2, 406, 1], [14, 414], [27, 394], [45, 342]],
    wall: [[-45, -13, 14], [-13, 45, 5]],
    story: ['The thin air carries the ball, so the plain field starts a little bigger.',
      'The flood channel can’t move: it slices off left field at a slant.',
      'Later: that wall goes up to 14 ft, and right-center is pushed out to 414 to make up for it, behind a low 5 ft fence.'],
    yes: null
  }
};
// Straight walls and smooth curves both become a point every 3 degrees or so: the game joins points evenly by angle.
function sample(pts) {
  const out = [[pts[0][0], pts[0][1]]], N = pts.length;
  const sl = (i) => (pts[i][1] - pts[i - 1][1]) / (pts[i][0] - pts[i - 1][0]);
  // The curve's slope at a point: shared where two round pieces meet, bowed at a loose end.
  const both = (i) => i > 0 && i < N - 1 && pts[i][2] && pts[i + 1][2];
  const mid = (i) => { const h = pts[i][0] - pts[i - 1][0], k = pts[i + 1][0] - pts[i][0]; return (sl(i) * k + sl(i + 1) * h) / (h + k); };
  for (let i = 1; i < N; i++) {
    const [a, r] = pts[i - 1], [b, s, round] = pts[i], w = b - a, n = Math.max(1, Math.round(w / 3));
    let m0, m1;
    if (round) {
      m0 = both(i - 1) ? mid(i - 1) : null; m1 = both(i) ? mid(i) : null;
      if (m0 === null && m1 === null) { m0 = sl(i) + 0.012 * w * 1.5; m1 = sl(i) - 0.012 * w * 1.5; }
      else if (m0 === null) m0 = 2 * sl(i) - m1;
      else if (m1 === null) m1 = 2 * sl(i) - m0;
    }
    for (let k = 1; k < n; k++) {
      const u = k / n, t = a + w * u;
      const v = round ? r * (1 + 2 * u) * (1 - u) * (1 - u) + m0 * w * u * (1 - u) * (1 - u) + s * u * u * (3 - 2 * u) + m1 * w * u * u * (u - 1)
        : r * s * Math.sin(w * RAD) / (r * Math.sin((t - a) * RAD) + s * Math.sin((b - t) * RAD));
      out.push([Math.round(t * 10) / 10, Math.round(v)]);
    }
    out.push([b, s]);
  }
  return out;
}
function walls(w) {
  if (typeof w === 'number') return w;
  const out = [];
  w.forEach(([a, b, h], i) => { out.push([i ? a + 0.5 : a, h]); out.push([i < w.length - 1 ? b - 0.5 : b, h]); });
  return out;
}
function shapes() {
  const o = {};
  for (const id in PARKS) { const p = PARKS[id]; o[id] = { fence: sample(p.fence), wall: walls(p.wall), reason: p.reason, yes: p.yes }; }
  return o;
}
module.exports = { PARKS, sample, walls, shapes };
if (require.main === module) {
  const s = shapes();
  fs.writeFileSync(path.join(__dirname, 'shapes.json'), '{ "note": "spray in degrees from center (-45 is the left-field line), feet; yes: the date of the owner\'s yes",\n "parks": {\n' +
    Object.keys(s).map((k) => '  "' + k + '": ' + JSON.stringify(s[k])).join(',\n') + '\n } }\n');
  console.log(Object.keys(s).length + ' parks written');
}
