'use strict';
// R2.3j3f (d): the sweep table. node table.js NAME... [--scr=/tmp/j3f] [--mlb=CACHE] > out/sweep/table.md
// Per point (out/sweep/NAME.*, seasons in SCR/NAME): Lift's slope overall and by power tercile (r23j3e/curve.js), the low tercile's
// slope split into balls in play and the rest (strikeouts, walks, hit by pitch), runs and HR a team-game and the hitters' mean LA
// (r23d4/league.js), pop-ups a team-game (r23j3c/mix.js), the run ledger's gap (tools/runledger.js, RE identity), and the low
// tercile's weak fly balls (25-50 deg, under 80 mph: share of balls in play, hit rate), bloops' hit rate (60-80 mph, 15-35 deg) and
// pulled share of hard air balls (95+ mph, 15-50 deg). MLB's row from --mlb (2024-26). Measuring only.
const fs = require('fs');
const path = require('path');
const L = require('./lib');
const here = __dirname, D = path.join(here, 'out/sweep');
const arg = (k, d) => { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; };
const scr = arg('scr', '/tmp/j3f');
const names = process.argv.slice(2).filter((s) => !s.startsWith('--'));
const rd = (f) => JSON.parse(fs.readFileSync(f, 'utf8'));
const f2 = (x) => (x >= 0 ? '+' : '−') + Math.abs(x).toFixed(2);

function lowParts(hs) {
  const low = hs.filter((h) => h.tercile === 0), balls = low.flatMap((h) => h.balls);
  const share = (f) => 100 * balls.filter(f).length / balls.length;
  const hit = (f) => { const b = balls.filter(f); return 100 * b.filter((x) => x.b > 0).length / b.length; };
  const wfb = (b) => b.la >= 25 && b.la < 50 && b.ev < 80, bloop = (b) => L.isBloop(b.ev, b.la);
  const hardAir = balls.filter((b) => b.ev >= 95 && b.la >= 15 && b.la < 50 && b.pull !== null);
  return {
    bip: L.slopeRuns(low, (h) => (h.w * h.pa - h.rest) / h.pa), rest: L.slopeRuns(low, (h) => h.rest / h.pa),
    wfbShare: share(wfb), wfbHit: hit(wfb), bloopHit: hit(bloop),
    pull: 100 * hardAir.filter((b) => b.dir === 0).length / hardAir.length,
  };
}

(async () => {
  const rows = [];
  const mlb = arg('mlb');
  if (mlb) {
    const { hs } = await L.load(mlb);
    const g = (t) => L.slopeRuns(t === null ? hs : hs.filter((h) => h.tercile === t), (h) => h.w);
    const p = lowParts(hs);
    rows.push(['MLB 2024-26', f2(g(null)), f2(g(0)), f2(p.bip) + ' / ' + f2(p.rest), f2(g(1)), f2(g(2)), '4.3–4.6', '1.07–1.21', '—', '2.66', '—',
      p.wfbShare.toFixed(1) + ' / ' + p.wfbHit.toFixed(1), p.bloopHit.toFixed(1), p.pull.toFixed(1)]);
  }
  for (const name of names) {
    const c = rd(path.join(D, name + '.curve.json')).groups;
    const t = fs.readFileSync(path.join(D, name + '.txt'), 'utf8').match(/runs ([\d.]+), HR ([\d.]+) a team-game; mean LA ([\d.]+)/);
    const pu = rd(path.join(D, name + '.mix.json')).all.perGame.PU.toFixed(2);
    const led = rd(path.join(D, name + '.ledger.json')).runs, gap = led.eng_re - led.mlb_re;
    const p = lowParts((await L.load(path.join(scr, name))).hs);
    rows.push([name, f2(c.all.slope), f2(c.low.slope), f2(p.bip) + ' / ' + f2(p.rest), f2(c.middle.slope), f2(c.high.slope), t[1], t[2], t[3], pu,
      f2(gap), p.wfbShare.toFixed(1) + ' / ' + p.wfbHit.toFixed(1), p.bloopHit.toFixed(1), p.pull.toFixed(1)]);
  }
  console.log('| point | slope all | low | low: in play / rest | middle | high | runs | HR | mean LA | pop-ups | ledger gap | low weak FB % / hit % | low bloop hit % | low hard air pulled % |');
  console.log('|' + '---|'.repeat(14));
  for (const r of rows) console.log('| ' + r.join(' | ') + ' |');
})();
