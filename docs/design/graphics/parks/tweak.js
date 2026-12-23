// Puts the new shapes into the running game's memory only: node tools/parks.js --tweak=docs/design/graphics/parks/tweak.js --only=MTL
module.exports = (B3) => { const s = require('./shapes.json').parks; for (const id in s) Object.assign(B3.teams.park(id), { fence: s[id].fence, wall: s[id].wall }); };
