# Question 3: is "no point holds both" right? The step's arithmetic (fit.py's gates, chain.py's chain), searched directly (no fitted surface), with wider bounds; then other shapes.   PROBE=/PIT= as in fit.py.
#   python3 search.py PIT_DIR SEED [--base=W,K,F --lim7=A,B] [--year=SURFACE.json]
import sys, os, json; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/..'); ar = sys.argv[1:]; O_ = dict(a[2:].split('=', 1) for a in ar if a.startswith('--')); sys.argv = ['x'] + [a for a in ar if not a.startswith('--')][:2]
import sum as S4
if "year" in O_:
    import numpy as np_; J = json.load(open(O_["year"])); S4.C.p = np_.array([np_.nan if x is None else x for x in J["calls"]]); S4.S.A, S4.S.B = np_.array(J["level"]), np_.array(J["place"])
import chain as ch; from chain import *; from concurrent.futures import ProcessPoolExecutor
sg = lambda v: 1 / (1 + np.exp(np.clip(v, -30, 30))); cdf = lambda v: np.interp(v, gx, gp)
def shape(v, kind):                                                   # kind 'round': the trial's; 'two': each edge judged on its own, no radius (v[0], v[2] unused); 'mix': that for the hitters, the round corner for the umpire
    if kind == 'round': return rates(v)
    r, o, R_, OO, T_ = v; tk_ = 1 - np.minimum(1, tk * T_); k = (line - off + OO) / sd
    p = tk_ * cdf(k - seen['a'] / sd) * cdf(k - seen['bb_'] / sd); q = sg((u_['a'] - o - fr) / .085) * sg((u_['bb_'] - o - fr) / .085); return p, (rates(v)[1] if kind == 'mix' else q)
def G8(p, q):
    out = []
    for g, rg, k in GATES:
        i = I[rg]
        if k == 'cs': i = i[ok[i]]; w = 1 - p[i]; out.append(100 * (w * (q[i] - pc[i])).sum() / w.sum())
        else: out.append(100 * (p[i] - ps[i]).mean())
    return np.array(out)
def full(v, kind): p, q = shape(v, kind); return np.r_[G8(p, q), np.array(chain(p, q)) - b0]
t0 = np.array([0, 0, 0, 0, 1.]); b0 = np.array([float(x) for x in O_['base'].split(',')]) if 'base' in O_ else np.array(chain(*rates(t0))); L = np.array([2, 2.62, 3.37, 2, 2, 2, 0, 0.]); L[6:] = [float(x) for x in O_['lim7'].split(',')] if 'lim7' in O_ else np.maximum(.5, abs(G8(*rates(t0))[6:]))
def cost(e, mode):                                                    # mode 'walks': fewest walks with every gate inside; 'both': worst of gates, walks (0.37), first pitches (0.5) and strikeouts (0.87)
    m = abs(e[:8]) / L; soft = (np.maximum(m - .97, 0) ** 2).sum() * 400
    return e[8] + soft if mode == 'walks' else -e[10] / 2 + soft if mode == 'first' else np.log(np.exp(12 * np.r_[m, e[8] / .37, -e[10] / .5, abs(e[9]) / .87]).sum()) / 12
def go(j):                                                            # a plain pattern search, from several starts
    kind, mode, x = j; hi = np.array([1.2, .12, 2.5, .6, 2.2]); lo = np.array([0, -.15, 0, -.15, 0.]); free = [0, 1, 2, 3, 4] if kind == 'round' else [0, 1, 3, 4] if kind == 'mix' else [1, 3, 4]; h = np.array([.08, .015, .2, .04, .15]); x = np.array(x); c = cost(full(x, kind), mode); r = np.random.default_rng(int(1e4 * x[2] + x[4]))
    for it in range(110):
        d = np.zeros(5); d[free] = r.normal(size=len(free)); better = False
        for s in (1, -1):
            y = np.clip(x + s * h * d, lo, hi); e = cost(full(y, kind), mode)
            if e < c: x, c, better = y, e, True; break
        h *= 1.12 if better else .95
    return kind, mode, c, x, full(x, kind)
KS, MS = O_.get('kinds', 'round,two').split(','), O_.get('modes', 'walks,first,both').split(',')
if __name__ == '__main__':
    print('base (walks, strikeouts, first-pitch strikes)', b0.tolist())
    sub = np.random.default_rng(5).random(len(c)) < .22                # a fifth of the season for the search; the answer is then read on all of it
    full_state = {k: globals()[k] for k in ('u_','seen','off','sd','fr','line','tk','pc','ps','ok','c','I','WH','IP')}
    def cutdown(m):
        i = np.where(m)[0]; back = -np.ones(len(m), int); back[i] = np.arange(len(i)); g = globals(); mm = {}
        for k in ('off','sd','fr','line','tk','pc','ps','ok','c','WH','IP'): mm[k] = full_state[k][i]
        for k in ('u_','seen'): mm[k] = {a: b[i] for a, b in full_state[k].items()}
        mm['I'] = {k: back[v][back[v] >= 0] for k, v in full_state['I'].items()}
        for M in (g, vars(ch), vars(sys.modules['fit'])): M.update(mm)
    cutdown(sub); print('limits', np.round(L, 2), '| today', np.round(full(t0, 'round'), 2), '| today with each edge on its own', np.round(full(t0, 'two'), 2))
    st = [[.42, .012, .9, .118, 1.247], [.3, 0, .6, .05, 1.8], [.6, .03, 1.5, .3, .6], [.44, .02, 1.04, .14, 1.]]; jobs = [(k, m, x) for k in KS for m in MS for x in st]
    with ProcessPoolExecutor(int(os.environ.get('JOBS', 4))) as P: R_ = list(P.map(go, jobs))
    cutdown(np.ones(len(sub), bool)); print('best of four starts each, read on the whole season:  gates 1..7b | walks, strikeouts, first-pitch strikes against today | worst gate over its limit')
    for k in KS:
        for m in MS: b = min((r for r in R_ if r[0] == k and r[1] == m), key=lambda r: r[2]); e = full(b[3], k); print(f'{k:6s}{m:6s}', np.round(b[3], 3).tolist(), '|', ' '.join(f'{v:+.2f}' for v in e[:8]), '|', ' '.join(f'{v:+.2f}' for v in e[8:]), f'| {(abs(e[:8]) / L).max():.2f}')
