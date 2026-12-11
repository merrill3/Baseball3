// X3's JSON and brief writer (filled in after the run; see X3brief.js).
'use strict';
module.exports = { write(o, data, G, report) { console.log(JSON.stringify(G.map((g) => [g.id, g.verdict, g.value, g.ci, g.n]))); return null; } };
