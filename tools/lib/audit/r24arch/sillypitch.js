// Silly pitching plans and a hitter who swings at everything, played as season review 1's item 4 plays its clubs (item4.js; state.md 518b).   node sillypitch.js NAME GAMES OUT.json   (node sillypitch.js list)
'use strict';
const fs = require('fs'), path = require('path'), Module = require('module'), F = path.join(__dirname, '../r24-review1/item4.js'); let s = fs.readFileSync(F, 'utf8');
const T = `const T = {
  ...(() => { const ZN = B3.data.ZONE, use = (g, d) => { const c = d.pitches.slice(), n = {}; for (const t of c) n[t] = g.teams[d.side].players[d.pitcher].pitches && g.teams[d.side].players[d.pitcher].pitches[t] || 0; return c; }, FB = ['FF', 'SI', 'FC'], away = (g) => (B3.pitch.who(g).bats === 'L' ? -1 : 1);
    const best = (d, g, fb) => { const o = {}; for (let i = 0; i < 40; i++) { const a = Z.pitch(d, { ...g, rng: RR }); o[a.type] = (o[a.type] || 0) + 1; } const c = d.pitches.filter((t) => FB.includes(t) === fb).sort((a, b) => (o[b] || 0) - (o[a] || 0)); return c[0] || d.pitches[0]; }, M = {}, RR = B3.rng.create('silly');
    const one = (fb) => (d, g) => { const k = d.pitcher + fb; const t = M[k] || (M[k] = best(d, g, fb)); let a = Z.pitch(d, g); for (let i = 0; i < 25 && a.type !== t; i++) a = Z.pitch(d, g); return { type: t, x: a.x, z: a.z }; };
    const spot = (f) => (d, g) => { const a = Z.pitch(d, g), p = f(g, d); return { type: a.type, x: p[0], z: p[1] }; };
    return {
      'one fastball, every pitch': { pitch: one(true) }, 'one breaking or slow pitch, every pitch': { pitch: one(false) },
      'low and away corner, every pitch': { pitch: spot((g) => [away(g) * (ZN.halfWidth - .05), ZN.bottom + .05]) },
      'just off the low and away corner, every pitch': { pitch: spot((g) => [away(g) * (ZN.halfWidth + .15), ZN.bottom - .15]) },
      'down the middle, every pitch': { pitch: spot(() => [0, (ZN.top + ZN.bottom) / 2]) }, 'high strikes, every pitch': { pitch: spot(() => [0, ZN.top - .1]) },
      'strikes until two strikes, then never': { pitch: (d, g) => { let a = Z.pitch(d, g); const inz = (q) => Math.abs(q.x) <= ZN.halfWidth && q.z >= ZN.bottom && q.z <= ZN.top; for (let i = 0; i < 25 && inz(a) !== (d.strikes < 2); i++) a = Z.pitch(d, g); return a; } },
      'swing at everything': { swing: (d, g) => ({ swing: true, timing: B3.pitch.cpuTiming(g, g.pitch) }) } }; })(),`;
if (s.split('const T = {').length !== 2) throw new Error('item4.js changed'); s = s.replace('const T = {', () => T);
const m = new Module(F, module); m.filename = F; m.paths = Module._nodeModulePaths(path.dirname(F)); const a = process.argv; if (a[2] !== 'list' && a[2] !== 'control') a[2] = 'tactic: ' + a[2]; if (a[2] === 'control') a[2] = 'ordinary club (control)'; m._compile(s, F);
