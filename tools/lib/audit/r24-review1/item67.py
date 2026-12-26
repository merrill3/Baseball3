# Item 6, situations, and item 7, matchups.   python3 item67.py     both sides from the pitch files by the same code (caches.py)
#   Matchups: each half of a season sorts the players (odd games), the other half is read (even games), so luck doesn't sort and count at once. Hitters and pitchers in four groups of equal plate appearances. 1 is the worst hitter (or pitcher), 4 the best.
import lib, sys, numpy as np, pandas as pd; from item5b import load, line, S; from multiprocessing import Pool
def ln(q):
    s = q[S].sum(); bip = s.ab - s.k - s.hr; sf = q.e.str.startswith('sac_fly').sum(); d = line(s); d['BABIP'] = (s.hit - s.hr) / (bip + sf); return d
def sit(k):
    a = load(k); a = a[a.e.ne('intent_walk')]; P0 = set()
    if k == 'M2021': z = a.groupby('p').size(); hb = a.groupby('b').size(); P0 = {p for p in z[z > 60].index if hb.get(p, 0) < 300}
    a = a[~a.b.isin(P0)]; r = {}; diff = np.where(a.bot, a.rh - a.ra, a.ra - a.rh); late = (a.inn >= 7) & ((diff == 0) | (diff == 1) | ((diff < 0) & (diff >= -(a.on + 2)) & (diff >= -4))); base = ln(a)
    G = {'all': a.pa > 0, 'bases empty': a.on == 0, 'men on': a.on > 0, 'man on 2nd or 3rd': a.r2, 'bases full': a.on == 3, 'nobody out': a.o == 0, 'two outs': a.o == 2, 'two outs, man on 2nd or 3rd': a.r2 & (a.o == 2), 'late and close': late, 'starter, 1st time': a.sp & (a.tto == 1), 'starter, 2nd time': a.sp & (a.tto == 2), 'starter, 3rd time': a.sp & (a.tto >= 3), 'reliever': ~a.sp, 'home': a.bot, 'away': ~a.bot, 'same hand': a.L == a.tl, 'other hand': a.L != a.tl, 'leading by 5+': diff >= 5, 'behind by 5+': diff <= -5, '9th inning and on': a.inn >= 9, '1st inning': a.inn == 1}
    for n, m in G.items(): d = ln(a[m]); r.update({f'{n}: {c}': v for c, v in d.items()}); r[f'{n}: share, %'] = 100 * m.mean()
    q = a[a.e.isin(['walk', 'hit_by_pitch', 'strikeout']) == False]; r['at 1st with under 2 out, balls hit: double plays, %'] = 100 * (lambda x: x.e.isin(['grounded_into_double_play', 'double_play']).mean())(q[q.r1 & (q.ol < 2)]); r['sac flies a team game'] = a.e.str.startswith('sac_fly').sum() / a.g.nunique() / 2; r['sac bunts a team game'] = a.e.str.startswith('sac_bunt').sum() / a.g.nunique() / 2; r['pitches a plate appearance'] = a.n.mean(); r['first-pitch balls in play, % of PA'] = 100 * (a.n == 1).mean()
    a['c'] = a.balls.astype(int).astype(str) + '-' + a.strikes.astype(int).astype(str)
    for c in ('0-0', '0-1', '1-0', '1-1', '0-2', '1-2', '2-2', '3-2', '2-0', '2-1', '3-1', '3-0'): m = a.c == c; d = line(a[m][S].sum()); r[f'ends on {c}: share, %'] = 100 * m.mean(); r.update({f'ends on {c}: {x}': d[x] for x in ('AVG', 'SLG')})
    u = pd.read_pickle(f'{lib.REV}/pa/{k}.cnt')
    for c in u.index:
        if c[0] < '4' and c[2] < '3': r[f'at {c}: swings, %'] = 100 * u.sw[c] / u.n[c]; r[f'at {c}: misses a swing, %'] = 100 * u.wh[c] / u.sw[c]
    return r
