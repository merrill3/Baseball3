# Where the walks went: a plate appearance as a walk through the counts, with one part of the point's play at a time put into today's (or MLB's chases into the point's).   python3 walks.py SEEDS ARM
#   Per count: hit batter, ball, called strike, whiff, foul, in play. Taken pitches' calls and each swing's result are held unless swapped. A swing added or removed has the results of all swings at that count (an approximation).
import sys; from nine import *
a, b = map(int, sys.argv[1].split('-')); S = {n: load(H + '/out/seasons', n, range(a, b + 1)) for n in ('today', sys.argv[2])}; Z = json.load(open(H + '/../r24-04b/reader/out/zones.json'))['rates_2024_25']
def parts(n):
    t = lambda f: sum(np.array([c[f] for c in q['cnt']], float) for q in S[n][1]); C = [j['count'] for j in S[n][0]]; N = np.array([c['n'] for c in C], float); g = lambda k, m: sum(np.array(c[k]) / 100 * m(c) for c in C)
    n_ = t('n'); z = t('zone') / n_; ch = g('chase', lambda c: np.array(c['n']) * (1 - np.array(c['zone']) / 100)) / (n_ * (1 - z)); zs = g('zswing', lambda c: np.array(c['n']) * np.array(c['zone']) / 100) / (n_ * z); cs = g('cstake', lambda c: np.array(c['n']) * (1 - np.array(c['swing']) / 100)) / (n_ - t('sw'))
    return dict(zone=z, chase=ch, zswing=zs, called=cs * (n_ - t('sw')), take=n_ - t('sw'), whiff=t('wh') / t('sw'), inplay=t('bip') / t('sw'), hb=t('hbp') / n_, n=n_)
def rates(p, base):                                                        # calls on taken pitches: strikes in the zone and out of it, at the base's mix
    sw = p['zone'] * p['zswing'] + (1 - p['zone']) * p['chase']; tz, to = p['zone'] * (1 - p['zswing']), (1 - p['zone']) * (1 - p['chase']); bz, bo = base['zone'] * (1 - base['zswing']), (1 - base['zone']) * (1 - base['chase']); c = base['called'] / base['n']; out = .06; cz = (c - out * bo) / bz
    k = cz * tz + out * to; return dict(hb=p['hb'], cs=k, ball=np.maximum(0, 1 - sw - k - p['hb']), wh=sw * p['whiff'], ip=sw * p['inplay'], foul=sw * (1 - p['whiff'] - p['inplay']))
def bb(r):
    P = np.zeros((5, 4)); P[0, 0] = 1; w = k = h = 0; r = {q: r[q].reshape(4, 3) for q in r}
    for tot in range(6):
        for x in range(4):
            s = tot - x
            if 0 <= s <= 2:
                stay = r['foul'][x, s] if s == 2 else 0; m = P[x, s] / (1 - stay); st = r['cs'][x, s] + r['wh'][x, s] + (r['foul'][x, s] if s < 2 else 0); h += m * r['hb'][x, s]
                if x == 3: w += m * r['ball'][x, s]
                else: P[x + 1, s] += m * r['ball'][x, s]
                if s == 2: k += m * st
                else: P[x, s + 1] += m * st
    return 100 * w, 100 * k
A, B = parts('today'), parts(sys.argv[2]); f = lambda p, b: bb(rates(p, b)); show = lambda n, v: print(f'{n:62s} walks {v[0]:.2f} %, strikeouts {v[1]:.2f} %')
for n, q in (('today', 'today'), (sys.argv[2], sys.argv[2])): p = parts(q); v = f(p, p); show(n + ', by the chain', v); print('     played:', *(round(float(np.mean([j['line'][k] for j in S[q][0]])), 2) for k in ('league.bb_pct', 'league.k_pct')))
for nm, ks in (('zone %', ['zone']), ('chases', ['chase']), ('swings in the zone', ['zswing']), ('what a swing gives (whiff, foul, in play)', ['whiff', 'inplay']), ('hit batters', ['hb'])): show("today with the point's " + nm, f({**A, **{k: B[k] for k in ks}}, A))
M = np.array(Z['chase'], float) / 100; show("today with MLB's chases (2024-25)", f({**A, 'chase': M}, A)); show("the point with MLB's chases", f({**B, 'chase': M}, B)); two = np.arange(12) % 3 == 2; show("the point with MLB's chases at two strikes only", f({**B, 'chase': np.where(two, M, B['chase'])}, B)); show("the point with MLB's chases at 0-2 only", f({**B, 'chase': np.where(np.arange(12) == 2, M, B['chase'])}, B))
print('chase % by count, today | point | MLB:'); [print(f'  {i//3}-{i%3}  {100*A["chase"][i]:.1f} | {100*B["chase"][i]:.1f} | {100*M[i]:.1f}') for i in range(12)]
