# Step 4b16 (state.md 499): how big and how steady are the holes, and how many kinds? SKL=.. python3 -I holes.py mlb|our batter|pitcher miss|chase|damage A|B|C [from-to]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib16 import *
src, who, what, cell = sys.argv[1:5]; yrs = sys.argv[5] if len(sys.argv) > 5 else None
d = load(src, ['batter', 'pitcher', cell, 'whiff', 'pm', 'pc', 'inplay', 'launch_speed', 'launch_angle'] + (['woba_value', 'woba_denom'] if src == 'mlb' else []), yrs)
n = d[d.swing == 1].groupby([who, 'y']).size(); k = 60
if what == 'miss': d = d[d.swing == 1]; r = 100. * (d.whiff == 1) - 100 * d.pm
if what[:3] == 'sim': # a check of the method: made-up misses with skill only (sim0) or with known holes too (sim3: 3 points or so in every cell)
    d = d[d.swing == 1]; g = np.random.default_rng(int(9)); u, inv = np.unique(d[who], return_inverse=True); z = g.normal(0, .35, len(u))[inv] + g.normal(0, float(what[3:]) / 17, (len(u), 12))[inv, d[cell].values]
    p = d.pm.clip(.002, .998); p = 1 / (1 + np.exp(-(np.log(p / (1 - p)) + z))); r = 100. * (g.random(len(d)) < p) - 100 * d.pm
if what == 'chase': d = d[d.C >= 0]; r = 100. * (d.swing == 1) - 100 * d.pc
if what == 'damage':
    d = d[(d.inplay == 1) & d.launch_speed.notna() & d.launch_angle.notna()]; w = np.load(T + '/worth.npy'); r = 1000. * pd.Series(w[np.clip(((d.launch_speed - 30) / 3).astype(int), 0, 29), np.clip(((d.launch_angle + 90) / 5).astype(int), 0, 35)], index=d.index); k = 40
ids, ys, S, N = sums(d, who, cell, r, n); q = N.sum((0, 1)); q = q / q.sum(); K = len(q); nm = NAMES[cell]
num, den = within(S, N, k); C = sym(num.sum(0) / den.sum(0)); v, b, P = split(C, q); H = sym(P @ C @ P.T)
B = boot(ids, num, den); hs = []; 
def own(M): _, _, p = split(M, q); return sym(p @ M @ p.T)
Hb = np.array([own(M) for M in B]); sb = np.array([size(h, q) for h in Hb])
unit = 'points' if what != 'damage' else 'wOBA points on contact'
print(f'== {src} {who} {what} grid {cell} {yrs or ""}: {len(ids)} player-seasons, {len(set(ids))} players, {int(N.sum())} events')
print(f'skill: spread {np.sqrt(v):.2f} {unit}. HOLES: size {size(H,q):.2f} (draws {np.percentile(sb,2.5):.2f} to {np.percentile(sb,97.5):.2f}); share of a cell\'s true spread that is the player\'s own there {100*(q*np.diag(H)).sum()/(q*np.diag(C)).sum():.0f} %')
if src == 'mlb' and len(set(ys)) > 1:
    i, j, (n2, d2) = apart(ids, ys, S, N, k); Y = sym(n2.sum(0) / d2.sum(0)); both = sorted(set(i) | set(j)); nw, dw = within(S[both], N[both], k); Cw = sym(nw.sum(0) / dw.sum(0)); _, _, Pw = split(Cw, q)
    f = lambda Y_, C_: (lambda p: (q * np.diag(p @ Y_ @ p.T)).sum() / (q * np.diag(p @ C_ @ p.T)).sum())(split(C_, q)[2])
    BY = boot(ids[i], n2, d2, seed=3); g = [f(BY[t], Cw) for t in range(len(BY))]
    print(f'STEADY a year apart: holes {f(Y,Cw):.2f} (draws {np.percentile(g,2.5):.2f} to {np.percentile(g,97.5):.2f}), skill {(q@Y@q)/(q@Cw@q):.2f}, {len(i)} pairs')
    for lag in (2, 3):
        try: i, j, (n2, d2) = apart(ids, ys, S, N, k, lag); print(f'   {lag} years apart: {f(sym(n2.sum(0)/d2.sum(0)),Cw):.2f} ({len(i)} pairs)', end='')
        except ValueError: pass
    print()
e = [np.std(Hb[:, c, c]) for c in range(K)]
print('cell                share  true spread  lean on skill  hole (SD)  range')
for c in range(K): lo, hi = np.sqrt(np.maximum(0, np.percentile(Hb[:, c, c], [2.5, 97.5]))); print(f'  {nm[c]:16s} {100*q[c]:5.1f}   {np.sqrt(max(0,C[c,c])):6.2f}      {b[c]:6.2f}       {np.sqrt(max(0,H[c,c])):6.2f}    {lo:.2f} to {hi:.2f}')
# how many kinds
D = np.sqrt(q); M = lambda h: h * np.outer(D, D); ev, V = np.linalg.eigh(M(H)); o = np.argsort(-ev); ev, V = ev[o], V[:, o]; eb = np.array([np.sort(np.linalg.eigvalsh(M(h)))[::-1] for h in Hb])
print('kinds: share of the holes\' variance', ' '.join(f'{100*x/ev.sum():.0f}' for x in ev[:6]), ' summed', ' '.join(f'{100*x/ev.sum():.0f}' for x in ev[:6].cumsum()))
u = np.unique(ids); g = np.random.default_rng(5); cv = []
for t in range(40):
    m = np.isin(ids, g.permutation(u)[:len(u) // 2]); h1, h2 = [own(sym(num[z].sum(0) / den[z].sum(0))) for z in (m, ~m)]; w1, v1 = np.linalg.eigh(M(h1)); v1 = v1[:, np.argsort(-w1)]; cv.append(np.cumsum([v1[:, a] @ M(h2) @ v1[:, a] for a in range(6)]) / np.trace(M(h2)))
print('on players not used to find them, summed:', ' '.join(f'{100*x:.0f}' for x in np.mean(cv, 0)))
for a in range(4): z = V[:, a] / D * np.sqrt(max(ev[a], 0)); z = z * np.sign(z[np.argmax(abs(z))]); print(f'  kind {a+1} (points a SD): ' + ', '.join(f'{nm[c]} {z[c]:+.1f}' for c in range(K)))
np.savez(f'{T}/h-{src}-{who}-{what}-{cell}.npz', C=C, H=H, q=q, b=b, V=V, ev=ev)
if cell == 'A' and what == 'miss': # named kinds, in order, each after the ones before
    t = np.repeat([1, -1], 6); hh = np.tile(np.repeat([1, 0, -1], 2), 2); s = np.tile([1, -1], 6); base = [np.ones(12)]; tot = np.trace(M(H)); out = []
    for lab, x in (('fast against slow', t), ('high against low, fast', hh * (t > 0)), ('high against low, slow', hh * (t < 0)), ('in against out, fast', s * (t > 0)), ('in against out, slow', s * (t < 0)), ('middle against edges', (hh == 0) * 1.)):
        x = x * D; 
        for z in base[1:]: x = x - (x @ z) * z
        z0 = D / np.linalg.norm(D); x = x - (x @ z0) * z0; x = x / np.linalg.norm(x); base.append(x); out.append(f'{lab} {100*(x@M(H)@x)/tot:.0f}')
    print('named kinds, % of the holes\' variance: ' + ', '.join(out))
