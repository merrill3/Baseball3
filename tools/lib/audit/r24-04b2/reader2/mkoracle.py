# Question 5(b): a table that moves our hitters' swings to MLB's 2024-25 rates by count, type, side and place, for a scratch copy only.   python3 -I mkoracle.py PIT_DIR MLB.pkl COPY OUT_COPY
# The hitter decides as today; then, where MLB swings more, some takes become swings, and where less, some swings become takes. It is the most a "swings matched to MLB" step could do, not a design.
import sys, os, shutil; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from com import *
D, P, C, O = sys.argv[1:5]; SE = [s for s in range(104, 110) if os.path.exists(f'{D}/point-{s}.pit')]; e = [engine(D, a, SE) for a in ('today', 'point')]; e = {k: np.concatenate([x[k] for x in e]) for k in e[0]}; pe, pm = surface2(e), surface2(mlb(P, (2024, 2025)))
f = np.where(pm > pe, (pm - pe) / np.maximum(1 - pe, 1e-6), (pm - pe) / np.maximum(pe, 1e-6)); q = np.clip(np.round(45 * f), -45, 45).astype(int) + 45; s = ''.join(chr(35 + v) if chr(35 + v) != '\\' else ']' for v in q); assert len(s) == N2
shutil.copytree(C, O); p = O + '/js/core/manager.js'; j = open(p).read(); a = 'if (B3.pitch.look(g, g.pitch).edge >= line) return { swing: false };\n      return { swing: true, timing: B3.pitch.cpuTiming(g, g.pitch) };'; b = 'if (g.rng.chance(S.take[d.balls][k] * (1 - S.aggTake * agg))) return { swing: false };'
assert j.count(a) == 1 and j.count(b) == 1 and "'" not in s[:0]
j = j.replace(b, 'const blind = g.rng.chance(S.take[d.balls][k] * (1 - S.aggTake * agg));'); j = j.replace(a, '''let sw = B3.pitch.look(g, g.pitch).edge < line && !blind; const F = FIX.table, p = g.pitch, w9 = B3.pitch.who(g), mid = 2.55, y = p.z - mid;
      const u = w9.bats === 'L' ? p.x : -p.x, v = Math.abs(y) <= 0.95 ? y / 0.95 : Math.sign(y) * (1 + Math.abs(y) - 0.95), at = (E, x) => { let i = 0; while (i < E.length && E[i] < x) i++; return i; };
      const h = (F.charCodeAt((((((d.balls * 3 + k) * 8 + FIX.t.indexOf(p.type)) * 2 + (w9.bats === w9.throws ? 1 : 0)) * FIX.U.length + ((d.balls * 3 + k) * 8 + FIX.t.indexOf(p.type)) * 2 + (w9.bats === w9.throws ? 1 : 0)) + at(FIX.U, u)) * (FIX.V.length + 1) + at(FIX.V, v)) - 80) / 45;
      if (h > 0 && !sw) sw = g.rng.chance(h); else if (h < 0 && sw) sw = !g.rng.chance(-h);
      return sw ? { swing: true, timing: B3.pitch.cpuTiming(g, g.pitch) } : { swing: false };''')
i = j.index('const cpu = {'); j = j[:i] + 'const FIX = { t: ' + str(T) + ', U: ' + str(UE.tolist()) + ', V: ' + str(VE.tolist()) + ', table: ' + __import__('json').dumps(s) + ' };\n  ' + j[i:]; open(p, 'w').write(j)
c = cell2(e); o = ~e['zone']; print(N2, 'cells; expected chase, zone swing on both engines\' pitches: ours', round(100 * e['sw'][o].mean(), 2), round(100 * e['sw'][~o].mean(), 2), '-> MLB\'s', round(100 * pm[c][o].mean(), 2), round(100 * pm[c][~o].mean(), 2))
