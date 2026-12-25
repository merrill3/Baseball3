// Loaded before season.js: turns it into loose games between the clubs of a made-up league (never a season's seed), recorded in the form the rule reads. The number is only a name: the league is made from 'loose21b:NUMBER', the salt 'loose21b:NUMBER-'.
//   GAMES=2430 node -r hook.js .. -r loose.js season.js 901 OUT.json --root=COPY --levers=..     numbers 901 to 999 only
'use strict'; const M = require('module'), fs = require('fs'), js = M._extensions['.js'];
M._extensions['.js'] = function (m, f) {
  if (!/audit\/rule\/season\.js$/.test(f)) return js.apply(this, arguments);
  let s = fs.readFileSync(f, 'utf8'); const rep = (a, b) => { if (s.split(a).length !== 2) throw new Error('loose.js: ' + a); s = s.replace(a, b); };
  rep('const stamp = stampFor(+seed);', "if (+seed < 901 || +seed > 999) stop('not a loose league: ' + seed); const stamp = null;"); rep("process.env.SALT = seed + '-'", "process.env.SALT = 'loose21b:' + seed + '-'"); rep('P.play({ games: 2430, seed })', "P.play({ games: +(process.env.GAMES || 2430), seed: 'loose21b:' + seed })"); m._compile(s, f);
};
