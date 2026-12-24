# Does the sinkers' miss matter? Points of swings turned into strikeouts, walks and runs, by arithmetic through the counts: every two-strike sinker off the zone taken 1.6 (or 3.8, or, as in today's engine, 13) points less or more often gets swung at instead.   SCR=SCRATCH python3 p2b.py SEEDS
from com import *; import json; a, z = map(int, sys.argv[1].split('-')); SD = list(range(a, z + 1)); d = eng('point', SD); m = d['off'] & (d['t'] == 1) & (d['s'] == 2); pa = (d['evt'] > 0).sum(); RV = json.load(open(H + '/../../r21f-targets.json'))['rv']['2025']
sw = m & d['sw']; tk = m & ~d['sw'] & ~d['hb']; print('such pitches: %.2f %% of all, %.1f a 100 batters; swung %.1f %%; taken: called %.1f %%; swung at: missed %.1f %%, fouled %.1f %%, in play %.1f %%' % (100 * m.mean(), 100 * m.sum() / pa, 100 * sw.sum() / m.sum(), 100 * d['cs'][tk].mean(), 100 * d['wh'][sw].mean(), 100 * (~d['wh'] & ~d['ip'])[sw].mean(), 100 * d['ip'][sw].mean()))
def val(d, q):                                                               # runs of a swing and of a take at those pitches
    v = 0; w = 0
    for b in range(4):
        k = q & (d['b'] == b); r = RV[f'{b}-2']; s = k & d['sw']; t = k & ~d['sw'] & ~d['hb']; e = d['evt'][s & d['ip']]; ip = np.select([e == 4, e == 5, e == 6, e == 7], [r['1B'], r['2B'], r['3B'], r['HR']], r['O']).sum(); n = k.sum(); v += n * (d['wh'][s].sum() * r['S'] + ip) / s.sum(); c = d['cs'][t].mean(); w += n * (c * r['C'] + (1 - c) * r['B'])
    return v / q.sum(), w / q.sum()
S_, T_ = val(d, m); per = m.sum() / (2 * 2430 * len(SD)); print('a swing is worth %+.3f runs, a take %+.3f' % (S_, T_))
for p in (1.6, 3.8, 13): n = p / 100 * 100 * m.sum() / pa; print(f'  {p} points more swings: strikeouts looking %+.3f, swinging %+.3f (this pitch only), walks %+.3f of 100 batters; runs a team-game %+.4f' % (-n * d['cs'][tk].mean(), n * d['wh'][sw].mean(), -n * (tk & (d['b'] == 3) & ~d['cs']).sum() / tk.sum(), p / 100 * per * (S_ - T_)))
