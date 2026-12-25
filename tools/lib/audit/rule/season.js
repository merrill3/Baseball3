// One season of a copy of the repo, as the judge and the by-pitch card read it (R2.4 step 1b; r24b2/season.js made general): the
// league line, every pitch type's rates by batter's side and role (the card's rows, map rule 9b), each type's median movement, the arsenals (arsenal.js) the choice by side, count and moment (choice.js) and strikes by count (count.js).
//   node tools/lib/audit/rule/season.js prepare COPY [FROM]      a salted copy (js, tools, index.html) of this repo, or of FROM, to play from
//   node tools/lib/audit/rule/season.js SEED OUT.json --root=COPY [--levers='{"TYPE.ST.reach":1.085,"CPU.pitch.use.SL":1.1}'] [--rule=RULE.json] [--unsalted]
//        [--dump=DIR] every pitch's place and pitcher, and whiffs by pitch (ARM-SEED.best.json), for a fit; [--last=X.best.json] another season's whiffs pick the best pitch
// Salted: every pitcher's own movement draws hang on the seed ("SEED-" before the id), as every fit and judge since R2.4a. OUT is
// named ARM-SEED.json. A lever is a path in B3.tune. A seed that isn't spent (seeds.json) is played only for a rule that lists it;
// a judge seed only once the rule is committed, and the season then carries the rule's stamp, which the judge checks.
'use strict';
const fs = require('fs'), path = require('path'), crypto = require('crypto');
const HERE = path.resolve(__dirname, '..', '..', '..', '..');
const L = require('./lib');
const a = process.argv.slice(2), pos = a.filter((x) => !x.startsWith('--')), opt = {};
for (const x of a) if (x.startsWith('--')) { const i = x.indexOf('='); opt[i < 0 ? x.slice(2) : x.slice(2, i)] = i < 0 ? true : x.slice(i + 1); }
const stop = (m) => { console.log('STOPPED: ' + m); process.exit(2); };

if (process.env.B3_RULE_TWEAK) { // loaded into the engine's sandbox by tools/lib/load.js (B3_TWEAK)
  module.exports = (B3) => {
    B3.SALT = process.env.B3_RULE_TWEAK === 'salted' ? process.env.SALT : undefined;
    const lev = JSON.parse(process.env.LEVERS || '{}');
    for (const k in lev) {
      const p = k.split('.'), last = p.pop(); let o = B3.tune;
      for (const x of p) { o = o && o[x]; }
      if (!o || typeof o !== 'object') throw new Error('no lever ' + k);
      o[last] = lev[k];
    }
    if (B3.tune.moveClear) B3.tune.moveClear();
    const G = globalThis.__b3rule = { B3, w: require('../../leagueline.js').watch(B3), choice: require(process.env.B3_RULE_CHOICE).watch(B3) }, cr = B3.season.create;
    B3.season.create = function (Lg) { const S = cr.apply(this, arguments); G.L = Lg; G.S = S; return S; };
  };
} else if (pos[0] === 'prepare') prepare(path.resolve(pos[1]), path.resolve(pos[2] || HERE)); else play();

