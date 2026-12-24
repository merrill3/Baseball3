# The arithmetic of a miss, a foul and a ball in play under other numbers, exact swing by swing (probe9.py keeps what each rested on). Used by reach9.py and fit9.py.
#   W: side = [inside, outside], height = [up, low]: feet added to the distance past that edge, for misses only; round: the corner's radius for misses. share: a hitter's spread with none, one, two strikes. reach: by type.
#   k = [inside, outside, up, low] is the other shape tried (weights; it reaches less, part1.md): the distance from the middle, each way by its own weight, the two ways added as the sides of a right angle; less 0.8 ft it is the distance off the edge a miss reads.
#   F: pow (SWING.foulPow), high (the fair core x exp(-high x feet above 2.55)), ride (x exp(-ride x the type's own rise over a fastball's of its speed, see RIDE)), foulStrike [none, one, two].
from lib9 import *; from math import erf
_g = np.linspace(-8, 8, 8001); _p = np.array([.5 * (1 + erf(v / 2 ** .5)) for v in _g]); Phi = lambda v: np.interp(v, _g, _p)
REACH = np.array([1.0264, 1.2846, 1.109, .9891, 1.137, 1.0917, 1.0756, 1.0198]); SHARE = np.array([1.062, .971, .7825]); SH = np.array([1., .9871, .9474, .8996, .8683, .8374, .9138, .9114])
def dist(a, v, r): return np.where((r > 0) & (a > -r) & (v > -r), np.hypot(np.maximum(a + r, 0), np.maximum(v + r, 0)) - r, np.maximum(a, v))
class Swings:
    def __init__(o, d, thin=1, seed=1):
        if thin > 1: d = sub(d, np.random.default_rng(seed).random(len(d['t'])) < 1 / thin)
        o.d = d; o.pm, o.pf = want9(d); con = d['res'] > 1; o.dead = d['r0'] <= 0; o.w = np.ones(len(d['t'])); o.reach0 = REACH; o.share0 = SHARE
        from sklearn.ensemble import HistGradientBoostingClassifier as G                 # the chance that a ball met in the fair core goes foul past a line, on the ground or in the air, by timing, place and type
        X = np.column_stack([d['tv'], d['in_'], d['z_'], d['t'], d['spd']]); o.line = G(max_iter=80, min_samples_leaf=200, early_stopping=False, random_state=0, categorical_features=[3]).fit(X[con], d['foul'][con]).predict_proba(X)[:, 1]
    def run(o, side=(0, 0), height=(0, 0), round=0., reach=None, share=None, core=None, slope=(0, 0, 0, 0), k=None, chase=None):      # chase: {type number: TYPE.chase} in place of 0.7 -> chance of a miss, of a foul once met; core: a factor on the fair core, swing by swing
        d = o.d; ch = d['ch'] if not chase else np.select([d['t'] == t for t in chase], list(chase.values()), d['ch']); i = d['u'] > 0; a = d['a'] + np.where(i, side[0], side[1]) + np.maximum(0, d['a']) * np.where(i, slope[0], slope[1]); v = d['v'] + np.where(d['up'], height[0], height[1]) + np.maximum(0, d['v']) * np.where(d['up'], slope[2], slope[3]); e = dist(a, v, round) if k is None else np.hypot(np.where(i, k[0], k[1]) * np.maximum(0, d['a'] + .8), np.where(d['up'], k[2], k[3]) * np.maximum(0, d['v'] + .8)) - .8; loc = 2.4 * np.maximum(0, e + .8) + 3. * ch * np.maximum(0, e)
        kk = d['kk'] * d['eff'] * d['short'] * (1 if share is None else (np.asarray(share) / o.share0)[d['s']]); sd = kk * np.sqrt(d['csd'] ** 2 + (d['mm'] * loc) ** 2 + d['bb'] ** 2); f = 1 if reach is None else (np.asarray(reach) / o.reach0)[d['t']]; r = d['r0'] * f; c = d['core'] * f * (1 if core is None else core); c = np.minimum(c, r)
        q = lambda x: Phi((x - d['mean']) / sd) - Phi((-x - d['mean']) / sd); hit = np.where(o.dead, 0, q(r)); fair = np.where(o.dead, 0, q(c)); return 1 - hit, np.where(hit > 0, (hit - fair + fair * o.line) / np.maximum(hit, 1e-9), 1)
def table(o, m, f, W=None):                                              # gaps to MLB at like places, points: by place, type, strikes; misses then fouls
    d = o.d; w = o.w if W is None else W; c = w * (1 - m); g = lambda x, y, z: 100 * (x[z] * y[z]).sum() / x[z].sum(); P = places(d); off = d['e'] > 0
    K = {**P, **{'strikes %d' % s: d['s'] == s for s in range(3)}, **{T[t] + ' in': ~off & (d['t'] == t) for t in range(8)}, **{T[t] + ' off': off & (d['t'] == t) for t in range(8)}}
    return {k: (g(w, m - o.pm, z), g(c, f - o.pf, z), 100 * w[z].sum() / w.sum()) for k, z in K.items()}
