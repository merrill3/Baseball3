# Hits, singles, doubles, triples, homers and errors in 1,000 balls by launch and by exit speed.   SCR=.. python3 tab13.py NAME=mlb NAME=FILE.bip[,FILE.bip] NAME=toss:FILE ..     the first is the measure
from lib13 import *
D = {}
for q in sys.argv[1:]:
    n, f = q.split('='); D[n] = mlb() if f == 'mlb' else pd.concat([toss(x) for x in f[5:].split(',')]) if f.startswith('toss:') else pd.concat([bip(x) for x in f.split(',')])
def show(t, key, B, names):
    print('\n' + t); print('%-13s %-7s %6s | %5s %5s %5s %5s %5s %5s' % ('', '', 'share%', 'hits', '1B', '2B', '3B', 'HR', 'err')); R = {n: rates(d, cuts(key(d), B), len(B) - 1) for n, d in D.items()}
    for i, l in enumerate(names):
        for j, (n, (N, r)) in enumerate(R.items()): print('%-13s %-7s %6.2f | ' % (l if j == 0 else '', n, 100 * N[i] / N.sum()) + ' '.join('%5.0f' % (1000 * x) for x in [r[1:5, i].sum(), *r[1:6, i]]))
lab = lambda B: ['%g to %g' % (a, b) for a, b in zip(B, B[1:])]
show('by kind', lambda d: d.la, CL, CN); show('all', lambda d: d.la * 0, [-1, 1], ['all'])
for n, d in D.items(): h = d.k.between(1, 3).sum(); print(n, 'BABIP without homers %.4f' % (h / (d.k != 4).sum()))
if '-s' not in os.environ.get('OPT', ''):
    show('by launch, degrees', lambda d: d.la, LB, lab(LB))
    for c in range(4): show(CN[c] + ' by exit speed', lambda d, c=c: np.where(cuts(d.la, CL) == c, d.ev, np.nan), EB + [999], lab(EB) + ['-'])
