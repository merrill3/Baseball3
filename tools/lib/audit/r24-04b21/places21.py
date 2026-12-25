# Misses, fouls and the side fouled by type, height and place: MLB's hitters at our own swings' places, counts and types (surf9.npz), and MLB's own bands.   SCR=.. python3 places21.py TAG [SET ..]
from lib21 import *; sys.path.insert(0, H + '/../r24-04b9'); import lib9
BN = ['over >.3', 'over 0-.3', 'top in', 'mid up', 'mid low', 'bottom in', 'under 0-.3', 'under >.3']; PL = ['inside, just off', 'inside, just in', 'outside, just off', 'outside, just in', 'low, just off', 'low, just in', 'high, just off', 'high, just in', 'off two edges', 'just inside a corner', 'middle', 'far inside', 'far outside', 'far low', 'far high']
def geo(d, bot, top): d['sl'], d['c'] = d['L'], d['b'].astype(int) * 3 + d['s'].astype(int); lib9.place(d, bot, top); v = d['v']; k = np.where(v > .3, 0, np.where(v > 0, 1, np.where(v > -.3, 2, 3))); d['k'] = np.where(d['up'], k, 7 - k); d['plate'] = d['a'] <= 0; return d
def gO(d): d['c'] = d.get('c'); return geo(d, 1.6, 3.5)
def gM(d): return geo(d, d['bot'] - lib9.RB, d['top'] + lib9.RB)
def band(d, wh, foul, up=None):                                        # 8 types x 8 bands: misses a swing, fouls of contact, share of fouls hit under
    c = d['t'] * 8 + d['k']; p = d['plate']; n = np.bincount(c[p], minlength=64); m = np.bincount(c[p & wh], minlength=64); f = np.bincount(c[p & foul], minlength=64); q = lambda a, b, lo: np.where(b >= lo, 100 * a / np.maximum(1, b), np.nan).reshape(8, 8)
    r = [n.reshape(8, 8), q(m, n, 100), q(f, n - m, 100)]
    if up is not None: s, k = up; r.append(q(np.bincount(c[p & foul & s], minlength=64), np.bincount(c[p & foul & k], minlength=64), 60))
    return r
if __name__ == '__main__':
    tag, S1 = sys.argv[1], sys.argv[2:]; O = gO(ours(tag, S1 or ())); M = gM(mlb()); la = np.nan_to_num(M['la']); hasla = M['foul'] & np.isfinite(M['la']); Mb = band(M, M['wh'], M['foul'], (hasla & (la > 30), hasla & ((la > 30) | (la < 0)))); W = lib9.want9(O); np.seterr(all='ignore')
    for nm, q in [('base', O)] + [(s, O['sets'][s]) for s in S1]:
        wh, fo = q['res'] == 0, q['res'] == 1; Ob = band(O, wh, fo, (q['off5'] < 0, q['off5'] != 0))
        for i, tt in ((1, 'misses a swing, %'), (2, 'fouls of contact, %'), (3, 'fouls hit under the ball, %')):
            print(f'\n{nm}: {tt}, over the plate: MLB / ours'); print(' ' * 13 + ' '.join('%13s' % b for b in BN))
            for t in range(8): print('%-13s' % NAME[t] + ' '.join('%6.1f/%6.1f' % (Mb[i][t, k], Ob[i][t, k]) for k in range(8)))
        P = lib9.places(O); print(f'\n{nm}: ours less MLB\'s hitters at the same places, counts and types, points: misses (all, fast, slow), then fouls of contact'); fast = O['t'] < 3
        for p in PL:
            m = P[p]; g = lambda y, w, k: 100 * (y[k].astype(float) - w[k]).mean(); print('  %-22s n%7d ' % (p, m.sum()) + ' '.join('%+6.1f' % g(wh, W[0], m & z) for z in (fast | True, fast, ~fast)) + '   |' + ' '.join('%+6.1f' % g(fo, W[1], m & z & ~wh) for z in (fast | True, fast, ~fast)))
        z = O['e'] <= 0; head('the same by type'); [row(l, [100 * (y[k & (O['t'] == t)].astype(float) - w[k & (O['t'] == t)]).mean() for t in range(8)], '%+7.1f') for l, y, w, k in (('misses, in the zone', wh, W[0], z), ('misses, off it', wh, W[0], ~z), ('fouls of contact, in', fo, W[1], z & ~wh), ('fouls of contact, off', fo, W[1], ~z & ~wh))]
