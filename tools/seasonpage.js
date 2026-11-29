// The season page (M2 step 2.2, Session 38; the owner's choice: look at a simmed season on a private web page before
// M3's screens): plays (or loads) one season and writes a page of its standings, leaders by league and overall,
// sortable player and team tables, and its realism rows (tools/lib/seasonreal.js). Checks nothing.
// Usage: node tools/seasonpage.js [--seed=1] [--load=save.json (from tools/seasontest.js --save)] [--out=DIR]
// Writes DIR/index.html (tools/lib/seasonpage.html) and DIR/season.json (the page fetches it).
'use strict';
const fs = require('fs');
const path = require('path');
const { loadCore } = require('./lib/load');

function args() {
  const a = process.argv.slice(2);
  const opt = (k, d) => { const x = a.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
  return { seed: opt('seed', '1'), load: opt('load', null), out: opt('out', 'season-page') };
}

const r3 = (x) => Math.round(x * 1000) / 1000, r1 = (x) => Math.round(x * 10) / 10, r2 = (x) => Math.round(x * 100) / 100;
const pc = (a, b) => (b ? r1(100 * a / b) : null);

function main() {
  const o = args();
  const B3 = loadCore();
  let S, seed = o.seed, ms = null;
  if (o.load) { const d = JSON.parse(fs.readFileSync(o.load, 'utf8')); seed = d.seed; S = d.season; }
  const L = B3.league.create(seed);
  if (!S) { S = B3.season.create(L); const t = Date.now(); B3.season.sim(L, S); ms = Date.now() - t; }
  const C = B3.stats.constants(L, S);
  const W = B3.war.season(L, S); // step 2.3 (Session 39): FanGraphs-style WAR
  const by = {};
  for (const t of L.teams) for (const k of ['regulars', 'bench', 'starters', 'relievers', 'reserves']) for (const p of t.org[k]) by[p.id] = p;
  const diagB = (id) => {
    const d = S.diag.bat[id];
    if (!d) return {};
    const m = d.bip ? d.la / d.bip : 0;
    return { chase: pc(d.osw, d.o), slChase: pc(d.slsw, d.sl), whiff: pc(d.wh, d.sw), sq: pc(d.sq, d.c), hard: pc(d.hard, d.bip),
      brl: pc(d.brl, d.bip), ev: d.bip ? r1(d.ev / d.bip) : null, laSd: d.bip ? r1(Math.sqrt(Math.max(0, d.la2 / d.bip - m * m))) : null,
      rvSw: r1(d.rvs), rvTk: r1(d.rvt) };
  };
  const diagP = (id) => {
    const d = S.diag.pit[id];
    if (!d) return {};
    return { chase: pc(d.osw, d.o), whiff: pc(d.wh, d.sw), zone: pc(d.z, d.n), hard: pc(d.hard, d.bip), brl: pc(d.brl, d.bip),
      ev: d.bip ? r1(d.ev / d.bip) : null, rv: r1(-(d.rvs + d.rvt)) };
  };
  const warB = (id) => { const w = W.bat[id]; return w ? { WAR: r1(w.war), wbat: r1(w.batting), wbsr: r1(w.bsr), wfld: r1(w.fld), wfrm: r1(w.frame), wpos: r1(w.pos) } : {}; };
  const hitters = B3.stats.players(L, S, 'bat', C).map((r) => {
    const p = by[r.id], l = r.line, x = r.rate;
    return Object.assign({ id: r.id, name: r.name, team: r.team, lg: r.league, pos: r.pos, age: p.age, bats: p.bats, q: r.qualified ? 1 : 0,
      G: l.G, PA: l.PA, AB: l.AB, R: l.R, H: l.H, '2B': l['2B'], '3B': l['3B'], HR: l.HR, RBI: l.RBI, BB: l.BB, HBP: l.HBP, K: l.K, SB: l.SB, CS: l.CS,
      AVG: r3(x.AVG), OBP: r3(x.OBP), SLG: r3(x.SLG), OPS: r3(x.OPS), OPSp: Math.round(x.OPSplus), wOBA: r3(x.wOBA), wRCp: Math.round(x.wRCplus),
      BABIP: r3(x.BABIP), Kp: r1(x.Kp), BBp: r1(x.BBp), ovr: B3.overall.of(p) }, warB(r.id), diagB(r.id));
  });
  const pitchers = B3.stats.players(L, S, 'pit', C).map((r) => {
    const p = by[r.id], l = r.line, x = r.rate;
    return Object.assign({ id: r.id, name: r.name, team: r.team, lg: r.league, role: p.role, age: p.age, throws: p.throws, q: r.qualified && l.GS >= 10 ? 1 : 0,
      G: l.G, GS: l.GS, W: l.W, L: l.L, SV: l.SV, HLD: l.HLD, BS: l.BS, QS: l.QS, CG: l.CG, IP: x.IP, ip: r2(x.ip), H: l.H, ER: l.ER, HR: l.HR, BB: l.BB, HBP: l.HBP, K: l.K,
      ERA: r2(x.ERA), ERAp: Math.round(x.ERAplus), FIP: r2(x.FIP), WHIP: r2(x.WHIP), Kp: r1(x.Kp), BBp: r1(x.BBp), KBBp: r1(x.KBBp), WAR: W.pit[r.id] ? r1(W.pit[r.id].war) : null, ovr: B3.overall.of(p) }, diagP(r.id));
  });
  const teams = B3.stats.teams(L, S, C).map((t) => {
    const tm = L.byId(t.id), rec = S.teams[t.id];
    return { id: t.id, full: tm.full, city: tm.city, name: tm.name, lg: tm.league, div: tm.division, colors: tm.colors, park: tm.park.name,
      pf: r3(B3.stats.parkFactor(t.id)), expected: tm.expected, ovr: tm.overall, W: rec.W, L: rec.L, RS: rec.RS, RA: rec.RA,
      AVG: r3(t.batRate.AVG), OBP: r3(t.batRate.OBP), SLG: r3(t.batRate.SLG), OPSp: Math.round(t.batRate.OPSplus), HR: t.bat.HR, SB: t.bat.SB,
      ERA: r2(t.pitRate.ERA), FIP: r2(t.pitRate.FIP), Kp: r1(t.pitRate.Kp), BBp: r1(t.pitRate.BBp), SV: t.pit.SV, E: t.fld.E, FPCT: r3(t.fld.FPCT) };
  });
  const leagues = B3.teams.LEAGUES.map((lg) => ({ id: lg.id, name: lg.name }));
  const data = {
    seed: seed, version: B3.VERSION, built: new Date().toISOString().slice(0, 10), seconds: ms === null ? null : r1(ms / 1000),
    games: Object.keys(S.results).length, extra: S.extra.map((x) => Object.assign({ score: S.results[x.id] }, x)),
    constants: { OBP: r3(C.OBP), SLG: r3(C.SLG), ERA: r2(C.ERA), FIP: r2(C.FIP), scale: r3(C.scale), RperPA: r3(C.RperPA),
      w: Object.keys(C.w).reduce((m, k) => { m[k] = r3(C.w[k]); return m; }, {}) },
    leagues: leagues, standings: B3.season.standings(L, S), post: S.post, teams: teams, hitters: hitters, pitchers: pitchers,
    leaders: B3.stats.leaders(L, S, { n: 5 }), cats: B3.stats.CATS, real: require('./lib/seasonreal').rows(B3, L, S),
    injuries: S.injLog.map((x) => ({ day: x.day, team: x.team, name: by[x.id] ? by[x.id].name : x.id, pos: by[x.id] ? by[x.id].pos : '', injury: ((x.side ? x.side + ' ' : '') + x.name).replace(/^./, (c) => c.toUpperCase()),
      list: x.list, days: x.days, season: x.season ? 1 : 0 })),
    moves: S.moves.map((m) => ({ day: m.day, team: m.team, kind: m.kind, name: by[m.id] ? by[m.id].name : m.id,
      note: m.list ? m.list.replace('IL', '') + '-day list' : m['for'] ? 'for ' + (by[m['for']] ? by[m['for']].name : m['for']) : m.better ? 'better than ' + (by[m.better] ? by[m.better].name : m.better) : m.shuttle ? 'bullpen shuttle' : m.emergency ? 'emergency' : '' }))
  };
  fs.mkdirSync(o.out, { recursive: true });
  fs.writeFileSync(path.join(o.out, 'season.json'), JSON.stringify(data));
  fs.copyFileSync(path.join(__dirname, 'lib', 'seasonpage.html'), path.join(o.out, 'index.html'));
  console.log('wrote ' + path.join(o.out, 'index.html') + ' and season.json (' + (JSON.stringify(data).length / 1e3).toFixed(0) + ' KB): ' +
    hitters.length + ' hitters, ' + pitchers.length + ' pitchers');
}

main();
