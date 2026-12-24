# What fork2.md 6 prints, never judged.   python3 -I print.py SEEDS ARM [HEAD] [DIR]      (MLB: out/mlbmap.json 2024-25 from reader/mlbmap.py; hit batters by thirds: reader/hbpmlb.txt)
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from nine import *
a = sys.argv[1:]; lo, hi = map(int, a[0].split('-')); seeds = range(lo, hi + 1); arm = a[1]; head = a[2] if len(a) > 2 else 'today'; d = a[3] if len(a) > 3 else H + '/out/seasons'; MP = json.load(open(H + '/out/mlbmap.json')); mm = np.array(MP['map'], float); mm /= mm.sum(1)[:, None]; ME = json.load(open(H + '/out/mlb.json'))['cells']; B4 = json.load(open(H + '/../r24-04b/out/mlb.json'))
S = {n: load(d, n, seeds) for n in (head, arm)}; tot = lambda C, key, f: sum(np.array([c[f] for c in q[key]], float) for q in C); pr = lambda t, *v: print(f'{t:46s}', *v)
print('today, the point, MLB. Seasons', a[0])
for j, s in enumerate(('same', 'opp')):
    for i, t in enumerate(T): ix = slice(i*10+j*5, i*10+j*5+5); v = [1000 * tot(S[n][1], 'cells', 'hbp')[ix].sum() / tot(S[n][1], 'cells', 'n')[ix].sum() for n in S]; h = MP['hbp'][f'{t}|{s}']; pr(f'hit batters a 1,000 pitches, {t} {s}', *(f'{x:.1f}' for x in v), f'{1000*h[1]/h[0]:.1f}')
def thirds(C):
    P = np.array([p for q in C for p in q['pit'] if p[1] >= 100], float); P = P[np.argsort(P[:, 2] / P[:, 1])]; k = np.minimum(2, (3 * (np.cumsum(P[:, 0]) - P[:, 0] / 2) / P[:, 0].sum()).astype(int)); return [round(1000 * P[k == i, 3].sum() / P[k == i, 0].sum(), 2) for i in range(3)]
pr('hit batters a 1,000, thirds of walk rate, low to high', *(thirds(S[n][1]) for n in S), '[2.41, 2.78, 2.92]')
up = [3, 8, 13, 18, 23, 4, 9, 14, 19, 24]; mp = {n: sum(np.array(q['map'], float) for q in S[n][1]) for n in S}; two = np.arange(80) % 5 == 3
for i, t in enumerate(T):
    if i < 3: continue
    ix = (np.arange(80) // 10 == i); f = lambda M, z: 100 * M[ix & z][:, up].sum() / M[ix & z].sum(); r = np.array(MP['map'], float); pr(f'{t} in the top third or above, two strikes, %', *(f'{f(mp[n], two):.1f}' for n in S), f'{f(r, two):.1f}'); pr(f'{t} hanging: middle box and over, any count, %', *(f'{100*M[ix][:, [7,12,17,8,13,18]].sum()/M[ix].sum():.1f}' for M in (*mp.values(), r)))
tv = lambda M: float((w * 50 * abs(M / M.sum(1)[:, None] - mm).sum(1)).sum()); pr('25-box map: share in the wrong box, %', *(f'{tv(mp[n]):.1f}' for n in S))
for n in S: x = mp[n] / mp[n].sum(1)[:, None]; e = 50 * abs(x - mm).sum(1); S[n] += (e,)
e0, e1 = (S[n][2] for n in S); pr('  cells of 0.1 % or more whose map gets worse', ', '.join(f'{K[i]} {e0[i]:.0f}->{e1[i]:.0f}' for i in np.argsort(e0 - e1) if BIG[i] and e1[i] > e0[i] + 1) or 'none')
for f, nm in (('hr', 'home runs a 1,000 pitches'), ('pull', 'pulled over 15 degrees, % of balls in play')):
    for i, t in enumerate(T): g = lambda C, k: tot(C, 'cells', k)[i*10:i*10+10].sum(); pr(f'{nm}, {t}', *(f"{(1000*g(S[n][1],'hr')/g(S[n][1],'n')) if f=='hr' else 100*g(S[n][1],'pull')/g(S[n][1],'bip'):.2f}" for n in S))
pr('wild pitches; passed balls, a game', *(f"{sum(q['log']['wp'] for q in S[n][1])/sum(q['log']['games'] for q in S[n][1]):.3f}; {sum(q['log']['pb'] for q in S[n][1])/sum(q['log']['games'] for q in S[n][1]):.3f}" for n in S))
C = S[arm][1]; n_, nL = tot(C, 'cells', 'n'), tot(C, 'cells', 'nL'); xL = tot(C, 'cells', 'xL') / nL; xR = (tot(C, 'cells', 'x') - tot(C, 'cells', 'xL')) / (n_ - nL); pr('left- less right-handers, place, in (the point), mean plain', f'{np.nansum(w * abs(xL - xR)):.2f}')
pr('platoon edge, wOBA', *(f"{np.mean([j['types']['all|opp']['woba'] - j['types']['all|same']['woba'] for j in S[n][0]]):.4f}" for n in S)); pr('zone %, waste %, all', *(f"{100*tot(S[n][1],'cnt','zone').sum()/tot(S[n][1],'cnt','n').sum():.2f}, {100*tot(S[n][1],'cnt','waste').sum()/tot(S[n][1],'cnt','n').sum():.2f}" for n in S))
for i, t in enumerate(T): pr(f'wOBA against {t}', *(f"{np.mean([j['types'][t]['woba'] for j in S[n][0]]):.3f}" for n in S))
c = {n: cellpool(S[n][1], np.ones((1, len(seeds)))) for n in S}; far = [(k, *(round(float(c[n][f][0, i] - TG[f][i]), 1) for n in S)) for f in ('x', 'h') for i, k in enumerate(K) if BIG[i] and abs(c[arm][f][0, i] - TG[f][i]) > 1.5]; pr('cells still over 1.5 in off (today, the point): place then height', far)
