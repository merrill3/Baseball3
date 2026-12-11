// Pitch geometry for the audit cache (ratings overhaul packet A3; docs/overhaul/phase1-plan.md section 7).
// attack(x, z, top, bot): Savant's attack zone exactly as tools/lib/realbuild.js attackOnly reads it: the rule-book zone
//   (17 in wide, sz_bot to sz_top) padded by the ball's radius, u = the larger of |x| / half-width and |z - middle| /
//   half-height; heart to 0.67, shadowIn to 1, shadowOut to 1.33, chase to 2, waste beyond. null when a value is missing.
// approach(v): vertical and horizontal approach angles (degrees) at the front of the plate from Statcast's 9-parameter fit
//   (velocities and accelerations at y = 50 ft): VAA negative when the ball descends; HAA in the catcher's view, positive
//   when the ball is moving toward +x (the first-base side). null when a value is missing.
// breaks(pfx_x, pfx_z, hand): induced vertical break and arm-side horizontal break, inches (Savant's pfx_x is the
//   catcher's view, so a right-hander's arm side is -x: arm-side = -12 pfx_x for R, +12 pfx_x for L, as api_break_x_arm).
'use strict';

const BALL_R = 1.45 / 12; // the ball's radius, feet (attackOnly's)
const Y0 = 50;            // Statcast's release-fit plane, feet from the back of the plate
const Y_FRONT = 17 / 12;  // the front of home plate, feet
const DEG = 180 / Math.PI;
const fin = (...v) => v.every(Number.isFinite);

function attackU(x, z, top, bot) {
  if (!fin(x, z, top, bot)) return null;
  const hw = 17 / 24 + BALL_R, zt = top + BALL_R, zb = bot - BALL_R, hh = (zt - zb) / 2;
  return Math.max(Math.abs(x) / hw, Math.abs(z - (zt + zb) / 2) / hh);
}
function attack(x, z, top, bot) {
  const u = attackU(x, z, top, bot);
  if (u === null) return null;
  return u <= 0.67 ? 'heart' : u <= 1.33 ? (u <= 1 ? 'shadowIn' : 'shadowOut') : u <= 2 ? 'chase' : 'waste';
}

// v = { vx0, vy0, vz0, ax, ay, az } (ft/s, ft/s^2). vy is negative (toward the plate).
function approach(v) {
  if (!fin(v.vx0, v.vy0, v.vz0, v.ax, v.ay, v.az)) return null;
  const disc = v.vy0 * v.vy0 - 2 * v.ay * (Y0 - Y_FRONT);
  if (!(disc > 0) || v.ay === 0) return null;
  const vyf = -Math.sqrt(disc);
  const t = (vyf - v.vy0) / v.ay;
  const vzf = v.vz0 + v.az * t, vxf = v.vx0 + v.ax * t;
  return { vaa: -Math.atan(vzf / vyf) * DEG, haa: -Math.atan(vxf / vyf) * DEG, t, vyf, vzf, vxf };
}

function breaks(pfxX, pfxZ, hand) {
  const ivb = Number.isFinite(pfxZ) ? 12 * pfxZ : null;
  const hb = Number.isFinite(pfxX) && (hand === 'R' || hand === 'L') ? 12 * pfxX * (hand === 'L' ? 1 : -1) : null;
  return { ivb, hb };
}

module.exports = { attack, attackU, approach, breaks, BALL_R, Y0, Y_FRONT };
