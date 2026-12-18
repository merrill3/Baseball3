'use strict';
// R2.3s1 (measure only): the cells a pitch falls in, one definition for the engine and for MLB, so the two tables line up.
// Attack zone as Savant (tools/lib/realbuild.js attackOnly): u, the larger of |x| / half-width and |z - middle| / half-height; heart to
// 0.67, shadowIn to 1, shadowOut to 1.33, chase to 2, waste beyond; in the zone = heart + shadowIn. Height: the zone's thirds
// (low below -1/3 of the half-height from the middle, high above +1/3), carried on outside it. Side: toward the batter (in) or away,
// the plate's thirds the same way; x is the catcher's view (plus toward first base), so a righty's away side is plus x. Claude's default.
function cell(x, z, hw, bot, top, stand) {
  const mid = (top + bot) / 2, hh = (top - bot) / 2;
  const u = Math.max(Math.abs(x) / hw, Math.abs(z - mid) / hh);
  const az = u <= 0.67 ? 'heart' : u <= 1 ? 'shadowIn' : u <= 1.33 ? 'shadowOut' : u <= 2 ? 'chase' : 'waste';
  const h = (z - mid) / hh, a = (stand === 'R' ? x : -x) / hw;
  return { az, inz: u <= 1, ht: h < -1 / 3 ? 'low' : h > 1 / 3 ? 'high' : 'mid', side: a < -1 / 3 ? 'in' : a > 1 / 3 ? 'away' : 'mid' };
}

// The keys one pitch adds to: the type's whole, its zone class, attack zone, strikes, count, height x side (in and out of the zone),
// and the platoon (same hand or opposite).
function keys(t, c, balls, strikes, same) {
  const io = c.inz ? 'in' : 'out';
  return [t + '|all', t + '|zone:' + io, t + '|az:' + c.az, t + '|str:' + strikes, t + '|cnt:' + balls + '-' + strikes,
    t + '|loc:' + c.ht + '-' + c.side, t + '|zloc:' + io + ':' + c.ht + '-' + c.side, t + '|plat:' + (same ? 'same' : 'opp'),
    t + '|platzone:' + (same ? 'same' : 'opp') + ':' + io];
}

const blank = () => ({ n: 0, sw: 0, wh: 0 });
function add(acc, ks, sw, wh, extra) {
  for (const k of ks) {
    const a = acc[k] || (acc[k] = blank());
    a.n++; if (sw) a.sw++; if (wh) a.wh++;
    if (extra) for (const e in extra) a[e] = (a[e] || 0) + extra[e];
  }
}
module.exports = { cell, keys, add };
