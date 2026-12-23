// The save guards.   node oldsave.js HEAD_COPY COPY [quick]
// 1. A franchise begun on the head is saved on day 60 and opened by the build: every pitcher unchanged, and the season plays to its end.
// 2. The finished season's save, MB (and gzipped, KB: the export), for a new league of each. Exit 1 if a pitcher changed or the save is over 5 MB.
'use strict';
const path = require('path'), zlib = require('zlib'), [h, b, quick] = process.argv.slice(2), load = (d) => require(path.resolve(d, 'tools/lib/load.js')).loadCore();
const H = load(h), B = h === b ? H : load(b), pits = (L) => { const o = []; for (const t of L.teams) for (const k of ['starters', 'relievers', 'reserves']) for (const p of t.org[k]) if (p.pitches) o.push([p.id, p.pitches, p.arsenal, p.ratings, p.tendencies]); return JSON.stringify(o.sort((x, y) => (x[0] < y[0] ? -1 : 1))); };
let bad = 0; const day = quick ? 3 : 60;
const L = H.league.create(104), S = H.season.create(L, { user: null }); H.season.sim(L, S, { to: day });
const was = pits(L), got = B.save.unpack(B.save.parse(H.save.text(H.save.pack(L, S)))), same = pits(got.league) === was; if (!same) bad = 1;
B.season.sim(got.league, got.season, quick ? { to: day + 3 } : undefined);
const end = pits(got.league).length >= was.length && got.season.day > day, C = quick ? null : B.stats.constants(got.league, got.season), g = Object.keys(got.season.results).length * 2; if (!end) bad = 1;
console.log('an old save from day ' + S.day + ' opens: pitchers ' + (same ? 'unchanged' : 'CHANGED') + '; played on to day ' + got.season.day + (C ? ', phase ' + got.season.phase + ', runs ' + (C.bat.R / g).toFixed(2) + ', K ' + (100 * C.bat.K / C.bat.PA).toFixed(1) + ' %' : ''));
if (!quick) for (const [n, X] of [['head', H], ['build', B]]) { const l = X.league.create(104), s = X.season.create(l, { user: null }); const first = X.save.text(X.save.pack(l, s)).length; X.season.sim(l, s); const t = X.save.text(X.save.pack(l, s)); console.log(n + ': a finished season\'s save ' + (t.length / 1e6).toFixed(3) + ' MB, exported ' + (zlib.gzipSync(t).length / 1e3).toFixed(0) + ' KB; a new league ' + (first / 1e6).toFixed(3) + ' MB'); if (t.length > 5e6) bad = 1; }
process.exit(bad);
