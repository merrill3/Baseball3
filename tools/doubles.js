// Where doubles come from: MLB's own balls through the engine's fielding, and the engine's own balls, against Statcast (Session 65).
// It checks nothing: it is the measure for the doubles gap (the league 1.32-1.34 doubles a team-game, MLB 2022-2026 1.54-1.69).
// Usage: node tools/doubles.js DIR [--games=400] [--of=ANGLE,FEET] [--if=ANGLE,FEET] [--part=real,spray,cells]
//   DIR holds Statcast pitch-level days as CSV (the same files as tools/replay.js; Session 65 used its 12 Wednesdays of 2024).
//   --of / --if move the corner outfielders / corner infielders for a trial (degrees from center, feet from home; first base
//   one degree wider, as B3.data.FIELD has it).
// real   MLB's balls through B3.ball.inPlay (average fielders, bases empty): hits and doubles in the corners (35 degrees and more
//        from center, as Statcast recorded where each ball was fielded) and the gaps (under 35), who fields grounders (the pull-side
//        corner infielder) and air balls (pull / center / opposite outfielder, Statcast's hit_location), and air balls' hits by
//        direction. A fair ball fielded past 45 degrees (it rolled into foul ground in the corner) counts at 44.5: tools/replay.js
//        leaves those out as fouls, and they are 22% of MLB's doubles.
// spray  fair balls by direction toward the batter's pull side (minus), by type: MLB (where fielded; grounders x 0.95, as
//        tools/replay.js) against the engine's own (where hit), rated test teams.
// cells  share of balls in play and doubles per ball by exit speed x launch angle, MLB against the engine's own; then doubles per
//        ball with the engine's mix at MLB's rates and MLB's mix at the engine's rates (which of the two is short).
'use strict';
const fs = require('fs');
const path = require('path');
const { loadCore } = require('./lib/load');
const { averagePair, ratedPair } = require('./lib/testteams');