function prepare(copy, from) {
  if (fs.existsSync(copy)) stop(copy + ' is already there');
  fs.mkdirSync(copy, { recursive: true });
  for (const f of ['js', 'tools', 'index.html']) fs.cpSync(path.join(from, f), path.join(copy, f), { recursive: true, filter: (s) => !/\/(seasons|e2e|kit-[0-9a-f]+)$/.test(s) });
  const f = path.join(copy, 'js/core/ratings.js'), s = fs.readFileSync(f, 'utf8'); let n = 0;
  const out = s.replace(/\{ id: String\(id\) \+ '\|' \+ type/, () => { n++; return "{ id: (B3.SALT || '') + String(id) + '|' + type"; });
  if (n !== 1) stop('ratings.js\'s residOf is not where the salt goes: look at r24a2/salted.sh');
  // Hitters' hidden draws too (04jb packet 2, state.md 513), where the engine has them.
  if (s.includes('function hiddenZ')) { if (out.split('idZ({ id: String(id) }').length !== 2) stop('ratings.js\'s hiddenZ is not where the salt goes'); }
  fs.writeFileSync(f, out.replace('idZ({ id: String(id) }', "idZ({ id: (B3.SALT || '') + String(id) }"));
  console.log('a salted copy in ' + copy + ', engine ' + engineOf(copy));
}
// The rules' and formulas' fingerprint: every file of js/core, the salt line aside.
function engineOf(root) {
  const h = crypto.createHash('sha256'), d = path.join(root, 'js/core');
  for (const f of fs.readdirSync(d).sort()) h.update(f + '\n' + fs.readFileSync(path.join(d, f), 'utf8').split("(B3.SALT || '') + ").join(''));
  return h.digest('hex').slice(0, 12);
}

function stampFor(seed) {
  const log = JSON.parse(fs.readFileSync(path.join(__dirname, 'seeds.json'), 'utf8')), spent = log.spent.some((x) => L.seeds(x.seeds).includes(seed));
  if (!opt.rule) { if (!spent) stop('seed ' + seed + ' is not spent: play it only for a rule that lists it (--rule=RULE.json)'); return null; }
  const R = require('./rule'), rule = R.load(opt.rule), sh = (...x) => require('child_process').execFileSync('git', x, { cwd: HERE, encoding: 'utf8' }).trim();
  if (log.reserved.some((x) => L.seeds(x.seeds).includes(seed))) stop('seed ' + seed + ' is reserved');
  if (!L.seeds(rule.seeds.judge).includes(seed)) { if (!spent && !L.seeds(rule.seeds.fit).includes(seed)) stop('seed ' + seed + ' is not in that rule'); return null; }
  if (spent) stop('judge seed ' + seed + ' is already spent');
  const f = path.relative(HERE, path.resolve(opt.rule)), dirty = sh('status', '--porcelain', '--', f), c = sh('log', '-1', '--format=%H', '--', f);
  if (!c || dirty) stop('the rule isn\'t committed as it stands: commit it before the first judge season');
  return { file: f, commit: c, blob: sh('hash-object', f), made: new Date().toISOString() };
}

function play() {
  const seed = pos[0], out = pos[1], root = path.resolve(opt.root || HERE), salted = !opt.unsalted;
  if (!/^\d+$/.test(seed || '') || !out) stop('usage: see the top of tools/lib/audit/rule/season.js');
  if (salted && !fs.readFileSync(path.join(root, 'js/core/ratings.js'), 'utf8').includes('B3.SALT')) stop(root + ' is not a salted copy: season.js prepare COPY, then --root=COPY (or --unsalted)');
  const stamp = stampFor(+seed);
  if (salted) process.env.SALT = seed + '-';
  process.env.LEVERS = opt.levers || '{}'; process.env.B3_TWEAK = __filename; process.env.B3_RULE_TWEAK = salted ? 'salted' : 'unsalted'; process.env.B3_RULE_CHOICE = path.join(__dirname, 'choice.js');
  delete require.cache[__filename];
  const P = require(path.join(root, 'tools/pitchladder.js')), LL = require(path.join(root, 'tools/lib/leagueline.js'));
  const RV = JSON.parse(fs.readFileSync(path.join(root, 'tools/lib/audit/r21f-targets.json'), 'utf8')).rv['2025'], WT = JSON.parse(fs.readFileSync(path.join(__dirname, 'mlb-card.json'), 'utf8')).woba;
  const { rows, bad } = P.play({ games: 2430, seed }), { B3, L: Lg, S } = globalThis.__b3rule, line = LL.line(B3, Lg, S, globalThis.__b3rule.w, 0, 0);
  for (const k in line) if (k === 'league.seconds' || k === 'league.save_mb' || k.startsWith('real.') || k.startsWith('league.hr_leader')) delete line[k];
  const { types, move } = tally(rows, RV, WT), b = B3.stats.constants(Lg, S).bat;
  line.babip = (b.H - b.HR) / (b.AB - b.K - b.HR + (b.SF || 0)); line.whiff = types.all.whiff;
  const starter = {}; for (const r of rows) if (r.start) starter[r.g + '|' + r.pid] = 1;
  const arsenal = require('./arsenal').read(rows, starter, B3, S);
  const last = opt.last ? JSON.parse(fs.readFileSync(opt.last, 'utf8')) : null, ch = require('./choice').read(rows, globalThis.__b3rule.choice, WT, last), choice = ch.out;
  if (opt.dump) { const d = ch.dump(); fs.mkdirSync(opt.dump, { recursive: true }); const f = path.join(opt.dump, path.basename(out, '.json')); fs.writeFileSync(f + '.bin', d.bytes); fs.writeFileSync(f + '.units.json', JSON.stringify(d.units)); fs.writeFileSync(f + '.best.json', JSON.stringify(ch.best)); }
  fs.mkdirSync(path.dirname(path.resolve(out)), { recursive: true });
  fs.writeFileSync(out, JSON.stringify({ seed, align: bad.align, engine: engineOf(root), salted, levers: opt.levers || null, rule: stamp, line, types, move, arsenal, choice, count: require('./count').read(rows) }));
  console.log(out, 'align', bad.align, 'runs', line['league.runs'].toFixed(3));
}

// Rates from pitchladder.js's rows. Batted balls: ground under 10 degrees, liner 10 to 25, fly to 50, popup over.
function tally(rows, RV, WT) {
  const HIT = { single: 1, double: 1, triple: 1, home_run: 1 }, NOAB = { walk: 1, hit_by_pitch: 1, sac_fly: 1, sac_bunt: 1, catcher_interf: 1 }, cells = {}, U = {}, starter = {}, types = {}, move = {};
  const med = (v) => { v.sort((x, y) => x - y); return v.length ? (v[(v.length - 1) >> 1] + v[v.length >> 1]) / 2 : null; }, pct = (x, y) => (y ? 100 * x / y : null);
  const blank = () => ({ n: 0, sw: 0, wh: 0, iz: 0, oz: 0, ozsw: 0, izsw: 0, take: 0, cs: 0, rv: 0, rvn: 0, bip: 0, ev: 0, la: 0, hard: 0, gb: 0, ld: 0, fb: 0, pu: 0, ab: 0, h: 0, pa: 0, wv: 0 });
  const add = (c, r) => {
    c.n++; c.sw += r.swing; c.wh += r.whiff; c.iz += r.zone === 1 ? 1 : 0;
    if (r.zone === 2) { c.oz++; c.ozsw += r.swing; } else c.izsw += r.swing;
    if (!r.swing) { c.take++; if (r.res === 'C') c.cs++; }
    const v = RV[r.c] ? RV[r.c][r.res] : NaN; if (Number.isFinite(v)) { c.rv += v; c.rvn++; }
    if (r.inplay && Number.isFinite(r.ev) && Number.isFinite(r.la)) { c.bip++; c.ev += r.ev; c.la += r.la; if (r.ev >= 95) c.hard++; if (r.la < 10) c.gb++; else if (r.la <= 25) c.ld++; else if (r.la <= 50) c.fb++; else c.pu++; }
    if (r.evt) { if (!NOAB[r.evt]) { c.ab++; if (HIT[r.evt]) c.h++; } if (r.evt !== 'sac_bunt' && r.evt !== 'catcher_interf') { c.pa++; c.wv += WT[r.evt] || 0; } }
  };
  const rates = (c) => ({ n: c.n, whiff: pct(c.wh, c.sw), swing: pct(c.sw, c.n), chase: pct(c.ozsw, c.oz), zswing: pct(c.izsw, c.iz), zone: pct(c.iz, c.n), cstake: pct(c.cs, c.take), rv100: pct(c.rv, c.rvn), bip: c.bip, ev: c.bip ? c.ev / c.bip : null,
    la: c.bip ? c.la / c.bip : null, hard: pct(c.hard, c.bip), ground: pct(c.gb, c.bip), liner: pct(c.ld, c.bip), fly: pct(c.fb, c.bip), popup: pct(c.pu, c.bip), avg: c.ab ? c.h / c.ab : null, woba: c.pa ? c.wv / c.pa : null });
  for (const r of rows) if (r.start) starter[r.g + '|' + r.pid] = 1; // r.start marks a starter's first pitch only
  for (const r of rows) {
    const side = r.stand === r.throws ? 'same' : 'opp', role = starter[r.g + '|' + r.pid] ? 'SP' : 'RP';
    for (const k of [r.type, r.type + '|' + side, r.type + '|' + role, 'all', 'all|' + side, 'all|' + role]) add(cells[k] || (cells[k] = blank()), r);
    const u = U[r.pid + '|' + r.type] || (U[r.pid + '|' + r.type] = { t: r.type, n: 0, vs: 0, is: 0, hs: 0 });
    u.n++; u.vs += r.v; u.is += r.ivb; u.hs += r.hb;
  }
  for (const k in cells) { const x = k.split('|')[1]; types[k] = rates(cells[k]); types[k].usage = pct(cells[k].n, cells[x ? 'all|' + x : 'all'].n); }
  for (const k in U) { const u = U[k]; if (u.n < 100) continue; const m = move[u.t] || (move[u.t] = { v: [], ivb: [], hb: [] }); m.v.push(u.vs / u.n); m.ivb.push(u.is / u.n); m.hb.push(u.hs / u.n); }
  for (const t in move) { const m = move[t]; move[t] = { units: m.v.length, v: med(m.v), ivb: med(m.ivb), hb: med(m.hb) }; }
  return { types, move };
}
