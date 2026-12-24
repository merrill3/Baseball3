# Four-seamers (and every type) in the zone: what a ball in play is worth by strikes, in and off the zone; how hard and how high; batting average on balls in play.   SCR=SCRATCH python3 ffin.py SEEDS
from com import *; a, z = map(int, sys.argv[1].split('-')); SD = list(range(a, z + 1)); W = {'MLB': mlb([2024, 2025]), 'today': eng('head', SD), 'point': eng('point', SD)}; w = np.array([0, 0, 0, 0, .47, .77, 1.04, 1.4, 0, .47, 0]) 
print('by type, in the zone | off it: share of swings put in play %, hits (homers apart) a ball in play %, homers %, mean exit speed; MLB / today / point')
for t in (0, 1, 2, 3, 6):
    for n, q in (('in', 0), ('off', 1)):
        o = []
        for d in W.values(): m = (d['t'] == t) & (d['off'] == bool(q)); i = m & d['ip']; e = d['evt'][i]; o.append('%.1f %.1f %.1f %.1f' % (100 * i.sum() / (m & d['sw']).sum(), 100 * np.isin(e, (4, 5, 6)).mean(), 100 * (e == 7).mean(), np.nanmean(d['ev'][i])))
        print(f'  {T[t]} {n:4s}', ' / '.join(o))
print('four-seamers, share of balls in play from off the zone %', ' / '.join('%.1f' % (100 * d['off'][(d['t'] == 0) & d['ip']].mean()) for d in W.values()))
