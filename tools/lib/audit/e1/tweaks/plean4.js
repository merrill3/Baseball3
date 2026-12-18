// a hidden per-hitter pull lean (emulated for the sweep): N(0, 4 deg) per batter id, from a hash (no game random numbers)
module.exports = (B3) => {
  const S = B3.tune.SWING, base = S.pullAt0, res = B3.pitch.resolve, memo = {};
  const u = (s, k) => { let h = 2166136261 ^ k; for (let i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 16777619) >>> 0; h = (h ^ (h >>> 13)) >>> 0; h = Math.imul(h, 0x5bd1e995) >>> 0; h = (h ^ (h >>> 15)) >>> 0; return (h + 0.5) / 4294967296; };
  const z = (id) => (memo[id] !== undefined ? memo[id] : (memo[id] = Math.sqrt(-2 * Math.log(u(String(id), 1))) * Math.cos(2 * Math.PI * u(String(id), 7))));
  B3.pitch.resolve = function (g) { const side = g.teams[g.half], id = side.lineup[side.spot]; S.pullAt0 = base - 4 * z(id); try { return res.apply(this, arguments); } finally { S.pullAt0 = base; } };
};
