# Step 4b16: do pitchers throw to the hole, and does a hole add to a pitcher's strength there, or more? SKL=.. python3 -I fits.py mlb|our [from-to]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib16 import *
src = sys.argv[1]; yrs = sys.argv[2] if len(sys.argv) > 2 else None
d = load(src, ['batter', 'pitcher', 'A', 'whiff', 'pm', 'lhb', 'strikes'] + (['delta_run_exp'] if src == 'mlb' else []), yrs).reset_index(drop=True); sw = d.swing == 1; w = d[sw].copy(); w['r'] = 100. * (w.whiff == 1) - 100 * w.pm; k = 60
F = {}
for who in ('batter', 'pitcher'):
    n = w.groupby([who, 'y']).size(); ids, ys, S, N = sums(w, who, 'A', w.r, n); q = N.sum((0, 1)); q /= q.sum(); num, den = within(S, N, k); C = sym(num.sum(0) / den.sum(0)); v, b, P = split(C, q); H = sym(P @ C @ P.T)
    s2 = w.groupby('A').r.var().values; Cp = np.linalg.eigh(C); Cp = Cp[1] @ np.diag(np.maximum(Cp[0], 1e-6)) @ Cp[1].T
    M = np.zeros((len(ids), 2, 12)) # best guess of each cell's rest from one half of the games, noise shrunk
    for h in (0, 1):
        for i in range(len(ids)): nn = np.maximum(N[i, h], 1e-6); M[i, h] = Cp @ np.linalg.solve(Cp + np.diag(s2 / nn), S[i, h] / nn)
    F[who] = dict(ix=pd.MultiIndex.from_arrays([ids, ys]), ids=ids, ys=ys, S=S, N=N, C=C, H=H, q=q, b=b, P=P, skill=M @ q, own=M @ P.T)
# 1. pitches in the hole: a pitch's cell against that pitcher's own habit to that side in that kind of count, this hitter left out
f = F['batter']; p = d[['batter', 'pitcher', 'y', 'half', 'A']].copy(); p['g'] = d.lhb * 2 + (d.strikes == 2); keyg = ['pitcher', 'y', 'g']; gi = p.groupby(keyg).ngroup().values; bi = f['ix'].get_indexer(pd.MultiIndex.from_frame(p[['batter', 'y']])); cid = p.A.values.astype(int)
T1 = np.zeros((gi.max() + 1, 12)); np.add.at(T1, (gi, cid), 1); nb = len(f['ids']); hv = p.half.values; pair = pd.Series(gi).astype('int64') * (nb + 1) + (bi + 1); u, inv = np.unique(pair.values, return_inverse=True); T2 = np.zeros((len(u), 12)); np.add.at(T2, (inv, cid), 1)
ug, ub = u // (nb + 1), u % (nb + 1) - 1; oth = T1[ug] - T2; no = oth.sum(1); good = (ub >= 0) & (no >= 60); E = oth / np.maximum(no, 1)[:, None]
gd = good[inv]; U = np.zeros((nb, 2, 12)); X = U.copy(); NN = np.zeros((nb, 2)); np.add.at(U, (bi[gd], hv[gd], cid[gd]), 1); np.add.at(NN, (bi[gd], hv[gd]), 1)
cnt = np.zeros((len(u), 2)); np.add.at(cnt, (inv, hv), 1)
for h in (0, 1): np.add.at(X, (ub[good], h), cnt[good, h][:, None] * E[good])
sh = 100 * (U - X) / np.maximum(NN, 1)[:, :, None]; lg = U.sum((0, 1)) / U.sum(); sh = sh - np.nanmean(sh, 0); m = f['S'] / np.maximum(f['N'], 1); gg = f['N'] / (f['N'] + k); m = m - (gg * m).sum(0) / gg.sum(0); own = m @ f['P'].T
def slope(sel):
    c = np.zeros(12)
    for h in (0, 1): ww = gg[sel, h] * gg[sel, 1 - h]; c += (ww * own[sel, h] * sh[sel, 1 - h]).sum(0) / ww.sum(0) / 2
    sd = np.sqrt(np.maximum(np.diag(f['H']), .25)); a = c / sd; return a, 100 * (lg * (a / (100 * lg))).sum()  # points of share a SD of hole; % more pitches, mean cell
