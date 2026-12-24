// Is a replayed season the stored one? Every number the stored file holds, but for the stamp, the levers and "last season's" best pitch.   node same.js STORED REPLAYED
'use strict';
const fs = require('fs'), [a, b] = process.argv.slice(2).map((f) => JSON.parse(fs.readFileSync(f))), out = []; let n = 0;
const go = (x, y, p) => { if (x && typeof x === 'object') { for (const k in x) if (!/^(\/rule|\/levers|\/engine|\/choice\/put\/last)$/.test(p + '/' + k)) go(x[k], y ? y[k] : undefined, p + '/' + k); } else { n++; if (x !== y) out.push(p + ' ' + x + ' ' + y); } };
go(a, b, ''); console.log(process.argv[3], a.engine, b.engine, n + ' numbers,', out.length ? out.length + ' differ: ' + out.slice(0, 5).join('; ') : 'all the same'); process.exit(out.length ? 1 : 0);
