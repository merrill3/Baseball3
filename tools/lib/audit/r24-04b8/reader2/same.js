// Do my replays give the trial's stored seasons again? Every number of the season and cells files, the stamp, time and note aside.   node same.js PIT_DIR
'use strict'; const fs = require('fs'), P = process.argv[2], O = __dirname + '/../trial4/out/seasons/'; let n = 0, bad = 0, f = 0; const skip = /seconds|rule|commit|made|stamp|root|engine|^log$|copy|levers|arm/;
const cmp = (a, b, k) => { if (a && typeof a === 'object') { for (const x of Object.keys(a)) if (!skip.test(x)) cmp(a[x], (b || {})[x], k + '.' + x); } else { n++; if (a !== b) { bad++; if (bad < 9) console.log(k, a, b); } } };
for (const [m, t] of [['head', 'jhead'], ['point', 'jbuild']]) for (let s = 305; s <= 328; s++) for (const e of ['.json', '.cells.json']) { const p = `${P}/${m}-${s}${e}`; if (fs.existsSync(`${P}/${m}-${s}.done`)) { f++; cmp(JSON.parse(fs.readFileSync(O + t + '-' + s + e)), JSON.parse(fs.readFileSync(p)), t + '-' + s); } }
console.log(f + ' files, ' + n + ' values, ' + bad + ' differ');
