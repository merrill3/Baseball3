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
    yes: '2026-12-23'
  },
  ATL: {
    city: 'Atlanta', reason: 'a working rail line cuts straight across center and right field',
    draft: even(330, 378, 400), draftWall: 9,
    fence: [[-45, 342], [-35, 369], [-24, 396], [-6, 405, 1], [31, 371], [45, 324]],
    wall: [[-45, -6, 7], [-6, 31, 15], [31, 45, 5]],
    story: ['The trains can’t move: one long, straight fence from center to right.',
      'Later: the fence by the tracks goes up to 15 ft, to keep balls off the trains.',
      'Later: old seats in left come out, so left-center gets deep.'],
    yes: '2026-12-23'
  },
  NM: {
    city: 'New Mexico', reason: 'a flood channel slices off left field, and the thin air keeps the rest big',
    draft: even(338, 384, 406), draftWall: 8,
    fence: [[-45, 332], [-13, 390], [2, 406, 1], [14, 414], [27, 394], [45, 342]],
    wall: [[-45, -13, 14], [-13, 45, 5]],
    story: ['The thin air carries the ball, so the plain field starts a little bigger.',
      'The flood channel can’t move: it slices off left field at a slant.',
      'Later: that wall goes up to 14 ft, and right-center is pushed out to 414 to make up for it, behind a low 5 ft fence.'],
    yes: '2026-12-23'
  },
  NYB: { city: 'New York (tight block)', around: [['street', 15, 45]],
    ideas: ['The block ends at an avenue, so right field stops short.', 'A subway vent tower in left.', 'A fire station that needs its driveway.'], built: 1,
    reason: 'the city block ends at an avenue, so right field stops short', draft: even(334, 370, 402), draftWall: 8,
    fence: [[-45, 336], [-25, 374, 1], [2, 404, 1], [17, 378], [45, 305]], wall: [[-45, 17, 8], [17, 45, 26]],
    story: ['The avenue can’t move: one straight, short right field.', 'Later: that wall goes up to 26 ft to save windshields.'] },
  NYC: { city: 'New York (bridge)', around: [['block', -30, -17]],
    ideas: ['A bus depot under the outfield.', 'A bridge’s stone anchor sticks into left-center.', 'A tower next door that shades right field.'], built: 2,
    reason: 'the stone anchor of a big bridge sticks into left-center', draft: even(328, 368, 401), draftWall: 8,
    fence: [[-45, 326], [-31, 362], [-30, 346], [-17, 360], [-16, 384], [2, 402, 1], [25, 364, 1], [45, 318, 1]], wall: [[-45, -30, 8], [-30, -16.5, 32], [-16.5, 45, 8]],
    story: ['The bridge can’t move: the fence bends in around 32 ft of stone.', 'Later: extra rows in right bring the pole in to 318.'] },
  ORL: { city: 'Orlando', around: [['water', 8, 45]],
    ideas: ['A lake’s shore curves in behind right.', 'A sinkhole, filled in, that nobody will build on.', 'An old citrus packing shed in left.'], built: 1,
    reason: 'a lake’s shore curves in behind right field', draft: even(331, 369, 402), draftWall: 8,
    fence: [[-45, 332], [-25, 373, 1], [0, 403, 1], [20, 380, 1], [33, 342, 1], [45, 312, 1]], wall: [[-45, 8, 8], [8, 45, 5]],
    story: ['The lake can’t move: right field follows the shore.', 'Later: the wall there drops to 5 ft, so everyone sees the water.'] },
  PHI: { city: 'Philadelphia', around: [['rail', -15, 14]],
    ideas: ['Row houses on a slanted street in right.', 'A creek buried under left.', 'A streetcar loop bites into center.'], built: 3,
    reason: 'a streetcar loop bites into center field', draft: even(330, 368, 401), draftWall: 10,
    fence: [[-45, 331], [-28, 368, 1], [-16, 394, 1], [0, 389], [15, 386], [27, 362, 1], [45, 328, 1]], wall: [[-45, 45, 10]],
    story: ['The streetcars still turn there: center is shallow, at 389.', 'The gaps stay nearly as deep as center.'] },
  NSH: { city: 'Nashville', around: [['trees', -45, 45]],
    ideas: ['Old fairgrounds: plenty of room on every side.', 'A record-pressing plant in right.', 'A river bluff behind center.'], built: 1,
    reason: 'built on the old fairgrounds, with room on every side', draft: even(330, 369, 402), draftWall: 8,
    fence: [[-45, 331], [-25, 370, 1], [0, 402, 1], [25, 368, 1], [45, 328, 1]], wall: [[-45, 45, 8]],
    story: ['Nothing pushed back, so it stayed nearly even.', 'Later: only a row of seats at the right pole.'] },
  CHE: { city: 'Chicago (tracks)', around: [['rail', 29, 45]],
    ideas: ['The elevated tracks bend around right-center.', 'An alley that must stay open in left.', 'A water main under center.'], built: 1,
    reason: 'the elevated tracks bend, leaving a deep pocket beside a short right field', draft: even(334, 367, 400), draftWall: 10,
    fence: [[-45, 338], [-25, 369, 1], [0, 399, 1], [11, 397], [13, 413], [25, 404], [29, 363], [45, 316]], wall: [[-45, 28, 10], [28, 45, 17]],
    story: ['The tracks can’t move: right field is short.', 'Where they bend away, the field fills the gap: a pocket out to 413.', 'Later: a 17 ft wall under the trains.'] },
  DET: { city: 'Detroit', around: [['block', 10, 30]],
    ideas: ['A riverside road behind left.', 'The foundry’s brick wall was kept in right-center.', 'A rail spur in center.'], built: 2,
    reason: 'the old foundry’s brick wall was kept, in right-center', draft: even(334, 372, 406), draftWall: 7,
    fence: [[-45, 344], [-25, 379, 1], [0, 408, 1], [10, 400, 1], [30, 353], [45, 333]], wall: [[-45, 10, 7], [10, 30, 21], [30, 45, 7]],
    story: ['The brick wall stays: straight, close and 21 ft high.', 'Later: the left side is pushed back to even things out.'] },
  IND: { city: 'Indianapolis', around: [['street', -45, 45]],
    ideas: ['Built inside an old oval running track.', 'A canal behind right.', 'A hospital helicopter path over left.'], built: 1,
    reason: 'built inside an old oval track, so the fence follows the oval', draft: even(328, 370, 400), draftWall: 9,
    fence: [[-45, 326], [-25, 378, 1], [0, 397, 1], [25, 377, 1], [45, 325, 1]], wall: [[-45, 45, 9]],
    story: ['The oval gives it wide, deep gaps and short poles.', 'The same on both sides, because an oval is.'] },
  MI: { city: 'Michigan', around: [['trees', -45, -6]],
    ideas: ['A furniture mill’s wall in right.', 'A frost pond in center.', 'The orchard next door sold only one side.'], built: 3,
    reason: 'the orchard behind left would not sell; the one behind right did', draft: even(330, 366, 400), draftWall: 6,
    fence: [[-45, 324], [-25, 360, 1], [0, 399, 1], [25, 383, 1], [45, 350, 1]], wall: [[-45, 45, 6]],
    story: ['The trees behind left stay, so left is close.', 'Later: the land behind right is bought, and right grows by 20 ft.'] },
  WI: { city: 'Wisconsin', around: [],
    ideas: ['The sliding roof runs on two equal rails.', 'A creamery’s cold store in left.', 'A freight dock in right.'], built: 1,
    reason: 'the sliding roof runs on two equal rails, so the field had to be even', draft: even(336, 369, 400), draftWall: 8,
    fence: [[-45, 336], [-25, 369, 1], [0, 400, 1], [25, 367, 1], [45, 334, 1]], wall: [[-45, 45, 8]],
    story: ['The roof sets the size: nobody can move a side.', 'Later: just 2 ft of padding on the right.'] },
  LA4: { city: 'Los Angeles (ramp)', around: [['street', -38, -4]],
    ideas: ['Oil wells still pumping in right.', 'Left field sits inside the loop of a freeway ramp.', 'A concrete river behind center.'], built: 2,
    reason: 'left field sits inside the loop of a freeway ramp', draft: even(330, 369, 400), draftWall: 8,
    fence: [[-45, 326], [-36, 369, 1], [-25, 401, 1], [-14, 406, 1], [-4, 394, 1], [8, 398, 1], [25, 368, 1], [45, 331, 1]], wall: [[-45, -4, 14], [-4, 45, 7]],
    story: ['The ramp can’t move, so the field grew into its loop: a big, round, deep left side.', 'Later: a 14 ft wall there, to keep balls off the road.'] },
  SF: { city: 'San Francisco', around: [['street', -45, -12]],
    ideas: ['A steep street climbs behind left.', 'A fog-horn station in right.', 'A sea wall in center.'], built: 1,
    reason: 'a steep street climbs behind left, so the wall goes up in steps', draft: even(329, 368, 400), draftWall: 8,
    fence: [[-45, 316], [-28, 354], [-10, 393], [5, 400, 1], [25, 371, 1], [45, 336, 1]], wall: [[-45, -34, 24], [-34, -23, 19], [-23, -12, 14], [-12, 45, 8]],
    story: ['The street can’t move: left is close.', 'The wall steps up with the hill: 14, 19, then 24 ft.', 'Later: right is moved back to 336.'] },
  PHX: { city: 'Phoenix', around: [['seats', -45, -9]],
    ideas: ['A cooling plant behind right.', 'A canal behind center.', 'A shaded stand, built into left field.'], built: 3,
    reason: 'fans wanted shade, so a covered stand was built into left field', draft: even(336, 376, 407), draftWall: 6,
    fence: [[-45, 322], [-25, 357], [-9, 387], [-8, 404], [10, 406, 1], [25, 384, 1], [45, 342, 1]], wall: [[-45, -8.5, 10], [-8.5, 45, 6]],
    story: ['It started big and even.', 'Later: the shaded stand brings left in by about 15 ft.', 'It ends in a step near center.'] },
  SEA: { city: 'Seattle', around: [['trees', -45, 45]],
    ideas: ['The whole fence was moved in, for the heavy air.', 'A ferry road behind right.', 'A roof leg in left.'], built: 1,
    reason: 'fly balls died in the cool, damp air, so the whole fence was moved in', draft: even(334, 374, 407), draftWall: 12,
    fence: [[-45, 328], [-25, 362, 1], [0, 395, 1], [25, 361, 1], [45, 325, 1]], wall: [[-45, 45, 8]],
    story: ['It started deep, with a 12 ft wall.', 'Later: the whole fence comes in about 10 ft and drops to 8.'] },
  TOR: { city: 'Toronto', around: [['bank', -45, 45]],
    ideas: ['Two sides of a ravine meet in center.', 'A streetcar barn in left.', 'A tower’s base in right.'], built: 1,
    reason: 'two sides of a ravine meet in center: a triangle', draft: even(330, 368, 401), draftWall: 12,
    fence: [[-45, 340], [0, 440], [45, 340]], wall: [[-45, 45, 12]],
    story: ['The ravine can’t move: two straight walls meet in a deep point.', 'Center is 440, the gaps are short.'] },
  BOS: { city: 'Boston', around: [['street', -45, 45]],
    ideas: ['A brick kiln in right-center.', 'A crooked old lane runs behind the whole outfield.', 'A graveyard in center.'], built: 2,
    reason: 'a crooked old lane runs behind the whole outfield', draft: even(328, 367, 400), draftWall: 9,
    fence: [[-45, 339], [-34, 362], [-27, 363], [-16, 391], [-4, 395], [6, 410], [18, 384], [26, 378], [36, 338], [45, 311]], wall: [[-45, -27, 9], [-27, 18, 6], [18, 45, 13]],
    story: ['The lane can’t move, so no two parts of the fence line up.', 'Later: 13 ft of brick in right, in front of the houses.'] },
  VA: { city: 'Virginia', around: [['seats', 12, 45]],
    ideas: ['A tobacco barn in left.', 'A battlefield marker in center.', 'Football’s old stand was left behind in right.'], built: 3,
    reason: 'the field was shared with football, and its stand was left behind in right', draft: even(340, 376, 404), draftWall: 8,
    fence: [[-45, 349], [-25, 384, 1], [-5, 404, 1], [12, 389], [30, 350], [45, 330]], wall: [[-45, 12, 7], [12, 45, 10]],
    story: ['The football stand stays: a straight, close right field.', 'Left keeps its old size, 349 at the pole.'] },
  PA: { city: 'Pennsylvania', around: [['bank', -14, 8]],
    ideas: ['Center field runs up a hillside.', 'A steel mill’s crane rail in left.', 'A river lock in right.'], built: 1,
    reason: 'built into a hillside: center field is a notch that runs up the slope', draft: even(330, 368, 400), draftWall: 8,
    fence: [[-45, 326], [-25, 372, 1], [-15, 389, 1], [-13, 421], [-3, 434], [7, 425], [9, 393], [25, 366, 1], [45, 322, 1]], wall: [[-45, -14, 10], [-14, 8, 6], [8, 45, 10]],
    story: ['Digging out the hill cost too much, so they mowed it: center climbs to 434.', 'Walls on both sides of the notch. The slope is in play.'] },
  CHD: { city: 'Chicago (lake wind)', around: [['block', -45, 45]],
    ideas: ['A bakery’s chimney in left.', 'The lake wind blows in, so the gaps were pulled in.', 'A parking deck in right.'], built: 2,
    reason: 'the lake wind blows in, so the gaps were pulled in close', draft: even(340, 374, 402), draftWall: 8,
    fence: [[-45, 340], [-25, 359, 1], [0, 397, 1], [25, 360, 1], [45, 338, 1]], wall: [[-45, 45, 12]],
    story: ['Hitters lost too many fly balls to the wind.', 'Later: both gaps come in 15 ft.', 'Later: too many homers on calm days, so the wall goes up to 12.'] },
  AUS: { city: 'Austin', around: [['bridge', 33, 45]],
    ideas: ['A limestone cliff in left.', 'A spring-fed pool in center.', 'A bridge full of bats crosses the right corner.'], built: 3,
    reason: 'a bridge full of bats crosses the right-field corner', draft: even(332, 368, 402), draftWall: 8,
    fence: [[-45, 335], [-25, 370, 1], [0, 403, 1], [22, 378, 1], [34, 350], [45, 309]], wall: [[-45, 34, 8], [34, 45, 20]],
    story: ['The bridge can’t move: the right corner is cut off.', 'Later: a 20 ft screen, so balls don’t bother the bats.'] },
  OH: { city: 'Ohio', around: [['bridge', 13, 28]],
    ideas: ['A fairground gate in left.', 'An old wooden coaster leans over right-center.', 'A corn silo in center.'], built: 2,
    reason: 'an old wooden coaster leans over right-center', draft: even(332, 369, 401), draftWall: 8,
    fence: [[-45, 333], [-25, 374, 1], [0, 402, 1], [12, 395, 1], [13, 379], [28, 352], [29, 364], [45, 330]], wall: [[-45, 12.5, 8], [12.5, 28.5, 20], [28.5, 45, 8]],
    story: ['The coaster still runs: the fence bends in around it.', 'Later: 20 ft of netting there, for the riders.'] },
  OKC: { city: 'Oklahoma City', around: [['trees', -45, -30]],
    ideas: ['A grain rail spur in right.', 'An oil pump in center.', 'A storm took the left bleachers.'], built: 3,
    reason: 'a storm took the left bleachers, and they were never rebuilt', draft: even(329, 368, 402), draftWall: 9,
    fence: [[-45, 353], [-30, 385], [-29, 364], [-14, 392, 1], [2, 402, 1], [25, 367, 1], [45, 328, 1]], wall: [[-45, -29.5, 5], [-29.5, 45, 9]],
    story: ['It was even until the storm.', 'Later: grass where the seats were, so the left corner is 353.'] },
  DAK: { city: 'Dakota', around: [['trees', -45, 45]],
    ideas: ['Open prairie: the biggest outfield of all.', 'A grain bin in left.', 'A snow fence in right.'], built: 1,
    reason: 'open prairie on every side: the biggest outfield of all', draft: even(332, 372, 404), draftWall: 6,
    fence: [[-45, 337], [-25, 386, 1], [0, 413, 1], [25, 386, 1], [45, 339, 1]], wall: [[-45, 45, 5]],
    story: ['Land was cheap, so they kept going.', 'A low 5 ft fence: the triples park.'] },
  LAT: { city: 'Los Angeles (sunset)', around: [['screen', -11, 11]],
    ideas: ['The sun sets behind center, so a big screen blocks it.', 'A hillside that slides in right.', 'A film studio’s back wall in left.'], built: 1,
    reason: 'the sun sets behind center, so a big screen blocks it', draft: even(328, 366, 397), draftWall: 6,
    fence: [[-45, 328], [-25, 366, 1], [-11, 390, 1], [11, 390], [25, 364, 1], [45, 325, 1]], wall: [[-45, -11, 6], [-11, 11, 30], [11, 45, 6]],
    story: ['Batters couldn’t see the pitch at sunset.', 'Later: a straight 30 ft screen across center.', 'The rest stays low and nearly even.'] },
  SD: { city: 'San Diego', around: [['water', 2, 45]],
    ideas: ['A navy fence in left.', 'Right field sits on the corner of a square pier.', 'A kelp-drying shed in center.'], built: 2,
    reason: 'right field sits on the corner of a square old pier', draft: even(332, 369, 397), draftWall: 6,
    fence: [[-45, 336], [-25, 371, 1], [2, 391, 1], [22, 407], [45, 318]], wall: [[-45, 2, 8], [2, 45, 6]],
    story: ['The pier’s corner is the field’s corner: 407 in right-center.', 'Then it runs straight back to a short pole.'] },
  SLC: { city: 'Salt Lake', around: [['street', -45, 45]],
    ideas: ['It fills one of the city’s huge square blocks, corner to corner.', 'A snow-melt ditch in left.', 'A quarry wall in center.'], built: 1,
    reason: 'it fills one of the city’s huge square blocks, so the outfield is a box', draft: even(340, 378, 408), draftWall: 8,
    fence: [[-45, 346], [-20, 415], [16, 406], [45, 336]], wall: [[-45, -20, 8], [-20, 16, 11], [16, 45, 8]],
    story: ['Three straight streets make three straight fences.', 'The gaps run into deep corners, and center is only 390.'] },
  LV: { city: 'Las Vegas', around: [['block', 20, 45]],
    ideas: ['A hotel’s laundry in left.', 'A flood basin in center.', 'A leftover wedge of land, narrow toward right.'], built: 3,
    reason: 'the last cheap lot was a wedge, narrow toward right', draft: even(332, 369, 400), draftWall: 8,
    fence: [[-45, 352], [-31, 377, 1], [-15, 395, 1], [0, 392, 1], [15, 375, 1], [30, 338, 1], [45, 304, 1]], wall: [[-45, 20, 6], [20, 45, 28]],
    story: ['The lot narrows: 352 at the left pole, 304 at the right.', 'A parking deck is the right wall: 28 ft of it.'] }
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
const REDRAWN = ['SLC', 'LA4']; // new versions the owner has not seen yet
const YES = '2026-12-23'; // the owner: "Yup, redraw those two and keep the rest"
function shapes() {
  const o = {};
  for (const id in PARKS) { const p = PARKS[id]; o[id] = { fence: sample(p.fence), wall: walls(p.wall), reason: p.reason, yes: p.yes || (REDRAWN.includes(id) ? null : YES) }; }
  return o;
}
module.exports = { PARKS, sample, walls, shapes };
if (require.main === module) {
  const s = shapes();
  fs.writeFileSync(path.join(__dirname, 'shapes.json'), '{ "note": "spray in degrees from center (-45 is the left-field line), feet; yes: the date of the owner\'s yes",\n "parks": {\n' +
    Object.keys(s).map((k) => '  "' + k + '": ' + JSON.stringify(s[k])).join(',\n') + '\n } }\n');
  console.log(Object.keys(s).length + ' parks written');
}
