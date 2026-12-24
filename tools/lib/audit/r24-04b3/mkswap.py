# A scratch copy whose pitches, calls, swings, whiffs or fouls are moved to MLB's rate at the same place, type and count.   python3 mkswap.py PACK.npz PIT_DIR ARM COPY OUT_COPY PARTS [YEARS]
# The engine decides as it does; then its choice is flipped just often enough (its own rate at that cell and MLB's are both known; with P among the parts give the places-only seasons, BASE+P, as ARM: the engine's own rates move a little when places are random). P: the pitch lands where a random MLB pitch of that count, type and batter's side and arm did.
from lib3 import *; import shutil, json
pk, pit, arm, copy, out, parts = sys.argv[1:7]; Y = [int(x) for x in (sys.argv[7] if len(sys.argv) > 7 else '2025').split(',')]
M = mlb(pk, Y); E = engine([f'{pit}/{arm}-{s}.pit' for s in range(104, 110)]); q = [p for p in parts if p != 'P']; tm, te = tables(M, q), tables(E, q); r = lambda a: [round(float(x), 3) for x in a]
D_ = {p: {'m': [r(tm[p][0]), r(tm[p][1])], 'e': [r(te[p][0]), r(te[p][1])]} for p in q}
if 'P' in parts:                                                       # each MLB pitch put on the engine's zone: feet past an edge kept, share of the height inside
    n = len(M['c']); z = np.where(M['z'] > M['top'], TOP + M['z'] - M['top'], np.where(M['z'] < M['bot'], BOT + M['z'] - M['bot'], BOT + M['h'] * (TOP - BOT))); k = (M['c'] * 8 + M['t']) * 4 + M['sl'] * 2 + M['tl']; i = np.random.default_rng(1).permutation(n); i = i[np.argsort(k[i], kind='stable')]; ct = np.bincount(k, minlength=384); D_['P'] = {'at': np.r_[0, np.cumsum(ct)].tolist(), 'x': np.round(100 * M['px'][i]).astype(int).tolist(), 'z': np.round(100 * z[i]).astype(int).tolist()}
