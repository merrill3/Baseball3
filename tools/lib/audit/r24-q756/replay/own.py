# The replay checker's OWN reader of the fifteen rows (not the packet's lib738/read756). Counts and shares only.
#   python3 -I -B -W ignore own.py ARM [ARM ..]
import sys, glob, json, subprocess
import numpy as np, pandas as pd

ARMS = sys.argv[1:]; SEEDS = (631, 632, 633, 634); D = '/root/w/n738'
EV = ((0, 75), (75, 85), (85, 95), (95, 105), (105, 130))
NAMES = ['out at home, slow', 'out at home, middle', 'out at home, fast'] + ['home first, 1 out, ev %d-%d' % e for e in EV] + \
        ['home then another, 0 out', 'home then another, 1 out', 'two elsewhere, 0 out', 'two elsewhere, 1 out', 'home first, level 7+, 0 out', 'home first, level 7+, 1 out']

# ---- MLB
q = pd.read_pickle('/root/w/r738.pkl')
sp = pd.concat([pd.read_csv(f, encoding='utf-8-sig', usecols=['player_id', 'sprint_speed']).assign(y=int(f[-8:-4])) for f in sorted(glob.glob('/root/w/sprint-*.csv'))]).drop_duplicates(['player_id', 'y'])
m = q[q.occ == 7].copy()
m = m.merge(sp.rename(columns={'player_id': 'on_3b', 'sprint_speed': 'v3'}), on=['on_3b', 'y'], how='left')
m = m.merge(sp.rename(columns={'player_id': 'batter', 'sprint_speed': 'vb'}), on=['batter', 'y'], how='left')
M = pd.DataFrame(dict(y=m.y.values, outs=m.outs_when_up.values, ev=m.launch_speed.values, inn=m.inning.values, diff=(m.fld_score - m.bat_score).values,
                      v3=m.v3.values, vb=m.vb.values, hout=(m.x3 == 4).values, nout=m.got.values, first=m['first'].values))
M['home_named'] = M['first'] == 4; M['safe_choice'] = M['first'] == -1; M['home_all'] = M.home_named  # for MLB "all" = named only; the choices are handled apart

# ---- ours
def parks():
    P = json.loads(subprocess.run(['node', '-e', "const {loadCore}=require('/root/w/c738/tools/lib/load.js');const B=loadCore();console.log(JSON.stringify(B.teams.list.map((t,i)=>[i,t.park.name||t.park])))"], capture_output=True, text=True).stdout)
    bad = [i for i, n in P if n in ('Parc du Vieux-Port', 'Arroyo Field')]; assert len(bad) == 2; return bad
BAD = parks()
def ours(a):
    o = []
    for s in SEEDS:
        x = np.fromfile('%s/%s-%d.h3' % (D, a, s), dtype='<f4').reshape(-1, 30).astype('f8')
        o.append(pd.DataFrame(dict(y=s, outs=x[:, 0], occ=x[:, 1], inn=x[:, 2], diff=x[:, 3], pos=x[:, 4], lost=x[:, 9], v3=x[:, 12], ch=x[:, 20], vb=x[:, 21], ev=np.round(x[:, 22], 1), la=x[:, 23], e3=x[:, 25], eB=x[:, 26], code=x[:, 27], park=x[:, 28])))
    z = pd.concat(o, ignore_index=True); z = z[(z.la < 9.5) & ~z.park.isin(BAD) & (z.occ == 7)].reset_index(drop=True)
    z['hout'] = (z.ch == 4) & (z.e3 == 0)                                   # out at home on the first choice
    z['safeH'] = (z.ch == 4) & (z.code == 1) & (z.e3 != 0)                   # a throw home, everyone safe, no error (a choice)
    z['nout'] = np.where(z.code == 2, 2, np.where(z.code.isin((3, 4)), 0, 1)); z.loc[z.safeH, 'nout'] = 0
    z['home_all'] = z.ch == 4; z['home_named'] = z.home_all & ~z.safeH; return z

