// Spin lab prototype physics. A toy model, plausible but not the game's engine.
// World: feet. x toward first base (the catcher's right), y from the front of the plate toward the pitcher, z up.
// Movement: inches over the last 40 ft, like the league's tracking. hb is arm side positive, ivb up positive.
// Tilt: clock hours from the pitcher's view, the way the movement points (12 = straight up).
(function (root) {
  'use strict';
  const K = 0.74;              // inches of movement per (active rpm / mph)
  const G = 32.17, MOUND = 60.5, EXT = 6.3, DECIDE = 24, SSW = 3;
  const D2R = Math.PI / 180;

  // League clouds for a right-hander, arm side positive. Typical, from general big-league knowledge.
  const TYPES = [
    { id: 'FF', name: 'Four-seamer', short: 'Four-seam', color: '#ff6b4f', v: 94.5, spin: 2300, seams: 4, aim: [0, 3.15], c: { hb: 7.5, ivb: 16, sh: 3.2, sv: 2.7, v: 94.2 }, whiff: 21 },
    { id: 'SI', name: 'Sinker', short: 'Sinker', color: '#ffb547', v: 93.5, spin: 2200, seams: 2, aim: [-0.5, 2.05], c: { hb: 15.5, ivb: 8, sh: 3, sv: 3.2, v: 93.2 }, whiff: 13 },
    { id: 'FC', name: 'Cutter', short: 'Cutter', color: '#e3c28f', v: 89, spin: 2400, seams: 4, aim: [0.55, 2.35], c: { hb: -2.5, ivb: 8.5, sh: 2.8, sv: 3, v: 89 }, whiff: 22 },
    { id: 'SL', name: 'Slider', short: 'Slider', color: '#6fe3ff', v: 85.5, spin: 2450, seams: 4, aim: [0.75, 1.75], c: { hb: -5, ivb: 1.5, sh: 3, sv: 3.2, v: 85.6 }, whiff: 34 },
    { id: 'ST', name: 'Sweeper', short: 'Sweeper', color: '#4a9dff', v: 82, spin: 2650, seams: 2, aim: [0.95, 2.0], c: { hb: -15, ivb: 0.5, sh: 3, sv: 3, v: 81.8 }, whiff: 31 },
    { id: 'CU', name: 'Curveball', short: 'Curve', color: '#bf8cff', v: 79.5, spin: 2550, seams: 4, aim: [0.3, 1.55], c: { hb: -9, ivb: -10, sh: 3.5, sv: 3.4, v: 79.3 }, whiff: 31 },
    { id: 'CH', name: 'Changeup', short: 'Change', color: '#7fe38c', v: 85.5, spin: 1750, seams: 2, aim: [-0.4, 1.6], c: { hb: 14.5, ivb: 6, sh: 3, sv: 3.3, v: 85.4 }, whiff: 31 },
    { id: 'FS', name: 'Splitter', short: 'Splitter', color: '#f4d86a', v: 86, spin: 1350, seams: 2, aim: [-0.1, 1.5], c: { hb: 10, ivb: 2, sh: 3.2, sv: 3, v: 86 }, whiff: 36 }
  ];
  const TYPE = {}; for (const t of TYPES) TYPE[t.id] = t;

  // Seam-shifted wake: a two-seam grip adds a few inches, more with some gyro.
  function ssw(eff, side) {
    const m = SSW * Math.min(1.1, 0.55 + 0.8 * (1 - eff));
    // arm-side movers get pushed arm side and down; glove-side movers further glove side
    return side >= 0 ? [m * Math.cos(35 * D2R), -m * Math.sin(35 * D2R)] : [-m * Math.cos(10 * D2R), -m * Math.sin(10 * D2R)];
  }

  // Movement as the pitcher sees it, for a right-hander: px (pitcher's right = his arm side), pz. Inches.
  function moveR(p) {
    const active = p.spin * p.eff, mag = K * active / p.velo, th = p.tilt * 30 * D2R;
    let px = mag * Math.sin(th), pz = mag * Math.cos(th);
    if (p.seams === 2 && p.spin > 500) { const s = ssw(p.eff, px); px += s[0]; pz += s[1]; }
    return { px, pz, active, mag };
  }

  // Solve tilt and efficiency so a preset lands on its cloud's center.
  function solve(t) {
    let eff = 0.8, tilt = 12;
    for (let i = 0; i < 30; i++) {
      let hb = t.c.hb, iv = t.c.ivb;
      if (t.seams === 2) { const s = ssw(eff, hb); hb -= s[0]; iv -= s[1]; }
      const mag = Math.hypot(hb, iv), a = Math.atan2(hb, iv) / D2R;
      tilt = ((a / 30) + 12) % 12;
      eff = Math.min(1, mag * t.v / K / t.spin);
    }
    return { tilt: Math.round(tilt * 12) / 12, eff: Math.round(eff * 100) / 100 };
  }
  for (const t of TYPES) Object.assign(t, solve(t));

  // Release point for an arm slot (degrees from straight over the top).
  function release(slot, hand) {
    const s = slot * D2R, side = 0.75 + 2.35 * Math.sin(s), z = 4.55 + 2.2 * Math.cos(s);
    return { x: hand === 'L' ? side : -side, y: MOUND - EXT, z };
  }
  // The fastball tilt an arm slot tends to give (pitcher's view, right-hander), hours.
  const naturalTilt = slot => 12 + slot / 90 * 2.7;

  // A thrown pitch. p: { spin, tilt (right-hander's clock), eff, velo, seams, aim:[glove-side ft, z ft] }
  function flight(p, hand, slot, seed) {
    const L = hand === 'L', m = moveR(p);
    const hb = m.px, ivb = m.pz;                      // arm side positive
    const r = release(slot, hand);
    const v0 = p.velo * 1.4667, vp = 0.915 * v0, T = 2 * r.y / (v0 + vp), dec = (v0 - vp) / T;
    const tAt = y => (v0 - Math.sqrt(Math.max(0, v0 * v0 - 2 * dec * (r.y - y)))) / dec;
    const t40 = tAt(40), T40 = T - t40;
    // catcher x: a right-hander's arm side is the third-base side (minus)
    const sideSign = L ? 1 : -1;
    const ax = 2 * (hb / 12) / (T40 * T40) * sideSign, az = 2 * (ivb / 12) / (T40 * T40) - G;
    const tx = p.aim[0] * (L ? -1 : 1), tz = p.aim[1];
    const vx = (tx - r.x - 0.5 * ax * T * T) / T, vz = (tz - r.z - 0.5 * az * T * T) / T;
    const knuck = p.spin < 500 ? (500 - p.spin) / 500 : 0, ph = (seed || 1) * 1.7;
    const wig = t => knuck ? [knuck * 0.32 * Math.sin(7.3 * t + ph) * (t / T) ** 1.5, knuck * 0.26 * Math.sin(5.1 * t + 2 * ph) * (t / T) ** 1.5] : [0, 0];
    const pos = t => { const w = wig(t); return [r.x + vx * t + 0.5 * ax * t * t + w[0], r.y - v0 * t + 0.5 * dec * t * t, r.z + vz * t + 0.5 * az * t * t + w[1]]; };
    const ghost = t => [r.x + vx * t, r.y - v0 * t + 0.5 * dec * t * t, r.z + vz * t - 0.5 * G * t * t];
    const end = pos(T), gEnd = ghost(T);
    const vzP = vz + az * T, vyP = vp, vxP = vx + ax * T;
    const vaa = Math.atan2(vzP, vyP) / D2R, haa = Math.atan2(vxP, vyP) / D2R;
    // spin axis in world terms (unit): transverse part from the movement direction, the rest gyro
    const mx = -(m.px - (p.seams === 2 && p.spin > 500 ? ssw(p.eff, m.px)[0] : 0)) * (L ? -1 : 1), mz = m.pz;
    const tl = Math.hypot(mx, mz) || 1, e = Math.max(0, Math.min(1, p.eff)), gy = Math.sqrt(1 - e * e);
    const axis = [-mz / tl * e, gy * (L ? -1 : 1), mx / tl * e];
    return { hb, ivb, active: m.active, T, pos, ghost, end, gEnd, vaa, haa, rel: r, tAt, axis, knuck, at: y => pos(tAt(y)) };
  }

  // Which cloud a pitch sits in, its grade on the 20-80 scale and a rough whiff rate.
  function judge(f, p) {
    if (p.spin < 500) return { id: 'KN', name: 'Knuckleball', sub: 'Almost no spin, so the air decides', grade: 55, whiff: 24, dist: 0 };
    let best = null;
    for (const t of TYPES) {
      const d = ((f.hb - t.c.hb) / t.c.sh) ** 2 + ((f.ivb - t.c.ivb) / t.c.sv) ** 2 + ((p.velo - t.c.v) / 3.2) ** 2;
      if (!best || d < best.d) best = { t, d };
    }
    const t = best.t, c = t.c, z = (v, m, s) => (v - m) / s;
    const zv = z(p.velo, c.v, 2.4), zh = z(f.hb, c.hb, c.sh), zi = z(f.ivb, c.ivb, c.sv), mag = Math.hypot(f.hb, f.ivb), zm = z(mag, Math.hypot(c.hb, c.ivb), 3);
    const comp = {
      FF: 0.6 * zv + 0.6 * zi + 0.1 * zh,
      SI: 0.5 * zv + 0.6 * zh - 0.3 * zi,
      FC: 0.5 * zv - 0.35 * zh + 0.2 * zi,
      SL: 0.45 * zv + 0.6 * zm,
      ST: 0.3 * zv - 0.7 * zh,
      CU: 0.3 * zv - 0.6 * zi + 0.25 * z(p.spin, 2550, 250),
      CH: -0.65 * zi + 0.35 * zh,
      FS: -0.7 * zi + 0.25 * zv
    }[t.id];
    const grade = Math.max(20, Math.min(80, Math.round(50 + 10 * comp)));
    const whiff = Math.round(t.whiff * Math.exp(0.3 * (grade - 50) / 10));
    let sub = '';
    const H = f.hb, I = f.ivb;
    if (t.id === 'FF') sub = I >= 19 ? 'Rising heater' : H >= 11 && I < 15 ? 'Dead-zone fastball' : I < 13 ? 'Flat-spin fastball' : 'Classic four-seamer';
    if (t.id === 'SI') sub = H >= 18 && I < 7 ? 'Bowling-ball sinker' : I < 5 ? 'Heavy sinker' : 'Running two-seamer';
    if (t.id === 'FC') sub = I > 12 ? 'Riding cutter' : H < -5 ? 'Slutter' : 'Late cutter';
    if (t.id === 'SL') sub = Math.hypot(H, I) < 4 ? 'Gyro slider, the bullet' : I < -3 ? 'Downer slider' : 'Hard slider';
    if (t.id === 'ST') sub = H <= -18 ? 'Frisbee sweeper' : 'Wide sweeper';
    if (t.id === 'CU') sub = I <= -16 && Math.abs(H) < 6 ? '12-to-6 hammer' : H <= -13 ? 'Slurve' : 'Big curveball';
    if (t.id === 'CH') sub = I <= 3 ? 'Kill-switch changeup' : H >= 18 ? 'Screwball-ish fader' : 'Fading changeup';
    if (t.id === 'FS') sub = I <= -1 ? 'Bottom-drops-out splitter' : 'Tumbling splitter';
    if (best.d > 14) sub = 'Uncharted: no league cloud claims it';
    if (p.velo >= 101) sub += ', triple-digit gas';
    return { id: t.id, name: t.name, sub, grade, whiff, dist: best.d };
  }

  const WORDS = {
    rise: ['Updraft', 'Ladder', 'Skyhook', 'Hopper', 'Helium'],
    sink: ['Anvil', 'Trapdoor', 'Cellar', 'Sinkhole', 'Bowling Ball'],
    sweep: ['Wiper', 'Sidewinder', 'Frisbee', 'Boomerang', 'Banana'],
    run: ['Fader', 'Tailwind', 'Runaway', 'Swerve', 'Drift'],
    drop: ['Waterfall', 'Hammer', 'Elevator Shaft', 'Ferris Wheel', 'Rainmaker'],
    cut: ['Buzzsaw', 'Box Cutter', 'Razor', 'Scalpel', 'Cutlass'],
    gyro: ['Bullet', 'Corkscrew', 'Drill', 'Needle', 'Spiral'],
    knuck: ['Butterfly', 'Moth', 'Falling Leaf', 'Ghost', 'Jellyfish']
  };
  function nickname(f, p, n) {
    let k;
    if (p.spin < 500) k = 'knuck';
    else if (Math.hypot(f.hb, f.ivb) < 6.5) k = 'gyro';
    else if (f.ivb >= 14) k = 'rise';
    else if (f.ivb <= -7) k = 'drop';
    else if (f.hb <= -8) k = 'sweep';
    else if (f.hb < 3) k = 'cut';
    else if (f.hb >= 11 && f.ivb < 8) k = 'sink';
    else k = 'run';
    const w = WORDS[k][((n % 5) + 5) % 5];
    return 'The ' + (p.velo >= 98 ? 'Express ' : p.velo <= 76 ? 'Lazy ' : '') + w;
  }

  // Seam curve on the unit sphere, and the curve's own axes for a four-seam or two-seam spin.
  const SEAM = (() => { const b = 0.3, out = []; for (let i = 0; i < 180; i++) { const t = 2 * Math.PI * i / 180; out.push([(1 - b) * Math.cos(t) + b * Math.cos(3 * t), (1 - b) * Math.sin(t) - b * Math.sin(3 * t), 2 * Math.sqrt(b * (1 - b)) * Math.sin(2 * t)]); } return out; })();
  const SEAM_AXIS = { 4: [0, 0, 1], 2: (() => { const a = [0.7, 0.7, 0.12], l = Math.hypot(...a); return a.map(x => x / l); })() };

  root.SPIN = { TYPES, TYPE, flight, judge, nickname, release, naturalTilt, SEAM, SEAM_AXIS, DECIDE, MOUND };
})(typeof window !== 'undefined' ? window : globalThis);
