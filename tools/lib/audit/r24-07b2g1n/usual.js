// 7b2g1n, 586a's proof: with TIMING.off on, does any pitcher who throws a four-seamer or a sinker lack pit.usual (gapOff would silently use pit.velo)? Counts pitches and pitchers, by what was thrown in a played season; draws nothing.
//   USUAL=file.json LEVERS=.. B3_TWEAK=$PWD/tools/lib/audit/r24-07b2g1n/usual.js node tools/audit.js engine-cache --seasons=1 --seed=567 --out=DIR
const fs = require('fs');
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (B3.usual1n) return; B3.usual1n = 1;
  const C = { pitches: 0, fast: 0, fastWithout: 0, other: 0, otherWithout: 0 }, all = new Set(), fast = new Set(), without = new Set(), bad = {}, odd = new Set(), thr = B3.pitch.throw;
  B3.pitch.throw = function (g, a) {
    const p = thr(g, a), id = g.teams[1 - g.half].pitcher, pit = g.teams[1 - g.half].inp[id].pit, F = p.type === 'FF' || p.type === 'SI', no = !Number.isFinite(pit.usual);
    C.pitches++; all.add(id); C[F ? 'fast' : 'other']++; if (no) { C[F ? 'fastWithout' : 'otherWithout']++; without.add(id); }
    if (F) { fast.add(id); if (no) bad[id] = (bad[id] || 0) + 1; } if (!no && Math.abs(pit.usual - pit.velo) > 4) odd.add(id);
    return p;
  };
  process.on('exit', () => fs.writeFileSync(process.env.USUAL, JSON.stringify(Object.assign(C, { pitchers: all.size, throwFast: fast.size, without: without.size, throwFastWithout: Object.keys(bad).length, who: bad, usualFarFromVelo: odd.size }), null, 1) + '\n'));
};
