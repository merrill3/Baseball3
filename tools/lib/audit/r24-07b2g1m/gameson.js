// 7b2g1m: tools/gametest.js with an arm's levers on (every rule of play checked from the log).   node gameson.js ARM.json [games] [seed]     (run from the checkout that holds the build)
const L = require(process.cwd() + '/tools/lib/load.js'), was = L.loadCore, fs = require('fs'), [A, N, S] = process.argv.slice(2); process.env.LEVERS = fs.readFileSync(A, 'utf8');
L.loadCore = function () { const B3 = was.apply(this, arguments); require(process.cwd() + '/tools/lib/audit/r24arch/tweak.js')(B3); return B3; };
const G = require(process.cwd() + '/tools/gametest.js'), r = G.run(+(N || 1000), S || '7', L.loadCore()); console.log('checksum ' + r.hash.toString(16).padStart(8, '0') + '; problems ' + r.problems.length + (r.problems.length ? '\n' + r.problems.slice(0, 20).join('\n') : ''));