def rows(L, home):  # (hits, plays) for the 14 shares; home: the column that says "home first"
    i = L.v3.notna() & L.vb.notna(); c = L.v3[i].quantile([1 / 3, 2 / 3]).values
    r = [(L.hout, i & (L.v3 <= c[0])), (L.hout, i & (L.v3 > c[0]) & (L.v3 <= c[1])), (L.hout, i & (L.v3 > c[1]))]
    r += [(L[home], (L.outs == 1) & (L.ev >= a) & (L.ev < b)) for a, b in EV]
    r += [(L.hout & (L.nout > 1), L.hout & (L.outs == o)) for o in (0, 1)]
    r += [(~L.hout & (L.nout > 1), L.outs == o) for o in (0, 1)]
    r += [(L[home], (L['diff'] == 0) & (L.inn > 6) & (L.outs == o)) for o in (0, 1)]
    return np.array([((w & k).sum(), k.sum()) for w, k in r], float)
def val(L, home):
    R = rows(L, home); n = R[:, 1]; p = R[:, 0] / np.maximum(n, 1); Y = sorted(L.y.unique())
    by = np.array([(lambda T: T[:, 0] / np.maximum(T[:, 1], 1))(rows(L[L.y == y], home)) for y in Y])
    e = (p * (1 - p) / np.maximum(n, 1)) ** .5; es = by.std(0, ddof=1) / len(Y) ** .5; e = np.where(n / len(Y) >= 100, np.maximum(e, es), e)
    return 100 * p, 100 * e, 100 * by, n
def season(L, k):
    c = np.array([L[L.y == y].hout.sum() for y in sorted(L.y.unique())]) * k
    return c.mean(), max(c.std(ddof=1) / len(c) ** .5, (c.mean() / len(c)) ** .5), c

print('OWN READER. MLB loaded plays %d (by year %s); first throw not said (NaN) %d; all-safe choices %d' % (len(M), M.groupby('y').size().tolist(), M['first'].isna().sum(), M.safe_choice.sum()))
print('MLB: outs at home %d; of them the first throw was not home %d' % (M.hout.sum(), (M.hout & ~M.home_named).sum()))
VM = val(M, 'home_named'); CM = season(M, 30 / 29)
O = {a: ours(a) for a in ARMS}
for a in ARMS:
    L = O[a]; V = val(L, 'home_named'); C = season(L, 30 / 28); z = (V[0] - VM[0]) / np.hypot(V[1], VM[1]); zc = (C[0] - CM[0]) / np.hypot(C[1], CM[1])
    print('\n%s: loaded plays %d | NAMED throws home (all-safe throws home left out)' % (a, len(L)))
    for i, nm in enumerate(NAMES):
        print('  %-30s MLB %5.1f (%.1f) n=%4d [%s] | ours %5.1f (%.1f) n=%4d [%s] | %+.1f' % (nm, VM[0][i], VM[1][i], VM[3][i], ' '.join('%2.0f' % v for v in VM[2][:, i]), V[0][i], V[1][i], V[3][i], ' '.join('%2.0f' % v for v in V[2][:, i]), z[i]))
    print('  %-30s MLB %5.1f (%.1f) [%s] | ours %5.1f (%.1f) [%s] | %+.1f' % ('outs at home, a league-season', CM[0], CM[1], ' '.join('%.0f' % v for v in CM[2]), C[0], C[1], ' '.join('%.0f' % v for v in C[2]), zc))
    zz = np.append(z, zc); print('  past two %d, past three %d' % ((abs(zz) > 2).sum(), (abs(zz) > 3).sum()))
    # the rows with our all-safe throws home IN, beside MLB with none / .44 / all of its all-safe choices called home
    W = val(L, 'home_all'); R = rows(L, 'home_all'); print('  WITH OUR ALL-SAFE THROWS HOME IN (home-first rows only): ours | MLB named only, +.44 of its choices, +all | gap in errors against each')
    ksel = [(M.outs == 1) & (M.ev >= x) & (M.ev < y) for x, y in EV] + [(M['diff'] == 0) & (M.inn > 6) & (M.outs == o) for o in (0, 1)]
    for j, i in enumerate((3, 4, 5, 6, 7, 12, 13)):
        k = ksel[j]; n = k.sum(); h = (M.home_named & k).sum(); w = (M.safe_choice & k).sum(); out = []
        for f in (0, .44, 1):
            p = (h + f * w) / n; e = (p * (1 - p) / n) ** .5; out.append((100 * p, (W[0][i] / 100 - p) / np.hypot(W[1][i] / 100, e)))
        print('  %-30s ours %5.1f (%.1f) | MLB %5.1f %5.1f %5.1f | %+.1f %+.1f %+.1f' % (NAMES[i], W[0][i], W[1][i], out[0][0], out[1][0], out[2][0], out[0][1], out[1][1], out[2][1]))
    # what sits behind "home first" in ours
    h = L[L.ch == 4]; cd = dict(enumerate(['GO', 'FC', 'DP', '1B', 'E']))
    print('  ours, first choice home %d: by code and whether the runner from third was out: %s' % (len(h), {'%s/%s' % (cd[int(c)], 'out' if o else 'not'): int(n) for (c, o), n in h.groupby(['code', 'hout']).size().items()}))
    print('  ours, first choice home after a fumble (lost>0): %d, of them out at home %d' % ((h.lost > 0).sum(), ((h.lost > 0) & h.hout).sum()))
    print('  ours, runner from third out but the first choice not home: %d' % ((L.e3 == 0) & (L.ch != 4)).sum())
    for o in (0, 1):
        x = L[L.outs == o]; t2 = x[x.ch == 2]
        print('  ours, %d out: first choice second %5.1f of 100 (n %d); of those: two outs %d, one "out" by the code (GO, FC) %d, a single by the code %d, an error %d | first choice first %5.1f, of those a single (nowhere) %d' % (o, 100 * len(t2) / len(x), len(x), (t2.code == 2).sum(), t2.code.isin((0, 1)).sum(), (t2.code == 3).sum(), (t2.code == 4).sum(), 100 * (x.ch == 1).mean(), ((x.ch == 1) & (x.code == 3)).sum()))
