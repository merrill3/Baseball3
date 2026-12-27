// The 30 parks as tables for lib7d.py: fence and wall every quarter degree from -45 to 45, elevation.   node parks.js OUT.json
const fs = require('fs'), path = require('path'), { loadCore } = require(path.resolve(__dirname, '../../load.js')), B3 = loadCore(), o = { fence: [], wall: [], elev: [], id: [], bend: B3.tune.BALL.bend, ball: {} };
for (const k of 'drag lift live dragSd airSd dt sample startHeight wallBack dragRef grassOn grassFric grassFrom bounceUp bounceOn bounceFric rolling'.split(' ')) o.ball[k] = B3.tune.BALL[k]; o.ball.air = B3.tune.BALL.air;
for (const t of B3.teams.list) { const f = [], w = []; for (let i = 0; i <= 360; i++) { f.push(B3.data.fenceAt(-45 + i / 4, t.park)); w.push(B3.data.wallAt(-45 + i / 4, t.park)); } o.fence.push(f); o.wall.push(w); o.elev.push(t.park.elevation || 0); o.id.push(t.id); }
fs.writeFileSync(process.argv[2], JSON.stringify(o));
