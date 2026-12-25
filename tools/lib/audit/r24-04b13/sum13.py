# Loose games beside each other and beside MLB: per team-game, and hits by kind of ball (homers in).   SCR=.. python3 sum13.py NAME ..     (SCR/gm/NAME*.json and .bip; several parts are added together)
from lib13 import *; import json, glob
M = mlb('mlball'); c = lambda d: np.digitize(d.la, [10, 25, 50.0001]); hk = lambda d: np.isin(d.k.values, (1, 2, 3, 4))
def row(n, d, o=None):
    g = c(d); h = hk(d); k = d.k.values; b = (h & (k != 4)).sum() / (k != 4).sum(); s = '%-10s ' % n + ' '.join('%5.0f' % (1000 * h[g == i].mean()) for i in range(4)) + ' %6.0f' % (1000 * h[d.la.values < -20].mean()) + '   %.4f' % b
    if o: t = 2 * o['g']; r = o['res']; s += '  %5.2f %5.3f %5.3f %5.3f %5.3f  %5.2f %5.2f  %6.3f s a game' % (o['runs'] / t, r['2B'] / t, r['3B'] / t, r['HR'] / t, r.get('E', 0) / t, r['K'] / t, r['BB'] / t, o['sec'] / o['g'])
    print(s)
print('hits in 1,000: grounders liners flies pop-ups choppers   BABIP   | a team-game: runs doubles triples homers errors strikeouts walks'); row('MLB', M); R = []
for n in sys.argv[1:]:
    J = [json.load(open(f)) for f in sorted(glob.glob(f'{S}/gm/{n}[-.]*json'))]; o = dict(g=sum(j['g'] for j in J), runs=sum(j['runs'] for j in J), sec=sum(j['sec'] for j in J), res={k: sum(j['res'].get(k, 0) for j in J) for k in J[0]['res']}); d = pd.concat([bip(f) for f in sorted(glob.glob(f'{S}/gm/{n}[-.]*bip'))]); row(n, d, o)