for o in (0, 1):
    x = M[M.outs == o]; print('MLB, %d out: first throw second %5.1f, first %5.1f, third %5.1f, home %5.1f, nowhere %5.1f, all-safe choice %5.1f of 100 (n %d)' % (o, *[100 * (x['first'] == b).mean() for b in (2, 1, 3, 4, 0, -1)], len(x)))

# ---- the "luck" simulation, own code: two draws of MLB's own plays
def sim(n2, N, seed, row15):
    rng = np.random.default_rng(seed); T = np.zeros((N, 2), int)
    for t in range(N):
        A = M.iloc[rng.integers(0, len(M), len(M))]; B = M.iloc[rng.integers(0, len(M), n2)]
        u = rows(A, 'home_named'); v = rows(B, 'home_named'); pu = u[:, 0] / np.maximum(u[:, 1], 1); pv = v[:, 0] / np.maximum(v[:, 1], 1)
        e = (pu * (1 - pu) / np.maximum(u[:, 1], 1) + pv * (1 - pv) / np.maximum(v[:, 1], 1)) ** .5; z = (pu - pv) / np.where(e > 0, e, 1)
        if row15 == 'normal': z15 = rng.normal()
        else:  # the count itself: outs at home in each draw, as a rate per play times MLB's plays a season, with a counting error
            a, b = A.hout.sum(), B.hout.sum() * len(M) / n2; z15 = (a - b) / (a + b * len(M) / n2) ** .5
        z = np.append(z, z15); T[t] = ((abs(z) > 2).sum(), (abs(z) > 3).sum())
    return [100 * (T[:, 0] == k).mean() for k in (0, 1, 2)] + [100 * (T[:, 0] > 2).mean(), 100 * (T[:, 1] > 0).mean(), 100 * ((T[:, 0] > 2) & (T[:, 1] > 0)).mean()]
if ARMS:
    n2 = len(O[ARMS[-1]]); print('\nLUCK, own code: two draws of MLB\'s loaded plays (sizes %d and %d). rows past two: none, one, two, three or more; any past three; both (three past two AND one past three), of 100' % (len(M), n2))
    for seed, N, r15 in ((1, 1000, 'normal'), (2, 1000, 'normal'), (3, 4000, 'normal'), (4, 4000, 'count')):
        print('  seed %d, %d times, row 15 %-6s: ' % (seed, N, r15) + ' '.join('%5.1f' % v for v in sim(n2, N, seed, r15)))
    from math import comb
    p = 0.0455; b = [comb(15, k) * p ** k * (1 - p) ** (15 - k) for k in range(3)]; print('  fifteen independent normal rows, by arithmetic: %.1f %.1f %.1f %.1f; any past three %.1f' % (100 * b[0], 100 * b[1], 100 * b[2], 100 * (1 - sum(b)), 100 * (1 - (1 - .0027) ** 15)))
