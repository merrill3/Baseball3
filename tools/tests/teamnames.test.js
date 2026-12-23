// The 30 teams' nicknames, colors and park names (owner's choice, Dec 23, 2026), typed by script from
// docs/look/teams/teams.json.
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');

// [id, city, nickname, first color, second color, park]
const ROWS = [
  ['NYB', 'New York', 'Bodegas', '#1F6F43', '#D9822B', 'The Corner Lot'],
  ['ORL', 'Orlando', 'Swans', '#2E7F86', '#E8752C', 'Lakeshore Park'],
  ['ATL', 'Atlanta', 'Hammers', '#6B1F2E', '#B9C0C6', 'The Railyard'],
  ['PHI', 'Philadelphia', 'Bolts', '#14264A', '#FFD21F', 'Rowhouse Park'],
  ['NSH', 'Nashville', 'Pickers', '#C1661C', '#2E4A6B', 'The Fairgrounds'],
  ['CHE', 'Chicago', 'Els', '#2B6CB0', '#B9BEC4', 'Loop Field'],
  ['DET', 'Detroit', 'Mustangs', '#D31F2B', '#D5D9DD', 'Foundry Field'],
  ['IND', 'Indianapolis', 'Pit Crew', '#232323', '#F4F4F2', 'The Oval'],
  ['MI', 'Michigan', 'Lumberjacks', '#2E5B38', '#C8202F', 'Old Orchard Field'],
  ['WI', 'Wisconsin', 'Choppers', '#4F2F1F', '#EFE3C8', 'Iron Horse Park'],
  ['LA4', 'Los Angeles', 'Condors', '#26211F', '#C9472B', 'Cloverleaf Park'],
  ['SF', 'San Francisco', 'Redwoods', '#23452F', '#A4533A', 'Fogline Park'],
  ['PHX', 'Phoenix', 'Gilas', '#E07B39', '#231F20', 'Saguaro Field'],
  ['SEA', 'Seattle', 'Freeze', '#A9D5E6', '#1D4D3A', 'Soundview Park'],
  ['MTL', 'Montreal', 'Owls', '#1B2F6E', '#F3F1E6', 'Parc du Vieux-Port'],
  ['NYC', 'New York', 'Cabbies', '#F2B705', '#2B2B2B', 'Medallion Park'],
  ['TOR', 'Toronto', 'Raccoons', '#1F3A5F', '#A9AFB4', 'The Ravine'],
  ['BOS', 'Boston', 'Harpoons', '#1F5F5B', '#EFE6D2', 'Crooked Lane Park'],
  ['VA', 'Virginia', 'Foxhounds', '#C8272D', '#C9A56B', 'The Kennel'],
  ['PA', 'Pennsylvania', 'Stags', '#5A3A22', '#E2B34B', 'Incline Field'],
  ['CHD', 'Chicago', 'Gales', '#7DB8E0', '#C8202F', 'Lakewind Park'],
  ['AUS', 'Austin', 'Bats', '#4B3A6B', '#D8CBB0', 'Congress Bridge Field'],
  ['OH', 'Ohio', 'Coasters', '#C8352E', '#6D7378', 'Lift Hill Field'],
  ['OKC', 'Oklahoma City', 'Twisters', '#2C3B50', '#D9653B', 'Red Dirt Park'],
  ['DAK', 'Dakota', 'Pheasants', '#A45A2A', '#D6B65A', 'The Prairie'],
  ['LAT', 'Los Angeles', 'Riptide', '#12355B', '#35C2C9', 'Sunset Point Park'],
  ['SD', 'San Diego', 'Sea Lions', '#1B7BAA', '#E5CB97', 'Harbor Cove Park'],
  ['SLC', 'Salt Lake', 'Racers', '#EE6A1F', '#1D2B45', 'Saltflat Park'],
  ['LV', 'Las Vegas', 'Dealers', '#1A1A22', '#FF3EA5', 'Full House Park'],
  ['NM', 'New Mexico', 'Invaders', '#2B1F4D', '#7CE04A', 'Arroyo Field']
];

module.exports = function (reg) {
  const t = reg.test;
  const B3 = loadCore();

  t('all 30 teams carry the owner\'s names, colors and park names', () => {
    assert.strictEqual(ROWS.length, 30);
    // Through JSON: the core's arrays come from its own loading context.
    const got = JSON.parse(JSON.stringify(B3.teams.list.map((x) => [x.id, x.city, x.name, x.colors[0], x.colors[1], x.park.name])));
    const byId = (a, b) => a[0].localeCompare(b[0]);
    assert.deepStrictEqual(got.sort(byId), ROWS.slice().sort(byId));
  });

  t('nicknames and park names are unique, and no two teams of a city share a nickname', () => {
    assert.strictEqual(new Set(B3.teams.list.map((x) => x.name)).size, 30);
    assert.strictEqual(new Set(B3.teams.list.map((x) => x.park.name)).size, 30);
    assert.strictEqual(new Set(B3.teams.list.map((x) => x.city + ' ' + x.name)).size, 30);
  });
};
