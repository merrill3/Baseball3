// The model behind "His season in our park": invented hitters, Diamond Dash parks, and a light
// batted-ball replay (prototype physics, not the game's engine). Spray is degrees from center
// field, plus toward right field (Diamond Dash's convention): -45 is the left-field line.
(function (root) {
  'use strict';

  function five(l, lc, c, rc, r) { return [[-45, l], [-25, lc], [0, c], [25, rc], [45, r]]; }

  // Parks from Diamond Dash's league file (js/core/teams.js): fence [[spray, ft]], wall ft or [[spray, ft]], elevation ft.
  const PARKS = [
    { id: 'lakeshore', name: 'Lakeshore Park', team: 'Orlando Swans', elev: 100,
      fence: five(330, 375, 401, 374, 325), wall: 8, note: 'the league standard, almost a mirror' },
    { id: 'corner', name: 'The Corner Lot', team: 'New York Bodegas', elev: 30,
      fence: [[-45, 335], [-25, 382], [0, 405], [20, 375], [30, 330], [45, 305]],
      wall: [[-45, 8], [10, 8], [20, 26], [45, 26]], note: 'a short right field behind a 26-foot wall' },
    { id: 'loop', name: 'Loop Field', team: 'Chicago Els', elev: 600,
      fence: [[-45, 335], [-25, 372], [0, 400], [12, 404], [16, 414], [26, 410], [30, 370], [45, 318]], wall: 10,
      note: 'the elevated tracks carve a deep pocket in right-center' },
    { id: 'ravine', name: 'The Ravine', team: 'Toronto Raccoons', elev: 300,
      fence: [[-45, 340], [-40, 339], [-35, 340], [-30, 343], [-25, 350], [-20, 360], [-15, 373], [-10, 390], [-5, 412], [0, 440],
        [5, 412], [10, 390], [15, 373], [20, 360], [25, 350], [30, 343], [35, 340], [40, 339], [45, 340]], wall: 12,
      note: 'a triangle: short alleys, a 440-foot point in center' },
    { id: 'incline', name: 'Incline Field', team: 'Pennsylvania Yinzers', elev: 730,
      fence: [[-45, 330], [-25, 375], [-8, 405], [0, 412], [8, 405], [25, 375], [45, 325]], wall: 8,
      note: 'deep center up a grassy hillside' },
    { id: 'prairie', name: 'The Prairie', team: 'Dakota Pheasants', elev: 1470,
      fence: five(332, 382, 412, 382, 332), wall: 6, note: 'the biggest outfield, behind a six-foot wall' },
    { id: 'mesa', name: 'Mesa Field', team: 'New Mexico Chiles', elev: 5310,
      fence: five(330, 375, 402, 375, 330), wall: 8, note: 'a mile up, where fly balls keep going' }
  ];

  function interp(pts, x) {
    if (x <= pts[0][0]) return pts[0][1];
    for (let i = 1; i < pts.length; i++) {
      if (x <= pts[i][0]) { const a = pts[i - 1], b = pts[i]; return a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]); }
    }
    return pts[pts.length - 1][1];
  }
  function fenceAt(p, sp) { return interp(p.fence, Math.max(-45, Math.min(45, sp))); }
  function wallAt(p, sp) { return typeof p.wall === 'number' ? p.wall : interp(p.wall, Math.max(-45, Math.min(45, sp))); }
  // Thin air: about 3% more carry a mile up, measured from the league's middle elevation.
  function carry(p) { return 1 + 0.034 * (p.elev - 700) / 5200; }

  // Invented hitters (sample data). pull: +1 pulls to right field (a lefty), -1 to left field.
  const HITTERS = [
    { id: 'marlow', name: 'Dez Marlow', bats: 'L', pos: 'LF', age: 27, home: 'lakeshore', team: 'Orlando Swans',
      kind: 'Pull-side lift, big raw power', seed: 11, pa: 638, bb: 71, hbp: 6, k: 151,
      ev: 93.6, evSd: 12.5, la: 18, laSd: 22, pull: 1, pullMean: 9, spraySd: 22, speed: 0.35 },
    { id: 'ocampo', name: 'Ilan Ocampo', bats: 'R', pos: 'CF', age: 25, home: 'ravine', team: 'Toronto Raccoons',
      kind: 'Gap to gap, liners and legs', seed: 29, pa: 662, bb: 52, hbp: 4, k: 104,
      ev: 88.6, evSd: 11, la: 13, laSd: 22, pull: -1, pullMean: 2, spraySd: 25, speed: 0.95 },
    { id: 'haverty', name: 'Rook Haverty', bats: 'R', pos: '1B', age: 30, home: 'mesa', team: 'New Mexico Chiles',
      kind: 'High flies, a mile up', seed: 47, pa: 611, bb: 64, hbp: 9, k: 150,
      ev: 90.1, evSd: 12.5, la: 21, laSd: 24, pull: -1, pullMean: 11, spraySd: 20, speed: 0.2 }
  ];

  function rng(seed) {
    let s = seed >>> 0 || 1;
    return function () { s ^= s << 13; s >>>= 0; s ^= s >> 17; s ^= s << 5; s >>>= 0; return s / 4294967296; };
  }
  function normal(r) { let u = 0, v = 0; while (!u) u = r(); v = r(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v); }

  const MONTHS = [['Apr', 30], ['May', 31], ['Jun', 30], ['Jul', 31], ['Aug', 31], ['Sep', 28]];
  function dateOf(f) {
    let d = Math.floor(f * 182);
    for (const m of MONTHS) { if (d < m[1]) return m[0] + ' ' + (d + 1); d -= m[1]; }
    return 'Sep 28';
  }

  // Carry in feet before thin air: about 400 ft at 105 mph and 28 degrees.
  function distance(ev, la) {
    const w = la > 28 ? 30 : 20;
    return Math.max(0, 6.4 * ev - 245) * Math.exp(-(((la - 28) / w) ** 2));
  }
  // Height (ft) at x feet from home for a ball that lands at D: drag makes the way down steeper.
  function heightAt(la, D, x) {
    if (x >= D) return 0;
    return 3 + Math.tan(la * Math.PI / 180) * x * (1 - Math.pow(x / D, 1.7));
  }

  function season(h) {
    const r = rng(h.seed * 7919);
    const n = h.pa - h.bb - h.hbp - h.k;
    const balls = [];
    for (let i = 0; i < n; i++) {
      let la = h.la + h.laSd * normal(r);
      la = Math.max(-35, Math.min(75, la));
      let ev = h.ev + h.evSd * normal(r) - 0.003 * (la - 16) ** 2;
      ev = Math.max(45, Math.min(117.5, ev));
      const grounder = la < 10;
      let sp = h.pull * (h.pullMean + (grounder ? 6 : 0)) + h.spraySd * normal(r);
      sp = Math.max(-44, Math.min(44, sp));
      const f = i / n;
      balls.push({ i: i, ev: +ev.toFixed(1), la: Math.round(la), sp: +sp.toFixed(1), d: distance(ev, la),
        u: r(), u2: r(), date: dateOf(f), m: Math.min(5, Math.floor(f * 6)), speed: h.speed });
    }
    return balls;
  }

  // Triples need a deep alley and legs: The Prairie's 382-foot alleys are the best place for them.
  function triP(b, F) { return (0.03 + 0.34 * b.speed) * Math.max(0, Math.min(1.4, (F - 360) / 35)); }

  // One batted ball in one park: { o: 'out' | '1B' | '2B' | '3B' | 'HR', r: feet where it's drawn, D, F, W, h }
  function play(b, p) {
    const sp = b.sp, gap = Math.abs(sp) > 10 && Math.abs(sp) < 36;
    if (b.la < 10) {
      const hit = b.u < Math.min(0.42, Math.max(0.1, 0.14 + (b.ev - 72) * 0.0085));
      const r = Math.min(150, 40 + Math.max(0, b.ev - 40) * 1.4 + (b.la + 10) * 1.5);
      return { o: hit ? (b.ev > 99 && Math.abs(sp) > 38 && b.u2 < 0.35 ? '2B' : '1B') : 'out', r: hit ? r + 40 : r, air: false };
    }
    const D = b.d * carry(p), F = fenceAt(p, sp), W = wallAt(p, sp);
    if (b.la > 50) return { o: 'out', r: D, D: D, F: F, W: W, air: true };
    if (D >= F) {
      const h = heightAt(b.la, D, F);
      if (h > W) return { o: 'HR', r: D, D: D, F: F, W: W, h: h, air: true };
      const tri = gap && b.u2 < triP(b, F);
      return { o: tri ? '3B' : '2B', r: F - 4, D: D, F: F, W: W, h: h, air: true, wall: true };
    }
    const room = F - D;
    if (b.la < 24) {
      if (D < 130) return { o: b.u < 0.72 ? '1B' : 'out', r: D, D: D, F: F, W: W, air: true };
      if (room < 45) return { o: b.u < 0.7 ? '2B' : 'out', r: D, D: D, F: F, W: W, air: true };
      if (gap && D > 240) return { o: b.u < 0.5 ? (b.u2 < triP(b, F) ? '3B' : '2B') : (b.u < 0.62 ? '1B' : 'out'), r: D, D: D, F: F, W: W, air: true };
      return { o: b.u < 0.58 ? '1B' : 'out', r: D, D: D, F: F, W: W, air: true };
    }
    if (D < 200) return { o: b.u < 0.14 ? '1B' : 'out', r: D, D: D, F: F, W: W, air: true };
    // Deep flies: the more ground the outfield has to cover, the more of them fall in.
    const p2 = Math.max(0.03, Math.min(0.6, 0.06 + (F - 385) * 0.012 + (room < 22 ? 0.22 : 0)));
    if (D > 300 && b.u < p2) {
      const tri = gap && b.u2 < triP(b, F);
      return { o: tri ? '3B' : '2B', r: D, D: D, F: F, W: W, air: true };
    }
    return { o: 'out', r: D, D: D, F: F, W: W, air: true };
  }

  const WOBA = { '1B': 0.89, '2B': 1.27, '3B': 1.62, HR: 2.1, BB: 0.69, HBP: 0.72 };
  function line(h, outs) {
    const c = { '1B': 0, '2B': 0, '3B': 0, HR: 0, out: 0 };
    for (const o of outs) c[o.o]++;
    const ab = h.pa - h.bb - h.hbp, hits = c['1B'] + c['2B'] + c['3B'] + c.HR;
    const tb = c['1B'] + 2 * c['2B'] + 3 * c['3B'] + 4 * c.HR;
    const woba = (WOBA.BB * h.bb + WOBA.HBP * h.hbp + WOBA['1B'] * c['1B'] + WOBA['2B'] * c['2B'] + WOBA['3B'] * c['3B'] + WOBA.HR * c.HR) / h.pa;
    return { c: c, hits: hits, xbh: c['2B'] + c['3B'] + c.HR, avg: hits / ab, obp: (hits + h.bb + h.hbp) / h.pa, slg: tb / ab, woba: woba };
  }

  root.DD = { PARKS: PARKS, HITTERS: HITTERS, season: season, play: play, line: line, fenceAt: fenceAt, wallAt: wallAt,
    heightAt: heightAt, carry: carry };
})(typeof window !== 'undefined' ? window : globalThis);
