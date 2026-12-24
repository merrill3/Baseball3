# The table: height band x type, over the plate and off it, misses a swing, fouls of contact, in play a swing.   table.py mlb | ARM SEEDS
from lib9b import *
def show(sides, off=False, what=('wh', 'foul', 'ip')):
    for w in what:
        print('\n' + {'wh': 'MISSES a swing', 'foul': 'FOULS of contact', 'ip': 'IN PLAY a swing'}[w] + ' %, ' + ('off the plate' if off else 'over the plate') + '; (standard error over games)'); print('%-22s' % '' + ' '.join('%13s' % b for b in B))
        for f, t in FAM.items():
            for n, d in sides.items():
                z = (d['over'] != off) & np.isin(d['t'], t) & (True if w != 'foul' else ~d['wh']); r = [rate(100 * d[w], d['grp'], z & (d['k'] == k)) for k in range(8)]; print('%-13s%-9s' % (f, n) + ' '.join('%6.1f (%4.1f)' % x for x in r))
if __name__ == '__main__':
    A = {}
    for q in sys.argv[1:]:
        if q == 'mlb': A['MLB'] = mlb()
        elif q == 'years': A.update({'2024': mlb([2024]), '2025': mlb([2025])})
        else: a, s = q.split(':'); d = ours(a, eval(f'range({s.replace("-", ",")}+1)')); d['grp'] = d['grp'] * 10000 + d['gm']; A[a] = d
    show(A); show(A, True)
    print('\nswings, thousands, over the plate'); [print('%-13s%-9s' % (f, n) + ' '.join('%13.1f' % ((d['over'] & np.isin(d['t'], t) & (d['k'] == k)).sum() / 1000) for k in range(8))) for f, t in FAM.items() for n, d in A.items()]
