# Plain counted misses a swing, no model: height x type family, MLB 2024 and 2025 beside today's engine and the point.   SCR=.. python3 typeplace.py PIT_DIR SEEDS
from fits import *
a, b = map(int, sys.argv[2].split('-')); D = {'MLB 24': mlb([2024]), 'MLB 25': mlb([2025]), 'today': eng(sys.argv[1], 'jhead', range(a, b + 1)), 'point': eng(sys.argv[1], 'jbuild', range(a, b + 1))}
FAM = {'four-seamers': [0], 'sinkers': [1], 'cutters': [2], 'sliders, sweepers': [3, 4], 'curves': [5], 'changeups, splitters': [6, 7]}; E = .3
Z = {'high, just off': lambda d: (d['v'] > 0) & (d['v'] <= E) & d['up'], 'high, just in': lambda d: (d['v'] > -E) & (d['v'] <= 0) & d['up'], 'middle': lambda d: d['v'] <= -E, 'low, just in': lambda d: (d['v'] > -E) & (d['v'] <= 0) & ~d['up'], 'low, just off': lambda d: (d['v'] > 0) & (d['v'] <= E) & ~d['up']}
for what in ('misses a swing', 'fouls of contact'):
    print('\n' + what + ', %, pitches over the plate (0.3 ft bands): ' + ', '.join(D)); print('%-22s' % '' + ' '.join('%27s' % z for z in Z))
    for f, t in FAM.items():
        r = '%-22s' % f
        for z in Z.values():
            for d in D.values(): m = d['sw'] & np.isin(d['t'], t) & z(d) & (d['a'] <= 0); m = m if what[0] == 'm' else m & ~d['wh']; r += '%6.1f' % (100 * (d['wh'] if what[0] == 'm' else d['foul'])[m].mean())
            r += '    '
        print(r)
