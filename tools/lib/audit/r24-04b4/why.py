# Which lever is missing: the count chain with MLB's own swings, calls and swing results (2024-25), each put on our pitches in turn, then on MLB's own pitches.   python3 why.py PIT_DIR SEEDS MLB.npz
import sys; a_ = sys.argv[1:]; sys.argv = sys.argv[:3]; import chain as ch; from chain import *
M = mlb(a_[2], (2024, 2025)); M['c'] = M['c']; e_ = lambda d: np.maximum(d['a'], d['bb_']); zz = lambda d: (np.searchsorted([-.4, -.2, 0, .15, .3, .6, 1], e_(d)) * 2 + ((d['a'] > 0) & (d['bb_'] > 0))) * 6 + d['g'] * 2 + (d['s'] == 2)
zm, zo, s_ = zz(M), zz(d), M['sw']; nm = np.bincount(zm[s_], minlength=96) + 1e-9; WHm, IPm = (np.bincount(zm[s_], M[k][s_], 96) / nm for k in ('wh', 'ip')); HBm = np.bincount(M['c'], M['hb'], 12) / np.bincount(M['c'], minlength=12)
def run(c_, p, q, w, i, h):                                            # the chain with every part given
    m = lambda x: np.bincount(c_, x, 12) / np.bincount(c_, minlength=12); B = m((1 - p) * (1 - q)) * (1 - h); K1 = m((1 - p) * q + p * w); F = m(p * (1 - w - i)); f = np.zeros((4, 3)); f[0, 0] = 1; bb = k = 0.
    for b in range(4):
        for s in range(3):
            j = 3 * b + s; a = f[b, s] / (1 - F[j] if s == 2 else 1)
            if s == 2: k += a * K1[j]
            else: f[b, s + 1] += a * (K1[j] + F[j])
            if b == 3: bb += a * B[j]
            else: f[b + 1, s] += a * B[j]
    return 100 * bb, 100 * k, 100 * (1 - B[0] - h[0])
p0, q0 = rates(np.array([0, 0, 0, 0, 1.])); q1 = np.where(ok, pc, q0); row = lambda n, r: print(f'  {n:62s} walks {r[0]:5.2f}  strikeouts {r[1]:5.2f}  first-pitch strikes {r[2]:5.2f}')
C_, S_ = C.at(M), S.at(M); C_ = np.where(np.isnan(C_), 0, C_); own = (M['c'], S_, C_, WHm[zm], IPm[zm], HBm)
print('Our pitches:'); row('today', run(c, p0, q0, ch.WH, ch.IP, HB)); row("MLB's calls", run(c, p0, q1, ch.WH, ch.IP, HB)); row("MLB's swings and calls", run(c, ps, q1, ch.WH, ch.IP, HB)); row("MLB's swings, calls and what comes of a swing at that place", run(c, ps, q1, WHm[zo], IPm[zo], HB)); print("MLB's pitches:"); row("MLB's swings, calls and results (MLB: 8.0, 22.3, 62.1)", run(*own))
def bycount(p, c_, y, t):                                             # MLB's umpires by count: the place's rate moved, in logits, to each count's own level
    L = np.log(np.clip(p, 1e-4, 1 - 1e-4) / (1 - np.clip(p, 1e-4, 1 - 1e-4))); sh = np.zeros(12)
    for j in range(12):
        i = t & (c_ == j); lo, hi = -4., 4.
        for _ in range(40): m = (lo + hi) / 2; lo, hi = (m, hi) if (1 / (1 + np.exp(-L[i] - m))).sum() < y[i].sum() else (lo, m)
        sh[j] = m
    return sh, lambda pp, cc: 1 / (1 + np.exp(-np.log(np.clip(pp, 1e-4, 1 - 1e-4) / (1 - np.clip(pp, 1e-4, 1 - 1e-4))) - sh[cc]))
sh, up = bycount(C_, M['c'], M['cs'] * 1., M['take']); print("With MLB's umpires as they call by count (feet the edge moves out, at a blur of 0.085):", ' '.join(f'{CNT[j]} {.085 * sh[j]:+.3f}' for j in range(12)))
row("MLB's pitches, all of MLB's", run(M['c'], S_, up(C_, M['c']), WHm[zm], IPm[zm], HBm)); row("our pitches, MLB's calls by count", run(c, p0, up(q1, c), ch.WH, ch.IP, HB)); row("our pitches, MLB's swings, calls by count and results", run(c, ps, up(q1, c), WHm[zo], IPm[zo], HB)); row("our pitches, today's umpire moved by count as MLB's", run(c, p0, up(q0, c), ch.WH, ch.IP, HB))
for a in ('0.422,0.012,0.9,0.118,1.247', '0.438,0.019,1.038,0.138,1.005', '0.45,0.015,0.9,0.1,1.1'): p, q = rates(np.array([float(x) for x in a.split(',')])); row(a, run(c, p, q, ch.WH, ch.IP, HB)); row('   its umpire moved by count as MLB\'s', run(c, p, up(q, c), ch.WH, ch.IP, HB))
print('Where they are: pitches in the zone at 0-0, ours and MLB', *(f'{100 * (e_(x)[x["c"] == 0] <= 0).mean():.1f}' for x in (d, M))); 
for nm_, rg in (('off two edges, within 0.3 ft', 'off2'), ('off one edge, within 0.3 ft', 'off1'), ('just inside a corner', 'inc')): print(f'  {nm_}: % of pitches, ours {100 * regions(d)[rg].mean():.2f}, MLB {100 * regions(M)[rg].mean():.2f}')
f = lambda x: 100 * ((e_(x) > 0) & (x['a'] > 0) & (x['bb_'] > 0)).sum() / (e_(x) > 0).sum(); print(f'  of pitches off the plate, off two edges: ours {f(d):.1f}, MLB {f(M):.1f}'); h_ = lambda x: 100 * (e_(x) <= -.4).mean(); print(f'  0.4 ft or more inside: ours {h_(d):.1f}, MLB {h_(M):.1f}')
