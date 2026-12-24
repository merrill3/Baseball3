# Which types lose the strikeouts looking: strikeouts looking a 1,000 two-strike pitches, by type.   python3 -I looktype.py LIBDIR MLB.npz SEASONS_DIR SEEDS
import sys; sys.path.insert(0, sys.argv[1]); from lib import *
seeds = [int(x) for x in sys.argv[4].split(',')]; S = {a: eng(sys.argv[3], a, seeds) for a in ('today', 'point')}; S['MLB'] = mlb(sys.argv[2], [2024, 2025]); print('type   ' + '   '.join(f'{a}: looking a 1,000, share of its strikeouts %' for a in S))
for t in list(range(8)) + [None]:
    o = []
    for d in S.values(): two = d['s'] == 2; m = two & (d['t'] == t if t is not None else True); k = m & d['pa'] & (d['evt'] == 3); o.append('%5.1f  %5.1f' % (1000 * (k & d['cs']).sum() / two.sum(), 100 * d['cs'][k].mean()))
    print(T[t] if t is not None else 'all', '   ', '      '.join(o))
