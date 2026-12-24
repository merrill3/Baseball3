# Is like() sound? Give it half of MLB's games as "the engine": its rate must come back. Then with the other half's pitches thinned to our own places.   python3 liketest.py MLB_DIR
import sys; from lib5 import *
d = mlb(sys.argv[1], (2024, 2025)); h = d['gm'] % 2 == 0; A = {k: v[h] for k, v in d.items()}; B = {k: v[~h] for k, v in d.items()}
for n, y, m in (('swings', lambda x: x['sw'], lambda x: x['o'] < 9), ('called strikes', lambda x: x['o'] == 1, lambda x: x['tk']), ('whiffs', lambda x: x['miss'], lambda x: x['sw'])):
    for z, w in (('in the zone', lambda x: x['e'] <= 0), ('off it', lambda x: x['e'] > 0)):
        mb = m(B); q = like(A, B, y, m(A), mb); s = w(B)[mb]; c = B['c'][mb][s]; g = 100 * (np.bincount(c, y(B)[mb][s], 12) - np.bincount(c, q[s], 12)) / np.bincount(c, minlength=12); print(f'{n:15s}{z:12s}' + ' '.join(f'{x:+5.1f}' for x in g))
