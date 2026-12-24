# Printed, not judged (the brief): misses and fouls by height and type; runs, hits and contact by type. MLB's rows are the ones already in reader/out/typeplace.txt and out/read-extras.txt (2024-25).   python3 print2.py PIT_DIR SEEDS ARM [ARM ..]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/..'); from lib9 import *
dr, sd, *arms = sys.argv[1:]; lo, hi = map(int, sd.split('-')); SD = range(lo, hi + 1)
FAM = {'four-seamers': [0], 'sinkers': [1], 'cutters': [2], 'sliders, sweepers': [3, 4], 'curves': [5], 'changeups, splitters': [6, 7]}
Z = {'high, just off': lambda d: (d['v'] > 0) & (d['v'] <= E) & d['up'], 'high, just in': lambda d: (d['v'] > -E) & (d['v'] <= 0) & d['up'], 'middle': lambda d: d['v'] <= -E, 'low, just in': lambda d: (d['v'] > -E) & (d['v'] <= 0) & ~d['up'], 'low, just off': lambda d: (d['v'] > 0) & (d['v'] <= E) & ~d['up']}
N = {a: np.zeros((6, 5, 3)) for a in arms}; Y = {a: np.zeros((8, 5)) for a in arms}
for a in arms:
    for s in SD:
        d = eng(dr, a, [s], swings=False); on = d['sw'] & (d['a'] <= 0)
        for i, t in enumerate(FAM.values()):
            for j, z in enumerate(Z.values()): m = on & np.isin(d['t'], t) & z(d); N[a][i, j] += [m.sum(), (m & d['wh']).sum(), (m & d['foul']).sum()]
        for t in range(8): m = d['sw'] & (d['t'] == t); b = m & d['ip']; Y[a][t] += [m.sum(), (m & d['wh']).sum(), (m & d['foul']).sum(), b.sum(), (b & np.isin(d['evt'], (4, 5, 6, 7))).sum()]
print('seasons', sd, ', '.join(arms))
for w, f in (('misses a swing', lambda n: 100 * n[..., 1] / n[..., 0]), ('fouls of contact', lambda n: 100 * n[..., 2] / (n[..., 0] - n[..., 1]))):
    print('\n%s, %%, pitches over the plate (0.3 ft bands)\n%-22s' % (w, '') + ' '.join('%*s' % (6 * len(arms) + 3, z) for z in Z))
    for i, k in enumerate(FAM): print('%-22s' % k + ' '.join(''.join('%6.1f' % f(N[a])[i, j] for a in arms) + '   ' for j in range(5)))
print('\n%-34s' % '' + ' '.join('%6s' % t for t in T))
for n, v in (('misses a swing, %', lambda y: 100 * y[:, 1] / y[:, 0]), ('fouls of contact, %', lambda y: 100 * y[:, 2] / (y[:, 0] - y[:, 1])), ('put in play a swing, %', lambda y: 100 * y[:, 3] / y[:, 0]), ('hits a ball in play, %', lambda y: 100 * y[:, 4] / y[:, 3])):
    for a in arms: print('%-34s' % (n + '  ' + a) + ' '.join('%6.1f' % x for x in v(Y[a])))
for k, n, p in (('rv100', 'runs a 100 pitches, for hitters', 2), ('ev', 'exit speed', 1), ('ground', 'ground balls, %', 1)):
    for a in arms: J = [json.load(open(f'{H}/out/seasons/{a}-{s}.json'))['types'] for s in SD]; print('%-34s' % (n + '  ' + a) + ' '.join('%6.*f' % (p, np.mean([j[t][k] for j in J])) for t in T))
