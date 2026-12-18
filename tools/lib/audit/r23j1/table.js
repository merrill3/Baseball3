// R2.3j1: the grid's table from out/grid/*.txt, *.perpitch.json, *.ledger.json and out/lift/*.json. node table.js [--md]
// Ledger parts are printed as moves against the base point (m0s2.25, today's engine), runs a team-game; a move past 0.05 is starred.
'use strict';
const fs = require('fs');
const path = require('path');
const D = path.join(__dirname, 'out', 'grid'), LD = path.join(__dirname, 'out', 'lift');
const names = fs.readdirSync(D).filter((f) => /^(m\d+s[\d.]+|h\w+)\.txt$/.test(f)).map((f) => f.slice(0, -4)).filter((n) => fs.existsSync(path.join(D, n + '.ledger.json')))
  .sort((a, b) => { const p = (n) => (n.match(/m(\d+)s([\d.]+)/) || [0, 99, 0]).slice(1).map(Number); const [am, as] = p(a), [bm, bs] = p(b); return am - bm || bs - as; });
const num = (re, s) => { const m = s.match(re); return m ? Number(m[1]) : null; };
const parts = (j) => {
  const r = j.rolled, sum = (k) => r[k].rate + r[k].context + r[k].advance, g = (n) => j.groups.find((x) => x.group.startsWith(n));
  const tot = (k) => j.groups.reduce((s, x) => s + x[k], 0);
  return { K: sum('strikeouts'), GB: sum('GB'), LD: sum('LD'), FB: sum('FB'), PU: sum('PU'), BB: sum('walks + HBP'), adv: j.totals.adv,
    quality: tot('quality'), conv: tot('conversion'), count: tot('count'), convLD: g('liners').conversion, convFB95: g('fly balls 25-50 deg, 95+').conversion,
    convSoftGB: g('soft grounders').conversion, gap: j.runs.eng_re - j.runs.mlb_re };
};
const rows = names.map((n) => {
  const t = fs.readFileSync(path.join(D, n + '.txt'), 'utf8');
  const pp = JSON.parse(fs.readFileSync(path.join(D, n + '.perpitch.json'), 'utf8'));
  const lj = JSON.parse(fs.readFileSync(path.join(D, n + '.ledger.json'), 'utf8'));
  const oppoLine = t.split('\n').find((l) => l.startsWith('oppo '));
  const lw = [1, 2].map((s) => { const f = path.join(LD, n + '.s' + s + '.json'); return fs.existsSync(f) && fs.statSync(f).size ? JSON.parse(fs.readFileSync(f, 'utf8')) : null; });
  return { n, point: t.split('\n')[0].replace('point: ', ''),
    runs: num(/runs ([\d.]+),/, t), hr: num(/HR ([\d.]+) a team-game/, t), la: num(/mean LA ([\d.]+) \(/, t),
    oppo: num(/^oppo\s+([\d.]+) %/m, t), oppoHR: num(/HR ([\d.]+) %; HR on 95\+/, oppoLine || ''), oppoHR95: num(/HR on 95\+ ([\d.]+) %/, oppoLine || ''),
    oppo100: 100 * pp.fly.oppo100, slope: num(/^all .*about (-?[\d.]+) runs per 600 PA/m, t),
    liftShare: num(/^\s+lift\s+([\d.]+) %/m, t), tmShare: num(/^\s+tm\s+([\d.]+) %/m, t), withoutLift: num(/without lift\s+([\d.]+) %/, t),
    mEv: pp.misread.slope.ev.b, mWh: 100 * pp.misread.slope.whiff.b, mOppo: 100 * pp.misread.slope.oppo.b,
    depthOppo: pp.fly.dirDepth ? pp.fly.dirDepth.oppo : null, depthPull: pp.fly.dirDepth ? pp.fly.dirDepth.pulled : null,
    L: parts(lj), lw };
});
const base = rows.find((r) => r.n === 'm0s2.25');
const f = (x, d) => (x === null || x === undefined || !Number.isFinite(x) ? '-' : x.toFixed(d));
const sg = (x, d) => (x === null || !Number.isFinite(x) ? '-' : (x >= 0 ? '+' : '') + x.toFixed(d));
const md = process.argv.includes('--md');
const line = (cells) => (md ? '| ' + cells.join(' | ') + ' |' : cells.map((c, i) => String(c).padStart(i ? 10 : 12)).join(''));
console.log(line(['point', 'misLate', 'sprayLA', 'runs', 'HR', 'mean LA', 'oppo %', 'oppo HR %', '(95+)', 'oppo 100+', 'slope', 'worth s1/s2', 'misread EV', 'whiff', 'lift-sent %']));
if (md) console.log('|' + '---|'.repeat(15));
for (const r of rows) {
  const p = Object.fromEntries(r.point.split(',').map((kv) => kv.split('=')));
  console.log(line([r.n, p.misLate, p.sprayLA, f(r.runs, 3), f(r.hr, 3), f(r.la, 2), f(r.oppo, 1), f(r.oppoHR, 1), f(r.oppoHR95, 1), f(r.oppo100, 1), f(r.slope, 1),
    r.lw.map((x) => (x ? f(x.worth, 2) : '-')).join('/'), sg(r.mEv, 3), sg(r.mWh, 2), f(r.liftShare, 1)]));
}
console.log(md ? '\nLedger moves against m0s2.25 (runs a team-game; * past 0.05):\n' : '\nledger moves against m0s2.25 (runs a team-game; * past 0.05)');
const LK = ['gap', 'K', 'GB', 'LD', 'FB', 'PU', 'BB', 'adv', 'count', 'quality', 'conv', 'convLD', 'convFB95', 'convSoftGB'];
console.log(line(['point'].concat(LK)));
if (md) console.log('|' + '---|'.repeat(LK.length + 1));
for (const r of rows) console.log(line([r.n].concat(LK.map((k) => { const d = r.L[k] - base.L[k]; return sg(d, 3) + (Math.abs(d) > 0.05 ? '*' : ''); }))));
fs.writeFileSync(path.join(__dirname, 'out', 'grid.json'), JSON.stringify(rows, null, 1) + '\n');
