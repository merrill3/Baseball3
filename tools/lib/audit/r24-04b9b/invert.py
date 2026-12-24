# MLB's misses and which side of the ball was fouled, turned back into the engine's own two numbers: the mean of the miss added (m, inches, above 0 the bat over the ball) and the spread's share (s), band by band and type, over the plate; every other factor of a swing (hitter, timing, reach, core, bite) stays as our swing had it. Then what those two say about the third, fouls of contact, which wasn't used.
#   invert.py ARM:SEEDS [thin]
from lib9b import *; from scipy.optimize import least_squares; from scipy.special import ndtr; import json
M = mlb(); a, s = sys.argv[1].split(':'); d = ours(a, eval(f'range({s.replace("-", ",")}+1)')); thin = float(sys.argv[2]) if len(sys.argv) > 2 else 4; d = sub(d, np.random.default_rng(1).random(len(d['t'])) < 1 / thin)
import arith9 as A; con = d['res'] > 1; cost = 1.
def model(x, m, s):                                                    # chances under a mean m added and the spread x s: miss, foul of contact (glancing; lines apart), the under share of glancing fouls
    e = x['e']; loc = 2.4 * np.maximum(0, x['e9'] + .8) + 3. * x['ch'] * np.maximum(0, x['e9']); sd = x['kk'] * x['eff'] * x['short'] * np.sqrt(x['csd'] ** 2 + (x['mm'] * loc) ** 2 + x['bb'] ** 2) * s; mu = x['mean'] + m; r, c = x['r0'], np.minimum(x['core'], x['r0']); P = lambda v: ndtr((v - mu) / sd)
    lo, l, h, hi = P(-r), P(-c), P(c), P(r); dead = r <= 0; hit = np.where(dead, 0, hi - lo); fair = np.where(dead, 0, h - l); u, o = np.where(dead, 0, l - lo), np.where(dead, 0, hi - h); return 1 - hit.mean(), ((u + o + fair * x['line']) / 1).mean() / hit.mean(), u.mean() / (u + o).mean(), sd.mean()
pt = a == 'point'; import json as J
if pt: q = J.load(open(H + '/../r24-04b9/point.json')); k = q['SWING.missAt']; e9 = A.dist(d['a'] + np.where(d['u'] > 0, k['inside'], k['outside']), d['v'] + np.where(d['up'], k['up'], k['low']), k['round'])
else: e9 = d['e']
d['e9'] = e9; g = np.zeros(len(d['t'])); 
for t in range(8): z = con & (d['t'] == t); g[d['t'] == t] = d['foul'][z].mean()
d['line'] = g; O = {}
print('%-12s%-11s | %-29s | %-23s | %6s %6s %6s | %s' % ('type', 'band', 'MLB: miss, foul, under', a + ': same', 'm', 's', 'sd', 'foul told (not used)'))
for t in range(8):
    for k in range(8):
        z = d['over'] & (d['t'] == t) & (d['k'] == k); y = M['over'] & (M['t'] == t) & (M['k'] == k)
        if y.sum() < 400 or z.sum() < 60: continue
        w = M['wh'][y].mean(); f = M['foul'][y & ~M['wh']].mean(); fl = y & M['foul'] & np.isfinite(M['la']); un = (M['la'][fl] > 30).sum() / ((M['la'][fl] > 30) | (M['la'][fl] < 0)).sum(); x = sub(d, z); q0 = model(x, 0, 1); L = lambda p: np.log(p / (1 - p)); un = np.clip(un, .03, .97)
        R = least_squares(lambda p: [L(model(x, p[0], np.exp(p[1]))[0]) - L(w), L(np.clip(model(x, p[0], np.exp(p[1]))[2], 1e-4, 1 - 1e-4)) - L(un)], [0, -.1]); m, s_ = R.x[0], np.exp(R.x[1]); q = model(x, m, s_); O[f'{T[t]}|{k}'] = [m, s_, q[3], float(x['mean'].mean()), float(x['h'].mean()), int(y.sum())]
        print('%-12s%-11s | %5.1f %5.1f %5.1f  (%6d)      | %5.1f %5.1f %5.1f       | %+6.2f %6.2f %6.2f | %5.1f' % (T[t], B[k], 100 * w, 100 * f, 100 * un, y.sum(), 100 * q0[0], 100 * q0[1], 100 * q0[2], m, s_, q[3], 100 * q[1]) + ('' if R.cost < 1e-4 else '   no fit, cost %.3f' % R.cost))
json.dump(O, open(H + f'/out/invert-{a}.json', 'w'))