const argv = process.argv.slice(2);
const opt = (k, d) => { const x = argv.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
const DIR = argv.find((s) => !s.startsWith('--'));
if (!DIR) { console.log('Usage: node tools/doubles.js DIR [--games=400] [--of=ANGLE,FEET] [--if=ANGLE,FEET] [--part=real,spray,cells]'); process.exit(1); }
const GAMES = +opt('games', 400), PARTS = opt('part', 'real,spray,cells').split(',');
const TB = { single: 1, double: 2, triple: 3, home_run: 4 }, ETB = { '1B': 1, '2B': 2, '3B': 3, HR: 4 };
const typ = (la) => (la < 10 ? 'GB' : la < 25 ? 'LD' : la < 50 ? 'FB' : 'PU');

function parseLine(s) {
  const out = []; let cur = '', q = false;
  for (let i = 0; i < s.length; i++) {
    const ch = s[i];
    if (q) { if (ch === '"') { if (s[i + 1] === '"') { cur += '"'; i++; } else q = false; } else cur += ch; }
    else if (ch === '"') q = true; else if (ch === ',') { out.push(cur); cur = ''; } else cur += ch;
  }
  out.push(cur);
  return out;
}

// MLB's balls in play (bunts left out): ev, la, the direction where fielded (plus toward right field), side, result, fielder.
function readReal(dir) {
  const balls = [];
  for (const f of fs.readdirSync(dir).filter((x) => x.endsWith('.csv'))) {
    const lines = fs.readFileSync(path.join(dir, f), 'utf8').replace(/^﻿/, '').split('\n');
    const ix = {};
    parseLine(lines[0]).forEach((h, i) => { ix[h] = i; });
    for (let li = 1; li < lines.length; li++) {
      if (!lines[li]) continue;
      const r = parseLine(lines[li]);
      if (r[ix.description] !== 'hit_into_play' || /bunt/i.test(r[ix.des])) continue;
      if (r[ix.launch_speed] === '' || r[ix.launch_angle] === '') continue;
      const b = { ev: +r[ix.launch_speed], la: +r[ix.launch_angle], stand: r[ix.stand], res: r[ix.events], loc: r[ix.hit_location], sp: null };
      if (r[ix.hc_x] !== '') b.sp = Math.atan2(+r[ix.hc_x] - 125.42, 198.27 - +r[ix.hc_y]) * 180 / Math.PI * (b.la < 10 ? 0.95 : 1);
      balls.push(b);
    }
  }
  return balls;
}

function load() {
  const B3 = loadCore();
  const F = B3.data.FIELD;
  const of = opt('of', null), inf = opt('if', null);
  if (of) { const [a, r] = of.split(',').map(Number); F.pos.LF = B3.data.polar(r, -a); F.pos.RF = B3.data.polar(r, a); }
  if (inf) { const [a, r] = inf.split(',').map(Number); F.pos['3B'] = B3.data.polar(r, -a); F.pos['1B'] = B3.data.polar(r, a + 1); }
  return B3;
}

function realPart(B3, balls) {
  const g = B3.game.create(Object.assign(averagePair(), { type: 'regular', rng: B3.rng.create('doubles') }));
  let d = g.pending;
  while (!(d.kind === 'swing' && B3.pitch.who(g).bats === 'R')) d = B3.game.answer(g, d.kind === 'swing' ? { swing: false } : B3.manager.cpu[d.kind](d, g));
  const REPS = 2;
  const t = { n: 0, rh: 0, eh: 0, r2: 0, e2: 0, cr: 0, ce: 0 }, gb = { n: 0, real: 0, eng: 0, rh: 0, eh: 0 };
  const air = { n: 0, real: { pull: 0, center: 0, oppo: 0 }, eng: { pull: 0, center: 0, oppo: 0 } }, dir = { pull: [0, 0, 0], center: [0, 0, 0], oppo: [0, 0, 0] };
  for (const b of balls) {
    if (b.sp === null || typ(b.la) === 'PU') continue;
    let sp = b.sp;
    if (Math.abs(sp) > 45) { if (!TB[b.res] && typ(b.la) !== 'GB') continue; sp = Math.sign(sp) * 44.5; } // fair, rolled foul
    const corner = Math.abs(b.sp) >= 35, own = b.stand === 'L' ? -sp : sp; // turned to a right-handed batter's view
    const pullDeg = own; // minus: the pull side
    for (let k = 0; k < REPS; k++) {
      g.bases = [null, null, null]; g.outs = 0;
      const play = B3.ball.inPlay(g, { ev: b.ev, la: b.la, sp: own, pull: -own }, null);
      if (play.foul) continue;
      const r2 = b.res === 'double' ? 1 : 0, e2 = play.code === '2B' ? 1 : 0;
      t.n++; t.rh += TB[b.res] ? 1 : 0; t.eh += ETB[play.code] ? 1 : 0; t.r2 += r2; t.e2 += e2;
      if (corner) { t.cr += r2; t.ce += e2; }
      if (b.la < 10 && Math.abs(b.sp) <= 45) {
        gb.n++; if (b.loc === (b.stand === 'R' ? '5' : '3')) gb.real++; if (play.fielder === '3B') gb.eng++;
        gb.rh += TB[b.res] ? 1 : 0; gb.eh += ETB[play.code] ? 1 : 0;
      }
      if (b.la >= 10 && b.res !== 'home_run' && Math.abs(b.sp) <= 45) {
        const pull = b.stand === 'R' ? '7' : '9', opp = b.stand === 'R' ? '9' : '7';
        const rl = b.loc === pull ? 'pull' : b.loc === '8' ? 'center' : b.loc === opp ? 'oppo' : null;
        const el = play.fielder === 'LF' ? 'pull' : play.fielder === 'CF' ? 'center' : play.fielder === 'RF' ? 'oppo' : null;
        if (rl && el) { air.n++; air.real[rl]++; air.eng[el]++; }
        const dd = dir[pullDeg < -15 ? 'pull' : pullDeg > 15 ? 'oppo' : 'center'];
        dd[0]++; dd[1] += TB[b.res] ? 1 : 0; dd[2] += ETB[play.code] ? 1 : 0;
      }
    }
  }
  const f3 = (x) => x.toFixed(3).replace(/^0/, ''), pc = (x, n) => (100 * x / n).toFixed(1);
  console.log('Real: MLB\'s balls through the engine\'s fielding (MLB / engine)' + (opt('of', null) ? ', outfield corners ' + opt('of') : '') + (opt('if', null) ? ', infield corners ' + opt('if') : ''));
  console.log('  hits per ball ' + f3(t.rh / t.n) + ' / ' + f3(t.eh / t.n) + '; doubles ' + pc(t.r2, t.n) + ' / ' + pc(t.e2, t.n) + '% of balls (corners ' +
    pc(t.cr, t.n) + ' / ' + pc(t.ce, t.n) + ', gaps ' + pc(t.r2 - t.cr, t.n) + ' / ' + pc(t.e2 - t.ce, t.n) + ')');
  console.log('  grounders: the pull-side corner fields ' + pc(gb.real, gb.n) + ' / ' + pc(gb.eng, gb.n) + '%, hits ' + f3(gb.rh / gb.n) + ' / ' + f3(gb.eh / gb.n));
  console.log('  air balls fielded pull / center / opposite: ' + ['pull', 'center', 'oppo'].map((k) => pc(air.real[k], air.n)).join(' / ') + ' / engine ' +
    ['pull', 'center', 'oppo'].map((k) => pc(air.eng[k], air.n)).join(' / '));
  console.log('  air balls\' hits by direction: ' + ['pull', 'center', 'oppo'].map((k) => k + ' ' + f3(dir[k][1] / dir[k][0]) + ' / ' + f3(dir[k][2] / dir[k][0])).join(', '));
}

// The engine's own balls in play from games between rated test teams: { ev, la, sp toward his pull side, res }.
function ownBalls(B3) {
  const out = [];
  for (let n = 0; n < GAMES; n++) {
    const g = B3.game.sim(Object.assign(ratedPair(B3.rng.create('teams:1:' + n)), { type: 'regular', rng: B3.rng.create('1:' + n) }));
    let last = null;
    for (const e of g.log) {
      if (e.e === 'pitch') { last = e; continue; }
      if (e.e !== 'pa' || !last || last.r !== 'X' || last.ev === undefined || ['K', 'BB', 'HBP'].indexOf(e.res) >= 0) continue;
      const pl = g.teams[0].players[e.b] || g.teams[1].players[e.b], pp = g.teams[0].players[e.p] || g.teams[1].players[e.p];
      const side = pl.bats === 'S' ? (pp && pp.throws === 'R' ? 'L' : 'R') : pl.bats;
      out.push({ ev: last.ev, la: last.la, sp: side === 'L' ? -last.sp : last.sp, res: e.res });
    }
  }
  return out;
}

function sprayPart(real, own) {
  const E = [-45, -40, -35, -25, -15, -5, 5, 15, 25, 35, 40, 45.01];
  const bin = (x) => { for (let i = 0; i < E.length - 1; i++) if (x >= E[i] && x < E[i + 1]) return i; return -1; };
  const mk = () => ({ GB: E.slice(1).map(() => 0), LD: E.slice(1).map(() => 0), FB: E.slice(1).map(() => 0) });
  const R = mk(), G = mk();
  for (const b of real) {
    const t = typ(b.la);
    if (t === 'PU' || b.sp === null || b.res === 'home_run') continue;
    let sp = b.sp;
    if (Math.abs(sp) > 45) { if (/out|play/.test(b.res) && t !== 'GB') continue; sp = Math.sign(sp) * 44.9; }
    const i = bin(b.stand === 'L' ? -sp : sp); if (i >= 0) R[t][i]++;
  }
  for (const b of own) { const t = typ(b.la); if (t === 'PU' || b.res === 'HR') continue; const i = bin(b.sp); if (i >= 0) G[t][i]++; }
  console.log('Spray: fair balls by direction, % of the type (minus: the pull side), MLB where fielded / the engine\'s own where hit');
  console.log('        ' + E.slice(0, -1).map((e, i) => (e + '..' + Math.round(E[i + 1])).padStart(7)).join(''));
  for (const t of ['GB', 'LD', 'FB']) {
    const sr = R[t].reduce((a, b) => a + b, 0), sg = G[t].reduce((a, b) => a + b, 0);
    console.log('  ' + t + ' MLB ' + R[t].map((x) => (100 * x / sr).toFixed(1).padStart(7)).join(''));
    console.log('  ' + t + ' eng ' + G[t].map((x) => (100 * x / sg).toFixed(1).padStart(7)).join(''));
  }
}

function cellsPart(real, own) {
  const EVB = [0, 80, 90, 95, 100, 105, 200], LAB = [-90, -10, 0, 10, 20, 25, 30, 35, 40, 50, 90];
  const cell = (ev, la) => { let i = 0; while (ev >= EVB[i + 1]) i++; let j = 0; while (la >= LAB[j + 1]) j++; return [i, j]; };
  const mk = () => EVB.slice(1).map(() => LAB.slice(1).map(() => ({ n: 0, d: 0 })));
  const R = mk(), G = mk();
  for (const b of real) { const [i, j] = cell(b.ev, b.la); R[i][j].n++; if (b.res === 'double') R[i][j].d++; }
  for (const b of own) { const [i, j] = cell(b.ev, b.la); G[i][j].n++; if (b.res === '2B') G[i][j].d++; }
  const nR = real.length, nG = own.length;
  console.log('Cells: share of balls % MLB/engine, doubles % of the cell MLB/engine; rows exit speed from ' + EVB.slice(0, -1).join(', ') +
    ' mph, columns launch angle from ' + LAB.slice(0, -1).join(', '));
  EVB.slice(1).forEach((_, i) => console.log(String(EVB[i]).padStart(5) + ' ' + LAB.slice(1).map((__, j) => {
    const r = R[i][j], g = G[i][j];
    return ((100 * r.n / nR).toFixed(1) + '/' + (100 * g.n / nG).toFixed(1) + ' ' + (r.n ? (100 * r.d / r.n).toFixed(0) : '-') + '/' + (g.n ? (100 * g.d / g.n).toFixed(0) : '-')).padEnd(15);
  }).join('')));
  let a = 0, b = 0, c = 0, d = 0;
  EVB.slice(1).forEach((_, i) => LAB.slice(1).forEach((__, j) => {
    const r = R[i][j], g = G[i][j], rr = r.n ? r.d / r.n : 0, gr = g.n ? g.d / g.n : 0;
    a += r.n / nR * rr; b += g.n / nG * gr; c += g.n / nG * rr; d += r.n / nR * gr;
  }));
  console.log('  doubles per ball in play: MLB ' + (100 * a).toFixed(2) + '%, the engine ' + (100 * b).toFixed(2) + '%; the engine\'s mix at MLB\'s rates ' +
    (100 * c).toFixed(2) + '%, MLB\'s mix at the engine\'s rates ' + (100 * d).toFixed(2) + '%');
}

const B3 = load();
const real = readReal(DIR);
console.log('MLB balls in play: ' + real.length + ' (' + DIR + ')');
if (PARTS.indexOf('real') >= 0) realPart(B3, real);
if (PARTS.indexOf('spray') >= 0 || PARTS.indexOf('cells') >= 0) {
  const own = ownBalls(B3);
  console.log('The engine\'s own balls in play: ' + own.length + ' (' + GAMES + ' games, rated test teams)');
  if (PARTS.indexOf('spray') >= 0) sprayPart(real, own);
  if (PARTS.indexOf('cells') >= 0) cellsPart(real, own);
}
