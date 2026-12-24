# Question 3: every season line of 4b4's rule, and the counts at like places, for each arm.   python3 arms.py MLB_DIR PIT_DIR ARM ...      (today must be there)
# Limits: a pair; {head: d} today's own average and d either way; {mlb: v, no_farther: d} no farther from v than today's average plus d (or_within: at least that).
# "years" prints how far walks, strikeouts and first-pitch strikes sit from MLB 2025 and from 2025-26.
import sys, json; from lib5 import *; from concurrent.futures import ProcessPoolExecutor
md, pd, arms = sys.argv[1], sys.argv[2], [a for a in sys.argv[3:] if a[0] != '-']; SE = range(104, 110); RU = json.load(open('../../r24-04b4/rule.json'))['lines']
def get(j, p):
    for k in p.split('/'): j = j[int(k)] if isinstance(j, list) else j[k]
    return float(j)
def vals(a): J = [json.load(open(f'{pd}/{a}-{s}.json')) for s in SE]; return {l['id']: np.array([get(j, l['read']) for j in J]) for l in RU if 'band' in l and '/' in l.get('read', '') and l['band'] != [None, None]}
def limits(b, h):
    if isinstance(b, list): return b
    if 'head' in b: return [h - b['head'], h + b['head']]
    m = b['mlb'] if not isinstance(b['mlb'], dict) else b['mlb']['value']; d = max(abs(h - m) + b['no_farther'], b.get('or_within', 0)); return [m - d, m + d]
def places(a):
    E = engine(pd, a); U = mlb(md, (2025,)); M = mlb(md, (2024, 2025)); o = []; iz = E['e'] <= 0; one = np.minimum(E['dx'], E['dz']) <= 0; near = (E['e'] > 0) & (E['e'] <= .3); inc = (E['dx'] <= 0) & (E['dz'] <= 0) & (E['dx'] > -.3) & (E['dz'] > -.3); tk = E['tk']; q = like(U, E, lambda d: d['o'] == 1, U['tk'], tk); y = E['o'][tk] == 1; g = lambda m, y, q: 100 * float((y[m] - q[m]).mean()); c = E['c']
    o.append('calls less MLB 2025: off two %+.1f, off one %+.1f, in a corner %+.1f; by count ' % tuple(g(m[tk], y, q) for m in (near & ~one, near & one, inc)) + ' '.join('%+.1f' % g(c[tk] == i, y, q) for i in range(12)))
    q = like(M, E, lambda d: d['sw'], M['o'] < 9, c < 99); y = E['sw']; o.append('swings less MLB 2024-25: off two %+.1f, off one %+.1f, in a corner %+.1f' % tuple(g(m, y, q) for m in (near & ~one, near & one, inc))); [o.append(f'   {n} by count ' + ' '.join('%+.1f' % g((c == i) & m, y, q) for i in range(12)) + '  all %+.1f' % g(m, y, q)) for n, m in (('in the zone', iz), ('off it', ~iz))]
    z = lambda d: 100 * np.bincount(d['c'], d['e'] <= 0, 12) / np.bincount(d['c'], minlength=12); o.append('zone % by count less MLB 2025: ' + ' '.join('%+.1f' % v for v in z(E) - z(U))); return a, o
if __name__ == '__main__':
    V = {a: vals(a) for a in ['today'] + [a for a in arms if a != 'today']}; H = {k: v.mean() for k, v in V['today'].items()}; KEY = ['g BB%', 'g K%', 'g first pitch', 'g runs', 'g BABIP', 'g HBP%', 'g HR', 'g SP innings', 'g walk spread', 'g RP busiest', 'g whiff', 'g whiff ST']; lim = {l['id']: limits(l['band'], H[l['id']]) for l in RU if l['id'] in H}
    print(f'{"":8s}' + ''.join(f'{k[2:]:>15s}' for k in KEY)); print(f'{"limits":8s}' + ''.join(f'{lim[k][0]:8.3f}-{lim[k][1]:6.3f}' if lim[k][1] < 10 else f'{lim[k][0]:8.2f}-{lim[k][1]:6.2f}' for k in KEY))
    for a, v in V.items():
        bad = [f'{k} {x.mean():.3f} ({lim[k][0]:.3f} to {lim[k][1]:.3f})' for k, x in v.items() if not lim[k][0] <= x.mean() <= lim[k][1]]; print(f'{a:8s}' + ''.join(f'{v[k].mean():14.3f}' + ('*' if not lim[k][0] <= v[k].mean() <= lim[k][1] else ' ') for k in KEY)); print(f'{"  +-":8s}' + ''.join(f'{(v[k] - V["today"][k]).std(ddof=1) / 6 ** .5:14.3f} ' for k in KEY)); print('        misses', len(bad), 'of', len(v), '|', '; '.join(b for b in bad))
    if '--short' not in sys.argv:
        with ProcessPoolExecutor(2) as p: [print(f'\n{a}\n ' + '\n '.join(o)) for a, o in p.map(places, V)]
