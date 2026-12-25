# Misses a swing by how far off the plate, one direction at a time (the other way inside the zone), sinkers and cutters against MLB 2024 and 2025.   SCR=.. python3 far.py ARM:SEEDS ..
import sys, os; HJ = os.path.dirname(os.path.abspath(__file__)); os.environ.setdefault('PIT', os.environ['SCR'] + '/pit'); sys.path.insert(0, HJ + '/../r24-04b9b'); from lib9b import *
A = {'MLB': mlb()}; [A.__setitem__(q.split(':')[0], ours(q.split(':')[0], [int(x) for x in q.split(':')[1].split(',')])) for q in sys.argv[1:]]
D = {'inside': lambda d: np.where((d['u'] > 0) & (d['v'] <= 0), d['a'], -1), 'outside': lambda d: np.where((d['u'] <= 0) & (d['v'] <= 0), d['a'], -1), 'up': lambda d: np.where(d['up'] & (d['a'] <= 0), d['v'], -1), 'down': lambda d: np.where(~d['up'] & (d['a'] <= 0), d['v'], -1)}
E_ = [0, .3, .6, .9, 1.2, 1.5, 9]
for t in (1, 2):
    for w, f in D.items():
        print('\n%s, %s: feet off   ' % (T[t], w) + ' '.join('%14s' % x for x in ('0 to .3', '.3 to .6', '.6 to .9', '.9 to 1.2', '1.2 to 1.5', 'over 1.5')))
        for n, d in A.items():
            x = f(d); s = [];
            for lo, hi in zip(E_[:-1], E_[1:]): m = (d['t'] == t) & (x > lo) & (x <= hi); k = m.sum(); p = d['wh'][m].mean() if k else np.nan; s.append('%6.1f (%5d)' % (100 * p, k / (1 if n == 'MLB' else len(np.unique(d['grp'])) / 2)) if k >= 20 else '       .      ')
            print('   %-20s' % n + '   '.join(s))
print('\n(in brackets: swings in two seasons)')
