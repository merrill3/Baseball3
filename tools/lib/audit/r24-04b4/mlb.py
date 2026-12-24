# MLB's seven numbers (eight reads): the plain rate by season; the same at one fixed set of places, counts and types (all six seasons' pitches), so that a change is the hitters' or umpires' and not where pitches go; which seasons hold still.
#   python3 -I mlb.py MLB.npz OUT.json      se: over batters (swings) or games (calls)
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lib import *; from concurrent.futures import ThreadPoolExecutor
Y = list(range(2021, 2027)); D = mlb(sys.argv[1], Y); RG = regions(D); key = lambda k: D['take'] if k == 'cs' else np.ones(len(D['y']), bool)
def one(y):
    m = D['y'] == y; d = {k: v[m] for k, v in D.items()}; C, S = Calls(d), Swings(d); at = {'cs': C.at(D), 'sw': S.at(D)}; r = {}
    for g, rg, k in GATES:
        f = RG[rg] & key(k); x = f[m]; y_ = d[k][x] * 1.; p = (C if k == 'cs' else S).at(d)[x]; cl = np.unique(d['gm' if k == 'cs' else 'bid'][x], return_inverse=True)[1]; e = np.bincount(cl, y_ - y_.mean()); e2 = np.bincount(cl, y_ - p); r[g] = dict(rate=100 * y_.mean(), se=100 * np.sqrt((e ** 2).sum()) / x.sum(), like=100 * float(np.nanmean(at[k][f])), like_se=100 * np.sqrt((e2 ** 2).sum()) / x.sum(), n=int(x.sum()), share=100 * float(RG[rg][m].mean()))
    return r
with ThreadPoolExecutor(3) as P: X = dict(zip(Y, P.map(one, Y)))
out = {}
for g, rg, k in GATES:
    v, s = (np.array([X[y][g][q] for y in Y]) for q in ('like', 'like_se')); A, B = slice(0, 3), slice(3, 6); gap = v[B].mean() - v[A].mean(); se = np.sqrt((s ** 2).sum()) / 3; sl = np.polyfit(range(5), v[:5], 1)[0]; sls = np.sqrt((s[:5] ** 2).mean() / 10); m5, sd5 = v[:5].mean(), v[:5].std(ddof=1); g6 = v[5] - m5
    out[g] = dict(what=WORDS[g], rate={y: round(X[y][g]['rate'], 2) for y in Y}, rate_se={y: round(X[y][g]['se'], 2) for y in Y}, like={y: round(X[y][g]['like'], 2) for y in Y}, like_se={y: round(X[y][g]['like_se'], 2) for y in Y}, share={y: round(X[y][g]['share'], 2) for y in Y}, halves=[round(gap, 2), round(se, 2)], trend_2021_25=[round(sl, 2), round(sls, 2)], sd_2021_25=round(sd5, 2), off_2026=[round(g6, 2), round(g6 / sd5, 1)])
    print(f"{g:3s}{WORDS[g]}\n    plain  ", ' '.join(f"{X[y][g]['rate']:6.2f}" for y in Y), '  se', round(X[2024][g]['se'], 2), '\n    at like places', ' '.join(f'{q:6.2f}' for q in v), f"  se {s[3]:.2f} | 2024-26 less 2021-23 {gap:+.2f} ± {se:.2f}; trend 2021-25 {sl:+.2f} ± {sls:.2f} a year; spread of 2021-25 {sd5:.2f}; 2026 less them {g6:+.2f} = {g6 / sd5:+.1f} spreads")
json.dump(out, open(sys.argv[2], 'w'), indent=1)