def grp(d, i, v, w): s = pd.DataFrame(dict(v=v, w=w)).sort_values('v'); c = (s.w.cumsum() - s.w / 2) / s.w.sum(); return (c * 4).astype(int).clip(0, 3) + 1
def match(k):
    a = load(k); a = a[a.e.ne('intent_walk')]; hb = a.groupby('b').size()
    if k == 'M2021': z = a.groupby('p').size(); a = a[~a.b.isin({p for p in z[z > 60].index if hb.get(p, 0) < 300})]
    g = a.g.rank(method='dense').astype(int) % 2; r = {}; acc = {}
    for h in (0, 1):
        x, y = a[g == h], a[g != h].copy()
        def rate(who, c, mn): s = x.groupby(who)[S].sum(); s = s[s.pa >= mn]; b = s.ab - s.k - s.hr; return {'wOBA': s.w / s.pa, 'K': s.k / s.pa, 'BB': s.bb / s.pa, 'HR': s.hr / s.pa, 'BABIP': (s.hit - s.hr) / b}[c], s.pa
        for c in ('wOBA', 'K', 'BB', 'HR', 'BABIP'):
            hv, hw = rate('b', c, 120); pv, pw = rate('p', c, 120); H, P = grp(x, 'b', hv, hw), grp(x, 'p', pv, pw); z = y.assign(H=y.b.map(H), P=y.p.map(P)).dropna(subset=['H', 'P'])
            if c != 'wOBA': z = z.assign(P=z.P, H=z.H)
            else: z['P'] = 5 - z.P                                     # 4 the best pitcher
            for (i, j), q in z.groupby(['H', 'P']): s = acc.setdefault((c, int(i), int(j)), np.zeros(len(S))); s += q[S].sum().values.astype(float)
    T = {k: pd.Series(v, S) for k, v in acc.items()}; F = dict(K=lambda s: 100 * s.k / s.pa, BB=lambda s: 100 * s.bb / s.pa, HR=lambda s: 100 * s.hr / s.pa, BABIP=lambda s: (s.hit - s.hr) / (s.ab - s.k - s.hr), wOBA=lambda s: s.w / s.pa, AVG=lambda s: s.hit / s.ab, OBP=lambda s: s.ob / s.pa, SLG=lambda s: s.h / s.ab)
    for c in ('wOBA', 'K', 'BB', 'HR', 'BABIP'):
        for m in (['wOBA', 'OBP', 'SLG', 'AVG', 'K', 'BB', 'HR', 'BABIP'] if c == 'wOBA' else [c]):
            for i in range(1, 5):
                for j in range(1, 5): r[f'by {c} | {m} | hitters {i}, pitchers {j}'] = F[m](T[c, i, j])
    return r
if __name__ == '__main__':
    K = [f'M{y}' for y in lib.YEARS] + [str(s) for s in lib.SEEDS]; w = sys.argv[1:] or ['6', '7']
    with Pool(3) as P:
        if '6' in w: open('out/item6.txt', 'w').close(); R = P.map(sit, K, 1); lib.table('item6.txt', dict(zip(lib.YEARS, R)), dict(zip(lib.SEEDS, R[6:])), 'SITUATIONS (no intentional walks; MLB 2021 without its pitchers\' bats)', fmt='g')
        if '7' in w:
            open('out/item7.txt', 'w').close(); R = P.map(match, K, 1); Z = lib.table('item7.txt', dict(zip(lib.YEARS, R)), dict(zip(lib.SEEDS, R[6:])), 'MATCHUPS. By K, BB, HR, BABIP: group 4 has the most of it on both sides. By wOBA: 4 is the best hitter, the best pitcher', fmt='g'); o = ['\nAS GRIDS: rows hitters 1 to 4, columns pitchers 1 to 4: MLB | ours | how far, in MLB\'s steps']
            for c in dict.fromkeys(k.rsplit(' | ', 1)[0] for k in Z):
                o.append(c); [o.append('  ' + ' | '.join(' '.join((f % Z[f'{c} | hitters {i}, pitchers {j}'][n]) for j in range(1, 5)) for n, f in ((0, '%7.4g'), (2, '%7.4g'), (3, '%+5.1f')))) for i in range(1, 5)]
            print('\n'.join(o)); open('out/item7.txt', 'a').write('\n'.join(o) + '\n')
