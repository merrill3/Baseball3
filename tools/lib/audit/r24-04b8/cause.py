# Which part of the swing choice makes the gap by type? Every choice of the seasons worked out again with one part changed (no season played), beside MLB's hitters at the same places.   python3 cause.py PIT_DIR SEEDS
from lib8 import *
d = rec(sys.argv[1], 'today', [int(x) for x in sys.argv[2].split(',')], True); w = want8(d); C = {'inside': .1, 'away': .06}
side = np.where(d['a'] > 0, np.where(d['u'] > 0, C['inside'], -C['away']), 0.); rest = d['o'] + side                      # o = lay - lean - rush - side
s0 = swing(d); print('check: what happened less what is worked out, points: %.3f' % (100 * (d['sw'].mean() - s0.mean()))); print('type' + ' ' * 40 + ' '.join(f'{t:>6s}' for t in T))
for n, m in cells(d): print(f'{n:16s} MLB at our places          ', row(bytype(d, w, m), '%6.1f')); print(f'{"":16s} ours                       ', row(bytype(d, d['sw'] * 1., m), '%6.1f'))
print('\nhow far each type\'s misread movement draws the eye toward the zone, off the zone: feet nearer'); m = d['off']; print(' ' * 43, row(bytype(d, (edge(d['px'], d['z']) - edge(d['sx'], d['sz'])) / 100, m), '%6.2f'))
print('the spread of his judgment, feet'.ljust(43), row(bytype(d, d['nsd'] / 100, m), '%6.2f')); print('\nours less MLB, with the part named changed; each line re-levelled to the same swings in the zone and off it together')
def lev(f):                                                            # shift all alike so that the league swings as often as today
    lo, hi = -.5, .5
    for _ in range(18):
        k = (lo + hi) / 2; lo, hi = (k, hi) if f(k).mean() < s0.mean() else (lo, k)
    return f(k)
V = {'as it is': s0, 'movement not misread (lookShare 0)': lev(lambda k: swing(d, d['px'], d['z'], add=k)), 'misread x 1.5': lev(lambda k: swing(d, d['px'] + 1.5 * (d['sx'] - d['px']), d['z'] + 1.5 * (d['sz'] - d['z']), add=k)),
     'inside and away alike (side 0)': lev(lambda k: swing(d, o=rest, add=k)), 'no lean of his own, no rush, no early read': lev(lambda k: swing(d, o=-side - .1, add=k)), 'judgment 30 % sharper': lev(lambda k: swing(d, sd=d['nsd'] * .7, add=k)), 'judgment 30 % rougher': lev(lambda k: swing(d, sd=d['nsd'] * 1.3, add=k))}
for n, m in cells(d):
    print(n); W = bytype(d, w, m); N = np.array([(m & (d['t'] == t)).sum() for t in range(8)])
    for k, p in V.items(): x = bytype(d, p, m) - W; print(f'   {k:40s}', row(x), '  average miss %.2f' % (abs(x) @ N / N.sum()))