shutil.copytree(copy, out); f = out + '/js/core/pitch.js'; j = open(f).read(); a = '  B3.pitch = {\n    look: look,\n    throw: throwPitch,\n    call: call,\n    resolve: resolve,'; assert j.count(a) == 1
JS = r'''
  // ---- r24-04b3/mkswap.py, a scratch copy only ----
  const SW = /*DATA*/, TY9 = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'], G9 = [0, 0, 0, 1, 1, 1, 2, 2], ss = (E, v) => { let i = 0; while (i < E.length && E[i] < v) i++; return i; };
  const L1 = [-.3, -.2, -.1, 0, .1, .2, .3, .45, .65, .9, 1.3], L2 = [-.3, -.25, -.2, -.15, -.1, -.05, 0, .05, .1, .15, .2, .25, .3, .45], LE = [-.4, -.2, 0, .15, .3, .6], cl = (v) => Math.max(0, Math.min(2, Math.trunc(v)));
  function cell9(L, a, b, u, h) { const n = L.length, ra = ss(L, a), rb = ss(L, b); return (ra === 0 ? 2 * n + cl((u + .53) / 1.06 * 3) : ra - 1 + (u > 0 ? n : 0)) * (2 * n + 3) + (rb === 0 ? 2 * n + cl(h * 3) : rb - 1 + (h > .5 ? n : 0)); }
  function rate9(g, p, part) {
    const w = who(g), a = Math.abs(p.x) - .83, b = Math.max(1.6 - p.z, p.z - 3.5), u = w.bats === 'L' ? p.x : -p.x, h = (p.z - 1.6) / 1.9, t = TY9.indexOf(p.type), c = 3 * g.balls + g.strikes;
    const i = (c * 3 + G9[t]) * 7 + ss(LE, Math.max(a, b)), k = part === 'U' ? cell9(L2, a, b, u, h) : (cell9(L1, a, b, u, h) * 8 + t) * 2 + (g.strikes === 2 ? 1 : 0), s = (T) => 1 / (1 + Math.exp(-(T[0][i] + T[1][k]))); return [s(SW[part].e), s(SW[part].m)];
  }
  // yes: what the engine chose; true if it should be the other way for MLB's rate
  function flip9(g, p, part, yes) { const r = rate9(g, p, part), e = r[0], m = r[1]; return yes ? m < e && g.rng.chance(1 - m / e) : m > e && g.rng.chance((m - e) / (1 - e)); }
  // an air ball outside the lines leaves here as 'X' and is called foul later (B3.ball), so it counts as a foul here; the few that are caught are the error
  const foul9 = (o) => o.r === 'F' || (o.r === 'X' && Math.abs(o.contact.sp) > T().SWING.foulLine);
  const throw0 = throwPitch, call0 = call, resolve0 = resolve;
  function throw9(g, a) {
    const p = throw0(g, a); if (!SW.P) return p;
    const w = who(g), k = ((3 * g.balls + g.strikes) * 8 + TY9.indexOf(p.type)) * 4 + (w.bats === 'L' ? 2 : 0) + (w.throws === 'L' ? 1 : 0), lo = SW.P.at[k], n = SW.P.at[k + 1] - lo; if (n < 20) return p;
    const i = lo + Math.min(n - 1, Math.floor(g.rng.range(0, n))); p.x = SW.P.x[i] / 100; p.z = SW.P.z[i] / 100; p.zone = B3.data.inZone(p.x, p.z); return p;
  }
  function call9(g, p) { let c = call0(g, p); if (SW.U && flip9(g, p, 'U', c === 'C')) c = c === 'C' ? 'B' : 'C'; return c; }
  function resolve9(g, p, a) {
    if (!a.swing) { const o = resolve0(g, p, a); if (SW.U && (o.r === 'C' || o.r === 'B') && flip9(g, p, 'U', o.r === 'C')) o.r = o.r === 'C' ? 'B' : 'C'; return o; }
    let o = resolve0(g, p, a); const again = (ok) => { for (let i = 0; i < 200 && !ok(o); i++) o = resolve0(g, p, { swing: true, timing: cpuTiming(g, p) }); };
    if (SW.W && flip9(g, p, 'W', o.r === 'S')) { const s = o.r === 'S'; if (s) again((x) => x.r !== 'S'); else { o = { r: 'S', off: o.off, bat: o.bat }; } }
    if (SW.F && o.r !== 'S' && flip9(g, p, 'F', foul9(o))) { const f = foul9(o); again((x) => x.r !== 'S' && foul9(x) === !f); }
    return o;
  }
  B3.pitch = {
    look: look,
    throw: throw9,
    call: call9,
    swing9: (g, p, yes) => (SW.S && flip9(g, p, 'S', yes) ? !yes : yes),
    resolve: resolve9,'''.replace('/*DATA*/', json.dumps(D_, separators=(',', ':')))
open(f, 'w').write(j.replace(a, JS)); f = out + '/js/core/manager.js'; j = open(f).read(); import re
if 'S' in parts:
    j, n1 = re.subn(r"if \((g\.rng\.chance\(S\.take\[d\.balls\]\[k\][^;]*)\) return \{ swing: false \};", r"const blind9 = \1;", j); b = 'if (B3.pitch.look(g, g.pitch).edge >= line) return { swing: false };'; assert n1 == 1 and j.count(b) == 1; j = j.replace(b, 'if (!B3.pitch.swing9(g, g.pitch, !blind9 && B3.pitch.look(g, g.pitch).edge < line)) return { swing: false };'); open(f, 'w').write(j)
print(out, 'parts', parts, 'MLB', Y, 'pitch.js', len(JS) // 1000, 'KB')
