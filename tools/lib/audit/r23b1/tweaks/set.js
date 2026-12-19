'use strict';
// R2.3b1 (B3_TWEAK, tools/lib/load.js): several sweep points at once, named in B3B1_SET (comma-separated file names in this folder).
const path = require('path');
module.exports = (B3) => { for (const n of (process.env.B3B1_SET || '').split(',').filter(Boolean)) require(path.join(__dirname, n + '.js'))(B3); };
