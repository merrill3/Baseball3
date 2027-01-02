import sys; sys.path.insert(0, "/tmp/claude-0/s/436410762147/scratchpad/v750/pay/"); from lib import *
m0 = mlb(); M1 = prep(m0); P = lambda a, f='%.1f': ' '.join(f % x for x in a)
E = np.arange(-10, 11, 1)
for t, q in (('foul', M1[~M1.fair]), ('fair', M1[M1.fair]), ('all', M1)):
    q = q.copy(); q['r'] = q.ev - q.groupby('unit').ev.transform('mean') + q.ev.mean(); b = np.digitize(q.d, E)
    print(t, 'n by step', P([np.sum(b == j) for j in range(1, 21)], '%d'))
    print(t, 'plain mean ev by step -10..+10:', P([q.ev[b == j].mean() for j in range(1, 21)]))
    print(t, 'inside-unit mean ev          :', P([q.r[b == j].mean() for j in range(1, 21)]))
    for lo, hi, nm in ((-99, 10, 'launch under 10'), (10, 25, '10 to 25'), (25, 99, '25 up')):
        g = q[(q.la >= lo) & (q.la < hi)]; bb = np.digitize(g.d, E); print('   ', nm, P([g.ev[bb == j].mean() for j in range(1, 21)]))
q = M1[~M1.fair]; b = np.digitize(q.d, E); print('foul launch: mean', P([q.la[b == j].mean() for j in range(1, 21)]), '| SD', P([q.la[b == j].std() for j in range(1, 21)]))
print('foul depth mean', P([q.dep[b == j].mean() for j in range(1, 21)]))
