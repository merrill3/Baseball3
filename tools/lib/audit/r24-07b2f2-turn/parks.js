// 7b2f2: the parks left out (Montreal, thin air), by rec48.js's number: /root/w/outparks.   node parks.js COPY
const B3 = require(require('path').resolve(process.argv[2], 'tools/lib/load.js')).loadCore(); console.log(JSON.stringify(B3.teams.list.map((t, i) => [t, i]).filter(([t]) => t.city === 'Montreal' || t.park.elevation > 5000).map(([, i]) => i)));
