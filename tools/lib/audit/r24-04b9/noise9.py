# The limits' noise, sized before any limit was set: how a season of today's engine scatters by cell, and how MLB's own years scatter round the ruler (2022 to 2025).   SCR=SCRATCH python3 noise9.py DIR SEEDS -> noise9.json
from sum9 import *
dr, a = sys.argv[1:3]; lo, hi = map(int, a.split('-')); J = [json.load(open(f'{dr}/today-{s}.s9.json')) for s in range(lo, hi + 1)]; O = {'seeds': a}
def gaps(j, k): v = np.array(j[k]); return np.array([100 * (v[:, 1] - v[:, 2]) / v[:, 0], 100 * (v[:, 4] - v[:, 5]) / v[:, 3], 100 * (v[:, 6] - v[:, 7]) / v[:, 0]])   # misses a swing, fouls of contact, in play a swing
Y = [sums(m, *want9(m)) for m in (mlb([y]) for y in range(2022, 2026))]; M = mlb([2024, 2025]); mc = sub(M, ~M['wh'])
for k, names in (('place', list(places(sub(M, np.arange(len(M['t'])) < 9)))), ('type', [t + z for z in (' in', ' off') for t in T]), ('strikes', ['0', '1', '2'])):
    G = np.array([gaps(j, k) for j in J]); g = np.array([gaps(j, k) for j in Y]); O[k] = dict(names=names, today=G.mean(0).round(3).tolist(), se24=(G.std(0, ddof=1) * (2 / 24) ** .5).round(3).tolist(), mlb=np.sqrt((g ** 2).mean(0)).round(3).tolist(), swings=[int(z.sum()) for z in cells9(M)[k]], contacts=[int(z.sum()) for z in cells9(mc)[k]])
    for i, n in enumerate(names): print('%-22s' % n, ' | '.join('%s %+6.2f se %.2f MLB years %.2f' % (w, O[k]['today'][q][i], O[k]['se24'][q][i], O[k]['mlb'][q][i]) for q, w in enumerate(('miss', 'foul', 'in play'))))
json.dump(O, open(H + '/noise9.json', 'w'))
