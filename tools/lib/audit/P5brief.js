'use strict';
module.exports = { write: (c) => { require('fs').writeFileSync(process.env.P5_DUMP || '/tmp/p5dump.json', JSON.stringify({ ST: c.ST, OOS: c.OOS, E: c.E && { ST: c.E.ST }, n: c.D.n, bf9: c.D.bf9 })); } };