a, t = slope(np.arange(nb)); rg = np.random.default_rng(2); uid, iv = np.unique(f['ids'], return_inverse=True); rows = [np.where(iv == i)[0] for i in range(len(uid))]
bt = [slope(np.concatenate([rows[i] for i in rg.integers(0, len(uid), len(uid))])) for _ in range(200)]; ea = np.std([x[0] for x in bt], 0); et = np.std([x[1] for x in bt])
print(f'== {src} {yrs or ""}: {nb} hitter-seasons, {len(F["pitcher"]["ids"])} pitcher-seasons'); print(f'1. pitches in a cell for one SD more hole there: {t:+.1f} % ({et:.1f}) more pitches on average; points of share by cell: ' + ', '.join(f'{AN[c]} {a[c]:+.2f} ({ea[c]:.2f})' for c in range(12)))
# 2. do they add up? misses on games neither guess has seen
w['bi'] = F['batter']['ix'].get_indexer(pd.MultiIndex.from_frame(w[['batter', 'y']])); w['pi'] = F['pitcher']['ix'].get_indexer(pd.MultiIndex.from_frame(w[['pitcher', 'y']])); z = w[(w.bi >= 0) & (w.pi >= 0)]; o = 1 - z.half.values; c = z.A.values.astype(int)
g = lambda who, i: (F[who]['skill'][i, o] * F[who]['b'][c], F[who]['own'][i, o, c]); bs, bo = g('batter', z.bi.values); ps, po = g('pitcher', z.pi.values)
pb = np.array([w[w.A == a].whiff.eq(1).mean() for a in range(12)]); lam = 1 / (100 * pb * (1 - pb))[c]; bs, bo, ps, po = [x * lam for x in (bs, bo, ps, po)]; off = z.pm.clip(.002, .998).values; off = np.log(off / (1 - off)); y = z.whiff.eq(1).values * 1.
s_ = lambda x: x / x.std(); Xm = np.column_stack([np.ones(len(z)), bs, bo, ps, po, bo * po, bs * ps]); be = np.zeros(7)
for _ in range(8): e = 1 / (1 + np.exp(-(off + Xm @ be))); W = e * (1 - e); Hm = np.linalg.inv(Xm.T @ (Xm * W[:, None])); be = be + Hm @ (Xm.T @ (y - e))
def cl(i): _, iv = np.unique(i, return_inverse=True); Q = np.zeros((iv.max() + 1, 7)); np.add.at(Q, iv, Xm * (y - e)[:, None]); return Q.T @ Q
se = np.sqrt(np.diag(Hm @ (cl(z.bi.values) + cl(z.pi.values)) @ Hm)); print(f'2. {len(z)} swings, on the logit scale (1 = adds up in full; products: 0 = nothing beyond): ' + ', '.join(f'{l} {x:+.2f} ({s:.2f})' for l, x, s in zip(['level', "hitter's skill", "hitter's hole", "pitcher's skill", "pitcher's hole", 'hole x hole', 'skill x skill'], be, se)))
print(f'   spreads (logit): hitter skill {bs.std():.3f}, hole {bo.std():.3f}, pitcher skill {ps.std():.3f}, hole {po.std():.3f}; hole x hole at one SD each {be[5]*bo.std()*po.std():+.4f} ({se[5]*bo.std()*po.std():.4f}), about {100*be[5]*bo.std()*po.std()*.19:+.2f} points of misses')
# 3. what a fit is worth for the pair as a whole: this pitcher's mix of cells on this hitter's holes (plus the pitcher's own strengths there)
mx = np.zeros((len(F['pitcher']['ids']), 12)); np.add.at(mx, (z.pi.values, c), 1); mx /= np.maximum(mx.sum(1), 1)[:, None]; dm = mx - F['batter']['q']
P3 = pd.DataFrame(dict(b=z.bi.values, p=z.pi.values, h=z.half.values, r=z.r.values)).groupby(['b', 'p', 'h']).agg(n=('r', 'size'), r=('r', 'mean')).reset_index(); fit = (dm[P3.p] * F['batter']['own'][P3.b, 1 - P3.h]).sum(1); fh = (F['pitcher']['own'][P3.p, 1 - P3.h] * F['batter']['own'][P3.b, 1 - P3.h] / (100 * pb * (1 - pb)) * mx[P3.p]).sum(1)
rr = P3.r - F['batter']['skill'][P3.b, 1 - P3.h] - F['pitcher']['skill'][P3.p, 1 - P3.h]; A = np.column_stack([np.ones(len(P3)), fit]); nn = P3.n.values.astype(float); I = np.linalg.inv(A.T @ (A * nn[:, None])); b3 = I @ (A.T @ (nn * rr)); e3 = rr.values - A @ b3; Q = np.zeros((nb, 2)); np.add.at(Q, P3.b.values, A * (nn * e3)[:, None]); s3 = np.sqrt(np.diag(I @ Q.T @ Q @ I))
tr = np.sqrt(np.average(np.einsum('ia,ab,ib->i', dm[P3.p], F['batter']['H'], dm[P3.p]), weights=nn)); print(f'3. a pair\'s fit (the pitcher\'s mix on the hitter\'s holes), beyond the two totals: slope {b3[1]:.2f} ({s3[1]:.2f}; 1 = pays in full); true spread {tr:.2f} points of misses, best tenth of pairs about {1.75*tr:+.1f}')
if src == 'mlb': x = w[w.delta_run_exp.notna()]; g2 = x.groupby([x.A, x.strikes]); u1 = g2.apply(lambda t: t.delta_run_exp[t.whiff != 1].mean() - t.delta_run_exp[t.whiff == 1].mean(), include_groups=False); n1 = g2.size(); print(f'   a miss costs {np.average(u1, weights=n1):.3f} runs against touching the ball; swings a plate appearance {len(w) / 182000 / w.y.nunique():.2f}')
