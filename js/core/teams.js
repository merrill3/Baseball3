// The league's 30 teams (M2 step 2.1b, Session 31; DESIGN.md section 6): leagues, divisions, names, codes, colors,
// home cities, market sizes, natural rivals and ballparks. Data only. Logic file: no DOM.
//
// The league, the cities, the staying nicknames, the rivals, the five odd parks and altitude by elevation are the
// owner's choices (Session 31); the new nicknames, codes, colors and home cities were Claude's drafts, confirmed in the
// owner's summary. Park names and the sizes of the other 25 parks are Claude's defaults (DESIGN.md section 6).
//
//   B3.teams.LEAGUES                 [{ id, name, divisions: [{ id, name, teams: [ids] }] }]
//   B3.teams.list                    every team: { id, city, name, full, league, division, colors, home, metro,
//                                    rival, park }
//   B3.teams.byId(id)                one team
//   B3.teams.park(id)                its park: { name, fence: [[spray, ft], ...], wall: ft or [[spray, ft], ...],
//                                    elevation (ft), odd (its shape, for the odd five) }
// Spray is degrees from center field, plus toward right field (B3.data's convention): -45 is the left-field line.
// metro: the home city's metro population in millions (about 2023; census areas for Montreal and Toronto); the two
// teams in New York, Chicago and Los Angeles share theirs (used from M7, budgets).
//   t.geo                            the home city: { lat (degrees north), lon (degrees east, so negative in North America),
//                                    utc (the standard time's offset in hours), dst (false where clocks never change: Phoenix) }
//                                    (M3 step 3.1 task 5, Session 46: for the Home styles' skies and first pitches)
//   t.scene                          the skyline style's ingredients for the park's scene (docs/look/skyline/notes.md
//                                    decision 44): h the horizon ('towers', 'hills', 'plains', 'desert', 'forest',
//                                    'mountains', 'mesas', 'ridges'), k the towers' height, k2 a second horizon, stand the
//                                    far grandstand ('classic', 'modern', 'open', 'roof', 'bleachers'), trees, fruit, bloom,
//                                    x the landmark-type elements and life, quirk the odd five's shape. Shapes are generated,
//                                    never a real building's likeness.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  // Five points: the left-field line, left-center (25 degrees), center, right-center, the right-field line.
  function five(l, lc, c, rc, r) { return [[-45, l], [-25, lc], [0, c], [25, rc], [45, r]]; }

  // [id, city, nickname, home, metro, elevation, colors, rival, park]
  const ROWS = {
    'United League': {
      East: [
        ['NYB', 'New York', 'Bodegas', 'New York', 19.5, 30, ['#1F6F43', '#D9822B'], 'NYC',
          { name: 'The Corner Lot', odd: 'squeezed into a city block: a short right field behind a very tall wall',
            fence: [[-45, 335], [-25, 382], [0, 405], [20, 375], [30, 330], [45, 305]], wall: [[-45, 8], [10, 8], [20, 26], [45, 26]] }],
        ['ORL', 'Orlando', 'Swans', 'Orlando', 2.8, 100, ['#2E7F86', '#E8752C'], 'LV', { name: 'Lakeshore Park', fence: five(330, 375, 401, 374, 325), wall: 8 }],
        ['ATL', 'Atlanta', 'Peaches', 'Atlanta', 6.3, 1050, ['#F4A261', '#A0442B'], 'VA', { name: 'Red Clay Field', fence: five(330, 378, 400, 377, 330), wall: 9 }],
        ['PHI', 'Philadelphia', 'Jawns', 'Philadelphia', 6.2, 40, ['#8A5A2B', '#D9A520'], 'PA', { name: 'Rowhouse Park', fence: five(328, 372, 398, 372, 328), wall: 8 }],
        ['NSH', 'Nashville', 'Pickers', 'Nashville', 2.1, 550, ['#C1661C', '#2E4A6B'], 'AUS', { name: 'Sunburst Field', fence: five(330, 375, 402, 375, 330), wall: 8 }]
      ],
      Central: [
        ['CHE', 'Chicago', 'Els', 'Chicago', 9.3, 600, ['#9EA3A8', '#1E5C8C'], 'CHD',
          { name: 'Loop Field', odd: 'the elevated tracks cut a notch into right-center: a deep pocket beside a short right-field line',
            fence: [[-45, 335], [-25, 372], [0, 400], [12, 404], [16, 414], [26, 410], [30, 370], [45, 318]], wall: 10 }],
        ['DET', 'Detroit', 'Mittens', 'Detroit', 4.3, 600, ['#5A6470', '#A8322D'], 'TOR', { name: 'Foundry Field', fence: five(330, 376, 401, 376, 330), wall: 8 }],
        ['IND', 'Indianapolis', 'Pit Crew', 'Indianapolis', 2.1, 720, ['#232323', '#E8682A'], 'OKC', { name: 'Pit Lane Park', fence: five(330, 375, 400, 375, 330), wall: 9 }],
        ['MI', 'Michigan', 'Cherries', 'Grand Rapids', 1.1, 610, ['#9E1B32', '#2E5339'], 'OH', { name: 'Blossom Field', fence: five(330, 376, 401, 376, 330), wall: 8 }],
        ['WI', 'Wisconsin', 'Curds', 'Milwaukee', 1.6, 620, ['#E89B2F', '#3D6FA5'], 'DAK', { name: 'Creamery Park', fence: five(327, 372, 400, 372, 327), wall: 8 }]
      ],
      West: [
        ['LA4', 'Los Angeles', '405s', 'Los Angeles', 12.8, 300, ['#006B3F', '#8E4F8C'], 'LAT', { name: 'Cloverleaf Park', fence: five(330, 375, 400, 375, 330), wall: 8 }],
        ['SF', 'San Francisco', 'Sourdoughs', 'San Francisco', 4.6, 50, ['#C0362C', '#B8BEC2'], 'SD', { name: 'Fogline Park', fence: five(330, 376, 400, 374, 325), wall: 9 }],
        ['PHX', 'Phoenix', 'Gilas', 'Phoenix', 5.1, 1090, ['#E07B39', '#231F20'], 'NM', { name: 'Saguaro Field', fence: five(330, 376, 402, 376, 330), wall: 8 }],
        ['SEA', 'Seattle', 'Freeze', 'Seattle', 4.0, 50, ['#5E6A71', '#1D4D3A'], 'SLC', { name: 'Drizzle Field', fence: five(330, 376, 401, 376, 327), wall: 8 }],
        ['MTL', 'Montreal', 'Poutine', 'Montreal', 4.3, 100, ['#1F4E9C', '#7A4A23'], 'BOS', { name: 'Parc du Vieux-Port', fence: five(330, 375, 400, 375, 330), wall: 8 }]
      ]
    },
    'Diamond League': {
      East: [
        ['NYC', 'New York', 'Cabbies', 'New York', 19.5, 30, ['#F2B705', '#2B2B2B'], 'NYB', { name: 'Medallion Park', fence: five(328, 372, 400, 372, 325), wall: 8 }],
        ['TOR', 'Toronto', 'Raccoons', 'Toronto', 6.7, 300, ['#7A7F84', '#2D5F8B'], 'DET',
          { name: 'The Ravine', odd: 'a triangle: straight walls from each foul pole to a deep point in dead center, so the alleys are short',
            // straight lines in space from 340 ft at each pole to 440 ft in center (the distances along each ray)
            fence: [[-45, 340], [-40, 339], [-35, 340], [-30, 343], [-25, 350], [-20, 360], [-15, 373], [-10, 390], [-5, 412], [0, 440], [5, 412], [10, 390], [15, 373], [20, 360], [25, 350], [30, 343], [35, 340], [40, 339], [45, 340]], wall: 12 }],
        ['BOS', 'Boston', 'Wicked', 'Boston', 4.9, 20, ['#8B2F23', '#6F7378'], 'MTL', { name: 'Brickworks Park', fence: five(325, 375, 400, 375, 330), wall: 9 }],
        ['VA', 'Virginia', 'Hams', 'Richmond', 1.3, 150, ['#8C2F22', '#4A6FA5'], 'ATL', { name: 'Smokehouse Field', fence: five(330, 375, 400, 375, 330), wall: 8 }],
        ['PA', 'Pennsylvania', 'Yinzers', 'Pittsburgh', 2.4, 730, ['#4A4A48', '#B23A2E'], 'PHI',
          { name: 'Incline Field', odd: 'built into a hillside: a deep center field up a grassy incline',
            fence: [[-45, 330], [-25, 375], [-8, 405], [0, 412], [8, 405], [25, 375], [45, 325]], wall: 8 }]
      ],
      Central: [
        ['CHD', 'Chicago', 'Deep Dish', 'Chicago', 9.3, 600, ['#C98A2B', '#B5302A'], 'CHE', { name: 'The Oven', fence: five(330, 372, 400, 372, 330), wall: 10 }],
        ['AUS', 'Austin', 'Bats', 'Austin', 2.5, 490, ['#4B3A6B', '#D8CBB0'], 'NSH', { name: 'Congress Bridge Field', fence: five(330, 375, 401, 375, 330), wall: 9 }],
        ['OH', 'Ohio', 'Coasters', 'Columbus', 2.2, 760, ['#C8352E', '#6D7378'], 'MI', { name: 'Lift Hill Field', fence: five(330, 375, 400, 375, 330), wall: 8 }],
        ['OKC', 'Oklahoma City', 'Twisters', 'Oklahoma City', 1.5, 1200, ['#5B6470', '#A4472C'], 'IND', { name: 'Red Dirt Park', fence: five(330, 376, 400, 376, 330), wall: 9 }],
        ['DAK', 'Dakota', 'Pheasants', 'Sioux Falls', 0.3, 1470, ['#A45A2A', '#D6B65A'], 'WI',
          { name: 'The Prairie', odd: 'the biggest outfield behind a low wall: the triples park', fence: five(332, 382, 412, 382, 332), wall: 6 }]
      ],
      West: [
        ['LAT', 'Los Angeles', 'Taco Trucks', 'Los Angeles', 12.8, 300, ['#B83A2B', '#7DB84A'], 'LA4', { name: 'Sunset Lot', fence: five(328, 372, 398, 372, 328), wall: 9 }],
        ['SD', 'San Diego', 'Sea Lions', 'San Diego', 3.3, 60, ['#1B7BAA', '#3B5323'], 'SF', { name: 'Harbor Cove Park', fence: five(330, 375, 400, 375, 330), wall: 8 }],
        ['SLC', 'Salt Lake', 'Powder', 'Salt Lake City', 1.3, 4230, ['#EEEDE8', '#3E5C8A'], 'SEA', { name: 'Wasatch Field', fence: five(330, 375, 400, 375, 330), wall: 9 }],
        ['LV', 'Las Vegas', 'Locals', 'Las Vegas', 2.3, 2030, ['#FF3EA5', '#1A1A2E'], 'ORL', { name: 'Off-Strip Park', fence: five(330, 375, 400, 375, 330), wall: 9 }],
        ['NM', 'New Mexico', 'Chiles', 'Albuquerque', 0.9, 5310, ['#4C7A2C', '#30A3A0'], 'PHX', { name: 'Mesa Field', fence: five(330, 375, 402, 375, 330), wall: 8 }]
      ]
    }
  };

  // Each home city's latitude and longitude, and its time zone (Session 46: moved here from the skyline's proposal,
  // docs/look/skyline/scene.js, as docs/plan.md "Step 3.1" asks). [lat, lon, utc, dst]
  const GEO = {
    NYB: [40.7, -74.0, -5], NYC: [40.7, -74.0, -5], ORL: [28.5, -81.4, -5], ATL: [33.7, -84.4, -5], PHI: [39.95, -75.2, -5],
    NSH: [36.2, -86.8, -6], CHE: [41.9, -87.6, -6], CHD: [41.9, -87.6, -6], DET: [42.3, -83.0, -5], IND: [39.8, -86.2, -5],
    MI: [43.0, -85.7, -5], WI: [43.0, -87.9, -6], LA4: [34.05, -118.2, -8], LAT: [34.05, -118.2, -8], SF: [37.8, -122.4, -8],
    PHX: [33.45, -112.1, -7, false], SEA: [47.6, -122.3, -8], MTL: [45.5, -73.6, -5], TOR: [43.65, -79.4, -5],
    BOS: [42.35, -71.1, -5], VA: [37.5, -77.4, -5], PA: [40.44, -80.0, -5], AUS: [30.27, -97.7, -6], OH: [39.96, -83.0, -5],
    OKC: [35.47, -97.5, -6], DAK: [43.55, -96.7, -6], SD: [32.7, -117.2, -8], SLC: [40.76, -111.9, -7], LV: [36.17, -115.1, -8],
    NM: [35.08, -106.65, -7]
  };
  // The skyline's scene ingredients (Session 42a's design, moved here in Session 46; the skyline style reads them, step 3.1
  // task 8).
  const SCENES = {
    NYB: { h: 'towers', k: 1.1, stand: 'classic', trees: '', x: ['watertowers'], quirk: 'cornerlot' },
    ORL: { h: 'plains', stand: 'open', trees: 'palms', x: ['lake', 'herons'] },
    ATL: { h: 'hills', k2: 'towers', k: 0.6, stand: 'modern', trees: 'orchard', fruit: '#f4a261', x: ['fireflies'] },
    PHI: { h: 'towers', k: 0.75, stand: 'classic', trees: '', x: ['rowhouses', 'fireflies'] },
    NSH: { h: 'hills', k2: 'towers', k: 0.55, stand: 'modern', trees: 'leafy', x: ['signs', 'fireflies'] },
    CHE: { h: 'towers', k: 1.05, stand: 'classic', trees: '', x: ['lake'], quirk: 'elevated' },
    DET: { h: 'towers', k: 0.7, stand: 'classic', trees: '', x: ['stacks', 'river'] },
    IND: { h: 'plains', stand: 'modern', trees: 'leafy', x: ['pagoda', 'watertower'] },
    MI: { h: 'hills', stand: 'open', trees: 'orchard', fruit: '#9e1b32', bloom: true, x: ['fireflies', 'petals'] },
    WI: { h: 'plains', stand: 'roof', trees: 'leafy', x: ['silos'] },
    LA4: { h: 'hills', k2: 'towers', k: 0.7, stand: 'modern', trees: 'palms', x: ['freeway'] },
    SF: { h: 'hills', k2: 'towers', k: 0.65, stand: 'modern', trees: '', x: ['bridge', 'fog', 'gulls'] },
    PHX: { h: 'desert', stand: 'roof', trees: 'saguaro', x: ['shimmer'] },
    SEA: { h: 'forest', stand: 'roof', trees: 'pines', x: ['volcano', 'mist', 'gulls'] },
    MTL: { h: 'hills', k2: 'towers', k: 0.6, stand: 'classic', trees: 'leafy', x: ['harbor'] },
    NYC: { h: 'towers', k: 1.35, stand: 'modern', trees: '', x: ['cabs'] },
    TOR: { h: 'towers', k: 0.9, stand: 'modern', trees: 'pines', x: ['lake'], quirk: 'ravine' },
    BOS: { h: 'towers', k: 0.65, stand: 'classic', trees: '', x: ['rowhouses', 'harbor'] },
    VA: { h: 'ridges', stand: 'classic', trees: 'leafy', x: ['smokehouse', 'fireflies'] },
    PA: { h: 'hills', k2: 'towers', k: 0.7, stand: 'modern', trees: '', x: ['truss', 'river'], quirk: 'incline' },
    CHD: { h: 'towers', k: 1.0, stand: 'classic', trees: '', x: ['lake', 'oven'] },
    AUS: { h: 'hills', k2: 'towers', k: 0.6, stand: 'modern', trees: 'leafy', x: ['archbridge', 'bats'] },
    OH: { h: 'plains', stand: 'modern', trees: 'leafy', x: ['coaster'] },
    OKC: { h: 'plains', stand: 'modern', trees: '', x: ['storm', 'turbines'] },
    DAK: { h: 'plains', stand: 'bleachers', trees: '', x: ['turbines', 'pheasants'], quirk: 'prairie' },
    LAT: { h: 'hills', stand: 'open', trees: 'palms', x: ['stringlights'] },
    SD: { h: 'hills', stand: 'modern', trees: 'palms', x: ['harbor', 'gulls'] },
    SLC: { h: 'mountains', stand: 'modern', trees: 'pines', x: [] },
    LV: { h: 'desert', k2: 'neon', k: 0.9, stand: 'modern', trees: 'palms', x: [] },
    NM: { h: 'mesas', stand: 'open', trees: '', x: ['balloons'] }
  };

  const LEAGUES = [], list = [], by = {};
  for (const lname in ROWS) {
    const lid = lname === 'United League' ? 'UL' : 'DL';
    const L = { id: lid, name: lname, divisions: [] };
    for (const dname in ROWS[lname]) {
      const D = { id: lid + '-' + dname, name: dname, teams: [] };
      for (const r of ROWS[lname][dname]) {
        const park = Object.assign({ elevation: r[5] }, r[8]);
        const t = { id: r[0], city: r[1], name: r[2], full: r[1] + ' ' + r[2], league: lid, division: D.id, home: r[3], metro: r[4],
          colors: r[6], rival: r[7], park: park, geo: null, scene: SCENES[r[0]] || null };
        const g = GEO[r[0]];
        if (g) t.geo = { lat: g[0], lon: g[1], utc: g[2], dst: g[3] !== false };
        list.push(t); by[t.id] = t; D.teams.push(t.id);
      }
      L.divisions.push(D);
    }
    LEAGUES.push(L);
  }

  B3.teams = {
    LEAGUES: LEAGUES,
    list: list,
    byId: function (id) { return by[id] || null; },
    park: function (id) { return by[id] ? by[id].park : null; }
  };
})(typeof globalThis !== 'undefined' ? globalThis : this);
