// R2.3j3d (c): the sweep table. node table.js NAME... (C3 first): for each point, Lift's paired worth (seeds 1 and 2, their mean; split.js)
// and its four largest parts by the 0 side's ball (hard and soft fly balls, hard grounders, strikeouts), the paired Lift shift out front
// against deep (fifth 5 and fifth 1), the engine's high - low attack tercile LA gap per degree out front and deep (attack.js; MLB .08 /
// .76), runs, HR and mean LA (league.js), pop-ups and 95+ fly balls a team-game, and the run ledger (its contact count part, the
// contact groups' total, and the six groups' counts; levtab.js's reading). --md prints a markdown table. Measuring only.
'use strict';
const fs = require('fs'), path = require('path');
const R = path.join(__dirname, 'out');
const md = process.argv.includes('--md');
const pts = process.argv.slice(2).filter((s) => !s.startsWith('--'));
const J = (p) => (fs.existsSync(p) ? JSON.parse(fs.readFileSync(p, 'utf8')) : null);
const short = { 'hard grounders (90+, <10)': 'hardGB', 'liners (10-25 deg)': 'LD', 'soft grounders (<90 mph, <10 deg)': 'softGB', 'pop-ups (50+ deg)': 'PU',
  'fly balls 25-50 deg, <95 mph': 'softFB', 'fly balls 25-50 deg, 95+ mph': 'hardFB' };
const order = ['softGB', 'hardGB', 'LD', 'softFB', 'hardFB', 'PU'];
const f = (x, d = 2) => (x === null || x === undefined || !Number.isFinite(x) ? '-' : (x >= 0 ? '+' : '') + x.toFixed(d));
const rows = [];
for (const p of pts) {
  const s = [1, 2].map((k) => J(path.join(R, 'split', p + '.s' + k + '.json'))).filter(Boolean);
  const av = (fn) => (s.length ? s.reduce((a, o) => a + fn(o), 0) / s.length : null);
  const part = (k) => av((o) => (o.paired['base ' + k] ? o.paired['base ' + k].worth : 0));
  const sh = (i) => av((o) => { const x = o.shift.find((z) => z.fifth === i); return x ? x.dLAup : NaN; });
  const txt = fs.existsSync(path.join(R, 'pts', p + '.txt')) ? fs.readFileSync(path.join(R, 'pts', p + '.txt'), 'utf8') : '';
  const m = txt.match(/runs ([\d.]+), HR ([\d.]+) a team-game; mean LA ([\d.]+)/);
  const mix = J(path.join(R, 'pts', p + '.mix.json')), at = J(path.join(R, 'pts', p + '.attack.json')), L = J(path.join(R, 'pts', p + '.ledger.json'));
  let led = null;
  if (L) { const g = {}; for (const r of L.groups) g[short[r.group]] = r; led = { count: order.reduce((a, k) => a + g[k].count, 0), sum: ['rate', 'ctx', 'adv'].reduce((a, k) => a + L.totals[k], 0), gap: L.runs.eng_re - L.runs.mlb_re }; }
  rows.push({ p, seeds: s.map((o) => o.worth), worth: av((o) => o.worth), side: av((o) => o.liftSide), hardFB: part('hardFB'), softFB: part('softFB'), hardGB: part('hardGB'), K: part('K'),
    sh5: sh(5), sh1: sh(1), at5: at ? at.gap[4].perAA : null, at1: at ? at.gap[0].perAA : null, runs: m ? +m[1] : null, hr: m ? +m[2] : null, la: m ? +m[3] : null,
    pu: mix ? mix.all.perGame.PU : null, hfb: mix ? mix.all.perGame.hardFB : null, led });
}
const head = ['point', 'worth (s1 / s2)', 'Lift side', 'parts: hardFB', 'softFB', 'hardGB', 'K', 'Lift dLA d5 / d1', 'AA gap/deg d5 / d1', 'runs', 'HR', 'LA', 'PU', '95+ FB', 'ledger count', 'RE gap'];
const cells = rows.map((r) => [r.p, f(r.worth) + ' (' + r.seeds.map((x) => f(x)).join(' / ') + ')', f(r.side), f(r.hardFB), f(r.softFB), f(r.hardGB), f(r.K), f(r.sh5) + ' / ' + f(r.sh1),
  (r.at5 === null ? '-' : r.at5.toFixed(2) + ' / ' + r.at1.toFixed(2)), r.runs === null ? '-' : r.runs.toFixed(3), r.hr === null ? '-' : r.hr.toFixed(3), r.la === null ? '-' : r.la.toFixed(2),
  r.pu === null ? '-' : r.pu.toFixed(2), r.hfb === null ? '-' : r.hfb.toFixed(2), r.led ? f(r.led.count, 3) : '-', r.led ? f(r.led.gap, 3) : '-']);
if (md) { console.log('| ' + head.join(' | ') + ' |'); console.log('|' + head.map(() => '---').join('|') + '|'); for (const c of cells) console.log('| ' + c.join(' | ') + ' |'); }
else { console.log(head.join(' | ')); for (const c of cells) console.log(c.join(' | ')); }
