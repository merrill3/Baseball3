# Played arms scored: average gap to MLB's own table by cell (height x type, over the plate and off it), weighted by MLB's swings (misses, fouls of contact, in play a swing), the side fouled, launch angle, ground balls, pop-ups and exit speed by cell; the six cells the brief names; noise by seeds.   score.py SEEDS ARM ..
from lib9b import *
a, b = map(int, sys.argv[1].split('-')); M = mlb(); C = lambda d: np.where(d['over'], 0, 64) + d['t'] * 8 + d['k']; L = lambda d: np.isfinite(d['la'])
def tab(d, w=None):
    c = C(d); f = lambda m, y: (np.bincount(c[m], minlength=128), np.bincount(c[m], y[m].astype(float), minlength=128) / np.maximum(1, np.bincount(c[m], minlength=128))); A = np.ones(len(c), bool); hit = ~d['wh']; ip = d['ip'] & L(d) & np.isfinite(d['ev']); un = d['foul'] & ((d['uf'] | d['of']))
    return {'misses': f(A, 100. * d['wh']), 'fouls': f(hit, 100. * d['foul']), 'in play': f(A, 100. * d['ip']), 'side': f(un, 100. * d['uf']), 'launch': f(ip, d['la']), 'ground': f(ip, 100. * (d['la'] < 10)), 'pop-ups': f(ip, 100. * (d['la'] > 50)), 'exit speed': f(ip, d['ev']), 'homers': f(d['ip'], 100. * d['hr'])}
M['uf'], M['of'] = M['la'] > 30, M['la'] < 0; TM = tab(M); H1, H2 = [tab(sub(M, M['y'] == y)) for y in (2024, 2025)]
print('%-10s' % 'average gap' + ' '.join('%10s' % k for k in TM)); g = lambda A, B: [abs(A[k][1] - B[k][1])[(z := (A[k][0] > 60) & (B[k][0] > 200))] @ B[k][0][z] / B[k][0][z].sum() for k in B]; print('%-10s' % '2024-2025' + ' '.join('%10.2f' % x for x in g(H1, H2)))
for m in sys.argv[2:]:
    S_ = [s for s in range(a, b + 1) if os.path.exists(f'{PIT}/{m}-{s}.x9b')]; d = ours(m, S_); d['uf'], d['of'] = d['off'] < 0, d['off'] > 0; t = tab(d); print('%-10s' % m + ' '.join('%10.2f' % x for x in g(t, TM)), ' seeds', S_)
    print('   misses less MLB, over the plate:', ' | '.join('%s %s' % (T[q], ' '.join('%+.0f' % (t['misses'][1][8 * q + k] - TM['misses'][1][8 * q + k]) if t['misses'][0][8 * q + k] > 60 and TM['misses'][0][8 * q + k] > 200 else '.' for k in range(8))) for q in range(8)))
    print('   launch less MLB:', ' | '.join('%s %s' % (T[q], ' '.join('%+.0f' % (t['launch'][1][8 * q + k] - TM['launch'][1][8 * q + k]) if t['launch'][0][8 * q + k] > 60 and TM['launch'][0][8 * q + k] > 200 else '.' for k in range(8))) for q in range(8)))
