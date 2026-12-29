// 7b2q8: the runner's own fixed draw in second2 (build642.py's go2Of), for the ids, speeds and judges in a file of lines "id speed judge". Prints one number a line.   node habitdraw.js COPY FILE
const { loadCore } = require(process.argv[2] + '/tools/lib/load.js'), B3 = loadCore(), fs = require('fs');
console.log(fs.readFileSync(process.argv[3], 'utf8').trim().split('\n').map((l) => { const [i, v, j] = l.split(' '); return B3.rng.create('second2:p' + i + ':' + (+v).toFixed(5) + ':' + (+j).toFixed(6)).normal(0, 1); }).join('\n'));
