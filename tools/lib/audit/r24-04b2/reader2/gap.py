# Questions 2 and 5: walks through the counts, with one part of MLB's play at a time put into the engine's point (and the point's into today's).   python3 -I gap.py PIT_DIR MLB.pkl YEARS(2024,2025)
# Parts by count: pitches in the zone; swings outside and inside it; called strikes on takes outside and inside; whiffs, fouls and balls in play a swing, outside and inside; hit batters. Bunts, pitchouts and automatic calls are out of MLB's side.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from com import *
D, P, Y = sys.argv[1:4]; AA, BB = (sys.argv[4:6] + ['today', 'point'])[:2] if len(sys.argv) > 5 else ('today', 'point'); SE = [s for s in range(104, 110) if os.path.exists(f'{D}/point-{s}.pit')]
def parts(d):
    n = lambda m: np.bincount(d['c'][m], minlength=12).astype(float); z, o, sw = d['zone'], ~d['zone'], d['sw']; r = {'zone': n(z) / n(z | o), 'hb': n(d['hb']) / n(~sw & o)}
    for k, m in (('z', z), ('o', o)): r['sw' + k] = n(m & sw) / n(m); r['cs' + k] = n(m & ~sw & d['cs']) / n(m & ~sw); r['wh' + k] = n(m & d['wh']) / n(m & sw); r['ip' + k] = n(m & d['ip']) / n(m & sw)
    return r
def bb(r):
    q = {k: v.reshape(4, 3) for k, v in r.items()}; z, o = q['zone'], 1 - q['zone']; swz, swo = z * q['swz'], o * q['swo']; tz, to = z - swz, o - swo; hb = to * q['hb']; cs = tz * q['csz'] + to * q['cso']; wh = swz * q['whz'] + swo * q['who']; ip = swz * q['ipz'] + swo * q['ipo']; fo = swz + swo - wh - ip; ball = tz + to - hb - cs
    M = np.zeros((5, 4)); M[0, 0] = 1; w = k = pit = 0
    for t in range(6):
        for b in range(4):
            s = t - b
            if 0 <= s <= 2:
                m = M[b, s] / (1 - (fo[b, s] if s == 2 else 0)); pit += m; st = cs[b, s] + wh[b, s] + (fo[b, s] if s < 2 else 0)
                if b == 3: w += m * ball[b, s]
                else: M[b + 1, s] += m * ball[b, s]
                if s == 2: k += m * st
                else: M[b, s + 1] += m * st
    return 100 * w, 100 * k, pit
A, B, M = parts(engine(D, AA, SE)), parts(engine(D, BB, SE)), parts(mlb(P, [int(y) for y in Y.split(',')])); show = lambda n, v, b: print(f'{n:58s} walks {v[0]:.2f} ({v[0]-b[0]:+.2f}), strikeouts {v[1]:.2f} ({v[1]-b[1]:+.2f}), pitches {v[2]:.3f}')
SW = {'zone %': ['zone'], 'chases': ['swo'], 'swings in the zone': ['swz'], 'both kinds of swing': ['swo', 'swz'], "the umpire's calls": ['csz', 'cso'], '  only outside the zone': ['cso'], '  only inside it': ['csz'], 'whiffs, fouls and balls in play': ['whz', 'who', 'ipz', 'ipo'], '  only outside the zone': ['who', 'ipo'], 'hit batters': ['hb'], 'swings and calls': ['swo', 'swz', 'csz', 'cso'], 'swings and what they give': ['swo','swz','whz','who','ipz','ipo']}
a, b, m = bb(A), bb(B), bb(M); show(AA, a, a); show(BB, b, a); show('MLB ' + Y, m, b)
print(AA, 'with the parts of', BB); [show('  ' + n, bb({**A, **{k: B[k] for k in ks}}), a) for n, ks in SW.items()]
print(BB, 'with the parts of MLB'); [show('  ' + n, bb({**B, **{k: M[k] for k in ks}}), b) for n, ks in SW.items()]
two = np.arange(12) % 3 == 2
for n, ks, w in (('swings, two strikes only', ['swo', 'swz'], two), ('swings, before two strikes only', ['swo', 'swz'], ~two), ('calls, two strikes only', ['csz', 'cso'], two), ('calls, 3-0 only', ['csz', 'cso'], np.arange(12) == 9), ('swings, 3-2 only', ['swo', 'swz'], np.arange(12) == 11), ('swings, 0-2 only', ['swo', 'swz'], np.arange(12) == 2)): show('  ' + n, bb({**B, **{k: np.where(w, M[k], B[k]) for k in ks}}), b)
print('by count, ' + BB + ' less MLB, points: ' + ', '.join(B)); [print('  ', CNT[i], ' '.join(f'{100*(B[k][i]-M[k][i]):+6.1f}' for k in B)) for i in range(12)]
