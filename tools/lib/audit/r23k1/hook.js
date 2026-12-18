'use strict';
// R2.3k1 item (d): a TEST HOOK for the tunnel term, loaded with B3_TWEAK (tools/lib/load.js); measuring only, nothing in js/ or tune.js.
// The engine has no tunnel term yet (j3 builds it). This hook is a stand-in of the form Gate 1 describes, so the term's run value per
// unit can be read before it exists:
//   - each pitch's PLANNED early path (Claude's default): the position 20 ft after the 50 ft mark (y = 30 ft, as H3's), from the
//     release (60.5 - ext, relZ, relX mirrored for a left-hander) to the aim point (a.x, a.z), bent by the type's norm break at the
//     planned speed (B3.tune.moveModel; gravity on the vertical) as -break x s(1 - s) at the share s of the distance. Planned, not
//     thrown, so the hook sets the read's threshold BEFORE the throw and draws no random number of its own: the game's random stream is
//     the same at every k, and paired replays differ only where a read flips.
//   - a pitch is "matched" when the PA's previous pitch is a different type and the two planned paths are within `cut` inches at that
//     point (the engine's own lowest tercile of different-type pairs, as H3 cut MLB's).
//   - on a matched pitch the share the hitter doesn't read is multiplied by (1 + k), through pit.deception (pinned 1, the read's
//     multiplier on the unread share, pitch.js readOf), set only for that throw and put back after.
// State (shared by every sandbox in the process): module.exports.state = { k, cut, log } (log: null, or an array the hook pushes
// { t, cc, zone, d, grp, sw, wh } into, one per pitch with a previous pitch in the PA, for the engine's own H3-style lifts).
const Z = require('../zones');
const state = { k: Number(process.env.B3_TUNNEL_K || 0), cut: Number(process.env.B3_TUNNEL_CUT || 0), log: null, cuts: null, n: 0, matched: 0 };
const TY = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'];
const ZN = { heart: 0, shadowIn: 1, shadowOut: 2, chase: 3, waste: 4 };

function hook(B3) {
  const T = () => B3.tune, throw0 = B3.pitch.throw, resolve0 = B3.pitch.resolve, pad = 1.45 / 12;
  function planned(w, a) {
    const pit = w.p.pit, type = B3.data.PITCH[a.type]; if (!type || !T().MOVE.model[a.type]) return null;
    const mirror = w.throws === 'L' ? -1 : 1, speed = pit.velo * type.v, ext = pit.ext === undefined ? T().PIT.ext : pit.ext;
    const b = T().moveModel(a.type, speed, pit.armAngle, ext), yr = 60.5 - ext, yp = 17 / 12;
    const tt = (yr - yp) / (speed * 1.4667 * T().PITCH.avgSpeedShare), s = (yr - 30) / (yr - yp);
    const rx = -mirror * (pit.relX || 0), rz = pit.relZ || 6, hx = -mirror * b[1] / 12, bv = b[0] / 12 - 16.087 * tt * tt;
    return [rx + s * (a.x - rx) - hx * s * (1 - s), rz + s * (a.z - rz) - bv * s * (1 - s)];
  }
  B3.pitch.throw = function (g, a) {
    const w = B3.pitch.who(g), p = planned(w, a);
    if (g.balls === 0 && g.strikes === 0) g.__k1 = null; // a new PA
    const pv = g.__k1, rec = { t: TY.indexOf(a.type), cc: g.balls * 3 + g.strikes, d: -1, grp: -1 };
    let on = false;
    if (pv && p && pv.p) { rec.d = 12 * Math.hypot(p[0] - pv.p[0], p[1] - pv.p[1]); rec.grp = pv.type === a.type ? 0 : 9; on = rec.grp === 9 && rec.d <= state.cut; }
    g.__k1 = { type: a.type, p };
    let out;
    if (on && state.k) { const pit = w.p.pit, d0 = pit.deception; pit.deception = d0 * (1 + state.k); try { out = throw0(g, a); } finally { pit.deception = d0; } } else out = throw0(g, a);
    if (rec.grp >= 0) { state.n++; if (on) state.matched++; }
    g.__k1rec = rec.grp >= 0 && state.log ? rec : null;
    return out;
  };
  B3.pitch.resolve = function (g, pitch, swing) {
    const r = resolve0(g, pitch, swing), rec = g.__k1rec;
    if (rec) {
      const zn = Z.attack(pitch.x, pitch.z, 3.5 - pad, 1.6 + pad);
      rec.zone = ZN[zn]; rec.sw = swing.swing ? 1 : 0; rec.wh = r.r === 'S' ? 1 : 0; rec.read = pitch.read ? 1 : 0;
      state.log.push(rec); g.__k1rec = null;
    }
    return r;
  };
}
module.exports = hook;
module.exports.state = state;
