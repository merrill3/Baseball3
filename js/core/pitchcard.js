// A pitcher's pitch card (R2.1e, docs/overhaul/phase2-r21.md section 2): what each pitch does as the engine throws it, for the
// player page's arsenal and its movement chart. Reads only: it asks the engine's own functions (B3.ratings.inputs,
// B3.pitch.breakOf, B3.tune's movement models) and changes nothing. Logic file: no DOM. Every choice here is Claude's default
// unless it says otherwise.
//
//   B3.pitchCard.of(player)   null for a non-pitcher, else:
//     { throws, spin (rating), extension: { rating, ft }, slot: { value (the tendency, 1-99), angle (degrees), name },
//       pitches: [{ code, name, mastery, speed (mph), rpm, ride (in), brk (in, + arm side, - glove side), gyro (%),
//                   x, y (the chart's inches: x toward first base, y up, from the catcher's view),
//                   sample: [[x, y], ...] (R2.1f: SAMPLE throws of a season, each with its own scatter, speed and day),
//                   use (R2.1g: his usual share of this pitch, %, as the CPU picks types at an even count: the type's usual
//                        share times his movement's pull, B3.ratings.usePull; before the count's fastballs and put-away pitch),
//                   lgSpeed (R2.1g: MLB 2025's median release speed for the type, mph, B3.tune.MOVE.at) }],
//       league: [{ code, x, y, sx, sy }] }   each of his types' league average (the type's norm at MLB's median speed, arm
//                                            angle and extension, B3.tune.MOVE.at) and its pitcher-to-pitcher SD, mirrored
//                                            for his hand
//   B3.pitchCard.slotName(angle)  the arm slot's name for an arm angle in degrees
//   B3.pitchCard.RINGS            the chart's rings, inches (owner's choice, Dec 12: 6, 12, 18 and 24)
//
// A pitch's numbers are his usual ones: no day-to-day speed, no fade, the league's mean park (the park's air moves the break a
// little: Coors about 0.8 of it), his own speed offset and his own draws for the look (B3.ratings.residOf). Ride is the induced
// vertical break, Break the horizontal break to his arm side, Gyro the share of the spin that does not move the ball (100 less his
// own spin efficiency for the pitch, R2.1f: B3.tune.effOf): the pitch's shape coordinates (spec section 2, R2.1e).
// The sample (R2.1f, for the chart's cloud; R2.1g draws it): SAMPLE throws a pitch as a season would throw them, each with its own
// break scatter (B3.pitch.scatter, tightened by his Mastery), its pitch-to-pitch speed and a day's speed, at the league's mean park,
// fresh; from a generator seeded by his id, so the same pitcher always shows the same cloud. Computed, never saved.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  const RINGS = [6, 12, 18, 24];
  // The arm slot's name by arm angle (Claude's default buckets; 0 degrees is straight sidearm, 90 straight over the top; MLB 2025's
  // middle half, 31-45 degrees, is about all Three-quarters).
  const SLOTS = [[-90, 'Submarine'], [0, 'Sidearm'], [20, 'Low three-quarters'], [32, 'Three-quarters'], [46, 'High three-quarters'], [60, 'Over the top']];
  function slotName(angle) {
    let name = SLOTS[0][1];
    for (const [at, n] of SLOTS) if (angle >= at) name = n;
    return name;
  }

  const round = (v, d) => { const k = Math.pow(10, d || 0); return Math.round(v * k) / k; };
  const SAMPLE = 40;

  function of(player) {
    if (!player || player.pos !== 'P' || !Array.isArray(player.pitches) || !player.pitches.length) return null;
    const T = B3.tune, inp = B3.ratings.inputs(player), pit = inp.pit;
    const mirror = inp.throws === 'L' ? -1 : 1;
    const w = { p: { pit: pit }, throws: inp.throws, live: null };
    const g = { park: null }; // the league's mean park (B3.tune.airBreak at the reference elevation)
    const pitches = [], league = [], P = T.PITCH, rng = B3.rng.create('card|' + (player.id === undefined ? '' : player.id));
    for (const code of player.pitches) {
      const d = B3.data.PITCH[code];
      const own = pit.resid && pit.resid[code] ? pit.resid[code] : { v: 0, h: 0, s: 0, spd: 0 };
      const gap = pit.gaps ? pit.gaps[code] : undefined;
      const spd = T.MOVE.speedSd[code] ? T.MOVE.speedSd[code] * (own.spd || 0) : 0;
      const speed = (gap === undefined ? pit.velo * (d ? d.v : 1) : pit.velo - gap) + spd;
      const q = pit.q && pit.q[code] !== undefined ? pit.q[code] : 0;
      const br = B3.pitch.breakOf(g, w, code, speed, q, 0, own);
      const a = player.arsenal && player.arsenal[code] ? player.arsenal[code] : {};
      const sample = [], m = pit.scat ? pit.scat[code] : undefined;
      for (let i = 0; i < SAMPLE; i++) {
        const v = speed + rng.normal(0, P.speedSd) + (P.daySd ? rng.normal(0, P.daySd) : 0);
        const b = B3.pitch.breakOf(g, w, code, v, q, 0, own, B3.pitch.scatter(rng, code, m));
        sample.push([round(-mirror * b.hb, 1), round(b.ivb, 1)]);
      }
      pitches.push({
        code: code, name: d ? d.name : code, mastery: a.mastery === undefined ? null : a.mastery,
        speed: round(speed, 1), rpm: Math.round(br.rpm / 10) * 10, ride: round(br.ivb, 1), brk: round(br.hb, 1),
        gyro: Math.round((1 - (br.eff || 0)) * 100),
        x: -mirror * br.hb, y: br.ivb, // B3.pitch's hx: minus to a right-hander's arm side (toward third base) from the catcher
        sample: sample
      });
      if (T.MOVE.model[code]) {
        const K = T.moveType(code), sd = T.MOVE.model[code].sd;
        league.push({ code: code, x: -mirror * K.norm[1], y: K.norm[0], sx: sd[1], sy: sd[0] });
      }
    }
    // His usual mix (R2.1g, Claude's default): the CPU's weights at an even count (B3.manager's pitch choice before the count terms).
    const CP = T.CPU && T.CPU.pitch ? T.CPU.pitch : { use: {} };
    const wt = pitches.map((x) => (CP.use[x.code] || 1) * (pit.relief ? CP.relief[x.code] || 1 : 1) * B3.ratings.usePull(x.code, T.moveExpect(x.code, pit.q[x.code] || 0, pit.spin, pit.resid[x.code]), pit.resid[x.code] && pit.resid[x.code].u));
    const wsum = wt.reduce((a, b) => a + b, 0) || 1;
    pitches.forEach((x, i) => { x.use = round(100 * wt[i] / wsum, 1); x.lgSpeed = T.MOVE.at.speed[x.code] === undefined ? null : round(T.MOVE.at.speed[x.code], 1); });
    const angle = Math.round(pit.armAngle);
    return {
      throws: inp.throws,
      spin: player.ratings && player.ratings.spin !== undefined ? player.ratings.spin : B3.ratings.AVG,
      extension: { rating: player.ratings && player.ratings.extension !== undefined ? player.ratings.extension : B3.ratings.AVG, ft: round(pit.ext, 1) },
      slot: { value: player.tendencies ? player.tendencies.armSlot : undefined, angle: angle, name: slotName(angle) },
      pitches: pitches,
      league: league
    };
  }

  B3.pitchCard = { of: of, slotName: slotName, RINGS: RINGS, SAMPLE: SAMPLE };
})(typeof globalThis !== 'undefined' ? globalThis : this);
