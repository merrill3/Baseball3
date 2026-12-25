// The league's 30 teams (M2 step 2.1b, Session 31; DESIGN.md section 6): leagues, divisions, names, codes, colors,
// home cities, market sizes, natural rivals and ballparks. Data only. Logic file: no DOM.
//
// The league, the cities, the rivals, the five odd parks and altitude by elevation are the owner's choices (Session 31);
// the nicknames, colors and park names are the owner's choice of Dec 23, 2026 (docs/look/teams/teams.json). The ids don't
// change with a new name. The codes and home cities were Claude's drafts, confirmed in the owner's summary; the sizes of the
// other 25 parks are Claude's defaults (DESIGN.md section 6).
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

  // A fence by its distances at -45 (the left-field line), -38, -26, -25, -12, 0 (center), 12, 25, 26, 38 and 45 degrees (the right-field
  // line). MLB's own fences are 6 to 7 ft nearer in the alleys than the ones we drew first and 2 ft deeper in dead center (measured on
  // MLB's homers and wall balls, state.md 511c): every park's points carry that, the odd five's too (built in 04jb packet 2, 513).
  const SPRAYS = [-45, -38, -26, -25, -12, 0, 12, 25, 26, 38, 45];
  function arc(...feet) { return feet.map((ft, i) => [SPRAYS[i], ft]); }

  // [id, city, nickname, home, metro, elevation, colors, rival, park]
  const ROWS = {
    'United League': {
      East: [
        ['NYB', 'New York', 'Bodegas', 'New York', 19.5, 30, ['#1F6F43', '#D9822B'], 'NYC',
          { name: 'The Corner Lot', odd: 'squeezed into a city block: a short right field behind a very tall wall',
            fence: [[-45, 335], [-38, 351.45], [-26, 372.65], [-25, 375.5], [-12, 393.96], [0, 407], [12, 387], [20, 371], [26, 341], [30, 325.333333], [38, 316.666667], [45, 305]], wall: [[-45, 8], [10, 8], [20, 26], [45, 26]] }],
        ['ORL', 'Orlando', 'Swans', 'Orlando', 2.8, 100, ['#2E7F86', '#E8752C'], 'LV', { name: 'Lakeshore Park', fence: arc(330, 345.75, 365.75, 368.5, 388.52, 403, 388.04, 367.5, 364.55, 342.15, 325), wall: 8 }],
        ['ATL', 'Atlanta', 'Hammers', 'Atlanta', 6.3, 1050, ['#6B1F2E', '#B9C0C6'], 'VA', { name: 'The Railyard', fence: arc(330, 346.8, 368.6, 371.5, 389.44, 402, 388.96, 370.5, 367.65, 346.45, 330), wall: 9 }],
        ['PHI', 'Philadelphia', 'Bolts', 'Philadelphia', 6.2, 40, ['#14264A', '#FFD21F'], 'PA', { name: 'Rowhouse Park', fence: arc(328, 343.4, 362.8, 365.5, 385.52, 400, 385.52, 365.5, 362.8, 343.4, 328), wall: 8 }],
        ['NSH', 'Nashville', 'Pickers', 'Nashville', 2.1, 550, ['#C1661C', '#2E4A6B'], 'AUS', { name: 'The Fairgrounds', fence: arc(330, 345.75, 365.75, 368.5, 389.04, 404, 389.04, 368.5, 365.75, 345.75, 330), wall: 8 }]
      ],
      Central: [
        ['CHE', 'Chicago', 'Els', 'Chicago', 9.3, 600, ['#2B6CB0', '#B9BEC4'], 'CHD',
          { name: 'Loop Field', odd: 'the elevated tracks cut a notch into right-center: a deep pocket beside a short right-field line',
            fence: [[-45, 335], [-38, 347.95], [-26, 363.15], [-25, 365.5], [-12, 386.56], [0, 402], [12, 404], [16, 412], [26, 403], [30, 365.333333], [38, 342.266667], [45, 318]], wall: 10 }],
        ['DET', 'Detroit', 'Mustangs', 'Detroit', 4.3, 600, ['#D31F2B', '#D5D9DD'], 'TOR', { name: 'Foundry Field', fence: arc(330, 346.1, 366.7, 369.5, 389, 403, 389, 369.5, 366.7, 346.1, 330), wall: 8 }],
        ['IND', 'Indianapolis', 'Pit Crew', 'Indianapolis', 2.1, 720, ['#232323', '#F4F4F2'], 'OKC', { name: 'The Oval', fence: arc(330, 345.75, 365.75, 368.5, 388, 402, 388, 368.5, 365.75, 345.75, 330), wall: 9 }],
        ['MI', 'Michigan', 'Lumberjacks', 'Grand Rapids', 1.1, 610, ['#2E5B38', '#C8202F'], 'OH', { name: 'Old Orchard Field', fence: arc(330, 346.1, 366.7, 369.5, 389, 403, 389, 369.5, 366.7, 346.1, 330), wall: 8 }],
        ['WI', 'Wisconsin', 'Choppers', 'Milwaukee', 1.6, 620, ['#4F2F1F', '#EFE3C8'], 'DAK', { name: 'Iron Horse Park', fence: arc(327, 342.75, 362.75, 365.5, 386.56, 402, 386.56, 365.5, 362.75, 342.75, 327), wall: 8 }]
      ],
      West: [
        ['LA4', 'Los Angeles', 'Condors', 'Los Angeles', 12.8, 300, ['#26211F', '#C9472B'], 'LAT', { name: 'Cloverleaf Park', fence: arc(330, 345.75, 365.75, 368.5, 388, 402, 388, 368.5, 365.75, 345.75, 330), wall: 8 }],
        ['SF', 'San Francisco', 'Redwoods', 'San Francisco', 4.6, 50, ['#23452F', '#A4533A'], 'SD', { name: 'Fogline Park', fence: arc(330, 346.1, 366.7, 369.5, 388.48, 402, 387.52, 367.5, 364.55, 342.15, 325), wall: 9 }],
        ['PHX', 'Phoenix', 'Gilas', 'Phoenix', 5.1, 1090, ['#E07B39', '#231F20'], 'NM', { name: 'Saguaro Field', fence: arc(330, 346.1, 366.7, 369.5, 389.52, 404, 389.52, 369.5, 366.7, 346.1, 330), wall: 8 }],
        ['SEA', 'Seattle', 'Freeze', 'Seattle', 4.0, 50, ['#A9D5E6', '#1D4D3A'], 'SLC', { name: 'Soundview Park', fence: arc(330, 346.1, 366.7, 369.5, 389, 403, 389, 369.5, 366.55, 344.15, 327), wall: 8 }],
        ['MTL', 'Montreal', 'Owls', 'Montreal', 4.3, 100, ['#1B2F6E', '#F3F1E6'], 'BOS', { name: 'Parc du Vieux-Port', fence: arc(330, 345.75, 365.75, 368.5, 388, 402, 388, 368.5, 365.75, 345.75, 330), wall: 8 }]
      ]
    },
    'Diamond League': {
      East: [
        ['NYC', 'New York', 'Cabbies', 'New York', 19.5, 30, ['#F2B705', '#2B2B2B'], 'NYB', { name: 'Medallion Park', fence: arc(328, 343.4, 362.8, 365.5, 386.56, 402, 386.56, 365.5, 362.65, 341.45, 325), wall: 8 }],
        ['TOR', 'Toronto', 'Raccoons', 'Toronto', 6.7, 300, ['#1F3A5F', '#A9AFB4'], 'DET',
          { name: 'The Ravine', odd: 'a triangle: straight walls from each foul pole to a deep point in dead center, so the alleys are short',
            // straight lines in space from 340 ft at each pole to 440 ft in center (the distances along each ray), with 511c's alleys
            fence: [[-45, 340], [-40, 339], [-38, 339.4], [-35, 338.25], [-30, 338.333333], [-26, 341.6], [-25, 343.5], [-20, 356], [-15, 371.5], [-12, 383.2], [-10, 390.333333], [-5, 413.166667], [0, 442], [5, 413.166667], [10, 390.333333], [12, 383.2], [15, 371.5], [20, 356], [25, 343.5], [26, 341.6], [30, 338.333333], [35, 338.25], [38, 339.4], [40, 339], [45, 340]], wall: 12 }],
        ['BOS', 'Boston', 'Harpoons', 'Boston', 4.9, 20, ['#1F5F5B', '#EFE6D2'], 'MTL', { name: 'Crooked Lane Park', fence: arc(325, 342.5, 365.5, 368.5, 388, 402, 388, 368.5, 365.75, 345.75, 330), wall: 9 }],
        ['VA', 'Virginia', 'Foxhounds', 'Richmond', 1.3, 150, ['#C8272D', '#C9A56B'], 'ATL', { name: 'The Kennel', fence: arc(330, 345.75, 365.75, 368.5, 388, 402, 388, 368.5, 365.75, 345.75, 330), wall: 8 }],
        ['PA', 'Pennsylvania', 'Stags', 'Pittsburgh', 2.4, 730, ['#5A3A22', '#E2B34B'], 'PHI',
          { name: 'Incline Field', odd: 'built into a hillside: a deep center field up a grassy incline',
            fence: [[-45, 330], [-38, 345.75], [-26, 365.75], [-25, 368.5], [-12, 397.941176], [-8, 405.666667], [0, 414], [8, 405.666667], [12, 397.941176], [25, 368.5], [26, 365.5], [38, 342.5], [45, 325]], wall: 8 }]
      ],
      Central: [
        ['CHD', 'Chicago', 'Gales', 'Chicago', 9.3, 600, ['#7DB8E0', '#C8202F'], 'CHE', { name: 'Lakewind Park', fence: arc(330, 344.7, 362.9, 365.5, 386.56, 402, 386.56, 365.5, 362.9, 344.7, 330), wall: 10 }],
        ['AUS', 'Austin', 'Bats', 'Austin', 2.5, 490, ['#4B3A6B', '#D8CBB0'], 'NSH', { name: 'Congress Bridge Field', fence: arc(330, 345.75, 365.75, 368.5, 388.52, 403, 388.52, 368.5, 365.75, 345.75, 330), wall: 9 }],
        ['OH', 'Ohio', 'Coasters', 'Columbus', 2.2, 760, ['#C8352E', '#6D7378'], 'MI', { name: 'Lift Hill Field', fence: arc(330, 345.75, 365.75, 368.5, 388, 402, 388, 368.5, 365.75, 345.75, 330), wall: 8 }],
        ['OKC', 'Oklahoma City', 'Twisters', 'Oklahoma City', 1.5, 1200, ['#2C3B50', '#D9653B'], 'IND', { name: 'Red Dirt Park', fence: arc(330, 346.1, 366.7, 369.5, 388.48, 402, 388.48, 369.5, 366.7, 346.1, 330), wall: 9 }],
        ['DAK', 'Dakota', 'Pheasants', 'Sioux Falls', 0.3, 1470, ['#A45A2A', '#D6B65A'], 'WI',
          { name: 'The Prairie', odd: 'the biggest outfield behind a low wall: the triples park', fence: arc(332, 349.5, 372.5, 375.5, 397.6, 414, 397.6, 375.5, 372.5, 349.5, 332), wall: 6 }]
      ],
      West: [
        ['LAT', 'Los Angeles', 'Riptide', 'Los Angeles', 12.8, 300, ['#12355B', '#35C2C9'], 'LA4', { name: 'Sunset Point Park', fence: arc(328, 343.4, 362.8, 365.5, 385.52, 400, 385.52, 365.5, 362.8, 343.4, 328), wall: 9 }],
        ['SD', 'San Diego', 'Sea Lions', 'San Diego', 3.3, 60, ['#1B7BAA', '#E5CB97'], 'SF', { name: 'Harbor Cove Park', fence: arc(330, 345.75, 365.75, 368.5, 388, 402, 388, 368.5, 365.75, 345.75, 330), wall: 8 }],
        ['SLC', 'Salt Lake', 'Racers', 'Salt Lake City', 1.3, 4230, ['#EE6A1F', '#1D2B45'], 'SEA', { name: 'Saltflat Park', fence: arc(330, 345.75, 365.75, 368.5, 388, 402, 388, 368.5, 365.75, 345.75, 330), wall: 9 }],
        ['LV', 'Las Vegas', 'Dealers', 'Las Vegas', 2.3, 2030, ['#1A1A22', '#FF3EA5'], 'ORL', { name: 'Full House Park', fence: arc(330, 345.75, 365.75, 368.5, 388, 402, 388, 368.5, 365.75, 345.75, 330), wall: 9 }],
        ['NM', 'New Mexico', 'Invaders', 'Albuquerque', 0.9, 5310, ['#2B1F4D', '#7CE04A'], 'PHX', { name: 'Arroyo Field', fence: arc(330, 345.75, 365.75, 368.5, 389.04, 404, 389.04, 368.5, 365.75, 345.75, 330), wall: 8 }]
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
    ATL: { h: 'hills', k2: 'towers', k: 0.6, stand: 'modern', trees: 'leafy', x: ['fireflies'] },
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
    VA: { h: 'ridges', stand: 'classic', trees: 'leafy', x: ['fireflies'] },
    PA: { h: 'hills', k2: 'towers', k: 0.7, stand: 'modern', trees: '', x: ['truss', 'river'], quirk: 'incline' },
    CHD: { h: 'towers', k: 1.0, stand: 'classic', trees: '', x: ['lake'] },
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
