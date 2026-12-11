'use strict';
const fs = require('fs');
module.exports = { write(o, res) { const { A, D, ...rest } = res; fs.writeFileSync(process.env.P6_DUMP || '/tmp/p6dump.json', JSON.stringify(rest, null, 1)); } };
